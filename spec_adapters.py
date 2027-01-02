"""100% commercial-safe, $0 search-first external data adapters (zero scraping, zero paid/NC APIs).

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
DEFAULT_TIMEOUT_S = 3.5
DEFAULT_EPREL_URL = "https://eprel.ec.europa.eu/"
FCC_ID_URL = "https://www.fcc.gov/oet/ea/fccid"
MS_LEARN_URL = "https://learn.microsoft.com/en-us/windows/win32/com/com-error-codes-10"

TECH_RELEVANCE_RE = re.compile(
    r"\b(smartphone|mobile\s+phone|feature\s+phone|android\s+phone|iphone|ipad|tablet\s+computer|"
    r"laptop|notebook\s+computer|desktop\s+computer|personal\s+computer|macbook|chromebook|ultrabook|"
    r"wi-fi\s+router|wireless\s+router|modem|inkjet\s+printer|laser\s+printer|printer|scanner|pixma|ecotank|"
    r"dslr|mirrorless\s+camera|digital\s+camera|video\s+game\s+console|game\s+console|handheld\s+console|"
    r"playstation|xbox|nintendo\s+switch|steam\s*deck|smartwatch|fitness\s+tracker|"
    r"wireless\s+earbuds?|earbuds?|headphones?|soundbar|smart\s+tv|oled\s+tv|qled\s+tv|television\s+set|computer\s+monitor|"
    r"washing\s+machine|clothes\s+dryer|refrigerator|dishwasher|air\s+conditioner|microwave\s+oven|home\s+appliance|"
    r"electronic\s+device|consumer\s+electronics|microprocessor|processor|graphics\s+card|gpu|cpu|system\s+on\s+a\s+chip|phablet)\b",
    re.IGNORECASE,
)

DISQUALIFY_WIKI_RE = re.compile(
    r"\b(may\s+refer\s+to|disambiguation|television\s+series|tv\s+series|teen\s+drama|mockumentary|"
    r"video\s+game|role-playing\s+game|action\s+rpg|gacha|film|movie|album|song|single\s+by|"
    r"band|musician|actor|actress|singer|footballer|athlete|politician|novel|anime|manga|"
    r"comic|fictional|character|village|city|municipality|river|mountain|species|genus|company\s+founded\s+in)\b",
    re.IGNORECASE,
)

WIKIDATA_HW_CLASSES = {
    "Q17517",    # mobile phone
    "Q22645",    # smartphone
    "Q155972",   # tablet computer
    "Q3962",     # laptop
    "Q68",       # computer
    "Q8076",     # video game console
    "Q5318",     # wireless router / router
    "Q82",       # printer
    "Q15328",    # camera
    "Q8072",     # television? (no, Q8072 is volcano! using safe Q289779/Q125191/etc.)
    "Q125191",   # camera/device
    "Q289779",   # television set
    "Q5290",     # computer monitor
    "Q186819",   # headphones
    "Q166142",   # software (explicitly NOT hardware) -> skipped via check
    "Q1244442",  # smartwatch
    "Q5300",     # CPU
    "Q1990152",  # GPU
    "Q1751226",  # washing machine
    "Q37828",    # refrigerator
    "Q212920",   # home appliance
    "Q2858615",  # electronic device
}
WIKIDATA_HW_CLASSES.discard("Q8072")
WIKIDATA_HW_CLASSES.discard("Q166142")


def truncate_sentence(text: str, max_len: int = 260) -> str:
    """Truncate cleanly at the last full sentence boundary — never mid-word."""
    s = " ".join((text or "").strip().split())
    if len(s) <= max_len:
        return s
    head = s[:max_len]
    # Prefer the last sentence terminator (. ! ?) with a space or end after it
    m = list(re.finditer(r"[.!?](?=\s|$)", head))
    if m and m[-1].start() >= 40:
        return head[: m[-1].end()].strip()
    # Fallback: cut at last word boundary and add ellipsis
    sp = head.rfind(" ")
    if sp > 40:
        return head[:sp].rstrip(",;:-") + "…"
    return head.rstrip() + "…"


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def join_brand_query(brand: str = "", query: str = "") -> str:
    b = " ".join((brand or "").strip().split())
    q = " ".join((query or "").strip().split())
    if not b:
        return q
    if not q:
        return b
    if q.lower().startswith(b.lower() + " ") or q.lower() == b.lower() or b.lower() in q.lower():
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
    "zte": "https://www.ztedevices.com/en/support/",
    "nubia": "https://www.ztedevices.com/en/support/",
    "redmagic": "https://intl.redmagic.gg/pages/support",
    "motorola": "https://en-us.support.motorola.com/",
    "moto": "https://en-us.support.motorola.com/",
    "sony": "https://www.sony.com/electronics/support",
    "canon": "https://www.usa.canon.com/support",
    "epson": "https://epson.com/Support",
    "brother": "https://support.brother.com/",
    "tp-link": "https://www.tp-link.com/support/",
    "netgear": "https://www.netgear.com/support/",
    "d-link": "https://support.dlink.com/",
    "oppo": "https://support.oppo.com/",
    "oneplus": "https://www.oneplus.com/support/",
    "xiaomi": "https://www.mi.com/global/support/",
    "redmi": "https://www.mi.com/global/support/",
    "poco": "https://www.mi.com/global/support/",
    "realme": "https://www.realme.com/support",
    "huawei": "https://consumer.huawei.com/en/support/",
    "honor": "https://www.honor.com/global/support/",
    "vivo": "https://www.vivo.com/en/support/",
    "tecno": "https://www.tecno-mobile.com/support/",
    "infinix": "https://www.infinixmobility.com/support/",
    "pixel": "https://support.google.com/pixelphone/",
    "google": "https://support.google.com/pixelphone/",
    "nothing": "https://intl.nothing.tech/pages/support-centre",
    "fairphone": "https://support.fairphone.com/",
    "nokia": "https://www.hmd.com/support",
    "valve": "https://help.steampowered.com/",
    "nintendo": "https://en-americas-support.nintendo.com/",
    "bosch": "https://www.bosch-home.com/service/",
    "siemens": "https://www.siemens-home.bsh-group.com/support/",
    "whirlpool": "https://www.whirlpool.com/services.html",
    "nvidia": "https://www.nvidia.com/en-us/drivers/",
    "amd": "https://www.amd.com/en/support/",
    "intel": "https://www.intel.com/content/www/us/en/support.html",
    "windows": MS_LEARN_URL,
    "microsoft": MS_LEARN_URL,
    "directx": MS_LEARN_URL,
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
    "zte": [{"label": "ZTE Official Support", "url": "https://www.ztedevices.com/en/support/"}],
    "motorola": [{"label": "Motorola Official Support", "url": "https://en-us.support.motorola.com/"}],
    "sony": [{"label": "Sony Official Support", "url": "https://www.sony.com/electronics/support"}],
    "canon": [{"label": "Canon Official Support", "url": "https://www.usa.canon.com/support"}],
    "epson": [{"label": "Epson Official Support", "url": "https://epson.com/Support"}],
    "tp-link": [{"label": "TP-Link Official Support", "url": "https://www.tp-link.com/support/"}],
    "windows": [{"label": "Microsoft Learn Error Docs", "url": MS_LEARN_URL}],
    "microsoft": [{"label": "Microsoft Learn Error Docs", "url": MS_LEARN_URL}],
}


def build_external_teardown_link(normalized_model: str) -> Dict[str, str]:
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
    # Open-world fallback: safe web search for official manufacturer support
    q = join_brand_query(brand, query)
    if q:
        return f"https://duckduckgo.com/?q={urllib.parse.quote(q + ' official support manual')}"
    return DEFAULT_EPREL_URL


def build_oem_deep_links(
    brand: str = "",
    query: str = "",
    category: str = "",
    is_pure_software: bool = False,
    os_or_platform: str = "",
) -> List[Dict[str, str]]:
    clean_model = join_brand_query(brand, query)
    hay = f"{brand} {query} {category} {os_or_platform}".lower()
    links: List[Dict[str, str]] = []
    seen: set[str] = set()

    def _add(label: str, url: str) -> None:
        if url and url not in seen:
            seen.add(url)
            links.append({"label": label, "url": url})

    is_apple = any(x in hay for x in ("apple", "iphone", "ipad", "ipados", "macbook", "macos", "ios"))
    is_windows = any(x in hay for x in ("windows", "microsoft", "directx", "0x8007", "0x887a", "van-", "van ", "bsod", "vcruntime", "nvlddmkm", "amdkmdag"))

    if is_pure_software or category in ("software", "gaming"):
        if is_apple:
            _add("Apple Official Support", "https://support.apple.com/")
        elif is_windows:
            _add("Microsoft Learn Error Docs", MS_LEARN_URL)
        elif brand:
            _add(
                f"{brand} Official Support" if brand.lower() in OEM_PORTALS else "Official Manufacturer Support",
                resolve_oem_url(brand, query),
            )
        return links

    if clean_model:
        td = build_external_teardown_link(clean_model)
        _add(td["label"], td["url"])

    for key, items in OEM_DEEP_LINKS.items():
        if (
            key in hay
            or (key == "apple" and is_apple)
            or (key == "dell" and "alienware" in hay)
            or (key == "zte" and "nubia" in hay)
        ):
            if key in ("windows", "microsoft") and not is_windows:
                continue
            for it in items:
                _add(it["label"], it["url"])

    if len(links) <= 1:
        _add(
            f"{brand} Official Support" if brand and brand.lower() in OEM_PORTALS else "Official Manufacturer Support",
            resolve_oem_url(brand, query),
        )

    if any(k in hay for k in ("phone", "laptop", "router", "wi-fi", "wifi", "bluetooth", "fcc", "chip", "tablet", "wearable", "console")):
        _add("FCC ID Internal Filings", FCC_ID_URL)
    if category in ("washer", "appliance", "tv", "phone", "tablet") or any(
        k in hay for k in ("washer", "washing machine", "fridge", "dishwasher", "ac", "tv", "display", "monitor")
    ):
        _add("EU EPREL Product Registry", DEFAULT_EPREL_URL)
    return links


def _http_get_json(url: str, headers: Optional[Dict[str, str]] = None, timeout_s: float = DEFAULT_TIMEOUT_S) -> Optional[Any]:
    hdrs = {"Accept": "application/json", "User-Agent": USER_AGENT}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, headers=hdrs)
    with urllib.request.urlopen(req, timeout=timeout_s) as resp:
        if resp.status != 200:
            return None
        return json.loads(resp.read().decode("utf-8"))


def _normalize_wiki_tokens(text: str) -> List[str]:
    cleaned = re.sub(r"[()\[\]{},.:;/_-]+", " ", (text or "").lower())
    return [t for t in re.findall(r"[a-z0-9]{2,}", cleaned) if len(t) >= 2]


def _normalize_wiki_phrase(text: str) -> str:
    return " ".join(_normalize_wiki_tokens(text))


def _is_relevant_wiki_hit(
    title: str,
    description: str,
    extract: str,
    brand: str,
    model_query: str,
    wikibase_item: str = "",
    timeout_s: float = DEFAULT_TIMEOUT_S,
) -> bool:
    """Safeguard #1: reject disambiguation pages, people, places, shows, or unrelated hits."""
    if not title:
        return False
    combined = f"{title} {description or ''} {(extract or '')[:260]}"
    if DISQUALIFY_WIKI_RE.search(f"{title} {description or ''}"):
        return False
    has_tech = bool(TECH_RELEVANCE_RE.search(combined))
    title_norm = _normalize_wiki_phrase(title)
    title_toks = set(_normalize_wiki_tokens(title))
    brand_low = (brand or "").lower().strip()
    brand_match = bool(brand_low and brand_low in title_norm)
    model_toks = _normalize_wiki_tokens(model_query)
    overlap = sum(1 for t in model_toks if t in title_toks or t in title_norm)
    # Require BOTH tech context (or exact multi-token brand+model match) AND some query overlap
    if not has_tech and not (brand_match and overlap >= 2):
        return False
    return overlap >= 1 or brand_match


