"""100% commercial-safe, $0 external data adapters (zero scraping, zero paid/NC APIs).

Every returned record includes:
  { source_name, source_url, license, verified, last_checked,
    attribution_required, safety_warnings, image_url, external_links, data }
"""

from __future__ import annotations

import json
import os
import re
import urllib.parse
import urllib.request
from abc import ABC, abstractmethod
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

from ttl_cache import TTL_PUBLIC_S, cache_get, cache_set, normalize_cache_key

USER_AGENT = "CeleronovaAISupport/1.0 (https://github.com/Fion676)"
DEFAULT_EPREL_URL = "https://eprel.ec.europa.eu/"
FCC_ID_URL = "https://www.fcc.gov/oet/ea/fccid"


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def join_brand_query(brand: str = "", query: str = "") -> str:
    b = " ".join((brand or "").strip().split())
    q = " ".join((query or "").strip().split())
    if not b:
        return q
    if not q:
        return b
    if q.lower().startswith(b.lower() + " ") or q.lower() == b.lower():
        return q
    if b.lower() in q.lower():
        return q
    return f"{b} {q}"


@dataclass
class VerifiedRecord:
    source_name: str
    source_url: str
    verified: bool
    license: str = "Official OEM"
    last_checked: str = field(default_factory=_now_iso)
    attribution_required: Optional[str] = None
    safety_warnings: List[str] = field(default_factory=list)
    image_url: Optional[str] = None
    external_links: List[Dict[str, str]] = field(default_factory=list)
    data: Optional[Dict[str, Any]] = None

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


OEM_PORTALS: Dict[str, str] = {
    "apple": "https://selfservicerepair.com/en-US/manuals",
    "iphone": "https://selfservicerepair.com/en-US/manuals",
    "ipad": "https://selfservicerepair.com/en-US/manuals",
    "macbook": "https://selfservicerepair.com/en-US/manuals",
    "samsung": "https://www.samsung.com/in/support/self-repair/",
    "lg": "https://www.lg.com/support/",
    "asus": "https://www.asus.com/support/",
    "lenovo": "https://psref.lenovo.com/",
    "dell": "https://www.dell.com/support/",
    "alienware": "https://www.dell.com/support/",
    "hp": "https://support.hp.com/",
    "acer": "https://www.acer.com/support/",
    "msi": "https://www.msi.com/support/",
    "oppo": "https://support.oppo.com/",
    "oneplus": "https://www.oneplus.com/support/",
    "xiaomi": "https://www.mi.com/global/support/",
    "redmi": "https://www.mi.com/global/support/",
    "poco": "https://www.mi.com/global/support/",
    "huawei": "https://consumer.huawei.com/en/support/",
    "honor": "https://www.honor.com/global/support/",
    "vivo": "https://www.vivo.com/en/support/",
    "pixel": "https://support.google.com/pixelphone/",
    "google": "https://support.google.com/pixelphone/",
    "nothing": "https://intl.nothing.tech/pages/support-centre",
    "fairphone": "https://support.fairphone.com/",
    "redmagic": "https://intl.redmagic.gg/pages/support",
    "bosch": "https://www.bosch-home.com/service/",
    "siemens": "https://www.siemens-home.bsh-group.com/support/",
    "nvidia": "https://www.nvidia.com/en-us/drivers/",
    "amd": "https://www.amd.com/en/support/",
    "intel": "https://www.intel.com/content/www/us/en/support.html",
    "windows": "https://learn.microsoft.com/en-us/windows/win32/com/com-error-codes-10",
    "directx": "https://learn.microsoft.com/en-us/windows/win32/com/com-error-codes-10",
}

OEM_DEEP_LINKS: Dict[str, List[Dict[str, str]]] = {
    "samsung": [
        {"label": "Samsung Self-Repair (IN)", "url": "https://www.samsung.com/in/support/self-repair/"},
        {"label": "Samsung Self-Repair (US)", "url": "https://www.samsung.com/us/support/self-repair/"},
    ],
    "apple": [{"label": "Apple Self Service Manuals", "url": "https://selfservicerepair.com/en-US/manuals"}],
    "lenovo": [{"label": "Lenovo PSREF Specs", "url": "https://psref.lenovo.com/"}],
    "asus": [{"label": "ASUS Official Support", "url": "https://www.asus.com/support/"}],
    "dell": [{"label": "Dell Official Support", "url": "https://www.dell.com/support/"}],
    "hp": [{"label": "HP Official Support", "url": "https://support.hp.com/"}],
    "lg": [{"label": "LG Official Support", "url": "https://www.lg.com/support/"}],
    "windows": [{"label": "Microsoft Learn Error Docs", "url": "https://learn.microsoft.com/en-us/windows/win32/com/com-error-codes-10"}],
}


