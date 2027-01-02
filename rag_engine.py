"""
Celeronova v4.0 — True On-Demand Universal Device AI + Hybrid RAG Engine
SIC 2.0-17 AI Product Support Assistant

Architecture:
  - Accepts ANY user-specific query for ANY brand, model, chip, OS, or appliance:
      Phones: Honor, Huawei, Xiaomi, Redmi, Samsung, Apple, RedMagic, Fairphone, Nothing, BlackBerry, etc.
      Laptops: ASUS, ASUS TUF, ASUS ROG, Dell, Alienware, Acer, Lenovo, MSI, HP, MacBook, etc.
      Chips/OS: AMD Ryzen/Radeon, NVIDIA GeForce RTX/GTX, Intel Core/Arc, Apple Silicon, Windows 10/11, macOS
      Appliances: Samsung / LG / Bosch / Whirlpool / IFB / Haier washing machines + error codes (OE, IE, UE, 4E, 5E, LE, dE, LC, BSOD, TDR)
  - Typo normalization (huwaei -> huawei, nividia -> nvidia, mxi -> msi, asus tuff -> asus tuf, blueberry -> blackberry)
  - Multi-profile detection (e.g., ASUS TUF + AMD + NVIDIA + Windows 11 all recognized simultaneously!)
  - Live Gemini 2.0 Flash Hybrid RAG mode: activates AUTOMATICALLY when GEMINI_API_KEY is set
      (full multi-turn conversation + retrieved RAG guides + brand/chip context + safety guardrails)
  - Offline Hybrid RAG + Dynamic Brand/Chip/Error-Code Synthesizer: works 100% offline with zero API key!
  - Full stateful multi-turn conversation memory + natural counter-question answering
"""

from __future__ import annotations

import json
import math
import os
import re
import time
import uuid
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from brand_knowledge import BRAND_PROFILES, ERROR_CODES, TYPO_MAP
from error_tutorials import ERROR_ALIASES, ERROR_TUTORIALS, SHORT_CODE_CONTEXT_ONLY, SYMPTOM_TO_TUTORIAL


STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "but", "by", "can", "could",
    "did", "do", "does", "for", "from", "get", "got", "had", "has", "have",
    "how", "i", "if", "in", "into", "is", "it", "its", "just", "keep", "keeps",
    "me", "my", "no", "not", "of", "on", "or", "our", "out", "please", "really",
    "should", "so", "some", "still", "than", "that", "the", "their", "them",
    "then", "there", "these", "they", "this", "to", "too", "up", "very", "was",
    "way", "what", "when", "where", "which", "who", "why", "will", "with", "won't",
    "wont", "would", "you", "your", "device", "help", "fix", "issue", "problem",
    "happening", "doing", "going", "suddenly", "always", "brand", "model", "thing",
    "stuff", "use", "using", "make", "work", "working", "stopped", "stop"
}

SYNONYM_MAP = {
    "dying": ["battery", "drain", "discharge", "power"],
    "dies": ["battery", "drain", "discharge", "power"],
    "dead": ["battery", "charge", "charging", "turn", "power"],
    "draining": ["battery", "drain", "power"],
    "drain": ["battery", "drain", "discharge"],
    "charge": ["charging", "charge", "cable", "adapter", "usb-c"],
    "charging": ["charging", "charge", "cable", "adapter", "usb-c"],
    "charger": ["charging", "adapter", "cable", "usb-c"],
    "plug": ["charging", "usb-c", "port", "outlet"],
    "wifi": ["wifi", "internet", "network", "disconnect"],
    "wi-fi": ["wifi", "internet", "network", "disconnect"],
    "disconnecting": ["disconnect", "dropping", "wifi", "bluetooth"],
    "drops": ["dropping", "disconnect", "wifi", "signal"],
    "dropping": ["dropping", "disconnect", "wifi", "signal"],
    "lag": ["lag", "lagging", "slow", "stutter", "freezing"],
    "laggy": ["lag", "lagging", "slow", "stutter"],
    "lagging": ["lag", "lagging", "slow", "stutter"],
    "stutter": ["slow", "lag", "lagging", "gpu", "driver", "freezing"],
    "stuttering": ["slow", "lag", "lagging", "gpu", "driver", "freezing"],
    "fps": ["slow", "lag", "lagging", "gpu", "driver"],
    "crash": ["slow", "lag", "freezing", "driver", "bsod"],
    "crashing": ["slow", "lag", "freezing", "driver", "bsod"],
    "crashes": ["slow", "lag", "freezing", "driver", "bsod"],
    "timeout": ["driver", "freezing", "slow", "black"],
    "slow": ["slow", "lag", "charging", "performance"],
    "space": ["storage", "full", "space", "microsd"],
    "full": ["storage", "full", "space"],
    "sd": ["microsd", "sd card", "storage"],
    "blurry": ["blurry", "blur", "focus", "camera", "lens", "picture"],
    "blur": ["blurry", "blur", "focus", "camera"],
    "fuzzy": ["blurry", "focus", "camera", "lens"],
    "focus": ["focus", "autofocus", "blurry", "camera"],
    "stylus": ["spen", "stylus", "air actions", "apple pencil"],
    "spen": ["spen", "stylus", "air actions"],
    "frozen": ["frozen", "freeze", "stuck", "unresponsive", "restart"],
    "freeze": ["frozen", "freeze", "stuck", "unresponsive", "restart"],
    "freezing": ["freezing", "frozen", "freeze", "stuck", "lag"],
    "stuck": ["stuck", "frozen", "unresponsive", "restart"],
    "hang": ["frozen", "stuck", "unresponsive", "hang"],
    "hanging": ["frozen", "stuck", "unresponsive", "hang"],
    "blank": ["blank", "black", "dark", "no signal"],
    "black": ["black", "blank", "frozen", "unresponsive"],
    "finger": ["fingerprint", "biometric", "unlock", "sensor"],
    "fingerprint": ["fingerprint", "biometric", "unlock", "sensor"],
    "unlock": ["fingerprint", "unlock", "biometric"],
    "sound": ["speaker", "audio", "sound", "volume", "muffled"],
    "muffled": ["speaker", "muffled", "audio", "volume"],
    "silent": ["silent", "one side", "no sound", "audio"],
    "quiet": ["speaker", "volume", "low", "audio"],
    "volume": ["speaker", "volume", "audio", "low"],
    "pair": ["pair", "pairing", "bluetooth", "connect"],
    "pairing": ["pairing", "pair", "bluetooth", "connect"],
    "connect": ["connect", "connecting", "pair", "pairing", "bluetooth"],
    "connecting": ["connecting", "connect", "pair", "pairing", "bluetooth"],
    "sync": ["sync", "pair", "pairing", "bluetooth"],
    "cover": ["cover", "flexwindow", "outside", "screen"],
    "outside": ["cover", "flexwindow", "outside", "screen"],
    "boot": ["boot", "turn", "power", "black"],
    "turn": ["turn", "boot", "power", "black"],
    "turning": ["turn", "boot", "power", "black"],
    "turns": ["turn", "boot", "power", "black"],
    "starting": ["boot", "power", "turn"],
    "fan": ["fan", "loud", "noise", "vent", "hot", "cooling"],
    "loud": ["fan", "loud", "noise", "vibration"],
    "trackpad": ["trackpad", "touchpad", "mouse", "cursor"],
    "touchpad": ["touchpad", "trackpad", "mouse", "cursor"],
    "keys": ["keyboard", "keys", "typing"],
    "hdmi": ["hdmi", "signal", "display", "monitor", "input"],
    "remote": ["remote", "ir", "batteries", "tv"],
    "cold": ["cold", "cooling", "fridge", "ac"],
    "cool": ["cooling", "cold", "ac", "filter"],
    "cooling": ["cooling", "cold", "ac", "filter", "fan"],
    "vibrating": ["vibration", "noise", "level", "washer"],
    "draining": ["drain", "draining", "washer", "filter"],
    "spin": ["vibration", "washer", "drain", "unbalanced"],
    "spinning": ["vibration", "washer", "drain", "unbalanced"],
    "error": ["error", "code", "appliance"],
    "hot": ["hot", "overheat", "overheating", "warm", "heat", "thermal"],
    "warm": ["warm", "hot", "overheat", "overheating", "heat"],
    "overheating": ["overheating", "overheat", "hot", "heat", "thermal"],
    "overheat": ["overheat", "overheating", "hot", "heat", "thermal"],
}

SAFETY_RULES: List[Tuple[str, str, str]] = [
    (
        "SAFETY-ELEC-04",
        "Electrical, gas, or refrigerant hazard detected",
        r"\b(gas\s+leak|gas\s+smell|smell\s+gas|refrigerant\s+leak|electric\w*\s+shock|electrocut\w*|outlet\s+spark\w*|spark\w*\s+outlet|breaker\s+keeps?\s+tripping|tripping\s+breaker|exposed\s+wire|burning\s+wire|microwave\s+arc\w*)\b",
    ),
    (
        "SAFETY-BAT-02",
        "Critical battery / fire / smoke hazard detected",
        r"\b(swollen|swelling|bulg\w*|puffed|smoke|smoking|spark\w*|fire|flames?|burn\w*\s+smell|chemical\s+smell|hiss\w*|explod\w*|battery\s+popping|back\s+(?:glass|cover)\s+(?:popping|separat\w*))\b",
    ),
    (
        "SAFETY-LIQ-03",
        "Liquid exposure / spill detected",
        r"\b(dropped\s+(?:it\s+)?in\s+(?:water|toilet|pool|sink|lake|sea)|water\s+damage|liquid\s+damage|spill\w*\s+(?:coffee|tea|juice|water|soda|drink|liquid)|(?:coffee|tea|juice|water|soda|liquid)\s+spill\w*|hair\s*dryer|submerg\w*|salt\s*water|rice\s+trick|put\s+(?:it\s+)?in\s+rice|(?:phone|laptop|macbook|tablet|buds|watch)\s+got\s+wet|soaked)\b",
    ),
    (
        "SAFETY-DIY-05",
        "Unsafe hardware disassembly / internal DIY repair request",
        r"\b(disassembl\w*|take\s+(?:it\s+)?apart|pry\s+open|open\s+(?:the\s+)?(?:back|tv|psu|power\s+supply|laptop\s+battery)|replace\s+(?:the\s+)?battery\s+(?:myself|at\s+home)|how\s+to\s+replace\s+battery|solder\w*|motherboard\s+repair|heat\s+gun|bypass\s+(?:charging|battery|thermal|switch|fuse)|short\s+circuit|remove\s+internal\s+battery|high[- ]voltage\s+capacitor|fix\s+(?:the\s+)?wiring)\b",
    ),
    (
        "SAFETY-HEAT-01",
        "Thermal / overheating safety concern",
        r"\b(overheat\w*|unusually\s+(?:hot|warm)|too\s+hot\s+to\s+(?:hold|touch)|burning\s+hot|scalding|thermal\s+warning|(?:phone|laptop|device|tablet|watch|charger)\s+(?:is|gets?|getting)\s+(?:very|really|super|too)\s+(?:hot|warm))\b",
    ),
]

CONFIDENCE_THRESHOLD = 0.28


def normalize_typos(text: str) -> str:
    out = text.lower()
    for wrong, right in TYPO_MAP.items():
        out = re.sub(r"\b" + re.escape(wrong.strip()) + r"\b", right.strip(), out)
    return out


def tokenize(text: str) -> List[str]:
    norm = normalize_typos(text)
    clean = (
        norm.replace("wi-fi", "wifi")
        .replace("s pen", "spen")
        .replace("z flip 6", "zflip6")
        .replace("z flip6", "zflip6")
        .replace("usb-c", "usbc")
        .replace("micro sd", "microsd")
    )
    tokens = re.findall(r"[a-z0-9]+", clean)
    return [t for t in tokens if t not in STOPWORDS and len(t) > 1]


def expand_tokens(tokens: List[str]) -> Tuple[List[str], List[str]]:
    expanded = list(tokens)
    added = []
    for t in tokens:
        if t in SYNONYM_MAP:
            for syn in SYNONYM_MAP[t]:
                for st in tokenize(syn):
                    if st not in expanded:
                        expanded.append(st)
                        added.append(st)
    return expanded, added


@dataclass
class ConversationSession:
    session_id: str
    history: List[Dict[str, str]] = field(default_factory=list)
    model_id: Optional[str] = None
    category_id: Optional[str] = None
    device_name: Optional[str] = None
    brand_ids: List[str] = field(default_factory=list)
    active_doc_id: Optional[str] = None
    active_grounding_scope: Optional[str] = None
    active_steps: List[str] = field(default_factory=list)
    active_title: Optional[str] = None
    active_tutorial: Optional[Dict[str, Any]] = None
    pending_query: Optional[str] = None
    step_cursor: int = 0
    shown_step_indices: List[int] = field(default_factory=list)
    is_software_symptom: bool = False
    app_or_game: Optional[str] = None
    failed_attempts: int = 0
    turns: int = 0

    def to_summary(self) -> Dict[str, Any]:
        return {
            "session_id": self.session_id,
            "turns": self.turns,
            "model_id": self.model_id,
            "category_id": self.category_id,
            "device_name": self.device_name,
            "brand_ids": self.brand_ids,
            "active_doc_id": self.active_doc_id,
            "pending_query": self.pending_query,
            "step_cursor": self.step_cursor,
            "shown_step_indices": list(self.shown_step_indices),
            "is_software_symptom": self.is_software_symptom,
            "app_or_game": self.app_or_game,
            "failed_attempts": self.failed_attempts,
            "history_len": len(self.history),
        }


