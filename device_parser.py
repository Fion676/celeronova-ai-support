"""Universal open-world device + symptom parser for Celeronova v8.6.

No closed brand whitelist. Combines fast typo normalization, symptom & error-code
stripping, heuristic brand/model/category extraction, and an optional lightweight
GEMINI_API_KEY JSON fallback when a brand/model isn't recognized by patterns.
"""

from __future__ import annotations

import json
import os
import re
import urllib.request
from dataclasses import asdict, dataclass
from typing import Any, Dict, List, Optional, Tuple


TYPO_REPLACEMENTS: List[Tuple[str, str]] = [
    (r"\bredmi\s+not\b", "Redmi Note"),
    (r"\bnote\s+(\d+)\s*pro\s*mx\b", r"Note \1 Pro Max"),
    (r"\bsamung\b|\bsamsng\b|\bsamsug\b", "Samsung"),
    (r"\biphne\b|\biphnoe\b|\bipone\b", "iPhone"),
    (r"\bhuwaei\b|\bhuawai\b|\bhawei\b", "Huawei"),
    (r"\bxiomi\b|\bxaomi\b", "Xiaomi"),
    (r"\breadmi\b", "Redmi"),
    (r"\bphon\b", "phone"),
    (r"\bmotorolla\b|\bmotrola\b", "Motorola"),
    (r"\blenova\b|\blinovo\b", "Lenovo"),
    (r"\baccer\b", "Acer"),
    (r"\bwindoes\b|\bwindos\b", "Windows"),
    (r"\bmac\s+book\b", "MacBook"),
    (r"\btp[\s-]*link\b", "TP-Link"),
    (r"\bnividia\b|\bnvdia\b", "NVIDIA"),
    (r"\ballienware\b|\balenware\b", "Alienware"),
    (r"\bblueberry\b", "BlackBerry"),
    (r"\basus\s+tuff\b", "ASUS TUF"),
    (r"\bwi[\s-]*fi\b", "Wi-Fi"),
    (r"\bzte\s+axon\b", "ZTE Axon"),
    (r"\bcanon\s+pixma\b", "Canon PIXMA"),
]

# Known OS/platform inference by brand/model token (open-world: defaults cleanly if unlisted)
BRAND_CANON: Dict[str, Tuple[str, str]] = {
    "zte": ("ZTE", "MyOS / Android"),
    "nubia": ("Nubia", "MyOS / Android"),
    "redmagic": ("RedMagic", "RedMagic OS / Android"),
    "redmi": ("Redmi", "MIUI / HyperOS (Android)"),
    "poco": ("POCO", "MIUI / HyperOS (Android)"),
    "xiaomi": ("Xiaomi", "HyperOS / MIUI (Android)"),
    "samsung": ("Samsung", "One UI (Android)"),
    "apple": ("Apple", "iOS / macOS"),
    "iphone": ("Apple", "iOS"),
    "ipad": ("Apple", "iPadOS"),
    "macbook": ("Apple", "macOS"),
    "oppo": ("OPPO", "ColorOS (Android)"),
    "oneplus": ("OnePlus", "OxygenOS (Android)"),
    "realme": ("Realme", "Realme UI (Android)"),
    "vivo": ("Vivo", "Funtouch OS / OriginOS (Android)"),
    "iqoo": ("iQOO", "Funtouch OS / OriginOS (Android)"),
    "tecno": ("Tecno", "HiOS (Android)"),
    "infinix": ("Infinix", "XOS (Android)"),
    "motorola": ("Motorola", "Android (My UX / Hello UI)"),
    "moto": ("Motorola", "Android (My UX / Hello UI)"),
    "nokia": ("Nokia", "Android"),
    "honor": ("Honor", "MagicOS (Android)"),
    "huawei": ("Huawei", "EMUI / HarmonyOS"),
    "pixel": ("Google", "Android (Pixel UI)"),
    "nothing": ("Nothing", "Nothing OS (Android)"),
    "fairphone": ("Fairphone", "Fairphone OS (Android)"),
    "blackberry": ("BlackBerry", "Android / BB10 (EOL)"),
    "sony": ("Sony", "Android / PlayStation / Proprietary"),
    "asus": ("ASUS", "Windows 11 / Android"),
    "acer": ("Acer", "Windows 11"),
    "dell": ("Dell", "Windows 11"),
    "alienware": ("Alienware", "Windows 11"),
    "hp": ("HP", "Windows 11 / Printer Firmware"),
    "lenovo": ("Lenovo", "Windows 11"),
    "msi": ("MSI", "Windows 11"),
    "tp-link": ("TP-Link", "Router Firmware (WebUI / Tether)"),
    "netgear": ("Netgear", "Router Firmware (WebUI / Nighthawk)"),
    "d-link": ("D-Link", "Router Firmware"),
    "canon": ("Canon", "Printer Firmware (IJ Utility)"),
    "epson": ("Epson", "Printer Firmware (Epson Smart Panel)"),
    "brother": ("Brother", "Printer Firmware"),
    "lg": ("LG", "webOS / Appliance Firmware"),
    "bosch": ("Bosch", "Appliance Firmware"),
    "siemens": ("Siemens", "Appliance Firmware"),
    "whirlpool": ("Whirlpool", "Appliance Firmware"),
    "valve": ("Valve", "SteamOS (Linux)"),
    "nintendo": ("Nintendo", "Switch OS"),
    "xbox": ("Microsoft", "Xbox OS"),
    "playstation": ("Sony", "PlayStation OS"),
    "nvidia": ("NVIDIA", "GeForce Driver (Windows / Linux)"),
    "amd": ("AMD", "Adrenalin / Chipset (Windows / Linux)"),
    "intel": ("Intel", "Intel DSA (Windows / Linux)"),
    "garmin": ("Garmin", "Garmin OS"),
    "fitbit": ("Fitbit", "Fitbit OS"),
}