def build_external_teardown_link(normalized_model: str) -> Dict[str, str]:
    """Browser-only external teardown search link (zero API calls)."""
    clean = " ".join((normalized_model or "").strip().split()) or "device"
    return {
        "label": "Search External Teardowns",
        "url": f"https://www.ifixit.com/Search?query={urllib.parse.quote(clean)}",
    }


def resolve_oem_url(brand: str = "", query: str = "") -> str:
    hay = f"{brand} {query}".lower().strip()
    for key, url in OEM_PORTALS.items():
        if key in hay:
            return url
    return DEFAULT_EPREL_URL


def build_oem_deep_links(brand: str = "", query: str = "", category: str = "") -> List[Dict[str, str]]:
    hay = f"{brand} {query} {category}".lower()
    links: List[Dict[str, str]] = []
    seen: set[str] = set()

    def _add(label: str, url: str) -> None:
        if url not in seen:
            seen.add(url)
            links.append({"label": label, "url": url})

    _add(
        build_external_teardown_link(f"{brand} {query}".strip())["label"],
        build_external_teardown_link(f"{brand} {query}".strip())["url"],
    )

    for key, items in OEM_DEEP_LINKS.items():
        if key in hay or (key == "apple" and any(x in hay for x in ("iphone", "ipad", "macbook"))) or (key == "dell" and "alienware" in hay):
            for it in items:
                _add(it["label"], it["url"])

    if len(links) <= 1:
        _add("Official OEM Manual", resolve_oem_url(brand, query))

    if any(k in hay for k in ("wifi", "wi-fi", "mt7921", "bluetooth", "fcc", "chip", "phone", "laptop")):
        _add("FCC ID Internal Filings", FCC_ID_URL)
    if any(k in hay for k in ("washer", "washing machine", "fridge", "dishwasher", "ac", "tv", "display", "monitor")):
        _add("EU EPREL Product Registry", DEFAULT_EPREL_URL)
    return links


def _http_get_json(url: str, headers: Optional[Dict[str, str]] = None, timeout_s: float = 4.0) -> Optional[Any]:
    hdrs = {"Accept": "application/json", "User-Agent": USER_AGENT}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, headers=hdrs)
    with urllib.request.urlopen(req, timeout=timeout_s) as resp:
        if resp.status != 200:
            return None
        return json.loads(resp.read().decode("utf-8"))


class SpecSourceAdapter(ABC):
    """Unified interface for commercial-safe external data adapters."""

    name: str

    @abstractmethod
    def lookup(self, query: str, brand: str = "", category: str = "") -> Optional[VerifiedRecord]:
        """Return a VerifiedRecord if verified data is found, otherwise None."""


class RepairWikiAdapter(SpecSourceAdapter):
    """Repair.wiki MediaWiki API (CC BY 3.0 — free commercial use)."""

    name = "Repair.wiki"

    def __init__(self, timeout_s: float = 4.0) -> None:
        self.timeout_s = timeout_s

    def lookup(self, query: str, brand: str = "", category: str = "") -> Optional[VerifiedRecord]:
        clean = query.strip()
        if not clean:
            return None
        ck = normalize_cache_key("repairwiki", clean)
        cached = cache_get(ck)
        if cached is not None:
            return VerifiedRecord(**cached) if cached else None

        search_url = (
            "https://repair.wiki/w/api.php?action=query&list=search&srlimit=3&format=json&srsearch="
            + urllib.parse.quote(clean, safe="")
        )
        payload = _http_get_json(search_url, timeout_s=self.timeout_s)
        hits = ((payload or {}).get("query") or {}).get("search") or []
        if not hits:
            cache_set(ck, False, TTL_PUBLIC_S)
            return None

        top = hits[0]
        title = str(top.get("title") or "").strip()
        if not title:
            return None

        extract_text = ""
        try:
            ext_url = (
                "https://repair.wiki/w/api.php?action=query&prop=extracts&explaintext=1"
                "&exintro=1&format=json&titles=" + urllib.parse.quote(title, safe="")
            )
            ext_payload = _http_get_json(ext_url, timeout_s=self.timeout_s) or {}
            pages = ((ext_payload.get("query") or {}).get("pages") or {})
            for pg in pages.values():
                if isinstance(pg, dict) and pg.get("extract"):
                    extract_text = str(pg["extract"]).strip()[:600]
                    break
        except Exception:
            extract_text = ""

        snippet = re.sub(r"<[^>]+>", "", str(top.get("snippet") or "")).strip()
        page_url = "https://repair.wiki/w/" + urllib.parse.quote(title.replace(" ", "_"), safe="_()")

        rec = VerifiedRecord(
            source_name="Repair.wiki",
            source_url=page_url,
            license="CC BY 3.0",
            verified=True,
            last_checked=_now_iso(),
            attribution_required=f"Source: Repair.wiki & contributors — '{title}' (CC BY 3.0).",
            safety_warnings=["Community technician notes — verify voltage & component values against OEM docs."],
            external_links=[{"label": f"Read on Repair.wiki: {title}", "url": page_url}],
            data={"title": title, "summary": extract_text or snippet or None},
        )
        cache_set(ck, rec.to_dict(), TTL_PUBLIC_S)
        return rec


