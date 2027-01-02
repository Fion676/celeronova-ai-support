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
    r"video\s+game|role-playing\s+game|role-playing|action\s+rpg|\brpg\b|gacha|"
    r"adventure\s+module|dungeons\s*&\s*dragons|d\s*&\s*d|tabletop|board\s+game|card\s+game|"
    r"published\s+by\s+tsr|\bmodule\b|\bbook\b|software|application|"
    r"film|movie|album|song|single\s+by|"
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


def _has_model_number_conflict(query_toks: List[str], title_toks: set[str]) -> bool:
    """Reject wrong-generation swaps (e.g. query S26 vs title S25, M5 vs M4, A16 vs A15, iPhone 17 vs 16)."""
    def _sig_parts(tok: str) -> Optional[tuple[str, str]]:
        m = re.match(r"^([a-z]{0,4})(\d{1,4})([a-z]?)$", tok)
        if not m:
            return None
        return (m.group(1), m.group(2))

    q_nums = [p for t in query_toks if (p := _sig_parts(t))]
    if not q_nums:
        return False
    t_nums = [p for t in title_toks if (p := _sig_parts(t))]
    for q_pref, q_num in q_nums:
        # Exact model-number match is good
        if any(tp == q_pref and tn == q_num for tp, tn in t_nums):
            continue
        # Same prefix (e.g. 's' or 'm' or '') but DIFFERENT number (s26 vs s25, m5 vs m4, 17 vs 16) -> CONFLICT!
        if any(tp == q_pref and tn != q_num for tp, tn in t_nums):
            return True
    return False


_STOP_WIKI_TOKS = {"the", "of", "and", "in", "on", "for", "my", "by", "with", "edition", "series", "gaming", "pro", "max", "ultra", "plus"}


def _is_relevant_wiki_hit(
    title: str,
    description: str,
    extract: str,
    brand: str,
    model_query: str,
    wikibase_item: str = "",
    timeout_s: float = DEFAULT_TIMEOUT_S,
) -> bool:
    """Strict hardware-only + anti-namesake + model-number-locked Wikipedia/Wikidata filter."""
    if not title:
        return False
    excerpt = (extract or "")[:360]
    if DISQUALIFY_WIKI_RE.search(f"{title} {description or ''} {excerpt}"):
        return False
    title_norm = _normalize_wiki_phrase(title)
    title_toks = set(_normalize_wiki_tokens(title))
    brand_low = (brand or "").lower().strip()
    brand_match = bool(brand_low and brand_low in title_norm)
    model_toks = _normalize_wiki_tokens(model_query)
    if _has_model_number_conflict(model_toks, title_toks):
        return False

    # Require positive hardware/electronics match in summary text OR Wikidata P31
    has_tech = bool(TECH_RELEVANCE_RE.search(f"{title} {description or ''} {excerpt}"))
    if not has_tech:
        if wikibase_item:
            try:
                url = (
                    "https://www.wikidata.org/w/api.php?action=wbgetentities&props=claims&format=json&ids="
                    + urllib.parse.quote(wikibase_item, safe="")
                )
                payload = _http_get_json(url, timeout_s=min(timeout_s, 2.5)) or {}
                claims = ((payload.get("entities") or {}).get(wikibase_item) or {}).get("claims") or {}
                has_hw_p31 = any(
                    isinstance(((st.get("mainsnak") or {}).get("datavalue") or {}).get("value"), dict)
                    and ((st.get("mainsnak") or {}).get("datavalue") or {}).get("value", {}).get("id") in WIKIDATA_HW_CLASSES
                    for st in (claims.get("P31") or [])
                )
                if not has_hw_p31:
                    return False
            except Exception:
                return False
        else:
            return False

    # High core-token overlap (reject partial word-swap namesakes like "Silver Palace" -> "Palace of the Silver Princess")
    core_toks = [t for t in model_toks if t not in _STOP_WIKI_TOKS] or model_toks
    if not core_toks:
        return False
    must_nouns = {"ipad", "iphone", "macbook", "imac", "galaxy", "pixel", "surface", "axon", "redmi", "poco", "tuf", "rog", "pixma", "archer", "nubia"}
    for n in must_nouns:
        if n in core_toks and n not in title_toks and n not in title_norm:
            return False
    matched_core = sum(1 for t in core_toks if t in title_toks or re.search(rf"\b{re.escape(t)}\b", title_norm))
    if len(core_toks) == 1:
        return matched_core == 1
    if len(core_toks) >= 2 and matched_core < max(2, int(len(core_toks) * 0.6 + 0.5)):
        return False
    return True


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
        is_pure_software: bool = False,
        os_or_platform: str = "",
    ) -> Optional[VerifiedRecord]:
        hay = f"{brand} {query}".lower().strip()
        matched_key = next((k for k in OEM_PORTALS if k in hay), None)
        oem_url = resolve_oem_url(brand, query)
        label = (
            f"Official {matched_key.upper()} Support Portal"
            if matched_key
            else "Official Manufacturer Support Lookup"
        )
        links = build_oem_deep_links(
            brand=brand,
            query=query,
            category=category,
            is_pure_software=is_pure_software,
            os_or_platform=os_or_platform,
        )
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