# Pure software / gaming error patterns (no hardware model required)
PURE_SOFTWARE_RE = re.compile(
    r"\b(van\s*-?\s*\d{3,4}|0x[0-9a-f]{8}|directx|vcruntime\d*\.dll|msvcp\d*\.dll|"
    r"aw,?\s*snap|dns_probe|bsod|blue\s*screen|critical_process_died|irql_not_less|"
    r"whea_uncorrectable|nvlddmkm|amdkmdag|steam\s+disk\s+write|windows\s+update|"
    r"eaddrinuse|err_connection|err_name_not_resolved|unlicensed\s+product|zoom\s+camera|"
    r"task\s+manager\s+100%|disk\s+100%|kernel[\s-]power\s*41|video_tdr_failure|"
    r"easy\s*anti[\s-]?cheat|vanguard|valorant|fortnite|chrome|edge|office)\b",
    re.IGNORECASE,
)

# Error codes (alphanumeric codes like 5B00, VAN 9001, 0x80070002, OE, 5E, E18, CH05)
ERROR_CODE_RE = re.compile(
    r"\b(0x[0-9a-f]{8}|van[\s-]?\d{3,4}|error\s+(?:code\s+)?([a-z0-9]{2,10})|"
    r"err_[a-z0-9_]+|ch\d{2}|e\d{2,3}|[45][ec]|oe|ie|ue|le|de|dc|lc|5b\d{2}|b2\d{2}|p\d{2})\b",
    re.IGNORECASE,
)

# Leading filler & trailing symptom phrases stripped before live API lookup
LEADING_FILLER_RE = re.compile(
    r"^(?:my|the|our|a|an|help\s+with|fix|troubleshoot|issue\s+with|problem\s+with|please\s+fix|on\s+my)\s+",
    re.IGNORECASE,
)
SYMPTOM_STRIP_RE = re.compile(
    r"\b(?:"
    r"wi-?fi\s+(?:issue|problem|drop\w*|disconnect\w*|not\s+working|missing|keeps?\s+dropping|slow|no\s+internet)|"
    r"red\s+internet\s+light|red\s+light|orange\s+light|blinking\s+light|solid\s+red|"
    r"not\s+(?:charging|turning\s+on|booting|powering\s+on|working|connecting|draining|printing|cooling|heating|scanning|responding)|"
    r"won'?t\s+(?:turn\s+on|charge|boot|connect|print|drain|start|pair|update|open|load)|"
    r"keeps?\s+(?:restarting|crashing|freezing|disconnecting|shutting\s+down|overheating)|"
    r"error\s*(?:code)?\s*[a-z0-9_-]+|code\s+[a-z0-9_-]+|"
    r"black\s+screen|green\s+line|blue\s+screen|no\s+signal|no\s+power|no\s+sound|no\s+internet|"
    r"slow\s+charging|fast\s+drain|battery\s+drain|overheating|stuck\s+(?:on|at)\b.*|"
    r"issue|issues|problem|problems|error|fix|broken|dead|help|pls|please|tutorial|guide"
    r")\b.*$",
    re.IGNORECASE,
)