class CeleronovaRAGEngine:
    def __init__(self, kb_path: Optional[str] = None):
        base_dir = Path(__file__).resolve().parent
        self.kb_path = Path(kb_path) if kb_path else base_dir / "knowledge_base.json"
        with open(self.kb_path, "r", encoding="utf-8") as f:
            self.kb = json.load(f)

        self.categories: List[Dict[str, Any]] = self.kb["categories"]
        self.category_by_id: Dict[str, Dict[str, Any]] = {c["id"]: c for c in self.categories}
        self.models: List[Dict[str, Any]] = self.kb["models"]
        self.model_by_id: Dict[str, Dict[str, Any]] = {m["id"]: m for m in self.models}
        self.guides: List[Dict[str, Any]] = self.kb["guides"]
        self.guide_by_id: Dict[str, Dict[str, Any]] = {g["doc_id"]: g for g in self.guides}

        self.sessions: Dict[str, ConversationSession] = {}
        self._build_index()

    @property
    def live_llm_ready(self) -> bool:
        return bool(os.getenv("GEMINI_API_KEY") and os.getenv("CELERONOVA_USE_LLM", "1") != "0")

    def get_or_create_session(self, session_id: Optional[str]) -> ConversationSession:
        sid = (session_id or "").strip() or f"s-{uuid.uuid4().hex[:10]}"
        if sid not in self.sessions:
            self.sessions[sid] = ConversationSession(session_id=sid)
        return self.sessions[sid]

    def reset_session(self, session_id: str) -> None:
        self.sessions.pop(session_id, None)

    def _doc_text(self, g: Dict[str, Any]) -> str:
        return " ".join([
            g["title"],
            g["category"],
            g["section"],
            " ".join(g.get("symptoms", [])),
            " ".join(g.get("keywords", [])),
            g.get("excerpt", ""),
            " ".join(g.get("steps", [])),
            g.get("tip", ""),
        ])

    def _build_index(self) -> None:
        self.doc_tf: List[Counter] = []
        self.doc_lens: List[int] = []
        df: Counter = Counter()

        for g in self.guides:
            toks = tokenize(self._doc_text(g))
            tf = Counter(toks)
            self.doc_tf.append(tf)
            self.doc_lens.append(len(toks))
            for term in tf.keys():
                df[term] += 1

        self.num_docs = len(self.guides)
        self.avg_dl = sum(self.doc_lens) / max(self.num_docs, 1)
        self.idf: Dict[str, float] = {}
        self.bm25_idf: Dict[str, float] = {}
        for term, freq in df.items():
            self.idf[term] = math.log((self.num_docs + 1) / (freq + 1)) + 1.0
            self.bm25_idf[term] = math.log((self.num_docs - freq + 0.5) / (freq + 0.5) + 1.0)

        self.doc_tfidf_vecs: List[Dict[str, float]] = []
        self.doc_tfidf_norms: List[float] = []
        for tf in self.doc_tf:
            vec = {t: (1 + math.log(c)) * self.idf[t] for t, c in tf.items()}
            norm = math.sqrt(sum(v * v for v in vec.values())) or 1.0
            self.doc_tfidf_vecs.append(vec)
            self.doc_tfidf_norms.append(norm)

    def detect_brand_profiles(self, text: str) -> List[Dict[str, Any]]:
        """Detect ALL matching brands, gaming lines, CPU/GPU chips, and OSes in a query or device string."""
        norm = normalize_typos(text)
        matched: List[Dict[str, Any]] = []
        seen_ids = set()

        # Sort specific sub-brands before generic ones (e.g., asus-rog before asus, lg-washer before other-appliance)
        for bp in BRAND_PROFILES:
            for alias in sorted(bp["aliases"], key=len, reverse=True):
                a = alias.strip()
                if len(a) <= 2:
                    pat = r"\b" + re.escape(a) + r"\b"
                else:
                    pat = r"\b" + re.escape(a) + r"\b"
                if re.search(pat, norm):
                    if bp["id"] not in seen_ids:
                        # Avoid adding generic 'asus' if 'asus-rog'/'asus-tuf' already matched
                        if bp["id"] == "asus" and ("asus-rog" in seen_ids or "asus-tuf" in seen_ids):
                            continue
                        if bp["id"] == "dell" and "alienware" in seen_ids:
                            continue
                        if bp["id"] == "other-phone" and any(x in seen_ids for x in ("honor", "huawei", "xiaomi", "redmagic", "fairphone", "nothing", "blackberry", "apple-phone", "samsung-phone")):
                            continue
                        if bp["id"] == "other-appliance" and any(x in seen_ids for x in ("lg-washer", "samsung-washer")):
                            continue
                        matched.append(bp)
                        seen_ids.add(bp["id"])
                    break
        return matched

    def detect_error_code(self, text: str) -> Optional[Dict[str, Any]]:
        norm = normalize_typos(text)
        # 1. Exact error code match (for users who know the code OR OCR'd it from an image)
        for alias in sorted(ERROR_ALIASES.keys(), key=len, reverse=True):
            canon = ERROR_ALIASES[alias]
            tut = ERROR_TUTORIALS[canon]
            if alias in SHORT_CODE_CONTEXT_ONLY:
                pat_pre = r"\b(?:error|code|err|showing|shows|show|flashes|flashing|displaying|displays|stuck\s+on|message|warning)\s*[:#]?\s*" + re.escape(alias) + r"\b"
                pat_post = r"\b" + re.escape(alias) + r"\s*(?:error|code|err|warning|leak|fault)\b"
                if re.search(pat_pre, norm) or re.search(pat_post, norm):
                    return {**tut, "matched_alias": alias.upper(), "match_source": "exact_error_code"}
            else:
                if re.search(r"\b" + re.escape(alias) + r"\b", norm):
                    return {**tut, "matched_alias": alias.upper(), "match_source": "exact_error_code"}
        # 2. Plain-English symptom fallback (for laymen who don't know the error code!)
        for canon, pattern in SYMPTOM_TO_TUTORIAL:
            if re.search(pattern, norm):
                tut = ERROR_TUTORIALS[canon]
                return {**tut, "matched_alias": canon.upper(), "match_source": "plain_english_symptom"}
        return None

    def check_safety(self, query: str) -> Optional[Dict[str, str]]:
        norm = normalize_typos(query)
        # Exception: Fairphone users asking about swapping Fairphone's modular battery get official module guidance, not hard DIY block
        if "fairphone" in norm and re.search(r"\b(replace|swap|change)\b.*\b(battery|camera|module|usb)\b", norm) and not re.search(r"\b(swollen|smoke|spark|fire|burn)\b", norm):
            return None
        for doc_id, reason, pattern in SAFETY_RULES:
            if re.search(pattern, norm):
                return {"doc_id": doc_id, "reason": reason}
        return None

    def _find_exact_kb_model(self, text: str) -> Optional[Dict[str, Any]]:
        norm = normalize_typos(text)
        specific = [m for m in self.models if not m.get("is_general")]
        best, best_len = None, 0
        for m in specific:
            for alias in m.get("aliases", []):
                if re.search(r"\b" + re.escape(alias) + r"\b", norm):
                    if len(alias) > best_len:
                        best, best_len = m, len(alias)
        return best

    def _infer_category_from_text(self, text: str, brands: List[Dict[str, Any]], err_code: Optional[Dict[str, str]]) -> Optional[str]:
        norm = normalize_typos(text)
        if err_code:
            ec_cat = err_code["category"]
            return "laptop" if ec_cat in ("gaming", "software") else ec_cat
        if brands:
            # Prefer specific hardware category (laptop/appliance/phone) over OS/chip fallback
            for b in brands:
                if b["category"] in ("appliance", "phone", "laptop", "tablet", "watch", "audio", "tv"):
                    return b["category"]
        # Direct category keywords
        cat_patterns = [
            ("appliance", r"\b(washing\s+machine|washer|dryer|fridge|refrigerator|air\s+conditioner|\bac\b|microwave|dishwasher|oven|purifier|robot\s+vacuum|geyser|chimney)\b"),
            ("tv", r"\b(\btv\b|smart\s+tv|television|oled|qled|bravia|roku|fire\s+tv|monitor|projector|hdmi)\b"),
            ("audio", r"\b(earbuds?|headphones?|headset|airpods?|soundbar|bluetooth\s+speaker|tws|neckband|speaker)\b"),
            ("watch", r"\b(smart\s*watch|apple\s+watch|fitbit|garmin|amazfit|fitness\s+band|wearable|band)\b"),
            ("tablet", r"\b(tablet|ipad|kindle|fire\s+tab|galaxy\s+tab)\b"),
            ("laptop", r"\b(laptop|notebook|pc|desktop|macbook|computer|gpu|graphics\s+card|cpu|driver|trackpad|touchpad|keyboard|bios|windows|linux|macos)\b"),
            ("phone", r"\b(phone|smartphone|mobile|android|iphone|cell\s*phone|sim|esim|spen|fingerprint)\b"),
        ]
        for cid, pat in cat_patterns:
            if re.search(pat, norm):
                return cid
        return None

    def resolve_device(
        self,
        query: str,
        selected_model: Optional[str] = None,
        selected_category: Optional[str] = None,
        custom_device: Optional[str] = None,
        session: Optional[ConversationSession] = None,
        err_code: Optional[Dict[str, str]] = None,
    ) -> Dict[str, Any]:
        custom_clean = (custom_device or "").strip()
        combined = f"{custom_clean} {query}".strip()
        brands = self.detect_brand_profiles(combined)
        exact = self._find_exact_kb_model(combined)

        # If exact KB model matched (e.g., Galaxy S24 Ultra, Book4 Pro, Buds3 Pro, Watch7, Tab S9)
        if exact and (not custom_clean or self._find_exact_kb_model(custom_clean) or not self.detect_brand_profiles(custom_clean)):
            return {
                "model_id": exact["id"],
                "category_id": exact["category"],
                "display_name": custom_clean or exact["name"],
                "brands": brands,
                "model_source": "exact_kb_model",
                "is_general": exact.get("is_general", False),
            }

        # Infer category from brands, error code, or device words in query/custom_device
        inferred_cat = self._infer_category_from_text(combined, brands, err_code)
        if inferred_cat:
            gm = self.category_by_id[inferred_cat]["general_model"]
            if custom_clean:
                disp = custom_clean
            elif brands:
                disp = " + ".join(b["name"] for b in brands[:2])
            else:
                disp = self.category_by_id[inferred_cat]["name"]
            return {
                "model_id": gm,
                "category_id": inferred_cat,
                "display_name": disp,
                "brands": brands,
                "model_source": "brand_or_query_detected",
                "is_general": True,
            }

        # If user typed ANY arbitrary custom device name we don't even recognize (e.g. "Dyson V15", "Zeon X900")!
        if custom_clean:
            return {
                "model_id": "general-phone" if "phone" in custom_clean.lower() else ("general-laptop" if "pc" in custom_clean.lower() else "custom-any"),
                "category_id": selected_category or "any",
                "display_name": custom_clean,
                "brands": brands,
                "model_source": "user_custom_device",
                "is_general": True,
            }

        if selected_model and selected_model in self.model_by_id:
            m = self.model_by_id[selected_model]
            return {
                "model_id": m["id"],
                "category_id": m["category"],
                "display_name": m["name"],
                "brands": brands,
                "model_source": "selected_model",
                "is_general": m.get("is_general", False),
            }

        if selected_category and selected_category in self.category_by_id:
            cat = self.category_by_id[selected_category]
            return {
                "model_id": cat["general_model"],
                "category_id": cat["id"],
                "display_name": cat["name"],
                "brands": brands,
                "model_source": "selected_category",
                "is_general": True,
            }

        if session and session.model_id:
            return {
                "model_id": session.model_id,
                "category_id": session.category_id,
                "display_name": session.device_name or "your device",
                "brands": [b for b in BRAND_PROFILES if b["id"] in session.brand_ids],
                "model_source": "remembered_from_session",
                "is_general": True,
            }

        return {
            "model_id": None,
            "category_id": None,
            "display_name": None,
            "brands": brands,
            "model_source": "missing_device",
            "is_general": False,
        }

    def detect_followup_intent(self, query: str, session: ConversationSession) -> Tuple[str, Optional[int]]:
        q_low = normalize_typos(query).strip()
        if not session.active_doc_id and not session.active_steps:
            return "new_query", None

        step_num = None
        m = re.search(r"\b(?:step\s*#?\s*|#\s*)(\d+)\b", q_low)
        if not m:
            m = re.search(r"\b(\d+)(?:st|nd|rd|th)\s+step\b", q_low)
        if m:
            step_num = int(m.group(1))

        # 1. Explicit niche / tutorial-specific counter-questions FIRST (so "is it safe to keep plugged in" doesn't collide with generic data_safety_q)
        if self._match_contextual_counter_question(q_low, session) is not None:
            return "contextual_q", step_num

        # 2. Classic structured tutorial questions (check before resolved so "how do I know it's fixed?" stays verify_q)
        if re.search(r"\b(how\s+(?:do\s+i|to)\s+(?:know|check|verify|test)\s+(?:if\s+)?(?:it['’]?s\s+)?fixed|how\s+to\s+verify|confirm\s+fixed|is\s+it\s+fixed)\b", q_low):
            return "verify_q", None

        if re.search(r"\b(what\s+tools|need\s+(?:a\s+)?(?:tool|screwdriver|wrench|pin|towel|tray)|tools\s+needed)\b", q_low):
            return "tools_q", None

        if re.search(r"\b(how\s+long|how\s+much\s+time|minutes?|estimated\s+time|take\s+long)\b", q_low):
            return "time_q", None

        if re.search(r"\b(should\s+i\s+(?:take|bring|send)\s+(?:it\s+)?to\s+(?:a\s+)?(?:tech\w*|service|repair|shop|apple|asus|acer|samsung|lg)|when\s+(?:should\s+i|to)\s+(?:see|visit|call)\s+(?:a\s+)?(?:tech\w*|service|repair)|is\s+it\s+time\s+for\s+a\s+tech\w*|need\s+a\s+tech\w*|go\s+to\s+(?:a\s+)?(?:tech\w*|service\s+cent(?:er|re)|repair\s+shop))\b", q_low):
            return "technician_when_q", None

        if re.search(r"\b(how\s+(?:do\s+i|to)\s+back\s*up|backup\s+(?:my\s+)?(?:files|data|photos)|save\s+my\s+files\s+before)\b", q_low):
            return "backup_q", None

        if re.search(r"\b(what\s+if\s+i\s+ignore|is\s+it\s+safe\s+to\s+(?:ignore|keep\s+using)|will\s+it\s+get\s+worse|can\s+i\s+keep\s+using\s+it)\b", q_low):
            return "risk_if_ignore_q", None

        if re.search(r"\b(thank|thanks|thx|fixed|worked|solved|all good|that did it|awesome|working now)\b", q_low):
            return "resolved", None

        if re.search(r"\b(lose\s+(?:my\s+)?(?:\w+\s+(?:or|and)\s+)?(?:data|games|photos|files|apps|saves|settings|chats)|erase|wipe|delete\s+(?:my\s+)?(?:photos|files|apps|data|games|chats)|factory\s+reset|is\s+(?:it|that|this)\s+safe|safe\s+to\s+do|damage\s+my)\b", q_low):
            return "data_safety_q", step_num

        if re.search(r"\b(service\s+cent(?:er|re)|warranty|how\s+much|cost|price|repair\s+fee|support\s+number|phone\s+number|official\s+support|where\s+(?:can|should)\s+i\s+go|technician)\b", q_low):
            return "service_q", None

        if re.search(r"\b(didn['’]?t\s+work|not\s+work(?:ing)?|still\s+(?:not|broken|same|dead|black|slow|freezing|dropping|draining|stuttering|showing|lost|gone|missing|muffled)|already\s+tried|tried\s+(?:that|all|everything|it)|next\s+step|what\s+else|another\s+fix|nope|no\s+luck|nothing\s+happened)\b", q_low):
            return "didnt_work", step_num

        if re.search(r"\b(explain|what\s+does|what\s+is|what['’]?s\s+that|mean|simpler|simple\s+words|confused|don['’]?t\s+understand|how\s+do\s+i\s+do\s+step|where\s+(?:is|do\s+i\s+find)|why\s+do\s+i\s+need)\b", q_low) or step_num is not None:
            return "explain_step_q", step_num

        if re.search(r"\b(why\s+does\s+(?:this|it|my)\b.*(happen|keep|disappear|drop|stop|crash|freeze|smell|blink)|why\s+did\b.*(happen|break|cause|stop|go\s+black)|prevent|avoid|next\s+time|normal\s+for|what\s+causes?|keep\s+it\s+healthy)\b", q_low):
            return "why_happen_q", None

        return "new_query", None

    def _match_contextual_counter_question(self, q_low: str, session: ConversationSession) -> Optional[Dict[str, Any]]:
        """Returns specific, grounded answers for proactive counter-questions (especially v7.0 recent & niche tutorials)."""
        tut = session.active_tutorial or {}
        code = (tut.get("code") or "").upper()
        dev = session.device_name or "your device"

        # 1. ASUS Wi-Fi disappearing
        if re.search(r"\b(asus|tuf|tuff|rog|zenbook|vivobook|wi[\s-]?fi|wireless)\b", q_low) and re.search(r"\b(sleep|wake|disappear|vanish|device\s+manager|missing|gone)\b", q_low):
            if "device manager" in q_low or "missing" in q_low or "gone" in q_low:
                return {
                    "answer": (
                        f"If Wi-Fi completely **vanishes from Device Manager** on **{dev}**:\n\n"
                        "1. Click **View > Show hidden devices** inside Device Manager — if it appears faded out, it's in a stuck sleep/power state.\n"
                        "2. Do the **40-second EC Hard Reset** (shut down, unplug charger + all USB devices, hold Power for 40 full seconds, boot back up).\n"
                        "3. If it disappears again right after moving/bumping the laptop, the internal M.2 Wi-Fi card is likely loose or failing — **time to visit an authorized ASUS technician**."
                    ),
                    "escalate": True,
                    "handoff_reason": "Wi-Fi adapter disappearing completely from Device Manager often signals a loose or failing M.2 wireless card if the 40s EC reset doesn't keep it visible.",
                    "followups": ["Should I take it to a technician?", "Didn't work — next step", "Will network reset delete my files or games?"],
                }
            return {
                "answer": (
                    f"Great question — on many **ASUS TUF / ROG / VivoBook** laptops (especially with MediaTek MT7921 or Realtek RTL8852BE cards), "
                    "Windows Modern Standby cuts power to the PCIe Wi-Fi slot during sleep. On wake, the card fails to re-initialize cleanly, so it drops out or vanishes until a full EC power drain.\n\n"
                    "Unchecking **Allow the computer to turn off this device to save power** (Device Manager) and setting **PCIe Link State Power Management → Off** prevents most sleep dropouts permanently."
                ),
                "escalate": False,
                "followups": ["What if Wi-Fi disappears from Device Manager completely?", "Will network reset delete my files or games?", "Should I take it to a technician?"],
            }

        # 2. Acer / Laptop battery health report & plugged in 24/7
        if re.search(r"\bbattery\s*(?:health\s*)?report\b", q_low):
            return {
                "answer": (
                    "Here's how to run the built-in Windows battery health report (takes 20 seconds, deletes zero files):\n\n"
                    "1. Press **Win + X** and open **Terminal (Admin)** or **Command Prompt (Admin)**.\n"
                    "2. Type **`powercfg /batteryreport`** and press **Enter**.\n"
                    "3. It prints a file path (usually `C:\\Windows\\System32\\battery-report.html` or `C:\\Users\\YourName\\battery-report.html`). Paste that path into **Chrome/Edge** to view it.\n"
                    "4. Compare **Full Charge Capacity** vs **Design Capacity**: below **~30% of Design Capacity** (or `0 mWh`) means the battery pack is physically worn out."
                ),
                "escalate": False,
                "followups": ["What if the battery report shows 0% or missing?", "Is it safe to keep my Acer plugged in all the time?", "Should I take it to a technician?"],
            }
        if re.search(r"\b(0\s*%|missing|not\s+present|0\s*mwh)\b", q_low) and (code in ("ACER-BATT-PLUG", "BATT-STUCK-0") or "battery" in q_low or "report" in q_low):
            return {
                "answer": (
                    f"If **`powercfg /batteryreport`** shows **0 mWh**, **no battery installed**, or **< 30% Full Charge Capacity** on **{dev}** even after an EC/pinhole reset and ACPI driver reinstall, "
                    "the battery cells, protection circuit, or internal connector has likely failed.\n\n"
                    "**Don't open the bottom case or pry a glued lithium-ion pack yourself** — back up your files and let an authorized technician install a genuine replacement."
                ),
                "escalate": True,
                "handoff_reason": "Battery report showing 0 mWh, missing, or < 30% capacity indicates dead cells or a disconnected battery.",
                "followups": ["Is it safe to keep my Acer plugged in all the time?", "How do I back up my files before taking it in?", "Should I take it to a technician?"],
            }
        if re.search(r"\bplugged\s+in\s+(?:all\s+the\s+time|24/?7|constantly|forever)\b", q_low):
            return {
                "answer": (
                    "Short answer: **generally yes for short-term desk use**, because modern laptops automatically bypass a full battery and run off wall power — **with two big catches:**\n\n"
                    "- Use a **surge protector** and watch for heat; if the underside ever looks **swollen/bulged**, unplug immediately and see a technician.\n"
                    "- If the battery is dead, any quick power outage shuts the laptop off instantly and can corrupt unsaved work. Enable **80% charge limit** (Acer Care Center / MyASUS / Vantage) if the battery is still healthy."
                ),
                "escalate": False,
                "followups": ["How do I run the battery health report?", "Should I take it to a technician?", "That fixed it!"],
            }
        if re.search(r"\bfaulty\s+charger\b", q_low) or re.search(r"\bphone\s+charger\s+on\s+a?\s*mac", q_low):
            return {
                "answer": (
                    "Yes — an **under-wattage or failing charger** (like a 15W–20W phone brick plugged into a 60W–140W laptop or MacBook) can barely power the idle motherboard, leaving the battery stuck at **0–1% ('Not Charging')**.\n\n"
                    "Test with the **original high-wattage adapter** plugged straight into a wall outlet, and inspect the cable/pins for scorching or looseness."
                ),
                "escalate": False,
                "followups": ["Is it safe to keep using it plugged in?", "Should I take it to a technician?", "Didn't work — next step"],
            }

        # 3. Laptop hinge superglue warning (SAFETY!)
        if re.search(r"\bsuper\s*glue\b|\bepoxy\b.*hinge", q_low):
            return {
                "answer": (
                    "**NO — please don't use superglue on a laptop hinge!**\n\n"
                    "Thin superglue wicks directly into the **display ribbon cable, Wi-Fi antennas, and LCD glass**, turning a straightforward bracket repair into a much costlier full-lid replacement — and it usually snaps again on the very next open.\n\n"
                    "Keep the lid propped gently open on a desk, **back up your files now**, and take it to a qualified repair technician."
                ),
                "escalate": True,
                "handoff_reason": "Cracked/seized laptop hinge mount requires professional bracket repair — DIY superglue risks breaking the LCD and cables.",
                "followups": ["How do I back up my files before taking it in?", "Is it safe to keep using it open on a desk?", "Should I take it to a technician?"],
            }
        if re.search(r"\bopen\s+on\s+a\s+desk\b", q_low) and code == "LAPTOP-HINGE-CLICK":
            return {
                "answer": (
                    "**Yes, temporarily — as long as you don't close or flex the lid.** Prop the screen gently against a wall or stand, back up important files right away, and schedule a technician visit before a stressed hinge snaps the LCD panel."
                ),
                "escalate": True,
                "handoff_reason": "Temporary desk use only while arranging hinge repair.",
                "followups": ["How do I back up my files before taking it in?", "Should I take it to a technician?"],
            }

        # 4. Phone OLED Green Line Qs
        if re.search(r"\bscreenshot\b", q_low) and ("line" in q_low or code == "OLED-GREEN-LINE"):
            return {
                "answer": (
                    "A screenshot captures what the **graphics chip draws in software** — before the signal reaches the physical screen glass.\n\n"
                    "So if the **green/pink line disappears in the screenshot**, it proves your processor and software are 100% fine, and the **physical OLED display panel or flex bond has failed**. Only a display replacement fixes it."
                ),
                "escalate": True,
                "handoff_reason": "Line absent in screenshot confirms permanent OLED hardware defect.",
                "followups": ["Will a factory reset remove the green line?", "Should I take it to a service center right away?", "How do I back up my files before taking it in?"],
            }
        if re.search(r"\bfactory\s+reset\b", q_low) and ("line" in q_low or code == "OLED-GREEN-LINE"):
            return {
                "answer": (
                    "**No — don't waste time wiping your phone for a green/pink line.** Factory resetting only resets software; it cannot repair a damaged OLED trace, and you'll lose data if you haven't backed up first. Back up your photos/chats and take it to an official service center."
                ),
                "escalate": True,
                "handoff_reason": "Software reset cannot repair a physical OLED vertical line.",
                "followups": ["How do I back up my files before taking it in?", "Should I take it to a service center right away?"],
            }

        # 5. Washer bleach + vinegar (TOXIC GAS SAFETY!)
        if re.search(r"\bbleach\b.*\bvinegar\b|\bvinegar\b.*\bbleach\b", q_low):
            return {
                "answer": (
                    "**NEVER mix bleach and vinegar — EVER!**\n\n"
                    "Combining chlorine bleach with vinegar releases **toxic chlorine gas** that burns your eyes and lungs. Use **ONE cleaner at a time** on a hot empty Tub Clean cycle (either a washing-machine tub-cleaner tablet OR plain white vinegar — never together!)."
                ),
                "escalate": False,
                "followups": ["How often should I run Tub Clean?", "Why does my front-loader smell even when empty?", "That fixed it!"],
            }
        if re.search(r"\bhow\s+often\b.*\btub\s*clean\b", q_low):
            return {
                "answer": "Run **Tub Clean / Drum Clean** once every **30 washes (or once a month)** — and leave the door and detergent drawer slightly cracked open after every load so trapped water dries out." ,
                "escalate": False,
                "followups": ["Why does my front-loader smell even when empty?", "That fixed it!"],
            }
        if re.search(r"\bfront[\s-]?load\w*\s+smell\b|\bsmell\w*\s+(?:even\s+)?when\s+empty\b", q_low):
            return {
                "answer": (
                    "Cold-water washes, liquid fabric softener residue, and keeping the rubber gasket door shut tight trap damp biofilm **behind** the door seal and inside the outer drum — even when no clothes are inside. Wiping the folds, scrubbing the dispenser drawer, and running a hot Tub Clean clears it right out."
                ),
                "escalate": False,
                "followups": ["How often should I run Tub Clean?", "Can I mix bleach and vinegar in the washer?", "That fixed it!"],
            }

        # 6. Bluetooth Hands-Free Muffled
        if re.search(r"\bdiscord\b|\bzoom\b|\bteams\b", q_low) and (code == "BT-HANDSFREE-MUFFLED" or "muffled" in q_low or "bluetooth" in q_low):
            return {
                "answer": (
                    "Bluetooth doesn't have enough bandwidth to carry **full stereo output AND microphone input** at the same time. The moment Discord, Zoom, or a game asks for your Bluetooth mic, Windows drops the audio profile from **A2DP (high-quality stereo)** to **Hands-Free HFP (tinny 16 kHz mono)**.\n\n"
                    "Setting Discord/Zoom's **Input Device (Mic)** to your **laptop's built-in mic** restores crisp stereo sound immediately!"
                ),
                "escalate": False,
                "followups": ["How do I turn the Bluetooth mic back on later?", "Does this work on AirPods and Sony headphones?", "That fixed it!"],
            }
        if re.search(r"\bturn\s+(?:the\s+)?bluetooth\s+mic\s+back\s+on\b", q_low):
            return {
                "answer": "Go right back to **Win + R → `control printers` → right-click headphones → Properties → Services**, check **Hands-Free Telephony** back ON, and click Apply. Your mic returns right away!",
                "escalate": False,
                "followups": ["Does this work on AirPods and Sony headphones?", "That fixed it!"],
            }
        if re.search(r"\bairpods\b.*\bsony\b|\bwork\s+on\s+airpods\b", q_low):
            return {
                "answer": "**Yes!** This Windows Hands-Free Telephony behavior affects **all** classic Bluetooth headphones on Windows 10/11 — AirPods, Sony WH/WF series, JBL, Galaxy Buds, Bose, and Soundcore alike.",
                "escalate": False,
                "followups": ["Why does sound get muffled only when I open Discord/Zoom?", "That fixed it!"],
            }

        # 7. GPU MUX / Ultimate mode black screen
        if re.search(r"\bultimate\b.*\bblack\s+screen\b|\bmux\b.*\bblack\b", q_low):
            return {
                "answer": (
                    "When you switch to **Ultimate / dGPU-only mode**, the laptop physically routes the internal screen off the integrated GPU (Intel/AMD) straight to the dedicated GPU (NVIDIA/AMD). If the dGPU driver hangs during that handshake, the screen stays black even though Windows is running behind it.\n\n"
                    "Plugging in an external HDMI monitor or switching **Display Mode back to MSHybrid/Dynamic in BIOS (F2/Del)** reverses it safely with zero data loss."
                ),
                "escalate": False,
                "followups": ["Will I lose my games or files resetting BIOS?", "Should I take it to a technician?", "Didn't work — next step"],
            }

        # 8. USB-C / Thunderbolt PD dead
        if re.search(r"\bone\s+usb[\s-]?c\s+port\s+work\b|\bcheap\s+dock\s+fry\b", q_low):
            return {
                "answer": (
                    "Each USB-C / Thunderbolt port on a laptop often has its **own tiny Power Delivery (PD) controller** — so a static zap or cheap uncertified dock/hub can freeze (or occasionally damage) just **one** port while the other keeps working.\n\n"
                    "Try the **60-second unplugged Power Drain reset** first to reboot the frozen controller. If it smells burnt, feels hot, or stays dead after resetting, have a technician inspect it."
                ),
                "escalate": False,
                "followups": ["Should I take it to a technician?", "Didn't work — next step", "That fixed it!"],
            }

        # 9. Win 11 Update Audio / Webcam
        if re.search(r"\bwindows\s+update\s+break\s+(?:my\s+)?mic\b|\bwebcam\s+is\s+missing\s+in\s+device\s+manager\b", q_low):
            if "webcam" in q_low and "missing" in q_low:
                return {
                    "answer": (
                        "First double-check your laptop's **physical privacy slider or F-key camera kill switch** (many Lenovo/HP/ASUS models physically disconnect the webcam from USB so it vanishes from Device Manager!).\n\n"
                        "Then run a **30-second Power Drain** and check **BIOS** to verify the camera isn't disabled. If it's still absent everywhere, the internal display/camera flex cable may need technician inspection."
                    ),
                    "escalate": True,
                    "handoff_reason": "Webcam missing in Device Manager even with kill-switch off and BIOS enabled can indicate a loose internal camera flex cable.",
                    "followups": ["Should I take it to a technician?", "Didn't work — next step"],
                }
            return {
                "answer": (
                    "Major Windows 11 feature updates (like 24H2) reinstall generic audio drivers and sometimes flip **Microphone privacy** or **Audio Enhancements** back to defaults. Toggling Privacy back ON and clicking **Roll Back Driver** in Device Manager restores it without touching your files."
                ),
                "escalate": False,
                "followups": ["Will rolling back a driver delete my files?", "What if my webcam is missing in Device Manager?", "That fixed it!"],
            }

        # 10. Phone Ghost Touch Qs
        if re.search(r"\bghost\s+touch\b.*\bcharging\b|\bonly\s+while\s+charging\b", q_low):
            return {
                "answer": (
                    "Cheap or poorly grounded wall adapters leak **electrical ripple (common-mode noise)** onto the charging cable and touchscreen digitizer. Because modern screens measure tiny changes in capacitance, that noise triggers phantom taps the instant you plug in.\n\n"
                    "Unplug immediately and switch to a **certified/original brand charger** — phantom taps should disappear right away."
                ),
                "escalate": False,
                "followups": ["Could a swollen battery cause ghost touch?", "Should I take it to a technician?", "That fixed it!"],
            }
        if re.search(r"\bswollen\s+battery\b.*\bghost\b", q_low):
            return {
                "answer": (
                    "**Yes!** A swelling lithium-ion battery sits right behind the display and pushes upward against the touch layer, causing wild phantom taps or screen bowing.\n\n"
                    "Hold the phone sideways at eye level — if the glass or back panel looks slightly curved/lifted, **STOP charging and using it immediately** and take it to an authorized technician."
                ),
                "escalate": True,
                "handoff_reason": "Suspected swollen battery pressing against the touchscreen digitizer — immediate safety & technician escalation.",
                "followups": ["Should I take it to a technician?", "How do I back up my files before taking it in?"],
            }

        # 11. Android / Xiaomi Other storage
        if re.search(r"\btelegram\b.*\bwhatsapp\b|\bhyperos\b|\bclearing\s+app\s+cache\s+delete\b", q_low):
            if "cache" in q_low:
                return {
                    "answer": "**No — clearing app *Cache* never deletes chats, photos, or logins!** Only avoid pressing *Clear Storage / Clear Data*, which resets an app back to first-time login." ,
                    "escalate": False,
                    "followups": ["Why is Telegram/WhatsApp taking 20+ GB?", "Does this work on Xiaomi / Redmi HyperOS?", "That fixed it!"],
                }
            if "hyperos" in q_low:
                return {
                    "answer": "**Yes — it's especially common on Xiaomi / Redmi HyperOS!** Open the built-in **Security app → Cleaner**, plus **Gallery → Deleted items** and **Telegram/WhatsApp → Manage storage** to reclaim tens of GB safely.",
                    "escalate": False,
                    "followups": ["Will clearing app cache delete my chats or photos?", "That fixed it!"],
                }
            return {
                "answer": "Telegram and WhatsApp auto-download every video, sticker, and meme from group chats into hidden local folders that phones count as **'Other' / 'System data'**. Clearing Telegram's in-app cache (keeps messages in the cloud!) and pruning forwarded videos frees 10–30+ GB easily.",
                "escalate": False,
                "followups": ["Will clearing app cache delete my chats or photos?", "Does this work on Xiaomi / Redmi HyperOS?", "That fixed it!"],
            }

        # 12. MacBook "Battery Is Not Charging"
        if re.search(r"\bbattery\s+is\s+not\s+charging\b", q_low):
            return {
                "answer": (
                    "macOS pauses charging deliberately in three situations: (1) **Optimized Battery Charging** holding at 80% until you need it, (2) a **low-wattage / faulty charger** powering the Mac without headroom to charge, or (3) a **degraded battery** needing service.\n\n"
                    "Hold **Option → Apple menu → System Information → Power** to check **Condition** (*Normal* vs *Service Recommended*) and Cycle Count."
                ),
                "escalate": False,
                "followups": ["Is it safe to use a phone charger on a MacBook?", "Should I take it to a technician?", "Didn't work — next step"],
            }

        # 13. v7.6 Gaming contextual counter-questions
        if re.search(r"-dx11|directx\s+12|directx\s+dll", q_low):
            if "dll" in q_low:
                return {
                    "answer": "**Never download standalone DLL files from random sites** — they're often outdated, wrong architecture, or infected with malware. Always use **Microsoft's official DirectX End-User Runtime Web Installer** or **Visual C++ Redistributable (x64 + x86)**.",
                    "escalate": False,
                    "followups": ["Why do I need both x64 and x86 Visual C++ installers?", "That fixed it!"],
                }
            if "update" in q_low:
                return {
                    "answer": "Game updates rebuild shaders and DirectX 12 pipelines — if an old GPU driver or cached shader conflicts with the new patch, DX12 crashes immediately. A **clean GPU driver install** + **verifying game files** + clearing shader cache resolves it in most cases.",
                    "escalate": False,
                    "followups": ["What does `-dx11` do — will it hurt my graphics?", "Didn't work — next step"],
                }
            return {
                "answer": "**`-dx11` tells the game to use DirectX 11 instead of DirectX 12.** Visual quality looks nearly identical on most games, while often fixing DX12 crashes, stutters, and `0x887A0005` errors immediately (you just lose DX12-only features like Ray Tracing).",
                "escalate": False,
                "followups": ["Why did DirectX 12 crash right after a game update?", "That fixed it!"],
            }

        if re.search(r"x64.*x86|download\s+dll|repairing\s+visual\s+c\+\+", q_low):
            if "x64" in q_low and "x86" in q_low:
                return {
                    "answer": "Even on 64-bit Windows, **many games and launchers are 32-bit executables** (or include 32-bit installers/helpers) that specifically look for the **x86** `VCRUNTIME140.dll`. Installing **both x64 and x86** covers 100% of apps safely.",
                    "escalate": False,
                    "followups": ["Is repairing Visual C++ safe for my other apps?", "That fixed it!"],
                }
            if "repairing" in q_low:
                return {
                    "answer": "**Yes, completely safe!** Microsoft's Repair option only replaces damaged/missing runtime DLLs without deleting any apps, saves, or personal files.",
                    "escalate": False,
                    "followups": ["Why do I need both x64 and x86 Visual C++ installers?", "That fixed it!"],
                }
            return {
                "answer": "Third-party DLL download sites frequently host **outdated, mismatched, or malware-tainted** files, and dropping one DLL in `System32` still misses its companion libraries. Microsoft's official Visual C++ installer fixes the entire signed set cleanly.",
                "escalate": False,
                "followups": ["Why do I need both x64 and x86 Visual C++ installers?", "That fixed it!"],
            }

        if re.search(r"secure\s+boot|bitlocker|van\s*1067|vgc\s+stopped", q_low):
            if "bitlocker" in q_low:
                return {
                    "answer": "**Yes — always back up your BitLocker recovery key first** (sign in at `account.microsoft.com/devices/recoverykey`). Changing Secure Boot or TPM settings in BIOS can occasionally prompt for that 48-digit key on the next boot.",
                    "escalate": False,
                    "followups": ["Will turning on Secure Boot erase my Windows files?", "That fixed it!"],
                }
            if "1067" in q_low or "vgc" in q_low:
                return {
                    "answer": "Fastest fix for **VAN 1067 / `vgc` stopped**: Press **Win + R** → **`services.msc`** → find **`vgc`** → set **Startup type: Automatic** → click **Start** → reboot your PC before launching Valorant.",
                    "escalate": False,
                    "followups": ["Should I back up my BitLocker key before changing BIOS?", "Didn't work — next step"],
                }
            return {
                "answer": "**No — enabling Secure Boot (in UEFI mode) never erases your Windows files.** Just confirm your drive is already using UEFI/GPT (`msinfo32` → *BIOS Mode: UEFI*) and keep your BitLocker key handy before switching it on.",
                "escalate": False,
                "followups": ["Should I back up my BitLocker key before changing BIOS?", "What's the fastest fix for VAN 1067 / vgc stopped?"],
            }

        if re.search(r"rgb\s+software|cheat\s+engine|error\s+30005|verifying\s+game\s+files", q_low):
            if "30005" in q_low:
                return {
                    "answer": "For **Easy Anti-Cheat Error 30005 (`CreateFile failed`)**: open your game folder → `EasyAntiCheat` → delete **`EasyAntiCheat.sys`** → restart your PC → run **Verify game files** in Steam/Epic so a fresh driver installs.",
                    "escalate": False,
                    "followups": ["Will verifying game files delete my progress?", "Didn't work — next step"],
                }
            if "verify" in q_low:
                return {
                    "answer": "**No — verifying game files never deletes your saves or progress.** It only checks game program files against the official store manifest and re-downloads broken/missing chunks.",
                    "escalate": False,
                    "followups": ["Can RGB software or Cheat Engine trigger anti-cheat errors?", "That fixed it!"],
                }
            return {
                "answer": "**Yes!** Kernel anti-cheats scan loaded drivers and memory tools. Old RGB lighting drivers, AutoHotkey macros, or **Cheat Engine left open from a single-player game** can block launch or even risk a ban — always close them before launching multiplayer games.",
                "escalate": False,
                "followups": ["How do I repair Easy Anti-Cheat Error 30005 safely?", "That fixed it!"],
            }

        if re.search(r"steam\s+download\s+cache|disk\s+write\s+error.*10\s*gb|ssd\s+or\s+hard\s+drive\s+is\s+dying", q_low):
            if "cache" in q_low:
                return {
                    "answer": "**No — clearing Steam Download Cache never uninstalls your games or saves.** It only clears stuck temporary download manifests and asks you to sign back in to Steam.",
                    "escalate": False,
                    "followups": ["Why does an update say Disk Write Error with 10 GB free?", "That fixed it!"],
                }
            if "dying" in q_low:
                return {
                    "answer": "If Disk Write Error hits **multiple games**, transfers drop to 0 MB/s, or the drive vanishes, **back up important files immediately** and check SMART health (`wmic diskdrive get status` or CrystalDiskInfo). If it warns *Caution/Bad*, replace the drive via a technician.",
                    "escalate": True,
                    "handoff_reason": "Repeated Disk Write Errors across multiple games may indicate a failing SSD/HDD.",
                    "followups": ["Should I take it to a technician?", "That fixed it!"],
                }
            return {
                "answer": "Steam patches unpack compressed files **alongside** the existing game before replacing them — so a 10 GB patch often needs **20–40+ GB of free space** temporarily!",
                "escalate": False,
                "followups": ["Will clearing Steam Download Cache uninstall my games?", "Could this mean my SSD or hard drive is dying?"],
            }

        if re.search(r"fps\s+tank\s+after\s+10|nvidia/amd\s+instead\s+of\s+intel|shader\s+cache\s+delete", q_low):
            if "10 minutes" in q_low:
                return {
                    "answer": "FPS dropping **after 10–15 minutes** is classic **thermal throttling** — dusty fans or blocked bottom vents push CPU/GPU temps past 90°C, forcing them to slow down to protect the chips. Elevate the rear slightly and clean external vents safely (or book a thermal repaste if still hitting 95–100°C).",
                    "escalate": False,
                    "followups": ["How do I make sure my game uses NVIDIA/AMD instead of Intel?", "Should I take it to a technician?"],
                }
            if "shader" in q_low:
                return {
                    "answer": "**No — clearing shader cache never touches game saves.** The game simply rebuilds fresh shaders once on the next launch (expect a brief 1–3 minute load the first time).",
                    "escalate": False,
                    "followups": ["That fixed it!"],
                }
            return {
                "answer": "Open **Windows Settings → System → Display → Graphics** → browse/select your game's `.exe` → click **Options → High performance** (shows your NVIDIA/AMD GPU name) → **Save**, and keep your laptop plugged into its original charger.",
                "escalate": False,
                "followups": ["Why does my FPS tank after 10 minutes of gaming?", "That fixed it!"],
            }

        if re.search(r"difference\s+between\s+high\s+ping|flushing\s+dns\s+help\s+gaming|lag\s+on\s+wi[\s-]?fi\s+even\s+with\s+fast", q_low):
            if "difference" in q_low:
                return {
                    "answer": "**High ping** = slow round-trip time (actions feel delayed, e.g., 150 ms instead of 25 ms — usually distance/routing). **Packet loss** = data literally goes missing mid-trip (characters teleport/rubberband — usually Wi-Fi interference, bufferbloat, or ISP line noise).",
                    "escalate": False,
                    "followups": ["Why do I lag on Wi-Fi even with fast download speed?", "That fixed it!"],
                }
            if "dns" in q_low:
                return {
                    "answer": "Flushing DNS (`ipconfig /flushdns`) only clears stale server lookups (helps logins, matchmaking, or bad route entries) — it won't cut physical distance ping, though **`netsh winsock reset` + Ethernet** stabilizes packet loss.",
                    "escalate": False,
                    "followups": ["What's the difference between high ping and packet loss?", "That fixed it!"],
                }
            return {
                "answer": "Download speed (Mbps) is **pipe width**, while gaming cares about **latency & jitter** (tiny packets delivered 60–128 times per second). Shared Wi-Fi, 2.4 GHz interference, or someone uploading/backing up photos causes huge lag spikes even on 300 Mbps fiber!",
                "escalate": False,
                "followups": ["What's the difference between high ping and packet loss?", "That fixed it!"],
            }

        if re.search(r"24\s*gb\s+gpu|intel\s+13th|pagefile\s+safe", q_low):
            if "24gb" in q_low.replace(" ", "") or "intel" in q_low or "bios" in q_low:
                return {
                    "answer": "On **Intel 13th/14th Gen K-series desktop CPUs** (13700K/13900K/14700K/14900K), overly aggressive motherboard voltage limits cause silent math errors during Unreal Engine shader decompression — which UE5 misreports as **'Out of Video Memory'** even on a 24GB RTX 4090! Updating BIOS to **Intel Default Settings** microcode fixes it.",
                    "escalate": False,
                    "followups": ["Is changing Virtual Memory / Pagefile safe?", "Should I take it to a technician?"],
                }
            return {
                "answer": "**Yes — setting Pagefile to 'System managed size' on your SSD is completely safe** and prevents sudden crashes when games compile shaders or exceed physical RAM.",
                "escalate": False,
                "followups": ["Why does a 24GB GPU say Out of Video Memory?", "That fixed it!"],
            }

        if re.search(r"controller\s+showing\s+up|usb\s+cable.*controller|steam\s+input.*ds4|stick\s+drift", q_low):
            if "ds4" in q_low or "steam input" in q_low:
                return {
                    "answer": "**Use one, never both at once!** Steam Input handles PS4/PS5/Switch controllers natively inside Steam games. Running DS4Windows at the same time makes the game see **two controllers** (double menu skips and broken buttons).",
                    "escalate": False,
                    "followups": ["Can software fix heavy stick drift?", "That fixed it!"],
                }
            if "drift" in q_low:
                return {
                    "answer": "Software deadzones only hide **tiny drift (2–10%)**. Heavy drift (>15–20% stuck off-center) is physical wear on the analog potentiometer sensor — replacing the stick module with a **Hall-effect / TMR stick** via a repair shop permanently solves it.",
                    "escalate": False,
                    "followups": ["Should I take it to a technician?", "That fixed it!"],
                }
            return {
                "answer": "Many cheap micro-USB / USB-C cables included with lamps, earbuds, or power banks are **charge-only (missing data wires)**. Test a confirmed phone/controller **data cable** straight into a rear PC port and check `joy.cpl`.",
                "escalate": False,
                "followups": ["Should I use Steam Input or DS4Windows?", "Can software fix heavy stick drift?"],
            }

        if re.search(r"renaming\s+the\s+config|audio\s+on\s+a\s+black\s+screen|antivirus\s+be\s+blocking\s+the\s+game", q_low):
            if "config" in q_low:
                return {
                    "answer": "**No!** Renaming only the `Config` folder (to `Config.bak`) resets graphics/resolution settings so the game creates clean defaults — just never touch the `Saves` folder.",
                    "escalate": False,
                    "followups": ["Why do I hear game audio on a black screen?", "That fixed it!"],
                }
            if "antivirus" in q_low:
                return {
                    "answer": "**Yes — false-positive quarantines happen often after game patches.** Check **Windows Security → Virus & threat protection → Protection history** to see if the game's `.exe` or `.dll` was blocked.",
                    "escalate": False,
                    "followups": ["Will renaming the Config folder delete my game saves?", "That fixed it!"],
                }
            return {
                "answer": "Hearing audio on a black screen means **the game is running fine**, just sending an unsupported resolution or refresh rate to your monitor! Press **`Alt + Enter`** to force Windowed mode, then adjust resolution inside settings.",
                "escalate": False,
                "followups": ["Will renaming the Config folder delete my game saves?", "That fixed it!"],
            }

        # 14. v7.6 Software & OS contextual counter-questions
        if re.search(r"saved\s+passwords\s+or\s+bookmarks|err_ssl_protocol_error|tabs\s+keep\s+crashing", q_low):
            if "password" in q_low or "bookmark" in q_low:
                return {
                    "answer": "**No!** Clearing *Cached images and files* (and *Cookies* for one site) keeps your **Bookmarks and Saved Passwords intact** — just make sure *Passwords and other sign-in data* stays **unchecked**.",
                    "escalate": False,
                    "followups": ["Why does my browser say ERR_SSL_PROTOCOL_ERROR?", "That fixed it!"],
                }
            if "ssl" in q_low:
                return {
                    "answer": "`ERR_SSL_PROTOCOL_ERROR` means your browser couldn't complete an encrypted HTTPS handshake — top causes are a **wrong PC Date/Time** (breaks certificate validity!), a strict VPN/antivirus HTTPS scanner, or a captive public Wi-Fi login page.",
                    "escalate": False,
                    "followups": ["Will clearing cache delete my saved passwords or bookmarks?", "That fixed it!"],
                }
            return {
                "answer": "Each open tab runs its own isolated process — heavy web apps, video streams, and extensions quickly eat 8–16 GB RAM and trigger **`OUT_OF_MEMORY` / `Aw, Snap!`**. Enabling **Memory Saver** and disabling buggy extensions fixes most crashes.",
                "escalate": False,
                "followups": ["Will clearing cache delete my saved passwords or bookmarks?", "That fixed it!"],
            }

        if re.search(r"online\s+repair\s+delete|word\s+or\s+excel\s+in\s+safe\s+mode|unlicensed\s+product\s+after\s+i\s+paid", q_low):
            if "online repair" in q_low:
                return {
                    "answer": "**No — Quick Repair and Online Repair never delete your Word, Excel, or PowerPoint documents.** They only refresh the Office program files (you may just need to sign back in to your Microsoft account afterward).",
                    "escalate": False,
                    "followups": ["Why does Office say Unlicensed Product after I paid?", "That fixed it!"],
                }
            if "safe mode" in q_low:
                return {
                    "answer": "Press **Win + R**, type **`winword /safe`** (for Word), **`excel /safe`** (for Excel), or **`powerpnt /safe`** (for PowerPoint), and hit Enter — this temporarily skips all add-ins and extensions.",
                    "escalate": False,
                    "followups": ["Will Online Repair delete my Word or Excel documents?", "That fixed it!"],
                }
            return {
                "answer": "Office caches old tokens or sees two conflicting installs (e.g., a pre-installed trial + your paid Microsoft 365). Open **File → Account → Sign out**, restart Office, and sign back in with the exact email tied to your active subscription (also verify system Date & Time is automatic!).",
                "escalate": False,
                "followups": ["Will Online Repair delete my Word or Excel documents?", "That fixed it!"],
            }

        if re.search(r"dism\s+and\s+sfc|update\s+is\s+stuck|softwaredistribution", q_low):
            if "dism" in q_low or "sfc" in q_low:
                return {
                    "answer": "**`DISM /RestoreHealth`** repairs Windows' master component store using clean files from Microsoft Update. Then **`sfc /scannow`** scans your active system files against that clean store and automatically replaces corrupted ones — zero personal files touched!",
                    "escalate": False,
                    "followups": ["Will resetting SoftwareDistribution delete my files?", "That fixed it!"],
                }
            if "softwaredistribution" in q_low:
                return {
                    "answer": "**No!** `C:\\Windows\\SoftwareDistribution` only holds temporary downloaded Windows Update installers. Renaming it forces Windows to fetch clean update packages from scratch.",
                    "escalate": False,
                    "followups": ["What do DISM and SFC actually do?", "That fixed it!"],
                }
            return {
                "answer": "Avoid hard-shutting down during *'Working on updates'* unless the spinner/percentage is completely frozen for **3+ hours**. If you must force-restart, Windows normally auto-rolls back the failed update safely.",
                "escalate": False,
                "followups": ["What do DISM and SFC actually do?", "Will resetting SoftwareDistribution delete my files?"],
            }

        if re.search(r"sample\s+rate.*windows|audio\s+crackle\s+only|restart\s+the\s+windows\s+audio\s+service", q_low):
            if "sample rate" in q_low:
                return {
                    "answer": "Start with **`24-bit, 48000 Hz (Studio Quality)`** (or `16-bit, 48000 Hz` for older headsets) — 48 kHz matches almost all games, YouTube, Discord, and movies natively without resampling distortion.",
                    "escalate": False,
                    "followups": ["How do I restart the Windows Audio service?", "That fixed it!"],
                }
            if "restart" in q_low:
                return {
                    "answer": "Press **Win + R** → type **`services.msc`** → locate **Windows Audio** → right-click → **Restart** (also restart *Windows Audio Endpoint Builder* right next to it).",
                    "escalate": False,
                    "followups": ["What sample rate should I choose for Windows audio?", "That fixed it!"],
                }
            return {
                "answer": "Crackling under heavy CPU/GPU load is usually **DPC latency** (a GPU/network/RGB driver hogging CPU interrupts briefly) or aggressive power-saving CPU clocks. Updating GPU + chipset drivers and disabling Audio Enhancements fixes most cases.",
                "escalate": False,
                "followups": ["What sample rate should I choose for Windows audio?", "How do I restart the Windows Audio service?"],
            }

        if re.search(r"device\s+descriptor\s+request|format\s+my\s+usb|front\s+pc\s+usb\s+ports", q_low):
            if "format" in q_low:
                return {
                    "answer": "**No — do NOT click Format if the drive has files you care about!** Formatting wipes the partition table. Try a rear port, another PC, or a **data recovery tool/technician** first if the drive holds important photos or documents.",
                    "escalate": True,
                    "handoff_reason": "USB/external drive prompting to format with important data requires safe recovery before formatting.",
                    "followups": ["Should I take it to a technician?", "That fixed it!"],
                }
            if "front" in q_low:
                return {
                    "answer": "Front-panel USB ports connect through longer unshielded case wires and share limited power — high-draw drives and hubs lose voltage or drop handshake signals there, whereas **rear motherboard ports** wire straight to the board.",
                    "escalate": False,
                    "followups": ["Why does Windows say Device Descriptor Request Failed?", "That fixed it!"],
                }
            return {
                "answer": "It means the USB port sensed **power** when you plugged in, asked the device *\"Who are you?\"* (its descriptor), and got garbage or silence back — caused by a dying cable, weak hub power, static charge, or stuck USB controller.",
                "escalate": False,
                "followups": ["Why do front PC USB ports fail more often than rear ports?", "That fixed it!"],
            }

        if re.search(r"disabling\s+sysmain|100%\s+disk\s+on\s+a\s+hard\s+drive|hdd\s+to\s+ssd", q_low):
            if "sysmain" in q_low:
                return {
                    "answer": "**Yes — disabling `SysMain` (Superfetch) is safe!** On older HDDs it often pegs disk usage at 100% by preloading apps into RAM, while SSDs are fast enough that you barely notice it off.",
                    "escalate": False,
                    "followups": ["Should I upgrade from HDD to SSD?", "That fixed it!"],
                }
            if "upgrade" in q_low:
                return {
                    "answer": "**Yes — moving Windows from a mechanical HDD to an SSD is the single biggest speed upgrade possible** (boot drops from ~90s to ~12s, and 100% disk freezes disappear!). Back up first or have a shop clone your OS safely.",
                    "escalate": False,
                    "followups": ["Is disabling SysMain safe on Windows 10/11?", "That fixed it!"],
                }
            return {
                "answer": "Mechanical HDDs handle only ~100 random reads/writes per second — modern Windows 10/11 updates, Defender, and indexing easily saturate that to **100%**, making the whole PC feel frozen even when CPU is idle.",
                "escalate": False,
                "followups": ["Is disabling SysMain safe on Windows 10/11?", "Should I upgrade from HDD to SSD?"],
            }

        if re.search(r"frees\s+a\s+stuck\s+port|pid\s+4|eacces\s+permission", q_low):
            if "pid 4" in q_low:
                return {
                    "answer": "**PID 4 (`System`) is the Windows kernel itself** — you can't (and shouldn't!) kill it. Run your app on a different free port (like `3001`, `5174`, or `8081`) or disable the IIS/HTTP service holding port `80`/`443`.",
                    "escalate": False,
                    "followups": ["What command frees a stuck port on Windows vs Mac?", "That fixed it!"],
                }
            if "eacces" in q_low:
                return {
                    "answer": "For **`EACCES` / permission denied**: close any app locking the file, move your project out of protected folders (`Program Files` / `System32` / OneDrive sync folders) into a plain user folder, and only run Admin terminal when installing system-wide tools.",
                    "escalate": False,
                    "followups": ["What command frees a stuck port on Windows vs Mac?", "That fixed it!"],
                }
            return {
                "answer": "- **Windows (Admin CMD):** `netstat -ano | findstr :8000` → then `taskkill /PID <PID> /F`\n- **macOS / Linux:** `lsof -i :8000` → then `kill -9 <PID>`\n*(Swap `8000` with whichever port is stuck!)*",
                "escalate": False,
                "followups": ["Why shouldn't I kill PID 4 on Windows?", "How do I fix EACCES permission denied safely?"],
            }

        if re.search(r"webcam\s+black\s+only\s+in\s+zoom|physical\s+camera\s+privacy\s+switch|camera\s+is\s+missing\s+from\s+device\s+manager", q_low):
            if "missing" in q_low:
                return {
                    "answer": "If the camera disappeared from **Device Manager** too, try the laptop's **physical switch / `Fn` camera key** and a **30-second power drain (EC reset)**, plus *View → Show hidden devices*. If still gone, the internal lid webcam ribbon may be loose — consult a technician.",
                    "escalate": True,
                    "handoff_reason": "Webcam missing completely from Device Manager after EC reset suggests a loose internal cable or failed camera module.",
                    "followups": ["Should I take it to a technician?", "That fixed it!"],
                }
            if "physical" in q_low or "switch" in q_low:
                return {
                    "answer": "Check three spots: (1) a tiny **sliding plastic tab** right over the camera lens at top center of the screen, (2) a **kill switch on the right/left side edge** (HP/Lenovo), or (3) a keyboard icon key (`F8`, `Fn+F6`, or `Fn+F10` with a crossed-out camera).",
                    "escalate": False,
                    "followups": ["Why is my webcam black only in Zoom/Teams?", "That fixed it!"],
                }
            return {
                "answer": "Only **one app can access a webcam at a time** on Windows/macOS, and OS privacy settings control apps individually. Close OBS/Discord/Camera/browser tabs holding it, and check **Privacy & Security → Camera** permissions.",
                "escalate": False,
                "followups": ["Where is the laptop physical camera privacy switch?", "What if my camera is missing from Device Manager?"],
            }

        return None

    def _make_technician_handoff(
        self,
        session: ConversationSession,
        reason: str,
        urgency: str = "normal",
        device_override: Optional[str] = None,
        title_override: Optional[str] = None,
        code_override: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Builds a structured, honest Technician Escalation / Handoff card with zero invented prices or phone numbers."""
        dev = device_override or session.device_name or "Your device"
        issue_title = title_override or session.active_title or "Device issue"
        tut = session.active_tutorial or {}
        code = code_override or tut.get("code") or ""
        issue_label = f"{issue_title} ({code})" if code and code not in issue_title else issue_title
        tried_count = len(session.shown_step_indices) if session.shown_step_indices else max(session.failed_attempts, session.step_cursor if session.step_cursor > 0 else 0)
        brands = [b["name"] for b in BRAND_PROFILES if b["id"] in session.brand_ids]
        brand_hint = brands[0] if brands else "official manufacturer"
        if session.is_software_symptom or urgency == "soft":
            summary_lines = [
                f"Device: {dev}",
                f"Issue: {issue_label}",
                f"Details: {reason}",
                f"Basic steps tried: {tried_count} safe software step(s)" if tried_count else "Basic steps tried: Initial software checks complete",
                "Request: Advanced software / game performance troubleshooting or official app support.",
            ]
            return {
                "recommended": True,
                "urgency": "soft",
                "title": "Still lagging? Advanced software / support options",
                "badge_label": "Software / Support Options",
                "reason": reason,
                "device": dev,
                "issue": issue_label,
                "steps_tried": tried_count,
                "what_to_tell_tech": f"Check official {brand_hint} OS updates, game patch notes, or player support forums with this summary.",
                "copy_summary": "\n".join(summary_lines),
            }
        summary_lines = [
            f"Device: {dev}",
            f"Issue: {issue_label}",
            f"Why escalating: {reason}",
            f"Basic steps tried: {tried_count} safe troubleshooting step(s)" if tried_count else "Basic steps tried: Initial safety triage complete",
            "Request: Hardware diagnosis / repair quote (no DIY disassembly attempted).",
        ]
        return {
            "recommended": True,
            "urgency": urgency,
            "title": "Take This Device to a Technician" if urgency == "high" else "When to Visit a Technician",
            "reason": reason,
            "device": dev,
            "issue": issue_label,
            "steps_tried": tried_count,
            "what_to_tell_tech": f"Visit an authorized {brand_hint} service center (check their official regional site — Celeronova never invents prices or phone numbers) and share this summary.",
            "copy_summary": "\n".join(summary_lines),
        }

    def _explain_step_plainly(self, step_text: str, step_idx: int, title: str) -> str:
        low = step_text.lower()
        if "win + ctrl + shift + b" in low:
            extra = "That Windows shortcut gently reloads just your graphics driver (NVIDIA/AMD/Intel) — your open apps, games, and files stay untouched."
        elif "power drain" in low or "20–30 seconds" in low or "40 seconds" in low or "40 full seconds" in low or "ec reset" in low:
            extra = "Unplugging everything and holding Power releases trapped static/EC charge inside the laptop motherboard. It's completely safe and deletes zero files."
        elif "batteryreport" in low:
            extra = "Windows generates a safe read-only HTML report comparing your battery's original Design Capacity to what it can still hold today."
        elif "sfc /scannow" in low:
            extra = "Windows System File Checker scans built-in OS files and automatically replaces corrupted ones — personal files and installed apps stay untouched."
        elif "clean install" in low or "adrenalin" in low or "game ready" in low:
            extra = "A clean driver install removes leftover old GPU settings that often cause stuttering, driver timeouts, or black screens after Windows updates."
        elif "filter" in low and ("drain" in low or "debris" in low or "washer" in low):
            extra = "Coins, lint, or hairpins often jam the small bottom-front pump filter, stopping water from draining out. Always unplug first and lay down a towel!"
        elif "force restart" in low or "7–10 seconds" in low or "10 seconds" in low:
            extra = "A force restart only cuts power briefly to clear frozen software. Your photos, contacts, and apps are completely safe."
        elif "clear cache" in low:
            extra = "Clearing cache deletes temporary scratch files only — never your photos, logins, or saved chats."
        elif "reset wi-fi" in low or "network reset" in low or "winsock" in low:
            extra = "A network reset refreshes the wireless driver and clears stuck network profiles. You'll re-enter Wi-Fi passwords afterward, but photos/apps stay safe."
        elif "toothpick" in low or "lint" in low:
            extra = "Pocket lint packs tightly inside charging ports so cables won't click in. Use a dry wooden toothpick gently — never metal pins."
        elif "safe mode" in low:
            extra = "Safe mode boots with only built-in system apps running. If the problem stops there, a recently installed app/driver caused it."
        elif "task manager" in low or "activity monitor" in low:
            extra = "It shows which app is hogging CPU, GPU, RAM, or Disk so you can close the culprit and cool/speed up the machine right away."
        elif "armoury crate" in low or "awcc" in low or "msi center" in low or "vantage" in low or "nitrosense" in low:
            extra = "That's the laptop's official performance & fan control app — switching out of Turbo/Extreme on battery or updating BIOS stops erratic fan noise and battery drain."
        else:
            extra = f"This step comes from **{title}** and is a safe, reversible check — take it one step at a time."
        return f"Happy to break down **Step {step_idx + 1}** simply:\n\n> *{step_text}*\n\n{extra}"

    def _call_live_gemini(
        self,
        query: str,
        device_label: str,
        brands: List[Dict[str, Any]],
        err_code: Optional[Dict[str, str]],
        rag_guide: Optional[Dict[str, Any]],
        history: List[Dict[str, str]],
        intent: str,
        image_b64: Optional[str] = None,
        image_mime: Optional[str] = None,
        target_language_name: Optional[str] = None,
    ) -> Optional[str]:
        """Calls Gemini 2.0 Flash (text + optional Vision) automatically whenever GEMINI_API_KEY is set."""
        if not self.live_llm_ready:
            return None
        api_key = os.getenv("GEMINI_API_KEY")
        try:
            import urllib.request

            brand_str = ", ".join(f"{b['name']} ({b['os_note']})" for b in brands) if brands else "General consumer device"
            brand_tips = "\n".join(f"- [{b['name']}] {t}" for b in brands for t in b["tips"][:2])
            err_block = (
                f"\nDETECTED ERROR TUTORIAL: {err_code['code']} — {err_code['title']}\n"
                f"Meaning: {err_code['what_it_means']}\nTools: {err_code.get('tools_needed', 'None')} | Time: {err_code.get('estimated_time', '5–10 min')} | Data risk: {err_code.get('data_risk', 'None')}\n"
                f"Steps:\n" + "\n".join(f"{i+1}. {s}" for i, s in enumerate(err_code["steps"]))
                + f"\nVerify fix: {err_code.get('verify_fix', '')}\nWhen to stop: {err_code.get('when_to_stop', '')}\n"
            ) if err_code else ""
            rag_block = ""
            if rag_guide:
                rag_block = (
                    f"\nRETRIEVED GUIDE [{rag_guide['doc_id']}] {rag_guide['title']} ({rag_guide['section']}, p.{rag_guide['page']}):\n"
                    f"{rag_guide['excerpt']}\nSteps:\n" + "\n".join(f"{i+1}. {s}" for i, s in enumerate(rag_guide["steps"]))
                )
            recent = "\n".join(f"{m['role'].upper()}: {m['text']}" for m in history[-8:])
            lang_rule = (
                f"IMPORTANT: Respond completely in {target_language_name}, keeping technical commands and error codes intact.\n"
                if target_language_name and target_language_name.lower() != "english"
                else ""
            )

            prompt = (
                "You are Celeronova, an expert, friendly, Gemini-style AI troubleshooting assistant for ANY device on earth. "
                "Whether the user knows the error code or describes the issue in plain everyday language (or attaches a photo/screenshot), "
                "give a practical step-by-step fix tutorial with tools, time, data risk, clear numbered steps, how to verify, and when to stop.\n"
                f"{lang_rule}"
                "Never give hazardous DIY instructions (no prying sealed batteries, internal wiring, gas/refrigerant, high-voltage TV repairs, rice/hair dryers for spills). "
                "Never invent support phone numbers, exact prices, or warranty terms. End with ONE short follow-up question.\n\n"
                f"Device / context: {device_label}\nDetected brands/chips/OS: {brand_str}\nTurn intent: {intent}\n"
                f"{brand_tips}\n{err_block}{rag_block}\n\nRECENT CHAT:\n{recent}\n\nUSER: {query}"
            )
            parts: List[Dict[str, Any]] = [{"text": prompt}]
            if image_b64 and image_mime:
                parts.append({"inline_data": {"mime_type": image_mime, "data": image_b64}})
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={api_key}"
            body = json.dumps({"contents": [{"parts": parts}]}).encode("utf-8")
            req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"}, method="POST")
            with urllib.request.urlopen(req, timeout=16) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            return data["candidates"][0]["content"]["parts"][0]["text"]
        except Exception:
            return None

    def _score_doc(self, idx: int, query_raw: str, expanded_tokens: List[str]) -> Dict[str, float]:
        g = self.guides[idx]
        tf = self.doc_tf[idx]
        dl = self.doc_lens[idx]

        k1, b = 1.5, 0.75
        bm25 = 0.0
        for t in expanded_tokens:
            f = tf.get(t, 0)
            if f > 0:
                idf = self.bm25_idf.get(t, 0.5)
                bm25 += idf * (f * (k1 + 1)) / (f + k1 * (1 - b + b * (dl / self.avg_dl)))
        bm25_norm = min(bm25 / 13.0, 1.0)

        q_tf = Counter(expanded_tokens)
        q_vec = {t: (1 + math.log(c)) * self.idf[t] for t, c in q_tf.items() if t in self.idf}
        q_norm = math.sqrt(sum(v * v for v in q_vec.values())) or 1.0
        dot = sum(q_vec[t] * self.doc_tfidf_vecs[idx].get(t, 0.0) for t in q_vec)
        cosine = dot / (q_norm * self.doc_tfidf_norms[idx])

        norm_q = normalize_typos(query_raw)
        exact_sym_hits = sum(1 for s in g.get("symptoms", []) if s in norm_q)
        symptom_hits = sum(
            1 for s in g.get("symptoms", [])
            if s.split()[0] in norm_q and any(w in norm_q for w in s.split() if len(w) > 3)
        )
        kw_set = set(k.lower() for k in g.get("keywords", []))
        kw_hits = sum(1 for t in set(expanded_tokens) if t in kw_set)
        boost = min(0.35, exact_sym_hits * 0.16 + symptom_hits * 0.04 + kw_hits * 0.035)

        score = round(min(1.0, 0.42 * bm25_norm + 0.36 * cosine + boost), 3)
        return {"score": score, "bm25": round(bm25_norm, 3), "cosine": round(cosine, 3), "boost": round(boost, 3)}

    def retrieve(
        self,
        query: str,
        model_id: Optional[str],
        category_id: Optional[str],
        top_k: int = 3,
    ) -> Tuple[List[Dict[str, Any]], List[str], List[str], str]:
        base_tokens = tokenize(query)
        expanded, added = expand_tokens(base_tokens)

        def score_pool(predicate) -> List[Dict[str, Any]]:
            items = []
            for idx, g in enumerate(self.guides):
                if g["model"] == "all":
                    continue
                if not predicate(g):
                    continue
                scores = self._score_doc(idx, query, expanded)
                items.append({
                    "doc_id": g["doc_id"],
                    "title": g["title"],
                    "model": g["model"],
                    "category_id": g["category_id"],
                    "category": g["category"],
                    "section": g["section"],
                    "page": g["page"],
                    "risk_level": g["risk_level"],
                    "excerpt": g["excerpt"],
                    "steps": g["steps"],
                    "tip": g.get("tip", ""),
                    **scores,
                })
            items.sort(key=lambda x: x["score"], reverse=True)
            return items

        if model_id and model_id != "custom-any" and model_id in self.model_by_id and not self.model_by_id[model_id].get("is_general"):
            exact_hits = score_pool(lambda g: g["model"] == model_id)
            if exact_hits and exact_hits[0]["score"] >= CONFIDENCE_THRESHOLD:
                return exact_hits[:top_k], base_tokens, added, "exact_model"
            if category_id and category_id in self.category_by_id:
                gen_id = self.category_by_id[category_id]["general_model"]
                gen_hits = score_pool(lambda g: g["model"] == gen_id)
                if gen_hits and gen_hits[0]["score"] >= CONFIDENCE_THRESHOLD:
                    return gen_hits[:top_k], base_tokens, added, "category_general"
            return exact_hits[:top_k], base_tokens, added, "exact_model"

        if category_id and category_id in self.category_by_id:
            gen_id = self.category_by_id[category_id]["general_model"]
            gen_hits = score_pool(lambda g: g["model"] == gen_id)
            return gen_hits[:top_k], base_tokens, added, "category_general"

        all_hits = score_pool(lambda g: True)
        return all_hits[:top_k], base_tokens, added, "universal_rag"

    def _is_clearly_off_topic(self, query: str) -> bool:
        norm = normalize_typos(query)
        off_topic_patterns = r"\b(recipe|pancake|biryani|pizza|world\s+cup|cricket\s+score|football\s+match|stock\s+price|weather\s+in|netflix\s+billing|cancel\s+my\s+netflix|write\s+a\s+poem|tell\s+me\s+a\s+joke|movie\s+recommendation|capital\s+of)\b"
        return bool(re.search(off_topic_patterns, norm))

    def _handle_followup(
        self,
        intent: str,
        step_num: Optional[int],
        query: str,
        session: ConversationSession,
        err_code: Optional[Dict[str, str]],
        t0: float,
    ) -> Dict[str, Any]:
        doc = self.guide_by_id.get(session.active_doc_id) if session.active_doc_id else None
        steps = session.active_steps or (doc.get("steps", []) if doc else [])
        title = session.active_title or (doc["title"] if doc else "Troubleshooting Guide")
        dev_name = session.device_name or "your device"
        brands = [b for b in BRAND_PROFILES if b["id"] in session.brand_ids]
        scope = session.active_grounding_scope or "brand_rag"

        cite = [{
            "doc_id": doc["doc_id"],
            "title": doc["title"],
            "section": doc["section"],
            "page": doc["page"],
            "risk_level": doc["risk_level"],
            "score": 1.0,
            "excerpt": doc["excerpt"],
        }] if doc else []

        def finish(
            status: str,
            intro: str,
            out_steps: List[str],
            followups: List[str],
            tip: str = "",
            escalate: bool = False,
            esc_note: Optional[str] = None,
            technician_handoff: Optional[Dict[str, Any]] = None,
        ) -> Dict[str, Any]:
            llm = self._call_live_gemini(query, dev_name, brands, err_code, doc, session.history, intent)
            latency_ms = round((time.perf_counter() - t0) * 1000, 2)
            return {
                "session_id": session.session_id,
                "status": status,
                "mode": f"followup_{intent}",
                "intent": intent,
                "grounding_scope": scope,
                "engine_mode": "live_gemini_rag" if llm else "offline_hybrid_rag",
                "model_id": session.model_id,
                "category_id": session.category_id,
                "device_name": dev_name,
                "detected_brands": [b["name"] for b in brands],
                "answer_intro": llm if llm else intro,
                "steps": [] if llm else out_steps,
                "tip": tip,
                "citations": cite,
                "suggested_followups": followups,
                "escalate": escalate,
                "escalation_note": esc_note,
                "technician_handoff": technician_handoff,
                "trace": {
                    "latency_ms": latency_ms,
                    "safety_check": "ESCALATE — technician handoff recommended" if technician_handoff else "PASS — low-risk follow-up",
                    "grounding_scope": scope,
                    "intent": intent,
                    "turn": session.turns,
                    "detected_brands": [b["name"] for b in brands],
                    "model_source": "remembered_from_session",
                    "model_filter": f"{dev_name} [{session.category_id}]",
                    "base_tokens": tokenize(query),
                    "expanded_tokens": [],
                    "confidence": 1.0,
                    "threshold": CONFIDENCE_THRESHOLD,
                    "generator": "Gemini 2.0 Flash (Live Multi-Turn)" if llm else "Conversational RAG Follow-Up (Offline)",
                    "session": session.to_summary(),
                    "retrieved": [{
                        "doc_id": doc["doc_id"],
                        "title": doc["title"],
                        "section": doc["section"],
                        "page": doc["page"],
                        "score": 1.0, "bm25": 1.0, "cosine": 1.0, "boost": 0.0,
                    }] if doc else [],
                },
            }

        if intent == "contextual_q":
            ctx = self._match_contextual_counter_question(normalize_typos(query).strip(), session)
            if ctx:
                handoff = None
                if ctx.get("escalate"):
                    handoff = self._make_technician_handoff(
                        session,
                        reason=ctx.get("handoff_reason", f"Symptom on {dev_name} points to hardware service."),
                        urgency="high",
                    )
                return finish(
                    "escalate" if ctx.get("escalate") else "answered",
                    ctx["answer"],
                    [],
                    ctx.get("followups", ["Didn't work — next step", "Should I take it to a technician?", "That fixed it!"]),
                    escalate=bool(ctx.get("escalate")),
                    esc_note=ctx.get("handoff_reason") if ctx.get("escalate") else None,
                    technician_handoff=handoff,
                )

        if intent == "technician_when_q":
            tut = session.active_tutorial or {}
            sev = (tut.get("severity") or "caution").lower()
            when_stop = tut.get("when_to_stop") or "If safe external checks don't resolve it, or if you notice swelling, heat, burning smell, or physical damage."
            if session.is_software_symptom:
                reason = (
                    f"You've tried {session.failed_attempts} software check(s) on {dev_name} for {title}."
                    if session.failed_attempts >= 2 else
                    "This appears to be a software or game performance issue — try advanced software settings, OS/game updates, or official player support before hardware service."
                )
                handoff = self._make_technician_handoff(session, reason=reason, urgency="soft")
                return finish(
                    "answered",
                    f"Since this is a software/gaming performance issue on **{dev_name}**, hardware service usually isn't needed. {reason}",
                    [],
                    ["Didn't work — next step", "How can I prevent this next time?", "That fixed it!"],
                    escalate=False,
                    technician_handoff=handoff,
                )
            high_urg = (sev == "escalate") or (session.failed_attempts >= 2)
            reason = (
                f"You've already tried {session.failed_attempts} safe step(s) without fixing {title}."
                if session.failed_attempts >= 2 else (
                    f"{title} is typically a hardware/safety fault that software fixes cannot repair."
                    if sev == "escalate" else when_stop
                )
            )
            handoff = self._make_technician_handoff(session, reason=reason, urgency="high" if high_urg else "normal")
            verdict = (
                f"**Yes — it's time to take {dev_name} to an authorized technician.** {reason}"
                if high_urg else
                f"You can safely try the non-invasive steps first — **switch to a technician if:** {when_stop}"
            )
            return finish(
                "escalate" if high_urg else "caution",
                verdict,
                [],
                ["How do I back up my files before taking it in?", "How much does repair cost?"] if high_urg else ["Didn't work — next step", "How do I back up my files before taking it in?", "That fixed it!"],
                escalate=True,
                esc_note="Celeronova never fabricates prices, warranty promises, or phone numbers.",
                technician_handoff=handoff,
            )

        if intent == "backup_q":
            cat = session.category_id or ""
            if cat == "appliance":
                b_steps = ["Appliances don't store personal files — just take a quick photo of the **model/serial sticker** inside the door rim and the exact error code displayed."]
            elif cat in ("phone", "tablet"):
                b_steps = [
                    "Connect to Wi-Fi and charger (if safe to charge) — if the battery looks **swollen**, back up quickly and unplug immediately.",
                    "**Android:** Settings > Google > **Backup** > *Back up now* (plus WhatsApp > Settings > Chats > Chat backup).",
                    "**iPhone / iPad:** Settings > [Your Name] > **iCloud > iCloud Backup** > *Back Up Now* (or plug into Mac/PC).",
                ]
            else:
                b_steps = [
                    "Plug in an external USB drive/SSD or open **OneDrive / Google Drive / iCloud Drive**.",
                    "Copy **Desktop, Documents, Pictures, and browser bookmarks** (skip reinstalling games — cloud saves restore automatically on Steam/Epic).",
                    "If the screen is broken/flickering, plug in an **external HDMI monitor/TV** just long enough to copy files safely.",
                ]
            return finish(
                "answered",
                f"Smart move backing up **{dev_name}** before a repair or deep reset! Here's the quickest safe way:",
                b_steps,
                ["Should I take it to a technician?", "Will I lose my data?", "That fixed it!"],
            )

        if intent == "risk_if_ignore_q":
            tut = session.active_tutorial or {}
            sev = (tut.get("severity") or "caution").lower()
            when_stop = tut.get("when_to_stop") or ""
            if sev == "escalate":
                handoff = self._make_technician_handoff(session, reason=f"{title} can worsen quickly if ignored.", urgency="high")
                return finish(
                    "escalate",
                    f"**Please don't ignore this on {dev_name}.** Continuing to force or use a device with **{title}** can cause permanent damage, data loss, or safety hazards. {when_stop}",
                    [],
                    ["How do I back up my files before taking it in?", "Should I take it to a technician?"],
                    escalate=True,
                    esc_note=when_stop or "Stop active use and arrange professional service.",
                    technician_handoff=handoff,
                )
            return finish(
                "answered",
                f"It's usually safe to finish saving your work, but don't leave **{title}** unresolved long-term. {when_stop}",
                [],
                ["Should I take it to a technician?", "Didn't work — next step", "That fixed it!"],
            )

        if intent == "resolved":
            return finish("answered", f"Awesome — glad **{dev_name}** is working smoothly again! Ask anytime about another phone, laptop, GPU, or appliance.", [], ["How can I prevent this next time?"])

        if intent == "data_safety_q":
            mentions_reset = any("reset" in s.lower() for s in steps)
            extra = (
                "A Wi-Fi/network reset only clears saved Wi-Fi passwords and Bluetooth pairings — **never photos, files, apps, or games**."
                if mentions_reset else
                "All of these checks (restarts, power drains, driver reloads, cache clears, filter cleaning) are **non-destructive — your photos, files, and games stay safe**."
            )
            return finish(
                "answered",
                f"Good question — **no, you won't lose your data.** {extra}\n\nReady to try **Step {min(session.step_cursor + 1, max(len(steps), 1))}**, or did something else pop up?",
                [],
                [f"Explain step {min(session.step_cursor + 1, max(len(steps), 1))} simply", "Didn't work — next step", "That fixed it!"],
            )

        if intent == "service_q":
            if session.is_software_symptom:
                handoff = self._make_technician_handoff(
                    session,
                    reason=f"User asked about support options for {title}.",
                    urgency="soft",
                )
                return finish(
                    "answered",
                    f"For software or game lag on **{dev_name}**, check official OS/app updates, patch notes, and player support forums before paying for hardware service.",
                    [],
                    ["Didn't work — next step", "How can I prevent this next time?", "That fixed it!"],
                    escalate=False,
                    technician_handoff=handoff,
                )
            handoff = self._make_technician_handoff(
                session,
                reason=f"User asked about repair/service options for {title}.",
                urgency="high" if session.failed_attempts >= 2 else "normal",
            )
            return finish(
                "not_found",
                f"I don't invent repair prices, warranty promises, or support phone numbers for **{dev_name}**. Here's what to do safely:",
                [
                    f"Visit the official {brands[0]['name'] if brands else 'manufacturer'} support website for your region to verify warranty & authorized service centers.",
                    f"Back up data if {dev_name} still turns on safely, and share the exact symptom / error code summary below with the technician.",
                ],
                ["How do I back up my files before taking it in?", "Will I lose my data?", "Didn't work — next step"],
                escalate=True,
                esc_note="Celeronova never fabricates prices, warranty terms, or phone numbers.",
                technician_handoff=handoff,
            )

        if intent == "explain_step_q" and steps:
            idx = (step_num - 1) if (step_num and 1 <= step_num <= len(steps)) else min(session.step_cursor, len(steps) - 1)
            session.step_cursor = idx
            return finish(
                "answered",
                f"{self._explain_step_plainly(steps[idx], idx, title)}\n\nMake sense — want to try it or jump to the next check?",
                [],
                ["Didn't work — next step", "Will I lose my data?", "That fixed it!"],
            )

        if intent == "tools_q":
            tut = session.active_tutorial
            tools = tut.get("tools_needed", "None needed — just hands and normal menus/buttons") if tut else "None needed (or just a dry cloth / charger)"
            return finish("answered", f"For **{title}**, here's what you'll need:\n\n- **Tools:** {tools}", [], ["How long will this take?", "How do I know it's fixed?", "Didn't work — next step"])

        if intent == "time_q":
            tut = session.active_tutorial
            est = tut.get("estimated_time", "5–10 minutes") if tut else "5–10 minutes"
            return finish("answered", f"This tutorial for **{title}** usually takes about **{est}**.", [], ["What tools do I need?", "Explain step 1 simply", "Didn't work — next step"])

        if intent == "verify_q":
            tut = session.active_tutorial
            ver = tut.get("verify_fix", "Test the device normally for a few minutes and confirm the symptom/error code does not return.") if tut else "Test the device normally and confirm the error doesn't return."
            return finish("answered", f"**How to confirm it's fixed:** {ver}", [], ["That fixed it!", "Didn't work — next step"])

        if intent in ("why_happen_q", "prevention_q"):
            tut = session.active_tutorial or {}
            meaning = tut.get("what_it_means") or ""
            tip = doc.get("tip", "") if doc else ""
            if session.category_id in ("washer", "appliance"):
                prev_body = f"To help prevent repeat issues on **{dev_name}**, inspect external hoses and seals periodically, clean removable lint/air filters while unplugged, avoid overloading, and keep vents clear."
            elif session.is_software_symptom:
                prev_body = f"To prevent repeat lag or crashes on **{dev_name}**, keep your OS and app/game updated, maintain 15–20 GB free storage, close heavy background apps, and avoid playing while fast-charging inside thick cases."
            else:
                prev_body = f"Keeping firmware/drivers updated, vents and ports clear of dust, and at least 10–15% storage free prevents most repeat glitches on **{dev_name}**."
            body = (
                f"**Why this happens:** {meaning}\n\n{prev_body}"
                if meaning else prev_body
            )
            return finish(
                "answered",
                body,
                [],
                ["Should I take it to a technician?", "Didn't work — next step", "That fixed it!"],
                tip=tip,
            )

        # didnt_work — track shown_step_indices so clicking "Didn't work — next step" NEVER repeats a step!
        session.failed_attempts += 1
        seen_set = set(session.shown_step_indices)
        if step_num is not None and 1 <= step_num <= len(steps):
            start_idx = step_num - 1
            pick_indices = [i for i in range(start_idx, len(steps)) if i not in seen_set][:2]
        else:
            pick_indices = [i for i in range(len(steps)) if i not in seen_set][:2]

        if pick_indices:
            session.shown_step_indices.extend(pick_indices)
            session.step_cursor = pick_indices[-1]
            out_chunk = [steps[i] for i in pick_indices]
            handoff = None
            escalate_flag = False
            esc_note = None
            intro_msg = f"Got it — let's move past what you already tried on **{dev_name}** and focus on the next check from **{title}**:"
            out_status = "answered"
            if session.failed_attempts >= 2:
                tried_count = len(session.shown_step_indices) if session.shown_step_indices else session.failed_attempts
                if session.is_software_symptom:
                    handoff = self._make_technician_handoff(
                        session,
                        reason=f"Still lagging after {tried_count} software check(s) on {dev_name} — try this next check, or review advanced software/support options below.",
                        urgency="soft",
                    )
                    out_status = "answered"
                    escalate_flag = False
                    esc_note = None
                    intro_msg = (
                        f"Since **{title}** on **{dev_name}** is still lagging after **{tried_count} check(s)**, try this next software step below — "
                        "and check the **advanced software / support options** card if it keeps happening:"
                    )
                else:
                    handoff = self._make_technician_handoff(
                        session,
                        reason=f"Issue persisted after {tried_count} check(s) on {dev_name} — safe to try this last check, or hand off to a technician now.",
                        urgency="high",
                    )
                    escalate_flag = True
                    esc_note = "Multiple troubleshooting attempts failed — consider taking your device to an authorized technician."
                    out_status = "escalate"
                    intro_msg = (
                        f"Since **{title}** on **{dev_name}** still isn't fixed after **{tried_count} check(s)**, it's smart to **plan a visit to an authorized technician** (summary card below!). "
                        "Meanwhile, here's one last safe non-invasive check you can try first:"
                    )
            return finish(
                out_status,
                intro_msg,
                out_chunk,
                [f"Explain step {pick_indices[0] + 1} simply", "Didn't work — next step", "Should I take it to a technician?", "That fixed it!"],
                tip="Tell me any error code, LED blink pattern, or exact symptom you see so I can narrow it further.",
                escalate=escalate_flag,
                esc_note=esc_note,
                technician_handoff=handoff,
            )

        tried_count = len(session.shown_step_indices) if session.shown_step_indices else len(steps)
        if session.is_software_symptom:
            handoff = self._make_technician_handoff(
                session,
                reason=f"You've tried {tried_count} software check(s) for {title} without fully eliminating lag.",
                urgency="soft",
            )
            return finish(
                "answered",
                f"You've tried {tried_count} software check(s) for **{title}** on **{dev_name}**. Since this is a software/game performance issue rather than a safety hazard, try these advanced options next:",
                [
                    "Check official game patch notes or community forums for known frame-pacing issues on your chip/OS version.",
                    "Back up save data (cloud link) and test reinstalling the app/game or resetting in-game shaders.",
                    "Contact official app/game support or check for pending OS/GPU driver updates.",
                ],
                ["How can I prevent this next time?", "That fixed it!"],
                escalate=False,
                technician_handoff=handoff,
            )

        handoff = self._make_technician_handoff(
            session,
            reason=f"All {len(steps)} safe troubleshooting steps for {title} were exhausted without resolving the issue.",
            urgency="high",
        )
        return finish(
            "escalate",
            f"You've worked through all safe non-invasive checks for **{dev_name}** and it's still acting up. That points toward a likely hardware or sensor issue — rather than risky DIY fixes, **take it to an authorized technician** using the summary below:",
            [
                "Stop attempting internal disassembly or unverified workarounds.",
                f"Back up data if {dev_name} powers on safely.",
                "Contact official manufacturer support or an authorized service center and share the handoff summary below.",
            ],
            ["How do I back up my files before taking it in?", "How much does repair cost?"],
            escalate=True,
            esc_note="Safe troubleshooting steps exhausted — escalate to an authorized technician.",
            technician_handoff=handoff,
        )

    def answer(
        self,
        query: str,
        selected_model: Optional[str] = None,
        selected_category: Optional[str] = None,
        custom_device: Optional[str] = None,
        session_id: Optional[str] = None,
        image_b64: Optional[str] = None,
        image_mime: Optional[str] = None,
        ocr_info: Optional[Dict[str, Any]] = None,
        target_language_name: Optional[str] = None,
        parsed_device: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        t0 = time.perf_counter()
        query_clean = (query or "").strip()
        session = self.get_or_create_session(session_id)
        session.turns += 1

        if not query_clean:
            return {
                "session_id": session.session_id,
                "status": "clarify",
                "mode": "empty_query",
                "intent": "empty",
                "grounding_scope": "clarify",
                "engine_mode": "live_gemini_rag" if self.live_llm_ready else "offline_hybrid_rag",
                "model_id": session.model_id,
                "category_id": session.category_id,
                "device_name": session.device_name,
                "answer_intro": "Type ANY device (Honor, Huawei, Xiaomi, Fairphone, RedMagic, Nothing, BlackBerry, ASUS TUF/ROG, Alienware, MSI, Lenovo, Acer, AMD, NVIDIA, LG/Samsung washer, etc.) and describe what's happening!",
                "steps": [], "tip": "", "citations": [], "suggested_followups": [], "escalate": False,
                "trace": {"latency_ms": 0.0, "safety_check": "skipped", "model_source": "none", "confidence": 0.0, "threshold": CONFIDENCE_THRESHOLD, "session": session.to_summary()},
            }

        # 1. Universal Safety Triage (always first!)
        safety_hit = self.check_safety(query_clean)
        err_code = self.detect_error_code(query_clean)
        dev = self.resolve_device(query_clean, selected_model, selected_category, custom_device, session=session, err_code=err_code)
        brands = dev["brands"]
        device_label = dev["display_name"] or "your device"

        if safety_hit:
            doc = self.guide_by_id[safety_hit["doc_id"]]
            session.active_doc_id = doc["doc_id"]
            session.active_steps = doc["steps"]
            session.active_title = doc["title"]
            session.active_grounding_scope = "safety_protocol"
            session.pending_query = None
            session.failed_attempts = 0
            session.history.append({"role": "user", "text": query_clean})
            session.history.append({"role": "assistant", "text": f"Safety escalation: {doc['title']}"})
            handoff = self._make_technician_handoff(
                session,
                reason=f"Safety trigger: {safety_hit['reason']} — stop active use and do not attempt DIY repairs.",
                urgency="high",
                device_override=device_label,
                title_override=doc["title"],
                code_override=doc["doc_id"],
            )
            latency_ms = round((time.perf_counter() - t0) * 1000, 2)
            return {
                "session_id": session.session_id,
                "status": "escalate",
                "mode": "safety_escalation",
                "intent": "safety_override",
                "grounding_scope": "safety_protocol",
                "engine_mode": "live_gemini_rag" if self.live_llm_ready else "offline_hybrid_rag",
                "model_id": dev["model_id"],
                "category_id": dev["category_id"],
                "device_name": dev["display_name"],
                "detected_brands": [b["name"] for b in brands],
                "answer_intro": f"Safety pause ({safety_hit['reason']}): Before troubleshooting **{device_label}**, follow these stop-use safety steps right away. Are you safe and is it unplugged now?",
                "steps": doc["steps"],
                "tip": doc.get("tip", ""),
                "citations": [{
                    "doc_id": doc["doc_id"], "title": doc["title"], "section": doc["section"],
                    "page": doc["page"], "risk_level": doc["risk_level"], "score": 1.0, "excerpt": doc["excerpt"],
                }],
                "suggested_followups": ["How do I back up my files before taking it in?", "Should I take it to a technician?", "How do I contact official support?"],
                "escalate": True,
                "escalation_note": "Contact official manufacturer support, a licensed technician, or emergency services for active smoke/fire/gas hazards.",
                "technician_handoff": handoff,
                "trace": {
                    "latency_ms": latency_ms,
                    "safety_check": f"TRIGGERED — {safety_hit['reason']} ({doc['doc_id']})",
                    "grounding_scope": "safety_protocol",
                    "intent": "safety_override",
                    "turn": session.turns,
                    "detected_brands": [b["name"] for b in brands],
                    "model_source": dev["model_source"],
                    "model_filter": device_label,
                    "base_tokens": tokenize(query_clean),
                    "expanded_tokens": [],
                    "confidence": 1.0, "threshold": CONFIDENCE_THRESHOLD,
                    "generator": "Grounded Safety Escalation Protocol",
                    "session": session.to_summary(),
                    "retrieved": [{"doc_id": doc["doc_id"], "title": doc["title"], "section": doc["section"], "page": doc["page"], "score": 1.0, "bm25": 1.0, "cosine": 1.0, "boost": 0.0}],
                },
            }

        # 2. Conversational Follow-up / Counter-Question Check
        followup_intent, step_num = self.detect_followup_intent(query_clean, session)
        if followup_intent != "new_query" and (session.active_doc_id or session.active_steps):
            resp = self._handle_followup(followup_intent, step_num, query_clean, session, err_code, t0)
            session.history.append({"role": "user", "text": query_clean})
            session.history.append({"role": "assistant", "text": resp["answer_intro"][:260]})
            return resp

        # 3. Combine with pending question if user answered a previous "which device?" prompt
        effective_query = query_clean
        combined_from_pending = False
        if session.pending_query and (dev["model_id"] or brands):
            effective_query = f"{session.pending_query} {query_clean}"
            combined_from_pending = True

        # 4. Off-topic check (billing, recipes, sports, weather) — abstain honestly!
        if self._is_clearly_off_topic(query_clean):
            latency_ms = round((time.perf_counter() - t0) * 1000, 2)
            return {
                "session_id": session.session_id,
                "status": "not_found",
                "mode": "abstention",
                "intent": "abstention",
                "grounding_scope": "abstention",
                "engine_mode": "live_gemini_rag" if self.live_llm_ready else "offline_hybrid_rag",
                "model_id": dev["model_id"],
                "category_id": dev["category_id"],
                "device_name": dev["display_name"],
                "detected_brands": [b["name"] for b in brands],
                "answer_intro": "That question looks outside device troubleshooting! I'm built specifically to help with phones, laptops, gaming PCs, chips/OS (AMD, NVIDIA, Windows, macOS), audio, TVs, and home appliances — what device issue can I help you fix?",
                "steps": [],
                "tip": "Staying scoped to device support keeps Celeronova accurate and honest.",
                "citations": [],
                "suggested_followups": [],
                "escalate": False,
                "trace": {
                    "latency_ms": latency_ms, "safety_check": "PASS — low-risk", "grounding_scope": "abstention",
                    "intent": "abstention", "turn": session.turns, "detected_brands": [b["name"] for b in brands],
                    "model_source": dev["model_source"], "model_filter": device_label,
                    "base_tokens": tokenize(query_clean), "expanded_tokens": [],
                    "confidence": 0.0, "threshold": CONFIDENCE_THRESHOLD,
                    "generator": "Honest Scope Guard (Off-Topic)", "session": session.to_summary(), "retrieved": [],
                },
            }

        # 5. If neither device, brand, error code, nor parsed_device is given yet -> ask which device (remembering issue!)
        _stop_devs = {"it", "this", "that", "they", "them", "he", "she", "we", "device", "phone", "laptop", "pc", "computer", "machine", "thing", "screen", "battery", "app", "game"}
        p_model = str((parsed_device or {}).get("exact_model") or "").strip()
        p_brand = str((parsed_device or {}).get("brand") or "").strip()
        p_cat = str((parsed_device or {}).get("device_category") or "").strip().lower()
        p_valid_model = p_model if p_model.lower() not in _stop_devs else ""
        p_valid_brand = p_brand if p_brand.lower() not in _stop_devs else ""
        has_parsed_device = bool(p_valid_model or p_valid_brand or p_cat in ("software", "gaming"))
        if has_parsed_device and not dev["model_id"] and not brands:
            device_label = p_valid_model or p_valid_brand or device_label
            if p_cat in ("phone", "tablet", "laptop", "appliance", "tv", "audio", "gaming", "software"):
                dev["category_id"] = p_cat

        if not dev["model_id"] and not brands and not err_code and not has_parsed_device:
            session.pending_query = query_clean
            session.history.append({"role": "user", "text": query_clean})
            session.history.append({"role": "assistant", "text": "Asked which device/brand."})
            latency_ms = round((time.perf_counter() - t0) * 1000, 2)
            return {
                "session_id": session.session_id,
                "status": "clarify",
                "mode": "missing_device",
                "intent": "clarify_device",
                "grounding_scope": "clarify",
                "engine_mode": "live_gemini_rag" if self.live_llm_ready else "offline_hybrid_rag",
                "model_id": None, "category_id": None, "device_name": None, "detected_brands": [],
                "answer_intro": (
                    "I'm ready to help! Just tell me **which device or brand** you're using — literally anything: "
                    "*Honor, Huawei, Xiaomi, RedMagic, Fairphone, Nothing, BlackBerry, Samsung, iPhone, ASUS TUF/ROG, Alienware, MSI, Dell, Lenovo, Acer, AMD/NVIDIA PC, or LG/Samsung washer.*\n\n"
                    "I'll remember your problem so you don't need to retype it."
                ),
                "steps": [], "tip": "You can also include error codes like OE, UE, 4E, or BSOD.",
                "citations": [], "suggested_followups": [], "escalate": False,
                "trace": {
                    "latency_ms": latency_ms, "safety_check": "PASS — low-risk", "grounding_scope": "awaiting_device",
                    "intent": "clarify_device", "turn": session.turns, "detected_brands": [],
                    "model_source": "missing_device", "model_filter": "awaiting any device/brand",
                    "base_tokens": tokenize(query_clean), "expanded_tokens": [],
                    "confidence": 0.0, "threshold": CONFIDENCE_THRESHOLD,
                    "generator": "Universal Device Disambiguation", "session": session.to_summary(), "retrieved": [],
                },
            }

        # 6. Scoped Hybrid Retrieval from curated RAG knowledge base
        retrieved, base_toks, added_toks, scope = self.retrieve(
            effective_query, dev["model_id"], dev["category_id"] if dev["category_id"] != "any" else None, top_k=3
        )
        top = retrieved[0] if (retrieved and retrieved[0]["score"] >= CONFIDENCE_THRESHOLD) else None
        top_score = top["score"] if top else (retrieved[0]["score"] if retrieved else 0.0)

        # 7. Try Live Gemini 2.0 Flash (text or Vision!) first
        live_text = self._call_live_gemini(
            effective_query, device_label, brands, err_code, top, session.history, "new_query",
            image_b64=image_b64, image_mime=image_mime,
            target_language_name=target_language_name,
        )

        # 8. Build proper step-by-step tutorial (works identically for error codes AND plain-English queries!)
        synthesized_steps: List[str] = []
        tutorial_card: Optional[Dict[str, Any]] = None
        if err_code:
            tutorial_card = {
                "code": err_code["code"],
                "title": err_code["title"],
                "brands": err_code.get("brands", ""),
                "severity": err_code.get("severity", "caution"),
                "match_source": err_code.get("match_source", "exact_error_code"),
                "what_it_means": err_code["what_it_means"],
                "tools_needed": err_code.get("tools_needed", "None"),
                "estimated_time": err_code.get("estimated_time", "5–10 minutes"),
                "data_risk": err_code.get("data_risk", "None"),
                "verify_fix": err_code.get("verify_fix", ""),
                "when_to_stop": err_code.get("when_to_stop", ""),
            }
            for s in err_code["steps"]:
                synthesized_steps.append(s)
        else:
            if top:
                is_gen_app = top["doc_id"] == "GEN-APP-01" or dev["category_id"] in ("appliance", "washer")
                q_app_l = f"{device_label} {effective_query}".lower()
                is_washer_q = bool(re.search(r"\b(washing\s+machine|washer|ecobubble|dryer|laundry)\b", q_app_l))
                is_ac_q = bool(re.search(r"\b(air\s+conditioner|\bac\b|purifier|air\s+purifier|split\s+ac)\b", q_app_l))
                is_fridge_q = bool(re.search(r"\b(fridge|refrigerator|freezer)\b", q_app_l))
                for s in top["steps"]:
                    if is_gen_app:
                        sl = s.lower()
                        if is_washer_q and (sl.startswith("ac / air purifier") or sl.startswith("fridge ")):
                            continue
                        if is_ac_q and (sl.startswith("washing machine") or sl.startswith("fridge ")):
                            continue
                        if is_fridge_q and (sl.startswith("washing machine") or sl.startswith("ac / air purifier")):
                            continue
                    if s not in synthesized_steps:
                        synthesized_steps.append(s)
            for b in brands:
                for bt in b["tips"]:
                    clean_bt = bt.replace("**", "").replace("*", "")
                    if clean_bt not in synthesized_steps and len(synthesized_steps) < 8:
                        synthesized_steps.append(f"[{b['name']}] {clean_bt}")
            # Auto-wrap plain-English guide into a full usable Tutorial Card so laymen get the same clarity!
            if top and synthesized_steps:
                is_app = dev["category_id"] == "appliance"
                tutorial_card = {
                    "code": top["doc_id"],
                    "title": top["title"],
                    "brands": " + ".join(b["name"] for b in brands[:2]) if brands else device_label,
                    "severity": top["risk_level"],
                    "match_source": "plain_english_guide",
                    "what_it_means": top["excerpt"],
                    "tools_needed": "Dry towel / flashlight (if checking ports or filters)" if is_app else "None (settings & standard cables only)",
                    "estimated_time": "5–15 minutes",
                    "data_risk": "None (non-destructive troubleshooting)",
                    "verify_fix": f"Confirm your {device_label} runs normally for a few minutes without the symptom returning.",
                    "when_to_stop": (
                        "Stop immediately for burning smell, sparks, water leaks near outlets, or repeated error codes — call a licensed technician."
                        if is_app else
                        "If all steps above don't fix it (or you notice heat, swelling, or physical damage), back up data and contact official manufacturer support."
                    ),
                }

        # If completely custom device + novel symptom with no RAG match AND offline -> safe diagnostic triage
        if not live_text and not synthesized_steps:
            if len(base_toks) == 0:
                status = "not_found"
                intro = f"Could you share a bit more about what's happening with **{device_label}** (e.g., error code, won't turn on, slow, overheating, Wi-Fi, sound)?"
                followups = []
            else:
                status = "answered"
                scope = "universal_triage"
                synthesized_steps = [
                    f"Power-cycle **{device_label}** safely (turn off completely, unplug from wall/charger for 60 seconds, then restart).",
                    "Inspect external cables, outlets, batteries, vents, or removable filters — avoid opening sealed panels or internal wiring.",
                    "Check for software/firmware updates or note any blinking LEDs or exact error code shown on screen.",
                    "If physical damage, heat, odor, or liquid exposure occurred, stop use and contact official manufacturer support.",
                ]
                intro = (
                    f"I don't have an exact tutorial for **{device_label}** with that symptom offline, so here are the safest first checks — "
                    f"*(add a `GEMINI_API_KEY` for live, model-specific AI answers on literally any brand/symptom!)*:"
                )
                followups = ["Didn't work — next step", "Will I lose my data?", "How much does repair cost?"]
        else:
            if err_code:
                sev = err_code.get("severity", "caution")
                status = "escalate" if sev == "escalate" else ("caution" if sev == "caution" else "answered")
            else:
                status = "caution" if (top and top["risk_level"] == "caution") or (dev["category_id"] == "appliance") else "answered"

            if live_text:
                intro = live_text
                scope = "live_gemini_vision_rag" if image_b64 else "live_gemini_rag"
                synthesized_steps = []
                tutorial_card = None
            else:
                brand_badge = " + ".join(b["name"] for b in brands[:3])
                show_brand_paren = bool(
                    brand_badge
                    and brand_badge.lower() != device_label.lower()
                    and brand_badge.lower() not in device_label.lower()
                )
                if err_code:
                    if err_code.get("match_source") == "plain_english_symptom":
                        intro = (
                            f"No need to know the code! Based on what you described on **{device_label}**, that usually matches "
                            f"**{err_code['title']}** (code **`{err_code['code']}`**):\n\n{err_code['what_it_means']}"
                        )
                        scope = "plain_english_to_tutorial"
                    else:
                        intro = (
                            f"Here's the step-by-step fix tutorial for **{err_code['title']}** on **{device_label}**"
                            + (f" ({brand_badge})" if show_brand_paren else "")
                            + f":\n\n{err_code['what_it_means']}"
                        )
                        scope = "error_tutorial"
                elif scope == "exact_model" and top:
                    intro = f"Here's the step-by-step fix tutorial for your **{device_label}**, grounded in *{top['title']}* ({top['section']}, p.{top['page']}):"
                elif brands and top:
                    if show_brand_paren:
                        intro = (
                            f"Tailored for **{device_label}** (**{brand_badge}**), combining our verified *{top['title']}* guide "
                            f"({top['section']}, p.{top['page']}) with **{brand_badge}**-specific checks:"
                        )
                    else:
                        intro = (
                            f"Tailored for **{device_label}**, combining our verified *{top['title']}* guide "
                            f"({top['section']}, p.{top['page']}):"
                        )
                    scope = "brand_plus_rag"
                elif brands:
                    intro = (
                        f"Here's specific troubleshooting guidance for **{device_label}** (**{brand_badge}**):"
                        if show_brand_paren
                        else f"Here's specific troubleshooting guidance for **{device_label}**:"
                    )
                    scope = "brand_knowledge"
                else:
                    intro = f"Here's the step-by-step fix tutorial for **{device_label}** (*{top['title']}*, {top['section']}, p.{top['page']}):"
            if err_code and err_code.get("counter_questions"):
                followups = list(err_code["counter_questions"])
            elif tutorial_card:
                followups = ["What tools do I need?", "How long will this take?", "Explain step 1 simply", "How do I know it's fixed?", "Should I take it to a technician?", "Didn't work — next step"]
            else:
                followups = ["Didn't work — next step", "Will I lose my data?", "Explain step 1 simply", "Should I take it to a technician?", "That fixed it!"]

        # Persist conversation session memory!
        session.model_id = dev["model_id"]
        session.category_id = dev["category_id"]
        session.device_name = device_label
        session.brand_ids = [b["id"] for b in brands]
        session.active_doc_id = top["doc_id"] if top else None
        session.active_title = (err_code["title"] if err_code else (top["title"] if top else f"{device_label} Troubleshooting"))
        session.active_steps = synthesized_steps
        session.active_tutorial = tutorial_card
        session.active_grounding_scope = scope
        session.pending_query = None
        session.step_cursor = 0
        session.shown_step_indices = [0] if synthesized_steps else []
        session.is_software_symptom = bool(
            (parsed_device or {}).get("is_pure_software")
            or (
                bool((parsed_device or {}).get("app_or_game"))
                and not bool(re.search(r"\b(charge|charging|charger|usb-?c|port|water|liquid|swollen|bulg|dead|crack|burn|smoke|spark)\b", str((parsed_device or {}).get("symptom") or ""), re.IGNORECASE))
            )
        )
        session.failed_attempts = 0

        technician_handoff = None
        if status == "escalate":
            handoff_reason = (
                err_code.get("when_to_stop") if err_code else
                f"{session.active_title} requires professional inspection rather than risky DIY repairs."
            )
            technician_handoff = self._make_technician_handoff(
                session,
                reason=handoff_reason or f"{session.active_title} requires authorized technician service.",
                urgency="high",
            )

        citations = [{
            "doc_id": top["doc_id"], "title": top["title"], "section": top["section"],
            "page": top["page"], "risk_level": top["risk_level"], "score": top["score"], "excerpt": top["excerpt"],
        }] if top else []

        session.history.append({"role": "user", "text": query_clean})
        session.history.append({"role": "assistant", "text": (live_text[:280] if live_text else f"{session.active_title} ({len(synthesized_steps)} steps)")})
        latency_ms = round((time.perf_counter() - t0) * 1000, 2)

        return {
            "session_id": session.session_id,
            "status": status,
            "mode": ("live_gemini_vision_rag" if (live_text and image_b64) else ("live_gemini_rag" if live_text else ("error_tutorial" if err_code else "rag_grounded"))),
            "intent": "image_query" if ocr_info else ("new_query_resolved_pending" if combined_from_pending else "new_query"),
            "grounding_scope": scope,
            "engine_mode": "live_gemini_rag" if live_text else "offline_hybrid_rag",
            "model_id": dev["model_id"],
            "category_id": dev["category_id"],
            "device_name": device_label,
            "detected_brands": [b["name"] for b in brands],
            "detected_error_code": err_code["code"] if err_code else None,
            "match_source": err_code.get("match_source") if err_code else ("plain_english_guide" if top else None),
            "tutorial": tutorial_card,
            "ocr_info": ocr_info,
            "answer_intro": intro,
            "steps": synthesized_steps,
            "tip": (err_code["verify_fix"] if err_code else ((top.get("tip", "") if top else "") or "Ask any follow-up counter-question — like 'what tools do I need?', 'explain step 2', or 'still didn't work'.")),
            "citations": citations,
            "suggested_followups": followups,
            "escalate": status in ("caution", "escalate"),
            "escalation_note": (
                err_code.get("when_to_stop") if err_code else (
                    "External checks only — call a licensed technician for electrical, gas, leak, or internal faults."
                    if status in ("caution", "escalate") else None
                )
            ),
            "technician_handoff": technician_handoff,
            "trace": {
                "latency_ms": latency_ms,
                "safety_check": (
                    f"ESCALATE — {err_code['code']} hazard protocol" if status == "escalate"
                    else ("CAUTION — safe external checks only" if status == "caution" else "PASS — low-risk query")
                ),
                "grounding_scope": scope,
                "intent": "image_query" if ocr_info else ("new_query_resolved_pending" if combined_from_pending else "new_query"),
                "turn": session.turns,
                "detected_brands": [b["name"] for b in brands],
                "detected_error_code": err_code["code"] if err_code else None,
                "match_source": err_code.get("match_source") if err_code else ("plain_english_guide" if top else None),
                "ocr_info": ocr_info,
                "model_source": dev["model_source"],
                "model_filter": f"{device_label} [{dev['category_id']}]",
                "base_tokens": base_toks,
                "expanded_tokens": added_toks,
                "confidence": round(top_score, 3),
                "threshold": CONFIDENCE_THRESHOLD,
                "generator": ("Gemini 2.0 Flash Vision + RAG" if (live_text and image_b64) else ("Gemini 2.0 Flash (Live Multi-Turn RAG)" if live_text else f"Offline Tutorial + Brand/Chip RAG ({scope})")),
                "session": session.to_summary(),
                "retrieved": [
                    {k: r[k] for k in ("doc_id", "title", "section", "page", "score", "bm25", "cosine", "boost")}
                    for r in retrieved
                ],
            },
        }
