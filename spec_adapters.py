"""Unified verified external data adapters with fail-closed OEM fallback.

Every returned record MUST contain:
  { source_name, source_url, verified, last_checked, attribution_required, safety_warnings, data }
No scraping of GSMArena, TechPowerUp, or OEM portals; no reposting copyrighted PDFs.
"""

from __future__ import annotations

import json
import os
import urllib.parse
import urllib.request
from abc import ABC, abstractmethod
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


@dataclass
class VerifiedRecord:
    source_name: str
    source_url: str
    verified: bool
    last_checked: str = field(default_factory=_now_iso)
    attribution_required: Optional[str] = None
    safety_warnings: List[str] = field(default_factory=list)
    data: Optional[Dict[str, Any]] = None

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


OEM_PORTALS: Dict[str, str] = {
    "apple": "https://selfservicerepair.com/",
    "iphone": "https://selfservicerepair.com/",
    "ipad": "https://selfservicerepair.com/",
    "macbook": "https://selfservicerepair.com/",
    "samsung": "https://www.samsung.com/support/",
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
    "windows": "https://support.microsoft.com/windows",
}

DEFAULT_EPREL_URL = "https://eprel.ec.europa.eu/"


class SpecSourceAdapter(ABC):
    """Unified interface for verified external spec & repair guide adapters."""

    name: str

    @abstractmethod
    def lookup(self, query: str, brand: str = "", category: str = "") -> Optional[VerifiedRecord]:
        """Return a VerifiedRecord if verified data is found, otherwise None."""


class IFixitAdapter(SpecSourceAdapter):
    """iFixit API 2.0 adapter (Bearer token via IFIXIT_API_KEY).

    Preserves original URL, iFixit attribution, and safety warnings.
    """

    name = "iFixit"

    def __init__(self, timeout_s: float = 4.0) -> None:
        self.timeout_s = timeout_s

    def lookup(self, query: str, brand: str = "", category: str = "") -> Optional[VerifiedRecord]:
        api_key = os.getenv("IFIXIT_API_KEY", "").strip()
        if not api_key or not query.strip():
            return None

        encoded = urllib.parse.quote(query.strip(), safe="")
        url = f"https://www.ifixit.com/api/2.0/suggest/{encoded}?doctypes=guide,device"
        req = urllib.request.Request(
            url,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Accept": "application/json",
            },
        )
        with urllib.request.urlopen(req, timeout=self.timeout_s) as resp:
            if resp.status != 200:
                return None
            payload = json.loads(resp.read().decode("utf-8"))

        results = payload.get("results") or []
        if not results:
            return None
        top = results[0]
        guide_url = str(top.get("url") or "").strip()
        if not guide_url:
            return None

        warnings = top.get("warnings") or [
            "Follow all original iFixit guide safety warnings and disconnect power/battery before disassembly."
        ]
        author = top.get("author") or "iFixit Community"
        return VerifiedRecord(
            source_name="iFixit",
            source_url=guide_url,
            verified=True,
            last_checked=_now_iso(),
            attribution_required=f"Guide data via iFixit (author: {author}). Retain original URL and safety warnings.",
            safety_warnings=[str(w) for w in warnings],
            data={
                "title": top.get("title"),
                "data_type": top.get("dataType"),
                "summary": top.get("summary"),
            },
        )


