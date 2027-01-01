"""
Celeronova Multilingual Layer (v7.2)
Zero-dependency, zero-API-key translation & language detection for 32 languages:
  - Auto-detect mode + English
  - Indian languages: Hindi, Tamil, Telugu, Gujarati, Punjabi, Marwari, Bengali,
    Marathi, Kannada, Malayalam, Odia, Urdu (RTL), Assamese, Nepali, Bhojpuri, Maithili
  - Global languages: Japanese, Chinese (Simplified & Traditional), French, German,
    Russian, Spanish, Korean, Arabic (RTL), Portuguese, Italian, Turkish, Vietnamese, Indonesian

Works automatically with live Gemini (native target-language prompting) AND in offline
Hybrid RAG mode via batched, cached HTTPS translation — safely preserving CLI commands
and error codes, and degrading gracefully to English if offline.
"""

from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from typing import Any, Dict, List, Optional, Tuple

LANGUAGES: List[Dict[str, Any]] = [
    {"code": "auto", "label": "Auto-detect", "native": "Auto-detect", "group": "default", "rtl": False},
    {"code": "en", "label": "English", "native": "English", "group": "default", "rtl": False},
    # Indian Languages
    {"code": "hi", "label": "Hindi", "native": "हिन्दी", "group": "indian", "rtl": False},
    {"code": "ta", "label": "Tamil", "native": "தமிழ்", "group": "indian", "rtl": False},
    {"code": "te", "label": "Telugu", "native": "తెలుగు", "group": "indian", "rtl": False},
    {"code": "gu", "label": "Gujarati", "native": "ગુજરાતી", "group": "indian", "rtl": False},
    {"code": "pa", "label": "Punjabi", "native": "ਪੰਜਾਬੀ", "group": "indian", "rtl": False},
    {"code": "mwr", "label": "Marwari", "native": "मारवाड़ी", "group": "indian", "rtl": False},
    {"code": "bn", "label": "Bengali", "native": "বাংলা", "group": "indian", "rtl": False},
    {"code": "mr", "label": "Marathi", "native": "मराठी", "group": "indian", "rtl": False},
    {"code": "kn", "label": "Kannada", "native": "ಕನ್ನಡ", "group": "indian", "rtl": False},
    {"code": "ml", "label": "Malayalam", "native": "മലയാളം", "group": "indian", "rtl": False},
    {"code": "or", "label": "Odia", "native": "ଓଡ଼ିଆ", "group": "indian", "rtl": False},
    {"code": "ur", "label": "Urdu", "native": "اردو", "group": "indian", "rtl": True},
    {"code": "as", "label": "Assamese", "native": "অসমীয়া", "group": "indian", "rtl": False},
    {"code": "ne", "label": "Nepali", "native": "नेपाली", "group": "indian", "rtl": False},
    {"code": "bho", "label": "Bhojpuri", "native": "भोजपुरी", "group": "indian", "rtl": False},
    {"code": "mai", "label": "Maithili", "native": "मैथिली", "group": "indian", "rtl": False},
    # Global Languages
    {"code": "ja", "label": "Japanese", "native": "日本語", "group": "global", "rtl": False},
    {"code": "zh-CN", "label": "Chinese (Simplified)", "native": "简体中文", "group": "global", "rtl": False},
    {"code": "zh-TW", "label": "Chinese (Traditional)", "native": "繁體中文", "group": "global", "rtl": False},
    {"code": "fr", "label": "French", "native": "Français", "group": "global", "rtl": False},
    {"code": "de", "label": "German", "native": "Deutsch", "group": "global", "rtl": False},
    {"code": "ru", "label": "Russian", "native": "Русский", "group": "global", "rtl": False},
    {"code": "es", "label": "Spanish", "native": "Español", "group": "global", "rtl": False},
    {"code": "ko", "label": "Korean", "native": "한국어", "group": "global", "rtl": False},
    {"code": "ar", "label": "Arabic", "native": "العربية", "group": "global", "rtl": True},
    {"code": "pt", "label": "Portuguese", "native": "Português", "group": "global", "rtl": False},
    {"code": "it", "label": "Italian", "native": "Italiano", "group": "global", "rtl": False},
    {"code": "tr", "label": "Turkish", "native": "Türkçe", "group": "global", "rtl": False},
    {"code": "vi", "label": "Vietnamese", "native": "Tiếng Việt", "group": "global", "rtl": False},
    {"code": "id", "label": "Indonesian", "native": "Bahasa Indonesia", "group": "global", "rtl": False},
]