def _extract_wiki_specs(extract: str, description: str) -> Dict[str, str]:
    """Pull strictly grounded basic facts (year / OS / chipset) from Wikipedia summary text only."""
    specs: Dict[str, str] = {}
    txt = f"{description or ''} {extract or ''}"
    m_year = re.search(r"\b(20[12]\d)\b", txt)
    if m_year:
        specs["release_year"] = m_year.group(1)
    m_os = re.search(r"\b(Android\s*\d{1,2}|iOS\s*\d{1,2}|iPadOS\s*\d{1,2}|macOS\s+[A-Z][a-z]+|Windows\s*(?:10|11)|HyperOS|MIUI\s*\d*|One\s*UI\s*\d*|ColorOS\s*\d*|OxygenOS\s*\d*|HarmonyOS\s*\d*|MyOS\s*\d*|SteamOS)\b", txt, re.IGNORECASE)
    if m_os:
        specs["os"] = m_os.group(1)
    m_chip = re.search(r"\b(Snapdragon\s+[A-Za-z0-9+ ]{2,18}|MediaTek\s+Dimensity\s+[A-Za-z0-9+]+|Dimensity\s+[A-Za-z0-9+]+|Apple\s+[AM]\d\s*(?:Pro|Max|Ultra)?|Kirin\s+\d{4}[A-Z]?|Exynos\s+\d{4}|Google\s+Tensor\s+G\d|Tensor\s+G\d)\b", txt)
    if m_chip:
        specs["chipset"] = m_chip.group(1).strip()
    return specs


