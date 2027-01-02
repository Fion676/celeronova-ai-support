"""Parallel cached open-world device resolver for Celeronova v8.6.

- Accepts ParsedDevice (from device_parser.py) so live APIs receive ONLY clean exact_model.
- Runs RepairWikiAdapter, WikimediaAdapter, and EPRELAdapter CONCURRENTLY (ThreadPoolExecutor, 3.5s timeout).
- Merges Repair.wiki (CC BY 3.0) diagnostics WITH Wikimedia (CC0/CC BY-SA 4.0) image_url & specs.
- Pure software/gaming errors skip hardware teardown links and suppress the no-internal-schematic banner.
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Any, Dict, List, Optional, Sequence

from device_parser import ParsedDevice, is_followup_query, is_physical_symptom, parse_device_query
from spec_adapters import (
    EPRELAdapter,
    MS_LEARN_URL,
    OEMLinkRegistryAdapter,
    RepairWikiAdapter,
    SoftwareIntelAdapter,
    SpecSourceAdapter,
    VerifiedRecord,
    WikimediaAdapter,
    build_oem_deep_links,
    truncate_sentence,
)
from ttl_cache import QUERY_CACHE_VER, TTL_QUERY_S, cache_get, cache_set, normalize_cache_key

NO_INTERNAL_NOTICE = (
    "No verified internal schematic on file — open the official OEM manual or external teardown search below."
)


def _run_adapter(
    adapter: SpecSourceAdapter,
    clean_model: str,
    brand: str,
    category: str,
    model_family: str,
    symptom: str,
) -> Optional[VerifiedRecord]:
    try:
        return adapter.lookup(
            clean_model,
            brand=brand,
            category=category,
            model_family=model_family,
            symptom=symptom,
        )
    except TypeError:
        # Backward compatibility with simple mock adapters implementing lookup(query, brand=, category=)
        return adapter.lookup(clean_model, brand=brand, category=category)
    except Exception:
        return None


def resolve_device_intel(
    query: str,
    brand: str = "",
    category: str = "",
    adapters: Optional[Sequence[SpecSourceAdapter]] = None,
    parsed: Optional[ParsedDevice] = None,
    software_adapter: Optional[SoftwareIntelAdapter] = None,
) -> Optional[Dict[str, Any]]:
    """Return merged, parallel-fetched, cached device intel (+ software_intel when app_or_game present)."""
    # Follow-up guard: NEVER hit live adapters on conversational follow-ups
    if (parsed and parsed.is_followup) or (not parsed and is_followup_query(query) and not brand):
        return None

    p = parsed or parse_device_query(query=query, custom_device=f"{brand}".strip() if brand and brand.lower() not in query.lower() else "")
    if p.is_followup:
        return None

    exact_model = p.exact_model or ""
    eff_brand = brand or p.brand
    eff_cat = category or p.device_category
    eff_family = p.model_family or ""
    eff_symptom = p.symptom or ""
    app_or_game = p.app_or_game or ""
    is_sw_symptom = bool(p.is_pure_software or (app_or_game and not is_physical_symptom(eff_symptom)))

    # Safeguard #3: pure software/gaming error with no hardware model
    if p.is_pure_software and not exact_model:
        sw_links = build_oem_deep_links(brand="microsoft", query=p.error_code or p.symptom, category=eff_cat, is_pure_software=True)
        return {
            "device_query": p.error_code or "Software / OS Error",
            "exact_model": "",
            "brand": eff_brand,
            "device_category": eff_cat,
            "os_or_platform": p.os_or_platform,
            "app_or_game": app_or_game,
            "is_pure_software": True,
            "is_software_symptom": True,
            "parsed_device": p.to_dict(),
            "summary": None,
            "image_url": None,
            "specs": {},
            "guides": [],
            "external_links": sw_links,
            "sources": [
                {
                    "source_name": "Microsoft Learn / Official Docs",
                    "source_url": MS_LEARN_URL,
                    "license": "Official Docs",
                    "verified": False,
                    "last_checked": "",
                    "attribution_required": "Software/OS diagnostic guidance — verify error details in official documentation.",
                }
            ],
            "software_intel": None,
            "has_verified_internal_guide": False,
            "internal_notice": None,
        }

    # Never pass app_or_game or unvalidated freeform text to hardware adapters
    lookup_q = exact_model.strip()
    if not lookup_q:
        return None
    if app_or_game and app_or_game.lower() in lookup_q.lower():
        return None

    ck = normalize_cache_key(f"intel_{QUERY_CACHE_VER}:{eff_cat}", f"{lookup_q}|{eff_family}|{eff_symptom}|{app_or_game}|{is_sw_symptom}")
    cached = cache_get(ck)
    if cached is not None:
        return cached

    active_adapters = (
        list(adapters)
        if adapters is not None
        else [RepairWikiAdapter(), WikimediaAdapter(), EPRELAdapter()]
    )
    sw_ad = software_adapter or (SoftwareIntelAdapter() if app_or_game else None)

    records: List[VerifiedRecord] = []
    software_intel: Optional[Dict[str, Any]] = None
    max_w = min(4, len(active_adapters) + (1 if sw_ad and app_or_game else 0))
    if max_w > 0:
        with ThreadPoolExecutor(max_workers=max_w) as pool:
            futs = [
                pool.submit(_run_adapter, ad, lookup_q, eff_brand, eff_cat, eff_family, eff_symptom)
                for ad in active_adapters
            ]
            sw_fut = pool.submit(sw_ad.lookup, app_or_game) if (sw_ad and app_or_game) else None
            for fut in as_completed(futs):
                rec = fut.result()
                if rec and rec.verified:
                    records.append(rec)
            if sw_fut is not None:
                try:
                    software_intel = sw_fut.result()
                except Exception:
                    software_intel = None

    sources: List[Dict[str, Any]] = []
    guides: List[Dict[str, Any]] = []
    specs: Dict[str, Any] = {}
    external_links: List[Dict[str, str]] = []
    seen_urls: set[str] = set()
    summary: Optional[str] = None
    image_url: Optional[str] = None
    has_verified_internal_guide = False

    def _add_link(label: str, url: str) -> None:
        if url and url not in seen_urls:
            seen_urls.add(url)
            external_links.append({"label": label, "url": url})

    # Prefer Wikimedia summary/image_url + Repair.wiki diagnostics merged together
    for rec in sorted(records, key=lambda r: 0 if "Wikipedia" in r.source_name or "Wikidata" in r.source_name else 1):
        d = rec.data or {}
        sources.append(rec.to_dict())
        if not image_url and rec.image_url:
            image_url = rec.image_url
        if not summary and d.get("summary"):
            summary = truncate_sentence(str(d["summary"]), max_len=280)
        if isinstance(d.get("specs"), dict):
            specs.update(d["specs"])
        for lk in rec.external_links or []:
            _add_link(lk.get("label", ""), lk.get("url", ""))
        if rec.source_name == "Repair.wiki" and not is_sw_symptom:
            has_verified_internal_guide = True
            guides.append(
                {
                    "title": d.get("title") or rec.source_name,
                    "source_name": rec.source_name,
                    "source_url": rec.source_url,
                    "license": rec.license,
                    "summary": truncate_sentence(str(d.get("summary") or ""), max_len=220) if d.get("summary") else None,
                    "safety_warnings": rec.safety_warnings,
                }
            )

    for lk in build_oem_deep_links(brand=eff_brand, query=lookup_q, category=eff_cat, is_pure_software=is_sw_symptom, os_or_platform=p.os_or_platform):
        if is_sw_symptom and "teardown" in lk["label"].lower():
            continue
        _add_link(lk["label"], lk["url"])

    if not sources:
        fallback = OEMLinkRegistryAdapter().lookup(
            lookup_q,
            brand=eff_brand,
            category=eff_cat,
            is_pure_software=is_sw_symptom,
            os_or_platform=p.os_or_platform,
        )
        if fallback:
            sources.append(fallback.to_dict())

    result: Dict[str, Any] = {
        "device_query": lookup_q,
        "exact_model": lookup_q,
        "brand": eff_brand,
        "device_category": eff_cat,
        "os_or_platform": p.os_or_platform,
        "app_or_game": app_or_game,
        "is_pure_software": False,
        "is_software_symptom": is_sw_symptom,
        "parsed_device": p.to_dict(),
        "summary": summary,
        "image_url": image_url,
        "specs": specs,
        "guides": guides,
        "external_links": external_links,
        "sources": sources,
        "software_intel": software_intel,
        "has_verified_internal_guide": has_verified_internal_guide,
        "internal_notice": None if (has_verified_internal_guide or is_sw_symptom) else NO_INTERNAL_NOTICE,
    }
    cache_set(ck, result, TTL_QUERY_S)
    return result