LANG_BY_CODE: Dict[str, Dict[str, Any]] = {l["code"].lower(): l for l in LANGUAGES}

# Friendly aliases so inputs like "zh", "hindi", "malwari" map cleanly
LANG_ALIASES: Dict[str, str] = {
    "zh": "zh-CN",
    "zh-cn": "zh-CN",
    "zh-hans": "zh-CN",
    "zh-tw": "zh-TW",
    "zh-hant": "zh-TW",
    "malwari": "mwr",
    "marwari": "mwr",
    "rajasthani": "mwr",
    "hindi": "hi",
    "tamil": "ta",
    "telugu": "te",
    "telgu": "te",
    "gujarati": "gu",
    "punjabi": "pa",
    "bengali": "bn",
    "marathi": "mr",
    "kannada": "kn",
    "malayalam": "ml",
    "odia": "or",
    "oriya": "or",
    "urdu": "ur",
    "assamese": "as",
    "nepali": "ne",
    "bhojpuri": "bho",
    "maithili": "mai",
    "japanese": "ja",
    "chinese": "zh-CN",
    "french": "fr",
    "german": "de",
    "russian": "ru",
    "spanish": "es",
    "korean": "ko",
    "arabic": "ar",
    "portuguese": "pt",
    "italian": "it",
    "turkish": "tr",
    "vietnamese": "vi",
    "indonesian": "id",
    "english": "en",
}

_TRANS_CACHE: Dict[Tuple[str, str, str], Tuple[str, str]] = {}
_CACHE_MAX = 600
_SEP = "\n<<<CLRN_SEP>>>\n"
_SEP_RE = re.compile(r"\s*<<<\s*CLRN_SEP\s*>>>\s*", re.IGNORECASE)
_CODE_SPAN_RE = re.compile(r"`([^`]+)`")

# Fast local check for non-Latin scripts so pure English ASCII queries skip unnecessary calls
_NON_ASCII_RE = re.compile(r"[^\x00-\x7F]")
_LATIN_HINT_RE = re.compile(
    r"\b(mera|meri|mere|nahi|nhi|kar|raha|rahi|ho|koni|mharo|thaaro|aapno|chaiye|kaise|kya|band|chalu|kaam|"
    r"bonjour|mon|ma|mes|pas|ordinateur|ecran|écran|batterie|probleme|problème|ne|fonctionne|plus|téléphone|"
    r"mein|meine|nicht|funktioniert|akku|bildschirm|hilft|bitte|geht|kaputt|stürzt|"
    r"mi|no|funciona|pantalla|batería|ayuda|carga|reinicia|teléfono|"
    r"nao|não|está|meu|minha|carrega|tela|ajuda|desliga|"
    r"il|mio|mia|non|funziona|schermo|batteria|carica|aiuto|"
    r"calismiyor|çalışmıyor|ekran|pil|şarj|telefon|bilgisayar|"
    r"khong|không|màn|hình|pin|máy|tính|sạc|"
    r"tidak|bisa|layar|baterai|mati|tolong)\b",
    re.IGNORECASE,
)