# ---------------------------------------------------------------------------
# v8.7 Software / Game Intel Adapter (Strictly separate from hardware lookups)
# ---------------------------------------------------------------------------

SW_WHITELIST_RE = re.compile(
    r"\b(video\s+game|action\s+role[\s-]playing|gacha|mobile\s+game|pc\s+game|"
    r"multiplayer\s+game|open[\s-]world\s+game|software|application|web\s+browser|mobile\s+app)\b",
    re.IGNORECASE,
)

SW_BLOCKLIST_RE = re.compile(
    r"\b(may\s+refer\s+to|disambiguation|adventure\s+module|dungeons\s*&\s*dragons|d\s*&\s*d|"
    r"tabletop|board\s+game|card\s+game|published\s+by\s+tsr|\bbook\b|\bnovel\b|"
    r"\bfilm\b|\bmovie\b|tv\s+series|television\s+series|anime|manga|comic|"
    r"album|song|band|musician|actor|politician|village|city|river|mountain)\b",
    re.IGNORECASE,
)

WIKIDATA_SW_CLASSES = {
    "Q7889",     # video game
    "Q7397",     # software
    "Q166142",   # software application
    "Q620615",   # mobile app
}


def _spaceless(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (text or "").lower())


def _is_relevant_sw_wiki_hit(title: str, description: str, extract: str, app_name: str, wikibase_item: str = "") -> bool:
    if not title or not app_name:
        return False
    excerpt = (extract or "")[:400]
    if SW_BLOCKLIST_RE.search(f"{title} {description or ''} {excerpt}"):
        return False
    q_toks = [t for t in _normalize_wiki_tokens(app_name) if t not in {"the", "of", "and", "game", "app"}]
    t_toks = set(_normalize_wiki_tokens(title))
    if not q_toks:
        return False
    matched = sum(1 for t in q_toks if t in t_toks)
    if _spaceless(title) != _spaceless(app_name) and matched < len(q_toks):
        return False
    if SW_WHITELIST_RE.search(f"{title} {description or ''} {excerpt}"):
        return True
    if wikibase_item and re.match(r"^Q\d+$", wikibase_item):
        try:
            url = (
                "https://www.wikidata.org/w/api.php?action=wbgetentities&props=claims&format=json&ids="
                + urllib.parse.quote(wikibase_item, safe="")
            )
            payload = _http_get_json(url, timeout_s=2.5) or {}
            claims = ((payload.get("entities") or {}).get(wikibase_item) or {}).get("claims") or {}
            return any(
                isinstance(((st.get("mainsnak") or {}).get("datavalue") or {}).get("value"), dict)
                and ((st.get("mainsnak") or {}).get("datavalue") or {}).get("value", {}).get("id") in WIKIDATA_SW_CLASSES
                for st in (claims.get("P31") or [])
            )
        except Exception:
            return False
    return False


def _extract_engine_from_text(text: str) -> str:
    m = re.search(
        r"\b(Unreal\s+Engine\s*[45]|UE\s*[45]|Unity(?:\s+\d+)?|Godot(?:\s+\d+)?|Source\s*2|Frostbite|RE\s+Engine|CryEngine|Creation\s+Engine|Decima)\b",
        text or "",
        re.IGNORECASE,
    )
    if not m:
        return ""
    val = m.group(1).strip()
    if val.upper().startswith("UE"):
        return f"Unreal Engine {val[-1]}"
    return val