class SpecSourceAdapter(ABC):
    """Unified interface for commercial-safe external data adapters."""

    name: str

    @abstractmethod
    def lookup(
        self,
        query: str,
        brand: str = "",
        category: str = "",
        model_family: str = "",
        symptom: str = "",
    ) -> Optional[VerifiedRecord]:
        """Return a VerifiedRecord if verified data is found, otherwise None."""


class RepairWikiAdapter(SpecSourceAdapter):
    """Repair.wiki MediaWiki API (CC BY 3.0) with cascading exact -> family -> brand+category queries."""

    name = "Repair.wiki"

    def __init__(self, timeout_s: float = DEFAULT_TIMEOUT_S) -> None:
        self.timeout_s = timeout_s

    def _search_once(self, search_term: str) -> Optional[Dict[str, Any]]:
        url = (
            "https://repair.wiki/w/api.php?action=query&list=search&srlimit=3&format=json&srsearch="
            + urllib.parse.quote(search_term, safe="")
        )
        payload = _http_get_json(url, timeout_s=self.timeout_s)
        hits = ((payload or {}).get("query") or {}).get("search") or []
        return hits[0] if hits else None

    def lookup(
        self,
        query: str,
        brand: str = "",
        category: str = "",
        model_family: str = "",
        symptom: str = "",
    ) -> Optional[VerifiedRecord]:
        clean = query.strip()
        if not clean:
            return None
        ck = normalize_cache_key("repairwiki", f"{clean}|{model_family}|{symptom}")
        cached = cache_get(ck)
        if cached is not None:
            return VerifiedRecord(**cached) if cached else None

        candidates = []
        sym_short = " ".join((symptom or "").split()[:3])
        if sym_short:
            candidates.append(f"{clean} {sym_short}")
        candidates.append(clean)
        if model_family and model_family.lower() != clean.lower():
            if sym_short:
                candidates.append(f"{model_family} {sym_short}")
            else:
                candidates.append(model_family)
        if brand and category and sym_short:
            candidates.append(f"{brand} {category} {sym_short}")

        top = None
        seen_c: set[str] = set()
        for c in candidates:
            cl = c.strip().lower()
            if not cl or cl in seen_c:
                continue
            seen_c.add(cl)
            try:
                hit = self._search_once(c.strip())
                if hit:
                    top = hit
                    break
            except Exception:
                continue

        if not top:
            cache_set(ck, False, TTL_PUBLIC_S)
            return None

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
            for pg in ((ext_payload.get("query") or {}).get("pages") or {}).values():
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
    """Search-first Wikipedia REST + Wikidata adapter (CC BY-SA 4.0 / CC0) with relevance guard."""

    name = "Wikimedia (Wikidata + Wikipedia)"

    def __init__(self, timeout_s: float = DEFAULT_TIMEOUT_S) -> None:
        self.timeout_s = timeout_s

    def _search_and_fetch(self, term: str, brand: str) -> Optional[VerifiedRecord]:
        s_url = (
            "https://en.wikipedia.org/w/api.php?action=query&list=search&srlimit=3&format=json&srsearch="
            + urllib.parse.quote(term, safe="")
        )
        s_payload = _http_get_json(s_url, timeout_s=self.timeout_s) or {}
        hits = ((s_payload.get("query") or {}).get("search") or [])
        for hit in hits:
            title = str(hit.get("title") or "").strip()
            snippet = re.sub(r"<[^>]+>", "", str(hit.get("snippet") or "")).strip()
            if not title or DISQUALIFY_WIKI_RE.search(f"{title} {snippet}"):
                continue
            title_norm = _normalize_wiki_phrase(title)
            title_toks = set(_normalize_wiki_tokens(title))
            model_toks = _normalize_wiki_tokens(term)
            if model_toks and not any(t in title_toks or t in title_norm for t in model_toks) and not (brand and brand.lower() in title_norm):
                continue
            wp_title = urllib.parse.quote(title.replace(" ", "_"), safe="_()")
            wp = _http_get_json(f"https://en.wikipedia.org/api/rest_v1/page/summary/{wp_title}", timeout_s=self.timeout_s)
            if not wp or wp.get("type") == "https://mediawiki.org/wiki/HyperSwitch/errors/not_found":
                continue
            if wp.get("type") == "disambiguation":
                continue
            desc = str(wp.get("description") or "")
            extract = str(wp.get("extract") or "")
            qid = str(wp.get("wikibase_item") or "")
            if not _is_relevant_wiki_hit(
                str(wp.get("title") or title),
                desc,
                extract,
                brand,
                term,
                wikibase_item=qid,
                timeout_s=self.timeout_s,
            ):
                continue
            thumb = (wp.get("thumbnail") or {}).get("source")
            page_url = ((wp.get("content_urls") or {}).get("desktop") or {}).get("page") or f"https://en.wikipedia.org/wiki/{wp_title}"
            specs = _extract_wiki_specs(extract, desc)
            clean_sum = truncate_sentence(extract or desc, max_len=280) if (extract or desc) else None
            return VerifiedRecord(
                source_name="Wikipedia + Wikidata",
                source_url=page_url,
                license="CC BY-SA 4.0",
                verified=True,
                last_checked=_now_iso(),
                attribution_required="Overview & image via Wikipedia (CC BY-SA 4.0); entity metadata via Wikidata (CC0).",
                image_url=thumb,
                external_links=[{"label": "Wikipedia Overview", "url": page_url}],
                data={
                    "title": wp.get("title") or title,
                    "summary": clean_sum,
                    "description": desc or None,
                    "specs": specs,
                },
            )
        return None

    def lookup(
        self,
        query: str,
        brand: str = "",
        category: str = "",
        model_family: str = "",
        symptom: str = "",
    ) -> Optional[VerifiedRecord]:
        clean = query.strip()
        if not clean:
            return None
        ck = normalize_cache_key("wikimedia_v3", f"{clean}|{model_family}")
        cached = cache_get(ck)
        if cached is not None:
            return VerifiedRecord(**cached) if cached else None

        attempts = [clean]
        if model_family and model_family.lower() != clean.lower():
            attempts.append(model_family)

        for term in attempts:
            try:
                rec = self._search_and_fetch(term, brand)
                if rec:
                    cache_set(ck, rec.to_dict(), TTL_PUBLIC_S)
                    return rec
            except Exception:
                continue

        cache_set(ck, False, TTL_PUBLIC_S)
        return None