def normalize_lang_code(code: Optional[str]) -> str:
    if not code:
        return "auto"
    raw = str(code).strip().lower()
    if raw in LANG_BY_CODE:
        return LANG_BY_CODE[raw]["code"]
    if raw in LANG_ALIASES:
        return LANG_ALIASES[raw]
    # Try primary subtag (e.g. "hi-IN" -> "hi", "fr-FR" -> "fr")
    primary = raw.split("-")[0]
    if primary in LANG_BY_CODE:
        return LANG_BY_CODE[primary]["code"]
    if primary in LANG_ALIASES:
        return LANG_ALIASES[primary]
    return "auto"


def get_lang_info(code: str) -> Dict[str, Any]:
    norm = normalize_lang_code(code)
    return LANG_BY_CODE.get(norm.lower(), LANG_BY_CODE["en"])


def _cache_get(sl: str, tl: str, text: str) -> Optional[Tuple[str, str]]:
    return _TRANS_CACHE.get((sl, tl, text))


def _cache_put(sl: str, tl: str, text: str, result: Tuple[str, str]) -> None:
    if len(_TRANS_CACHE) >= _CACHE_MAX:
        # Evict oldest quarter
        for k in list(_TRANS_CACHE.keys())[: _CACHE_MAX // 4]:
            _TRANS_CACHE.pop(k, None)
    _TRANS_CACHE[(sl, tl, text)] = result


def translate_text(text: str, tl: str, sl: str = "auto", timeout: float = 6.0) -> Tuple[str, str, bool]:
    """
    Translates a single string using public HTTPS translation endpoint.
    Returns (translated_text, detected_source_lang, ok).
    """
    clean = (text or "").strip()
    if not clean:
        return text, sl, True
    if sl != "auto" and normalize_lang_code(sl) == normalize_lang_code(tl):
        return text, sl, True

    cached = _cache_get(sl, tl, clean)
    if cached:
        return cached[0], cached[1], True

    try:
        params = urllib.parse.urlencode({
            "client": "gtx",
            "sl": sl,
            "tl": tl,
            "dt": "t",
            "q": clean,
        })
        url = f"https://translate.googleapis.com/translate_a/single?{params}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        out = "".join(seg[0] for seg in (data[0] or []) if seg and seg[0]).strip()
        det = str(data[2]) if len(data) > 2 and data[2] else sl
        if not out:
            return text, det, False
        _cache_put(sl, tl, clean, (out, det))
        return out, det, True
    except Exception:
        return text, sl, False


def _protect_code_spans(text: str) -> Tuple[str, List[str]]:
    spans: List[str] = []

    def repl(match: re.Match) -> str:
        idx = len(spans)
        spans.append(match.group(0))
        return f"__CLRNCODE{idx}__"

    return _CODE_SPAN_RE.sub(repl, text), spans


def _restore_code_spans(text: str, spans: List[str]) -> str:
    out = text
    for idx, orig in enumerate(spans):
        out = re.sub(rf"__\s*CLRNCODE\s*{idx}\s*__", lambda _, o=orig: o, out, flags=re.IGNORECASE)
    return out


def translate_batch(items: List[str], tl: str, sl: str = "en") -> Tuple[List[str], bool]:
    """
    Translates a list of strings in minimal HTTPS round-trips using a sentinel delimiter.
    Uses per-item caching so common follow-ups translate instantaneously.
    """
    if not items or tl == "en":
        return list(items), True

    results: List[Optional[str]] = [None] * len(items)
    pending_indices: List[int] = []
    pending_protected: List[str] = []
    pending_spans: List[List[str]] = []

    for i, s in enumerate(items):
        if not s or not str(s).strip():
            results[i] = s
            continue
        cached = _cache_get(sl, tl, str(s))
        if cached:
            results[i] = cached[0]
            continue
        prot, spans = _protect_code_spans(str(s))
        pending_indices.append(i)
        pending_protected.append(prot)
        pending_spans.append(spans)

    if not pending_indices:
        return [r if r is not None else "" for r in results], True

    # Chunk payloads so URLs stay well under safe limits (~1400 chars per GET chunk)
    chunks: List[Tuple[List[int], List[str], List[List[str]]]] = []
    cur_i: List[int] = []
    cur_p: List[str] = []
    cur_s: List[List[str]] = []
    cur_len = 0
    for idx, prot, spans in zip(pending_indices, pending_protected, pending_spans):
        add_len = len(prot) + len(_SEP)
        if cur_i and cur_len + add_len > 1400:
            chunks.append((cur_i, cur_p, cur_s))
            cur_i, cur_p, cur_s, cur_len = [], [], [], 0
        cur_i.append(idx)
        cur_p.append(prot)
        cur_s.append(spans)
        cur_len += add_len
    if cur_i:
        chunks.append((cur_i, cur_p, cur_s))

    all_ok = True
    for ch_i, ch_p, ch_s in chunks:
        joined = _SEP.join(ch_p)
        translated, _, ok = translate_text(joined, tl=tl, sl=sl, timeout=8.0)
        if not ok:
            all_ok = False
            for idx in ch_i:
                results[idx] = items[idx]
            continue
        parts = _SEP_RE.split(translated)
        if len(parts) == len(ch_i):
            for idx, part, spans in zip(ch_i, parts, ch_s):
                restored = _restore_code_spans(part.strip(), spans)
                # Normalize stray spaces inside markdown bold markers without eating surrounding spaces
                restored = re.sub(r"\*\*\s*([^\*]+?)\s*\*\*", lambda m: f"**{m.group(1).strip()}**", restored)
                results[idx] = restored
                _cache_put(sl, tl, str(items[idx]), (restored, sl))
        else:
            # Fallback: translate items individually if MT altered a separator
            for idx, prot, spans in zip(ch_i, ch_p, ch_s):
                t1, _, ok1 = translate_text(prot, tl=tl, sl=sl, timeout=6.0)
                if ok1:
                    restored = _restore_code_spans(t1.strip(), spans)
                    results[idx] = restored
                    _cache_put(sl, tl, str(items[idx]), (restored, sl))
                else:
                    all_ok = False
                    results[idx] = items[idx]

    return [r if r is not None else items[i] for i, r in enumerate(results)], all_ok


def prepare_query(query: str, requested_lang: str) -> Dict[str, Any]:
    """
    Normalizes the user's preferred language and translates non-English input queries
    to English so hybrid RAG, 62 error tutorials, brand detection, and safety checks run accurately.
    """
    req = normalize_lang_code(requested_lang)
    text = (query or "").strip()
    if not text:
        target = "en" if req == "auto" else req
        info = get_lang_info(target)
        return {
            "english_query": text,
            "detected_lang": target,
            "target_lang": target,
            "target_info": info,
            "was_input_translated": False,
            "translation_ok": True,
        }

    # Explicit English -> zero network latency (preserves fast offline eval benchmark!)
    if req == "en":
        return {
            "english_query": text,
            "detected_lang": "en",
            "target_lang": "en",
            "target_info": get_lang_info("en"),
            "was_input_translated": False,
            "translation_ok": True,
        }

    needs_detect = bool(_NON_ASCII_RE.search(text) or _LATIN_HINT_RE.search(text))
    if req == "auto" and not needs_detect:
        return {
            "english_query": text,
            "detected_lang": "en",
            "target_lang": "en",
            "target_info": get_lang_info("en"),
            "was_input_translated": False,
            "translation_ok": True,
        }

    sl = "auto" if req == "auto" else ("auto" if not _NON_ASCII_RE.search(text) else req)
    en_text, det, ok = translate_text(text, tl="en", sl=sl, timeout=6.0)
    det_norm = normalize_lang_code(det) if det and det != "auto" else ("en" if req == "auto" else req)
    # Handle Google's zh / zh-CN mapping cleanly
    if det.lower() in ("zh", "zh-cn"):
        det_norm = "zh-CN"
    elif det.lower() == "zh-tw":
        det_norm = "zh-TW"

    if req == "auto":
        target = det_norm if det_norm != "auto" else "en"
    else:
        target = req

    return {
        "english_query": en_text if (ok and en_text) else text,
        "detected_lang": det_norm,
        "target_lang": target,
        "target_info": get_lang_info(target),
        "was_input_translated": bool(ok and det_norm != "en" and en_text.lower() != text.lower()),
        "translation_ok": ok,
    }


def translate_response(resp: Dict[str, Any], lang_ctx: Dict[str, Any]) -> Dict[str, Any]:
    """
    Translates all user-visible fields of a Celeronova response dict into target_lang
    while preserving doc IDs, error codes, confidence scores, and copyable structured fields.
    """
    target = lang_ctx["target_lang"]
    info = lang_ctx["target_info"]
    det = lang_ctx["detected_lang"]
    det_info = get_lang_info(det)

    meta = {
        "detected_language": det,
        "detected_language_name": det_info["native"],
        "response_language": target,
        "response_language_name": info["native"],
        "response_language_label": info["label"],
        "rtl": bool(info.get("rtl")),
        "translated_query": lang_ctx["english_query"] if lang_ctx.get("was_input_translated") else None,
    }
    resp.update(meta)
    if isinstance(resp.get("trace"), dict):
        resp["trace"]["language"] = meta

    if target == "en":
        return resp

    # Skip translating again if Live Gemini already generated natively in target_lang
    if resp.get("engine_mode") == "live_gemini_rag":
        return resp

    slots: List[Tuple[str, Any]] = []
    strings: List[str] = []

    def add(key: str, val: Optional[str]) -> None:
        if val and isinstance(val, str) and val.strip():
            slots.append((key, len(strings)))
            strings.append(val)

    add("answer_intro", resp.get("answer_intro"))
    add("tip", resp.get("tip"))
    add("escalation_note", resp.get("escalation_note"))

    steps = resp.get("steps") or []
    for i, s in enumerate(steps):
        add(f"step:{i}", s)

    followups = resp.get("suggested_followups") or []
    for i, f in enumerate(followups):
        add(f"fu:{i}", f)

    tut = resp.get("tutorial")
    if isinstance(tut, dict):
        for tk in ("title", "what_it_means", "tools_needed", "estimated_time", "data_risk", "verify_fix", "when_to_stop"):
            add(f"tut:{tk}", tut.get(tk))

    ho = resp.get("technician_handoff")
    if isinstance(ho, dict) and ho.get("recommended"):
        for hk in ("title", "reason", "what_to_tell_tech", "copy_summary"):
            add(f"ho:{hk}", ho.get(hk))

    translated, ok = translate_batch(strings, tl=target, sl="en")
    if not ok:
        resp["translation_warning"] = f"Live translation to {info['label']} was temporarily unavailable — showing English reply."
        return resp

    new_steps = list(steps)
    new_followups = list(followups)
    new_tut = dict(tut) if isinstance(tut, dict) else None
    new_ho = dict(ho) if isinstance(ho, dict) else None

    for key, idx in slots:
        val = translated[idx]
        if key == "answer_intro":
            resp["answer_intro"] = val
        elif key == "tip":
            resp["tip"] = val
        elif key == "escalation_note":
            resp["escalation_note"] = val
        elif key.startswith("step:"):
            new_steps[int(key.split(":")[1])] = val
        elif key.startswith("fu:"):
            new_followups[int(key.split(":")[1])] = val
        elif key.startswith("tut:") and new_tut is not None:
            new_tut[key.split(":")[1]] = val
        elif key.startswith("ho:") and new_ho is not None:
            new_ho[key.split(":")[1]] = val

    resp["steps"] = new_steps
    resp["suggested_followups"] = new_followups
    if new_tut is not None:
        resp["tutorial"] = new_tut
    if new_ho is not None:
        resp["technician_handoff"] = new_ho

    return resp