class TechSpecsAdapter(SpecSourceAdapter):
    """Structured device specs connector (TechSpecs / MobileAPI via env keys).

    No web scraping. Returns None cleanly when no API key is configured.
    """

    name = "TechSpecs / MobileAPI"

    def __init__(self, timeout_s: float = 4.0) -> None:
        self.timeout_s = timeout_s

    def lookup(self, query: str, brand: str = "", category: str = "") -> Optional[VerifiedRecord]:
        api_key = (os.getenv("TECHSPECS_API_KEY") or os.getenv("MOBILEAPI_KEY") or "").strip()
        endpoint = (os.getenv("TECHSPECS_API_URL") or "").strip()
        if not api_key or not endpoint or not query.strip():
            return None

        url = f"{endpoint.rstrip('/')}?query={urllib.parse.quote(query.strip(), safe='')}"
        req = urllib.request.Request(
            url,
            headers={"Authorization": f"Bearer {api_key}", "Accept": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=self.timeout_s) as resp:
            if resp.status != 200:
                return None
            payload = json.loads(resp.read().decode("utf-8"))

        source_url = str(payload.get("source_url") or endpoint)
        if not payload.get("specs"):
            return None
        return VerifiedRecord(
            source_name=self.name,
            source_url=source_url,
            verified=True,
            last_checked=_now_iso(),
            attribution_required="Structured specs via licensed TechSpecs/MobileAPI feed.",
            safety_warnings=[],
            data={"specs": payload["specs"]},
        )


class EPRELAdapter(SpecSourceAdapter):
    """EU EPREL connector stub for appliances and electronic displays."""

    name = "EU EPREL Registry"

    def __init__(self, timeout_s: float = 4.0) -> None:
        self.timeout_s = timeout_s

    def lookup(self, query: str, brand: str = "", category: str = "") -> Optional[VerifiedRecord]:
        cat_l = (category or "").lower()
        q_l = (query or "").lower()
        is_appliance_or_display = cat_l in ("appliance", "washer", "tv") or any(
            k in q_l for k in ("washer", "washing machine", "fridge", "dishwasher", "dryer", "tv", "display", "monitor")
        )
        if not is_appliance_or_display:
            return None

        api_base = os.getenv("EPREL_API_URL", "").strip()
        if api_base:
            url = f"{api_base.rstrip('/')}?query={urllib.parse.quote(query.strip(), safe='')}"
            req = urllib.request.Request(url, headers={"Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=self.timeout_s) as resp:
                if resp.status == 200:
                    payload = json.loads(resp.read().decode("utf-8"))
                    if payload.get("eprel_id"):
                        return VerifiedRecord(
                            source_name=self.name,
                            source_url=f"{DEFAULT_EPREL_URL}screen/product/{payload['eprel_id']}",
                            verified=True,
                            last_checked=_now_iso(),
                            attribution_required="Official EU EPREL product energy & repairability registry.",
                            data=payload,
                        )
        # Official deep-link fallback only (unverified specific model)
        return None


class OEMLinkRegistryAdapter(SpecSourceAdapter):
    """Deep-link registry to official OEM support portals only (no scraping, no PDF hosting)."""

    name = "Official OEM Support Portal"

    def lookup(self, query: str, brand: str = "", category: str = "") -> Optional[VerifiedRecord]:
        hay = f"{brand} {query}".lower().strip()
        matched_key = None
        for key in OEM_PORTALS:
            if key in hay:
                matched_key = key
                break
        oem_url = OEM_PORTALS[matched_key] if matched_key else DEFAULT_EPREL_URL
        label = (
            f"Official {matched_key.upper()} Support Portal"
            if matched_key
            else "Official OEM / EPREL Support Portal"
        )
        return VerifiedRecord(
            source_name=label,
            source_url=oem_url,
            verified=False,
            last_checked=_now_iso(),
            attribution_required="Deep-link only. Manuals and copyrighted PDFs remain hosted by the OEM.",
            safety_warnings=[
                "Verify exact model/SKU, regional voltage (110–120 V vs 220–240 V), and part codes on the official OEM manual."
            ],
            data={
                "note": (
                    "No verified live adapter record available — confirm exact voltages, pinouts, "
                    "torque, and part numbers directly via the official OEM portal."
                ),
                "lookup_query": query.strip(),
            },
        )


def resolve_oem_url(brand: str = "", query: str = "") -> str:
    hay = f"{brand} {query}".lower().strip()
    for key, url in OEM_PORTALS.items():
        if key in hay:
            return url
    return DEFAULT_EPREL_URL


DEFAULT_ADAPTERS: List[SpecSourceAdapter] = [
    IFixitAdapter(),
    TechSpecsAdapter(),
    EPRELAdapter(),
]


def fetch_verified_spec_or_fallback(
    brand: str,
    model_query: str,
    category: str = "",
    adapters: Optional[Sequence[SpecSourceAdapter]] = None,
) -> VerifiedRecord:
    """Fail-closed lookup: tries verified adapters first, else returns verified=False OEM deep-link."""
    full_query = f"{brand} {model_query}".strip()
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
        verified=False,
        last_checked=_now_iso(),
        data={"note": "Unverified — verify exact specs on the official OEM portal."},
    )