def _extract_wikidata_sw_props(qid: str, timeout_s: float = DEFAULT_TIMEOUT_S) -> Dict[str, str]:
    out: Dict[str, str] = {}
    if not qid or not re.match(r"^Q\d+$", qid):
        return out
    try:
        url = (
            "https://www.wikidata.org/w/api.php?action=wbgetentities&props=claims&format=json&ids="
            + urllib.parse.quote(qid, safe="")
        )
        payload = _http_get_json(url, timeout_s=min(timeout_s, 2.5)) or {}
        claims = ((payload.get("entities") or {}).get(qid) or {}).get("claims") or {}
        for st in claims.get("P856") or []:
            dv = ((st.get("mainsnak") or {}).get("datavalue") or {}).get("value")
            if isinstance(dv, str) and dv.startswith("https://"):
                out["official_url"] = dv
                break
        p408_ids = []
        for st in claims.get("P408") or []:
            dv = ((st.get("mainsnak") or {}).get("datavalue") or {}).get("value") or {}
            if isinstance(dv, dict) and dv.get("id"):
                p408_ids.append(dv["id"])
        if p408_ids:
            l_url = (
                "https://www.wikidata.org/w/api.php?action=wbgetentities&props=labels&languages=en&format=json&ids="
                + urllib.parse.quote(p408_ids[0], safe="")
            )
            l_pay = _http_get_json(l_url, timeout_s=min(timeout_s, 2.0)) or {}
            lbl = ((((l_pay.get("entities") or {}).get(p408_ids[0]) or {}).get("labels") or {}).get("en") or {}).get("value")
            if lbl:
                out["engine"] = str(lbl)
    except Exception:
        pass
    return out