CATEGORY_RULES: List[Tuple[str, str]] = [
    ("router", r"\b(router|modem|archer|deco|nighthawk|mesh|ap\b|gateway|ont|red\s+internet\s+light|wan\s+light)\b"),
    ("printer", r"\b(printer|pixma|deskjet|laserjet|ecotank|inkjet|officejet|mfc-|hl-|scanner|5b00|b200|fuser|toner|ink)\b"),
    ("console", r"\b(playstation|ps[345]|xbox|nintendo|switch|steam\s*deck|rog\s*ally|console|joy[\s-]?con)\b"),
    ("camera", r"\b(dslr|mirrorless|camera|eos|alpha\s+a\d|nikon|fujifilm|gopro|lumix|powershot)\b"),
    ("wearable", r"\b(watch|smartwatch|band|fitbit|garmin|whoop|galaxy\s+watch|apple\s+watch)\b"),
    ("audio", r"\b(earbud\w*|airpod\w*|headphone\w*|headset|speaker|soundbar|wh-\d+|wf-\d+|buds|bluetooth\s+audio)\b"),
    ("tv", r"\b(tv|television|oled\s+tv|qled|bravia|roku|fire\s*tv|monitor|projector|hdmi)\b"),
    ("washer", r"\b(washing\s+machine|washer|ecobubble|front[\s-]?load|top[\s-]?load|dryer)\b"),
    ("appliance", r"\b(fridge|refrigerator|dishwasher|microwave|air\s+conditioner|\bac\b|purifier|heater|oven|kettle|vacuum|roomba)\b"),
    ("tablet", r"\b(ipad|tablet|galaxy\s+tab|tab\s+s\d|tab\s+a\d|surface\s+pro|matepad|xiaomi\s+pad|lenovo\s+tab)\b"),
    ("laptop", r"\b(laptop|notebook|macbook|chromebook|thinkpad|legion|loq|ideapad|yoga|tuf|rog|zenbook|vivobook|xps|inspiron|latitude|alienware|predator|nitro|aspire|katana|stealth|pavilion|omen|victus|envy|elitebook|desktop|\bpc\b|rtx|gtx|radeon|ryzen|core\s*i\d)\b"),
    ("phone", r"\b(phone|smartphone|iphone|galaxy\s+[smazf]|redmi|poco|xiaomi|oppo|find\s*x|reno|oneplus|vivo|iqoo|realme|pixel|nothing|fairphone|redmagic|nubia|zte|axon|blade|tecno|infinix|motorola|moto|edge\s+\d|honor|huawei|pura|mate\s+\d|nokia|blackberry|xperia|pixel)\b"),
]

# Never emit bucket names or duplicate "Brand (Brand)"
BUCKET_LABELS = {"xiaomi / redmi / poco", "android / smartphone", "home appliance", "any smartphone", "your device"}


@dataclass
class ParsedDevice:
    brand: str
    exact_model: str
    model_family: str
    device_category: str
    os_or_platform: str
    symptom: str
    error_code: Optional[str] = None
    is_pure_software: bool = False
    raw_query: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def normalize_typos(text: str) -> str:
    out = " ".join((text or "").strip().split())
    for pat, repl in TYPO_REPLACEMENTS:
        out = re.sub(pat, repl, out, flags=re.IGNORECASE)
    return " ".join(out.split())


def clean_device_label(label: str) -> str:
    """Eliminate bucket labels and 'Brand (Brand)' duplicates."""
    s = " ".join((label or "").strip().split())
    if not s or s.lower() in BUCKET_LABELS:
        return ""
    # Fix "Brand (Brand)" or "Samsung (Samsung)"
    m = re.match(r"^(.+?)\s*\(\s*\1\s*\)$", s, flags=re.IGNORECASE)
    if m:
        s = m.group(1).strip()
    # Fix duplicated leading word "Samsung Samsung ..."
    words = s.split()
    if len(words) >= 2 and words[0].lower() == words[1].lower():
        s = " ".join(words[1:])
    return s


def _extract_error_code(text: str) -> Optional[str]:
    m = ERROR_CODE_RE.search(text or "")
    if not m:
        return None
    raw = m.group(0).strip()
    # Ignore stray words like "error is"
    if raw.lower().startswith("error "):
        code_part = m.group(2)
        if not code_part or not any(ch.isdigit() for ch in code_part):
            return None
        return code_part.upper()
    return raw.upper() if len(raw) <= 12 else raw