class WikimediaAdapter(SpecSourceAdapter):
    """Wikidata (CC0) + Wikipedia REST API (CC BY-SA 4.0) — free commercial use."""

    name = "Wikimedia (Wikidata + Wikipedia)"

    def __init__(self, timeout_s: float = 4.0) -> None:
        self.timeout_s = timeout_s

    def lookup(self, query: str, brand: str = "", category: str = "") -> Optional[VerifiedRecord]:
        clean = query.strip()
        if not clean:
            return None
        ck = normalize_cache_key("wikimedia", clean)
        cached = cache_get(ck)
        if cached is not None:
            return VerifiedRecord(**cached) if cached else None

        wd_url = (
            "https://www.wikidata.org/w/api.php?action=wbsearchentities&language=en&limit=2&format=json&search="
            + urllib.parse.quote(clean, safe="")
        )
        wd = _http_get_json(wd_url, timeout_s=self.timeout_s) or {}
        wd_hit = (wd.get("search") or [None])[0]
        wd_label = (wd_hit or {}).get("label") or clean
        wd_desc = (wd_hit or {}).get("description") or None
        wd_id = (wd_hit or {}).get("id") or None

        wp_title = urllib.parse.quote(str(wd_label).replace(" ", "_"), safe="_()")
        wp_url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{wp_title}"
        wp = _http_get_json(wp_url, timeout_s=self.timeout_s)
        if not wp or wp.get("type") == "https://mediawiki.org/wiki/HyperSwitch/errors/not_found":
            if not wd_hit:
                cache_set(ck, False, TTL_PUBLIC_S)
                return None
            rec = VerifiedRecord(
                source_name="Wikidata",
                source_url=f"https://www.wikidata.org/wiki/{wd_id}",
                license="CC0",
                verified=True,
                last_checked=_now_iso(),
                attribution_required="Structured entity metadata via Wikidata (CC0).",
                image_url=None,
                data={"title": wd_label, "summary": wd_desc, "wikidata_id": wd_id},
            )
            cache_set(ck, rec.to_dict(), TTL_PUBLIC_S)
            return rec

        thumb = (wp.get("thumbnail") or {}).get("source")
        page_url = ((wp.get("content_urls") or {}).get("desktop") or {}).get("page") or f"https://en.wikipedia.org/wiki/{wp_title}"
        rec = VerifiedRecord(
            source_name="Wikipedia + Wikidata",
            source_url=page_url,
            license="CC BY-SA 4.0",
            verified=True,
            last_checked=_now_iso(),
            attribution_required="Overview & image via Wikipedia (CC BY-SA 4.0); entity ID via Wikidata (CC0).",
            image_url=thumb,
            external_links=[{"label": "Wikipedia Overview", "url": page_url}],
            data={
                "title": wp.get("title") or wd_label,
                "summary": wp.get("extract") or wd_desc,
                "description": wp.get("description") or wd_desc,
                "wikidata_id": wd_id,
            },
        )
        cache_set(ck, rec.to_dict(), TTL_PUBLIC_S)
        return rec