class SoftwareIntelAdapter:
    """Commercial-safe $0 software/game resolver (Wikimedia + Apple iTunes Search + optional Gemini Search Grounding)."""

    def __init__(self, timeout_s: float = DEFAULT_TIMEOUT_S) -> None:
        self.timeout_s = timeout_s

    def _lookup_wikimedia_sw(self, app_name: str) -> Optional[Dict[str, Any]]:
        try:
            s_url = (
                "https://en.wikipedia.org/w/api.php?action=query&list=search&srlimit=4&format=json&srsearch="
                + urllib.parse.quote(app_name, safe="")
            )
            s_pay = _http_get_json(s_url, timeout_s=self.timeout_s) or {}
            hits = ((s_pay.get("query") or {}).get("search") or [])
            for hit in hits:
                title = str(hit.get("title") or "").strip()
                snippet = re.sub(r"<[^>]+>", "", str(hit.get("snippet") or "")).strip()
                if not title or SW_BLOCKLIST_RE.search(f"{title} {snippet}"):
                    continue
                if _spaceless(title) != _spaceless(app_name):
                    q_toks = [t for t in _normalize_wiki_tokens(app_name) if t not in {"the", "of", "and", "game", "app"}]
                    t_toks = set(_normalize_wiki_tokens(title))
                    if not q_toks or sum(1 for t in q_toks if t in t_toks) < len(q_toks):
                        continue
                wp_title = urllib.parse.quote(title.replace(" ", "_"), safe="_()")
                wp = _http_get_json(f"https://en.wikipedia.org/api/rest_v1/page/summary/{wp_title}", timeout_s=self.timeout_s)
                if not wp or wp.get("type") in ("disambiguation", "https://mediawiki.org/wiki/HyperSwitch/errors/not_found"):
                    continue
                desc = str(wp.get("description") or "")
                extract = str(wp.get("extract") or "")
                qid = str(wp.get("wikibase_item") or "")
                if not _is_relevant_sw_wiki_hit(str(wp.get("title") or title), desc, extract, app_name, wikibase_item=qid):
                    continue
                wd = _extract_wikidata_sw_props(qid, timeout_s=self.timeout_s) if qid else {}
                engine = wd.get("engine") or _extract_engine_from_text(f"{desc} {extract}")
                m_yr = re.search(r"\b(20[12]\d)\b", f"{desc} {extract}")
                genre = ""
                m_gen = re.search(r"\b(action role-playing|role-playing|gacha|open-world|battle royale|first-person shooter|sandbox|strategy|racing|MOBA|MMORPG)\b", f"{desc} {extract}", re.I)
                if m_gen:
                    genre = m_gen.group(1).title()
                page_url = ((wp.get("content_urls") or {}).get("desktop") or {}).get("page") or f"https://en.wikipedia.org/wiki/{wp_title}"
                return {
                    "source_name": "Wikipedia + Wikidata",
                    "source_url": page_url,
                    "license": "CC BY-SA 4.0",
                    "verified": True,
                    "last_checked": _now_iso(),
                    "attribution_required": "Game/app metadata via Wikipedia (CC BY-SA 4.0) & Wikidata (CC0).",
                    "icon_url": (wp.get("thumbnail") or {}).get("source"),
                    "engine": engine,
                    "genre": genre,
                    "release_date": m_yr.group(1) if m_yr else "",
                    "official_url": wd.get("official_url") or "",
                    "summary": truncate_sentence(extract or desc, max_len=280) if (extract or desc) else "",
                }
        except Exception:
            return None
        return None

    def _lookup_itunes(self, app_name: str) -> Optional[Dict[str, Any]]:
        try:
            url = (
                "https://itunes.apple.com/search?entity=software&limit=5&term="
                + urllib.parse.quote(app_name, safe="")
            )
            pay = _http_get_json(url, timeout_s=self.timeout_s) or {}
            results = pay.get("results") or []
            target = _spaceless(app_name)
            if not target:
                return None
            match = None
            for it in results:
                tname = str(it.get("trackName") or "")
                norm_t = _spaceless(tname)
                if not norm_t:
                    continue
                if norm_t == target:
                    match = it
                    break
                if norm_t.startswith(target) and len(norm_t) <= len(target) + 12:
                    match = match or it
            if not match:
                return None
            store_url = str(match.get("trackViewUrl") or "")
            if store_url and not store_url.startswith("https://"):
                store_url = ""
            rel_raw = str(match.get("releaseDate") or "")
            rel = rel_raw[:10] if len(rel_raw) >= 10 else rel_raw
            icon = str(match.get("artworkUrl100") or match.get("artworkUrl60") or "")
            return {
                "source_name": "Apple App Store Lookup",
                "source_url": store_url or f"https://apps.apple.com/us/search?term={urllib.parse.quote(app_name)}",
                "license": "Apple App Store Lookup",
                "verified": True,
                "last_checked": _now_iso(),
                "attribution_required": "Artwork & metadata via Apple iTunes Search API (App Store link attached).",
                "icon_url": icon if icon.startswith("https://") else "",
                "genre": str(match.get("primaryGenreName") or ""),
                "release_date": rel,
                "developer": str(match.get("artistName") or ""),
                "store_url": store_url,
                "track_name": str(match.get("trackName") or app_name),
            }
        except Exception:
            return None

    def _lookup_gemini_grounded(self, app_name: str) -> Optional[Dict[str, Any]]:
        if os.getenv("ENABLE_GEMINI_SEARCH_GROUNDING", "false").strip().lower() != "true":
            return None
        api_key = os.getenv("GEMINI_API_KEY", "").strip()
        if not api_key:
            return None
        try:
            prompt = (
                f"Find factual release details for the software or video game named '{app_name}'. "
                "Return strict JSON with keys: engine, genre, release_date, official_url, summary. "
                "Use empty strings for any unverified field. Do NOT invent or guess values."
            )
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={api_key}"
            body = json.dumps(
                {
                    "contents": [{"parts": [{"text": prompt}]}],
                    "tools": [{"google_search": {}}],
                    "generationConfig": {"temperature": 0},
                }
            ).encode("utf-8")
            req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json", "User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=6.0) as resp:
                if resp.status != 200:
                    return None
                payload = json.loads(resp.read().decode("utf-8"))
            cand = (payload.get("candidates") or [{}])[0]
            parts = ((cand.get("content") or {}).get("parts") or [])
            raw_text = "".join(str(p.get("text") or "") for p in parts).strip()
            m_json = re.search(r"\{[\s\S]*\}", raw_text)
            if not m_json:
                return None
            data = json.loads(m_json.group(0))
            if not isinstance(data, dict):
                return None

            # Verify official_url strictly against groundingChunks (must start with https://)
            gm = cand.get("groundingMetadata") or {}
            grounded_urls = []
            for ch in gm.get("groundingChunks") or []:
                web = (ch or {}).get("web") or {}
                u = str(web.get("uri") or "").strip()
                if u.startswith("https://"):
                    grounded_urls.append(u)
            off_url = str(data.get("official_url") or "").strip()
            if not (off_url.startswith("https://") and off_url in grounded_urls):
                off_url = grounded_urls[0] if grounded_urls else ""

            summary = truncate_sentence(str(data.get("summary") or ""), max_len=280) if data.get("summary") else ""
            engine = _extract_engine_from_text(str(data.get("engine") or "")) or str(data.get("engine") or "").strip()[:40]
            return {
                "source_name": "Google Search Grounded",
                "source_url": off_url or "https://www.google.com/search?q=" + urllib.parse.quote(app_name),
                "license": "Google Search Grounded",
                "verified": bool(grounded_urls),
                "last_checked": _now_iso(),
                "attribution_required": "Facts grounded via Google Search (Gemini grounding metadata).",
                "engine": engine,
                "genre": str(data.get("genre") or "").strip()[:60],
                "release_date": str(data.get("release_date") or "").strip()[:24],
                "official_url": off_url,
                "summary": summary,
            }
        except Exception:
            return None

    def lookup(self, app_or_game: str) -> Optional[Dict[str, Any]]:
        from concurrent.futures import ThreadPoolExecutor
        from ttl_cache import SW_INTEL_PREFIX

        clean = " ".join((app_or_game or "").strip().split())
        if not clean:
            return None
        ck = normalize_cache_key(SW_INTEL_PREFIX, clean)
        cached = cache_get(ck)
        if cached is not None:
            return cached if cached else None

        with ThreadPoolExecutor(max_workers=2) as pool:
            f_wm = pool.submit(self._lookup_wikimedia_sw, clean)
            f_it = pool.submit(self._lookup_itunes, clean)
            wm = f_wm.result()
            it = f_it.result()

        gem = None
        if not (wm and wm.get("engine") and wm.get("summary")):
            gem = self._lookup_gemini_grounded(clean)

        sources: List[Dict[str, Any]] = []
        external_links: List[Dict[str, str]] = []
        seen_urls: set[str] = set()

        def _add_link(label: str, url: str) -> None:
            if url and url.startswith("https://") and url not in seen_urls:
                seen_urls.add(url)
                external_links.append({"label": label, "url": url})

        icon_url = ""
        engine = ""
        genre = ""
        release_date = ""
        developer = ""
        official_url = ""
        store_url = ""
        summary = ""
        verified_facts: List[str] = []

        for src in (wm, it, gem):
            if not src:
                continue
            sources.append(
                {
                    "source_name": src["source_name"],
                    "source_url": src["source_url"],
                    "license": src["license"],
                    "verified": bool(src.get("verified")),
                    "last_checked": src["last_checked"],
                    "attribution_required": src.get("attribution_required"),
                }
            )
            if not icon_url and src.get("icon_url"):
                icon_url = src["icon_url"]
            if not engine and src.get("engine"):
                engine = src["engine"]
            if not genre and src.get("genre"):
                genre = src["genre"]
            if not release_date and src.get("release_date"):
                release_date = src["release_date"]
            if not developer and src.get("developer"):
                developer = src["developer"]
            if not official_url and src.get("official_url"):
                official_url = src["official_url"]
            if not store_url and src.get("store_url"):
                store_url = src["store_url"]
            if not summary and src.get("summary"):
                summary = src["summary"]

        if summary:
            verified_facts.append(summary)
        if engine:
            verified_facts.append(f"Engine: {engine}")
        if official_url:
            _add_link(f"{clean} Official Site", official_url)
        if store_url:
            _add_link("View on App Store", store_url)
        if wm and wm.get("source_url"):
            _add_link("Wikipedia", wm["source_url"])
        _add_link("Google Play Search", f"https://play.google.com/store/search?q={urllib.parse.quote(clean)}&c=apps")
        _add_link("Official Support Search", f"https://duckduckgo.com/?q={urllib.parse.quote(clean + ' official support')}")

        result = {
            "name": clean,
            "icon_url": icon_url or None,
            "engine": engine or None,
            "genre": genre or None,
            "release_date": release_date or None,
            "developer": developer or None,
            "official_url": official_url or None,
            "store_url": store_url or None,
            "summary": summary or None,
            "verified_facts": verified_facts,
            "external_links": external_links,
            "sources": sources,
        }
        cache_set(ck, result, TTL_PUBLIC_S)
        return result