def _extract_model_family(exact_model: str, brand: str) -> str:
    if not exact_model:
        return brand
    # Drop trailing tier words like Max / Plus / Ultra / Lite / 5G / 4G / FE / Edition / Wi-Fi
    fam = re.sub(
        r"\s+\b(max|plus|ultra|mini|lite|fe|5g|4g|se|edition|wi-fi|cellular|pro\s+max)\b$",
        "",
        exact_model,
        flags=re.IGNORECASE,
    ).strip()
    # If still >=4 tokens, keep first 3 tokens (e.g. "Redmi Note 9 Pro Max" -> "Redmi Note 9")
    toks = fam.split()
    if fam.lower() == exact_model.lower() and len(toks) >= 3:
        fam = " ".join(toks[:3])
    return fam or exact_model


def _infer_category(text: str, is_pure_software: bool, has_model: bool) -> str:
    low = (text or "").lower()
    for cat, pat in CATEGORY_RULES:
        if re.search(pat, low, re.IGNORECASE):
            return cat
    if is_pure_software and not has_model:
        return "software"
    return "device"


def _infer_brand_and_os(model_text: str, category: str) -> Tuple[str, str]:
    low = (model_text or "").lower()
    for key, (canon, os_name) in BRAND_CANON.items():
        if re.search(rf"\b{re.escape(key)}\b", low):
            if category == "printer" and key in ("hp", "canon", "epson", "brother"):
                return canon, f"{canon} Printer Firmware"
            if category == "router":
                return canon, f"{canon} Router Firmware (WebUI)"
            if category == "laptop" and key == "asus":
                return "ASUS", "Windows 11"
            return canon, os_name
    # Open-world fallback: take leading capitalized/alphanumeric token as brand!
    toks = (model_text or "").split()
    if toks and re.match(r"^[A-Za-z][A-Za-z0-9-]{1,18}$", toks[0]):
        inferred = toks[0] if toks[0].isupper() or "-" in toks[0] else toks[0].title()
        default_os = {
            "phone": "Android / Mobile OS",
            "tablet": "Android / Tablet OS",
            "laptop": "Windows / Linux / macOS",
            "router": "Router Firmware (WebUI)",
            "printer": "Printer Firmware",
            "console": "Console OS",
            "camera": "Camera Firmware",
            "wearable": "Wearable OS",
            "tv": "Smart TV OS",
            "audio": "Bluetooth Audio",
            "washer": "Appliance Firmware",
            "appliance": "Appliance Firmware",
            "software": "Windows / App Runtime",
        }.get(category, "Verify OS in device settings")
        return inferred, default_os
    return "", "Verify OS in device settings"


def _llm_parse_fallback(raw_query: str) -> Optional[Dict[str, str]]:
    """Lightweight optional Gemini JSON fallback ONLY when regex parser cannot identify model."""
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key:
        return None
    prompt = (
        "Extract device and problem as strict JSON with keys: "
        "brand, exact_model, model_family, device_category, os_or_platform, symptom, error_code. "
        "Return empty strings when absent. Query: " + raw_query[:300]
    )
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={api_key}"
    body = json.dumps(
        {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": 0, "responseMimeType": "application/json"},
        }
    ).encode("utf-8")
    try:
        req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=3.5) as r:
            payload = json.loads(r.read().decode("utf-8"))
        txt = payload["candidates"][0]["content"]["parts"][0]["text"]
        parsed = json.loads(txt)
        return parsed if isinstance(parsed, dict) else None
    except Exception:
        return None