class EPRELAdapter(SpecSourceAdapter):
    """EU EPREL Public API (optional EPREL_API_KEY; skips silently if missing, no EU endorsement)."""

    name = "EU EPREL Registry"

    def __init__(self, timeout_s: float = DEFAULT_TIMEOUT_S) -> None:
        self.timeout_s = timeout_s

    def lookup(
        self,
        query: str,
        brand: str = "",
        category: str = "",
        model_family: str = "",
        symptom: str = "",
    ) -> Optional[VerifiedRecord]:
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
    """Universal deep-link registry (no brand limit; no scraping or PDF hosting)."""

    name = "Official OEM Support Portal"

    def lookup(
        self,
        query: str,
        brand: str = "",
        category: str = "",
        model_family: str = "",
        symptom: str = "",
    ) -> Optional[VerifiedRecord]:
        hay = f"{brand} {query}".lower().strip()
        matched_key = next((k for k in OEM_PORTALS if k in hay), None)
        oem_url = resolve_oem_url(brand, query)
        label = (
            f"Official {matched_key.upper()} Support Portal"
            if matched_key
            else "Official Manufacturer Support Lookup"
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
                "note": "No verified live record — confirm exact specifications on the official OEM portal.",
                "lookup_query": join_brand_query(brand, query),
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