class EPRELAdapter(SpecSourceAdapter):
    """EU EPREL Public API (optional EPREL_API_KEY; skips silently if missing, no EU endorsement)."""

    name = "EU EPREL Registry"

    def __init__(self, timeout_s: float = 4.0) -> None:
        self.timeout_s = timeout_s

    def lookup(self, query: str, brand: str = "", category: str = "") -> Optional[VerifiedRecord]:
        api_key = os.getenv("EPREL_API_KEY", "").strip()
        api_base = os.getenv("EPREL_API_URL", "").strip()
        if not api_key or not api_base:
            return None

        cat_l = (category or "").lower()
        q_l = (query or "").lower()
        is_supported = cat_l in ("appliance", "washer", "tv", "phone", "tablet") or any(
            k in q_l for k in ("washer", "washing machine", "fridge", "dishwasher", "dryer", "tv", "display", "monitor", "smartphone", "tablet")
        )
        if not is_supported:
            return None

        ck = normalize_cache_key("eprel", query)
        cached = cache_get(ck)
        if cached is not None:
            return VerifiedRecord(**cached) if cached else None

        url = f"{api_base.rstrip('/')}?query={urllib.parse.quote(query.strip(), safe='')}"
        payload = _http_get_json(url, headers={"x-api-key": api_key}, timeout_s=self.timeout_s)
        if not payload or not payload.get("eprel_id"):
            return None

        eprel_url = f"{DEFAULT_EPREL_URL}screen/product/{payload['eprel_id']}"
        rec = VerifiedRecord(
            source_name=self.name,
            source_url=eprel_url,
            license="EU Public Open Data",
            verified=True,
            last_checked=_now_iso(),
            attribution_required="Data from EU EPREL public registry. No EU endorsement implied.",
            external_links=[{"label": "EU EPREL Product Sheet", "url": eprel_url}],
            data=payload,
        )
        cache_set(ck, rec.to_dict(), TTL_PUBLIC_S)
        return rec


class OEMLinkRegistryAdapter(SpecSourceAdapter):
    """Deep-link registry to official OEM support portals only (no scraping, no PDF hosting)."""

    name = "Official OEM Support Portal"

    def lookup(self, query: str, brand: str = "", category: str = "") -> Optional[VerifiedRecord]:
        hay = f"{brand} {query}".lower().strip()
        matched_key = next((k for k in OEM_PORTALS if k in hay), None)
        oem_url = OEM_PORTALS[matched_key] if matched_key else DEFAULT_EPREL_URL
        label = (
            f"Official {matched_key.upper()} Support Portal"
            if matched_key
            else "Official OEM / EPREL Support Portal"
        )
        links = build_oem_deep_links(brand=brand, query=query, category=category)
        return VerifiedRecord(
            source_name=label,
            source_url=oem_url,
            license="Official OEM",
            verified=False,
            last_checked=_now_iso(),
            attribution_required="Deep-link only. Manuals and copyrighted PDFs remain hosted by the OEM.",
            safety_warnings=[
                "Verify exact model/SKU, regional voltage (110–120 V vs 220–240 V), and part codes on the official OEM manual."
            ],
            external_links=links,
            data={
                "note": "No verified live record — confirm exact voltages, pinouts, torque, and part numbers on the official OEM portal.",
                "lookup_query": query.strip(),
            },
        )


DEFAULT_ADAPTERS: List[SpecSourceAdapter] = [
    RepairWikiAdapter(),
    WikimediaAdapter(),
    EPRELAdapter(),
]


def fetch_verified_spec_or_fallback(
    brand: str,
    model_query: str,
    category: str = "",
    adapters: Optional[Sequence[SpecSourceAdapter]] = None,
) -> VerifiedRecord:
    """Fail-closed lookup: tries commercial-safe adapters, else returns verified=False OEM deep-link."""
    full_query = join_brand_query(brand, model_query)
    for adapter in adapters if adapters is not None else DEFAULT_ADAPTERS:
        try:
            record = adapter.lookup(full_query, brand=brand, category=category)
            if record and record.verified:
                return record
        except Exception:
            continue

    return OEMLinkRegistryAdapter().lookup(full_query, brand=brand, category=category) or VerifiedRecord(
        source_name="Official OEM Support Portal",
        source_url=resolve_oem_url(brand, model_query),
        license="Official OEM",
        verified=False,
        last_checked=_now_iso(),
        external_links=build_oem_deep_links(brand=brand, query=model_query, category=category),
        data={"note": "Unverified — verify exact specs on the official OEM portal."},
    )