def parse_device_query(query: str, custom_device: str = "") -> ParsedDevice:
    """Parse ANY user query into a clean, typo-fixed, symptom-stripped ParsedDevice."""
    raw = " ".join(f"{custom_device or ''} {query or ''}".strip().split())
    norm = normalize_typos(raw)
    err_code = _extract_error_code(norm)

    # Check if this is purely a software/gaming error with no hardware model
    dev_input = normalize_typos(custom_device) if custom_device else ""
    stripped = norm
    for _ in range(3):
        stripped = LEADING_FILLER_RE.sub("", stripped).strip()

    has_sw_sig = bool(PURE_SOFTWARE_RE.search(norm))
    sym_match = SYMPTOM_STRIP_RE.search(stripped)
    if sym_match:
        cand_model = stripped[: sym_match.start()].strip(" ,.-:?!")
        symptom = stripped[sym_match.start():].strip(" ,.-:?!")
    else:
        cand_model = stripped.strip(" ,.-:?!")
        symptom = ""

    # If custom_device was explicitly supplied, trust it as the model candidate
    if dev_input:
        cand_model = clean_device_label(dev_input)
        symptom = symptom or normalize_typos(query)

    # Strip leading filler again from model candidate
    for _ in range(2):
        cand_model = LEADING_FILLER_RE.sub("", cand_model).strip()
    cand_model = clean_device_label(cand_model)

    # Strip trailing standalone error code words or stray prepositions from model name (word-boundary safe!)
    cand_model = re.sub(r"\s+(?:error|code|has|is|was|keeps|wont|won't|not|with|showing|giving|having)\b.*$", "", cand_model, flags=re.IGNORECASE).strip()
    cand_model = re.sub(r"\s+(?:5b\d{2}|b2\d{2}|0x[0-9a-f]{8}|van\s*-?\s*\d{3,4})$", "", cand_model, flags=re.IGNORECASE).strip()
    # Guard against bare software/error terms becoming a fake hardware model
    cand_stripped_sw = PURE_SOFTWARE_RE.sub("", cand_model).strip(" ,.-:?!0123456789")
    cand_stripped_sw = re.sub(r"\b(windows|update|error|code|crash|crashes|crashing|issue|problem|fix|game|gaming|app|pc)\b", "", cand_stripped_sw, flags=re.IGNORECASE).strip(" ,.-:?!")
    pure_sw_only = has_sw_sig and not cand_stripped_sw

    if pure_sw_only and not dev_input:
        return ParsedDevice(
            brand="Microsoft" if re.search(r"windows|directx|0x8007|bsod|edge|office", norm, re.I) else "",
            exact_model="",
            model_family="",
            device_category="software" if not re.search(r"valorant|vanguard|van\s*-?\s*\d|directx|steam|fortnite|0x887a", norm, re.I) else "gaming",
            os_or_platform="Windows 10/11" if re.search(r"windows|directx|0x8007|0x887a|van\s*-?\s*\d|bsod", norm, re.I) else "OS / Application",
            symptom=symptom or norm,
            error_code=err_code,
            is_pure_software=True,
            raw_query=raw,
        )

    # Remove generic trailing device words only if a real brand/model precedes them
    # (keep e.g. "LG washing machine" intact, drop stray "phone" after "ZTE Axon 40 Ultra phone")
    cand_model = re.sub(r"\b(\w+\s+\w+\s+\w+)\s+(?:phone|mobile|device|smartphone)\b$", r"\1", cand_model, flags=re.IGNORECASE).strip()

    category = _infer_category(norm, pure_sw_only, bool(cand_model))
    brand, os_name = _infer_brand_and_os(cand_model, category)

    # Optional lightweight LLM JSON fallback when brand/model couldn't be identified
    if not cand_model and not pure_sw_only and os.getenv("GEMINI_API_KEY"):
        llm = _llm_parse_fallback(norm)
        if llm:
            cand_model = clean_device_label(llm.get("exact_model") or "")
            brand = clean_device_label(llm.get("brand") or brand)
            category = (llm.get("device_category") or category).lower()
            os_name = llm.get("os_or_platform") or os_name
            symptom = llm.get("symptom") or symptom
            err_code = llm.get("error_code") or err_code

    # Canonicalize known brand casing inside exact_model (e.g. "zte axon 40 ultra" -> "ZTE Axon 40 Ultra")
    if cand_model and brand:
        parts = cand_model.split()
        if parts[0].lower() == brand.lower():
            parts[0] = brand
            cand_model = " ".join(parts)
        elif brand.lower() == "tp-link" and cand_model.lower().startswith("tp link"):
            cand_model = "TP-Link" + cand_model[7:]

    # Special crisp casing for common series words
    for word, proper in (("note", "Note"), ("pro", "Pro"), ("max", "Max"), ("ultra", "Ultra"), ("plus", "Plus"), ("axon", "Axon"), ("pixma", "PIXMA"), ("archer", "Archer"), ("tuf", "TUF"), ("rog", "ROG")):
        cand_model = re.sub(rf"\b{word}\b", proper, cand_model, flags=re.IGNORECASE)
    cand_model = clean_device_label(cand_model)

    model_family = _extract_model_family(cand_model, brand) if cand_model else ""
    if not symptom and not err_code:
        symptom = ""

    return ParsedDevice(
        brand=brand,
        exact_model=cand_model,
        model_family=model_family,
        device_category=category,
        os_or_platform=os_name,
        symptom=symptom or norm,
        error_code=err_code,
        is_pure_software=False,
        raw_query=raw,
    )
