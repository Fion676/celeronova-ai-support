"""Cached multi-source commercial-safe device resolver for Celeronova v8.5.

Merges RepairWikiAdapter (CC BY 3.0 fault diagnostics) WITH WikimediaAdapter
(real image_url + CC0/CC BY-SA 4.0 specs) and optional EPRELAdapter (when EPREL_API_KEY set),
so a Repair Wiki hit still displays the real device image. Never stops on the first match.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Sequence

from spec_adapters import (
    EPRELAdapter,
    OEMLinkRegistryAdapter,
    RepairWikiAdapter,
    SpecSourceAdapter,
    VerifiedRecord,
    WikimediaAdapter,
    build_oem_deep_links,
    join_brand_query,
)
from ttl_cache import TTL_QUERY_S, cache_get, cache_set, normalize_cache_key

NO_INTERNAL_NOTICE = (
    "No verified internal schematic on file — open the official OEM manual or external teardown search below."
)


def resolve_device_intel(
    query: str,
    brand: str = "",
    category: str = "",
    adapters: Optional[Sequence[SpecSourceAdapter]] = None,
) -> Dict[str, Any]:
    """Return merged, cached device overview, image_url, guides, external_links & license-tagged sources."""
    clean_q = join_brand_query(brand, query)
    ck = normalize_cache_key(f"intel:{category}", clean_q)
    cached = cache_get(ck)
    if cached is not None:
        return cached

    active_adapters = (
        list(adapters)
        if adapters is not None
        else [RepairWikiAdapter(), WikimediaAdapter(), EPRELAdapter()]
    )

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

    # Always iterate ALL adapters so RepairWiki diagnostics merge with Wikimedia image_url & specs
    for adapter in active_adapters:
        try:
            rec: Optional[VerifiedRecord] = adapter.lookup(clean_q, brand=brand, category=category)
        except Exception:
            continue
        if not rec or not rec.verified:
            continue

        d = rec.data or {}
        sources.append(rec.to_dict())

        if not image_url and rec.image_url:
            image_url = rec.image_url
        if not summary and d.get("summary"):
            summary = str(d["summary"])
        if isinstance(d.get("specs"), dict):
            specs.update(d["specs"])
        for lk in rec.external_links or []:
            _add_link(lk.get("label", ""), lk.get("url", ""))
        if rec.source_name == "Repair.wiki":
            has_verified_internal_guide = True
            guides.append(
                {
                    "title": d.get("title") or rec.source_name,
                    "source_name": rec.source_name,
                    "source_url": rec.source_url,
                    "license": rec.license,
                    "summary": d.get("summary"),
                    "safety_warnings": rec.safety_warnings,
                }
            )

    for lk in build_oem_deep_links(brand=brand, query=clean_q, category=category):
        _add_link(lk["label"], lk["url"])

    if not sources:
        fallback = OEMLinkRegistryAdapter().lookup(clean_q, brand=brand, category=category)
        if fallback:
            sources.append(fallback.to_dict())

    result: Dict[str, Any] = {
        "device_query": clean_q,
        "summary": summary,
        "image_url": image_url,
        "specs": specs,
        "guides": guides,
        "external_links": external_links,
        "sources": sources,
        "has_verified_internal_guide": has_verified_internal_guide,
        "internal_notice": None if has_verified_internal_guide else NO_INTERNAL_NOTICE,
    }
    cache_set(ck, result, TTL_QUERY_S)
    return result
