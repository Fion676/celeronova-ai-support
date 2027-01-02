"""
Celeronova — FastAPI Backend & SQLite Feedback Store (v2.0 Universal Multi-Device)
SIC 2.0-17 AI Product Support Assistant Prototype
"""

from __future__ import annotations

import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, File, Form, HTTPException, Query, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from device_parser import clean_device_label, is_followup_query, is_physical_symptom, parse_device_query
from device_resolver import resolve_device_intel
from eval import run_evaluation
from image_ocr import extract_text_from_image, tesseract_available
from rag_engine import CeleronovaRAGEngine
from safety_guardrails import build_escalation_response, check_safety_hazard
from spec_adapters import fetch_verified_spec_or_fallback, truncate_sentence
from tech_rundown import build_technician_notes
from translator import LANGUAGES, prepare_query, translate_response
from universal_tutorial import build_universal_tutorial

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)
DB_PATH = DATA_DIR / "feedback.db"
STATIC_DIR = BASE_DIR / "static"
EVAL_PATH = BASE_DIR / "eval_results.json"
FB_CFG_PATH = BASE_DIR / "firebase-applet-config.json"

from brand_knowledge import BRAND_PROFILES
from error_tutorials import ERROR_ALIASES, ERROR_TUTORIALS

app = FastAPI(
    title="Celeronova — Universal Open-World Tech Support AI ($0 Commercial-Safe)",
    description="SIC 2.0-17 AI Capstone v8.6: Open-world parser, parallel Wikimedia+Repair.wiki+EPREL resolver, grounded tutorials & deterministic safety guardrails.",
    version="8.6.1",
)


@app.middleware("http")
async def add_revalidate_headers(request, call_next):
    response = await call_next(request)
    path = request.url.path
    if path == "/" or path.endswith((".html", ".css", ".js")):
        response.headers["Cache-Control"] = "no-cache"
    return response

engine = CeleronovaRAGEngine()

_fs_client = None
_fs_db_id = "tom-support-db"
_fs_project_id = None
if FB_CFG_PATH.exists():
    try:
        _fb_cfg = json.loads(FB_CFG_PATH.read_text(encoding="utf-8"))
        _fs_project_id = _fb_cfg.get("projectId")
        _fs_db_id = _fb_cfg.get("firestoreDatabaseId") or _fs_db_id
    except Exception:
        pass


def get_firestore_client():
    """Returns a cached Firestore Enterprise client on Cloud Run (or when ADC is available); None offline."""
    global _fs_client
    if _fs_client is not None:
        return _fs_client
    import os
    if not (os.getenv("K_SERVICE") or os.getenv("USE_FIRESTORE") == "1"):
        return None
    try:
        from google.cloud import firestore
        _fs_client = firestore.Client(project=_fs_project_id, database=_fs_db_id)
        return _fs_client
    except Exception:
        return None


def init_db() -> None:
    if os.getenv("K_SERVICE"):
        return
    try:
        import sqlite3
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS feedback (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    created_at TEXT NOT NULL,
                    query TEXT NOT NULL,
                    model_id TEXT,
                    doc_id TEXT,
                    status TEXT,
                    rating TEXT NOT NULL CHECK (rating IN ('helpful', 'unhelpful')),
                    comment TEXT
                )
                """
            )
            conn.commit()
    except Exception:
        pass


init_db()


class ChatRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=1000)
    model_id: Optional[str] = None
    category_id: Optional[str] = None
    custom_device: Optional[str] = Field(default=None, max_length=160)
    session_id: Optional[str] = Field(default=None, max_length=80)
    ocr_info: Optional[dict] = None
    language: Optional[str] = Field(default="auto", max_length=24)
    audience: Optional[str] = Field(default="user", pattern="^(user|technician)$")


class ResetSessionRequest(BaseModel):
    session_id: str = Field(..., min_length=1, max_length=80)


class FeedbackRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=600)
    model_id: Optional[str] = Field(default=None, max_length=120)
    doc_id: Optional[str] = Field(default=None, max_length=120)
    status: Optional[str] = Field(default=None, max_length=40)
    rating: str = Field(..., pattern="^(helpful|unhelpful)$")
    comment: Optional[str] = Field(default="", max_length=400)


@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "version": "8.6.1",
        "project": engine.kb["metadata"]["project"],
        "engine_mode": "live_gemini_rag" if engine.live_llm_ready else "offline_hybrid_rag",
        "live_llm_ready": engine.live_llm_ready,
        "ocr_available": tesseract_available(),
        "feedback_store": "firestore" if get_firestore_client() is not None else "sqlite",
        "categories_count": len(engine.categories),
        "brands_count": len(BRAND_PROFILES),
        "tutorials_count": len(ERROR_TUTORIALS),
        "error_codes_count": len(ERROR_ALIASES),
        "guides_count": len(engine.guides),
        "languages_count": len(LANGUAGES) - 1,
        "active_sessions": len(engine.sessions),
    }


@app.get("/api/languages")
def get_languages():
    return {"languages": LANGUAGES}


@app.get("/api/firebase-config")
def get_firebase_config():
    """Return public Firebase Web SDK configuration (no server secrets)."""
    if not FB_CFG_PATH.exists():
        return {"enabled": False}
    try:
        cfg = json.loads(FB_CFG_PATH.read_text(encoding="utf-8"))
        public_keys = (
            "apiKey",
            "appId",
            "authDomain",
            "messagingSenderId",
            "projectId",
            "storageBucket",
            "firestoreDatabaseId",
        )
        data = {k: cfg[k] for k in public_keys if k in cfg and cfg[k]}
        data["enabled"] = bool(data.get("apiKey") and data.get("projectId") and data.get("firestoreDatabaseId"))
        return data
    except Exception:
        return {"enabled": False}


@app.get("/api/brands")
def get_brands():
    return {
        "brands": [{"id": b["id"], "name": b["name"], "category": b["category"], "os_note": b["os_note"]} for b in BRAND_PROFILES],
        "error_codes": [t["code"] for t in ERROR_TUTORIALS.values()],
        "tutorials_count": len(ERROR_TUTORIALS),
        "aliases_count": len(ERROR_ALIASES),
    }


@app.get("/api/tutorials")
def get_tutorials(category: Optional[str] = Query(default=None), q: Optional[str] = Query(default=None)):
    items = list(ERROR_TUTORIALS.values())
    if category and category != "all_filter":
        items = [t for t in items if t["category"] == category]
    if q:
        ql = q.lower().strip()
        items = [
            t for t in items
            if ql in t["code"].lower()
            or ql in t["title"].lower()
            or ql in t["brands"].lower()
            or ql in t["what_it_means"].lower()
        ]
    return {"count": len(items), "tutorials": items}


@app.get("/api/models")
def get_models():
    return {
        "categories": engine.categories,
        "models": engine.models,
        "disclaimer": engine.kb["metadata"]["disclaimer"],
    }


@app.get("/api/specs/lookup")
def lookup_verified_spec(
    query: str = Query(..., min_length=1),
    brand: str = Query(default=""),
    category: str = Query(default=""),
):
    return fetch_verified_spec_or_fallback(brand=brand, model_query=query, category=category).to_dict()


@app.get("/api/device/resolve")
def resolve_device_endpoint(
    query: str = Query(..., min_length=1),
    brand: str = Query(default=""),
    category: str = Query(default=""),
):
    pre = check_safety_hazard(f"{brand} {query}".strip())
    if not pre.allowed:
        sid = engine.get_or_create_session(None).session_id
        return build_escalation_response(pre, sid, phase="pre_check")
    parsed = parse_device_query(query=query, custom_device=brand if brand and brand.lower() not in query.lower() else "")
    if parsed.is_followup:
        return {"resolved": False, "is_followup": True, "device_intel": None}
    intel = resolve_device_intel(
        query=parsed.exact_model or "",
        brand=brand or parsed.brand,
        category=category or parsed.device_category,
        parsed=parsed,
    )
    return intel if intel is not None else {"resolved": False, "device_intel": None}


def _response_text_for_postcheck(resp: dict) -> str:
    parts = [str(resp.get("answer_intro") or "")]
    for st in resp.get("steps") or []:
        if isinstance(st, dict):
            parts.append(str(st.get("title") or ""))
            parts.append(str(st.get("detail") or ""))
        else:
            parts.append(str(st))
    return " ".join(parts)


def _is_generic_boilerplate(resp: dict) -> bool:
    intro = str(resp.get("answer_intro") or "")
    dev = str(resp.get("device_name") or "")
    cites = " ".join(str(c.get("doc_id") or "") for c in (resp.get("citations") or []))
    return (
        "any smartphone" in dev.lower()
        or "xiaomi / redmi / poco" in dev.lower()
        or "GP.3" in cites
        or "universal connectivity reset" in intro.lower()
        or resp.get("mode") in ("clarify", "fallback", "missing_device")
    )


def _attach_audience(
    resp: dict,
    audience: str,
    custom_device: Optional[str],
    category_id: Optional[str] = None,
    query_text: str = "",
) -> dict:
    aud = "technician" if str(audience or "").lower() == "technician" else "user"
    resp["audience"] = aud
    if query_text:
        resp["user_query"] = query_text
    tut = resp.get("tutorial")
    sid = resp.get("session_id")
    session_obj = engine.sessions.get(sid) if sid else None
    raw_dev = custom_device or resp.get("device_name") or resp.get("model") or ""

    # Follow-up guard: detect BEFORE calling parse_device_query() for hardware or resolve_device_intel()
    followup_intents = {
        "next_step", "followup_answered", "explain_step", "clarify_meta",
        "confirm_fixed", "escalate_check", "counter_question", "tutorial_meta",
        "data_safety_check", "repair_cost_check", "tools_check", "time_check",
        "verify_fix_check", "handoff_check", "followup_reset",
    }
    is_fu = bool(
        (not custom_device and is_followup_query(query_text))
        or str(resp.get("intent") or "").lower() in followup_intents
    )
    if is_fu:
        prior_dev = clean_device_label(
            (session_obj.device_name if session_obj and session_obj.device_name else "")
            or resp.get("device_name")
            or raw_dev
        )
        if prior_dev:
            resp["device_name"] = prior_dev
            resp["display_device_name"] = prior_dev
        if isinstance(resp.get("answer_intro"), str):
            resp["answer_intro"] = clean_device_label(resp["answer_intro"]) if "(" in resp["answer_intro"] and re.search(r"([A-Za-z0-9 ]+)\s*\(\s*\1\s*\)", resp["answer_intro"], re.I) else resp["answer_intro"]
        resp["is_followup"] = True
        resp["is_software_symptom"] = True
        resp["device_intel"] = None
        resp["parsed_device"] = {
            "brand": "",
            "exact_model": prior_dev,
            "model_family": "",
            "device_category": (session_obj.category_id if session_obj else "") or "",
            "os_or_platform": "",
            "app_or_game": "",
            "symptom": query_text,
            "error_code": None,
            "is_pure_software": False,
            "is_followup": True,
            "raw_query": query_text,
        }
        return resp

    parsed = parse_device_query(query=query_text or raw_dev, custom_device=custom_device or "")
    # Single source of truth for display_device_name everywhere
    display_dev = clean_device_label(parsed.exact_model or parsed.brand or raw_dev)
    if display_dev:
        prev_rag_dev = str(resp.get("device_name") or "").strip()
        resp["device_name"] = display_dev
        resp["display_device_name"] = display_dev
        if session_obj is not None and parsed.exact_model:
            session_obj.device_name = display_dev
        # Normalize RAG intro header so it matches canonical exact_model (never "Samsung Galaxy (Samsung Galaxy)")
        if isinstance(resp.get("answer_intro"), str):
            intro_txt = resp["answer_intro"]
            intro_txt = re.sub(r"\b([A-Za-z0-9][A-Za-z0-9 +\-/]{1,40}?)\s*\(\s*\1\s*\)", r"\1", intro_txt, flags=re.IGNORECASE)
            if prev_rag_dev and prev_rag_dev.lower() != display_dev.lower() and prev_rag_dev.lower() in display_dev.lower():
                intro_txt = intro_txt.replace(f"**{prev_rag_dev}**", f"**{display_dev}**")
            resp["answer_intro"] = intro_txt

    cat = category_id or parsed.device_category or resp.get("category_id") or (tut or {}).get("category") or ""
    intel = resolve_device_intel(
        query=parsed.exact_model or "",
        brand=parsed.brand,
        category=cat,
        parsed=parsed,
    )

    is_sw_sym = bool(
        parsed.is_pure_software
        or (intel and intel.get("is_software_symptom"))
        or (parsed.app_or_game and not is_physical_symptom(parsed.symptom))
    )
    resp["is_followup"] = False
    resp["is_software_symptom"] = is_sw_sym
    if parsed.app_or_game:
        resp["app_or_game"] = parsed.app_or_game

    # Upgrade generic boilerplate to grounded model/OS-tailored walkthrough
    needs_universal = bool(
        intel
        and parsed.exact_model
        and not parsed.is_pure_software
        and not parsed.app_or_game
        and (
            _is_generic_boilerplate(resp)
            or parsed.device_category in ("router", "printer", "console", "camera", "wearable")
            or (parsed.error_code or "").upper() == "5B00"
        )
    )
    utut = build_universal_tutorial(parsed.to_dict(), intel) if needs_universal else None
    if utut:
        resp["answer_intro"] = utut["intro"]
        resp["steps"] = utut["steps"]
        resp["mode"] = "universal_tailored"
        if resp.get("status") in ("clarify", "fallback", "missing_device", None):
            resp["status"] = "ok"
        resp["detected_error_code"] = parsed.error_code or resp.get("detected_error_code")
        intel["verified_facts"] = utut.get("verified_facts") or []
    elif intel:
        # Keep summary cleanly in ONE place (verified_facts only — compliance_ui.js won't duplicate it)
        vf = []
        if intel.get("summary"):
            vf.append(truncate_sentence(str(intel["summary"]), max_len=280))
        for g in intel.get("guides") or []:
            if g.get("summary"):
                vf.append(f"Repair.wiki ({g.get('title')}): {truncate_sentence(str(g['summary']), max_len=220)}")
        intel["verified_facts"] = vf

    resp["parsed_device"] = parsed.to_dict()
    resp["device_intel"] = intel
    primary_source = ((intel or {}).get("sources") or [None])[0]
    if aud == "technician" and not parsed.is_pure_software and not is_sw_sym:
        code = parsed.error_code or resp.get("detected_error_code") or (tut or {}).get("code") or ""
        resp["technician_notes"] = build_technician_notes(
            tut,
            device_name=display_dev or raw_dev,
            category_id=cat,
            error_code=code,
            query_text=query_text,
        )
        if primary_source:
            resp["technician_notes"]["source_metadata"] = primary_source
    resp["source_metadata"] = primary_source or fetch_verified_spec_or_fallback(
        brand=parsed.brand,
        model_query=display_dev or query_text or raw_dev,
        category=cat,
    ).to_dict()
    return resp


@app.post("/api/chat")
def chat(req: ChatRequest):
    raw_combined = f"{req.custom_device or ''} {req.query or ''}".strip()
    pre = check_safety_hazard(raw_combined)
    if not pre.allowed:
        sid = req.session_id or engine.get_or_create_session(None).session_id
        lang_ctx = prepare_query(req.query, req.language or "auto")
        return translate_response(build_escalation_response(pre, sid, phase="pre_check"), lang_ctx)

    lang_ctx = prepare_query(req.query, req.language or "auto")
    en_pre = check_safety_hazard(f"{req.custom_device or ''} {lang_ctx['english_query'] or ''}".strip())
    if not en_pre.allowed:
        sid = req.session_id or engine.get_or_create_session(None).session_id
        return translate_response(build_escalation_response(en_pre, sid, phase="pre_check"), lang_ctx)

    resp = engine.answer(
        lang_ctx["english_query"],
        selected_model=req.model_id or None,
        selected_category=req.category_id or None,
        custom_device=req.custom_device or None,
        session_id=req.session_id or None,
        ocr_info=req.ocr_info,
        target_language_name=lang_ctx["target_info"]["label"],
    )
    post = check_safety_hazard(_response_text_for_postcheck(resp))
    if not post.allowed:
        sid = resp.get("session_id") or req.session_id or engine.get_or_create_session(None).session_id
        return translate_response(build_escalation_response(post, sid, phase="post_check"), lang_ctx)

    resp["safety_check"] = pre.to_dict()
    resp = _attach_audience(
        resp,
        req.audience or "user",
        req.custom_device,
        req.category_id,
        query_text=lang_ctx["english_query"] or req.query,
    )
    return translate_response(resp, lang_ctx)


@app.post("/api/chat/image")
async def chat_image(
    file: UploadFile = File(...),
    query: str = Form(default=""),
    custom_device: str = Form(default=""),
    session_id: str = Form(default=""),
    language: str = Form(default="auto"),
    audience: str = Form(default="user"),
):
    raw_bytes = await file.read()
    ocr = extract_text_from_image(
        raw_bytes,
        filename=file.filename or "error_photo.png",
        content_type=file.content_type or "image/png",
    )
    if not ocr.get("ok"):
        raise HTTPException(status_code=400, detail=ocr.get("error", "Invalid image"))

    caption = (query or "").strip()
    ocr_text = (ocr.get("text") or "").strip()
    ocr_meta = {
        "filename": ocr["filename"],
        "format": ocr["format"],
        "width": ocr["width"],
        "height": ocr["height"],
        "status": ocr["status"],
        "text": ocr_text,
        "raw_passes": ocr.get("raw_passes", 0),
    }

    combined = " ".join(p for p in (caption, ocr_text) if p).strip()
    if not combined:
        if engine.live_llm_ready:
            combined = "Please inspect this uploaded error image and provide a step-by-step fix tutorial."
        else:
            lang_ctx = prepare_query(caption or "en", language or "auto")
            resp = {
                "session_id": session_id or engine.get_or_create_session(None).session_id,
                "status": "clarify",
                "mode": "image_unreadable",
                "intent": "image_needs_caption",
                "grounding_scope": "ocr_empty",
                "engine_mode": "offline_hybrid_rag",
                "ocr_info": ocr_meta,
                "answer_intro": (
                    f"I received your image (**{ocr['filename']}**, {ocr['width']}×{ocr['height']} {ocr['format']}), "
                    f"but offline OCR couldn't read clear text from it (common on blurry or angled glossy screens).\n\n"
                    f"Could you tell me in a few words what's on the screen — e.g., the error text/code or what the device is doing?"
                ),
                "steps": [],
                "tip": "Set GEMINI_API_KEY to enable live Gemini 2.0 Flash Vision reading of blurry/photo error screens directly!",
                "citations": [],
                "suggested_followups": [],
                "escalate": False,
                "trace": {
                    "latency_ms": 0.0,
                    "safety_check": "PASS — awaiting readable caption",
                    "grounding_scope": "ocr_empty",
                    "intent": "image_needs_caption",
                    "ocr_info": ocr_meta,
                    "detected_brands": [],
                    "confidence": 0.0,
                    "threshold": 0.28,
                    "generator": "Offline Tesseract OCR (no readable text)",
                    "retrieved": [],
                },
            }
            return translate_response(resp, lang_ctx)

    lang_ctx = prepare_query(combined, language or "auto")
    pre_img = check_safety_hazard(f"{custom_device or ''} {combined} {lang_ctx['english_query'] or ''}".strip())
    if not pre_img.allowed:
        sid = session_id.strip() or engine.get_or_create_session(None).session_id
        return translate_response(build_escalation_response(pre_img, sid, phase="pre_check"), lang_ctx)

    resp = engine.answer(
        lang_ctx["english_query"],
        custom_device=custom_device.strip() or None,
        session_id=session_id.strip() or None,
        image_b64=ocr.get("b64"),
        image_mime=ocr.get("content_type"),
        ocr_info=ocr_meta,
        target_language_name=lang_ctx["target_info"]["label"],
    )
    post_img = check_safety_hazard(_response_text_for_postcheck(resp))
    if not post_img.allowed:
        sid = resp.get("session_id") or session_id.strip() or engine.get_or_create_session(None).session_id
        return translate_response(build_escalation_response(post_img, sid, phase="post_check"), lang_ctx)

    resp["safety_check"] = pre_img.to_dict()
    resp = _attach_audience(
        resp,
        audience or "user",
        custom_device.strip() or None,
        query_text=lang_ctx["english_query"] or combined,
    )
    return translate_response(resp, lang_ctx)


@app.post("/api/session/reset")
def reset_session(req: ResetSessionRequest):
    engine.reset_session(req.session_id)
    return {"ok": True, "session_id": req.session_id}


@app.get("/api/session/{session_id}")
def get_session(session_id: str):
    if session_id not in engine.sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    s = engine.sessions[session_id]
    return {**s.to_summary(), "history": s.history[-12:]}


@app.get("/api/kb")
def list_kb(
    category: Optional[str] = Query(default=None),
    model: Optional[str] = Query(default=None),
    q: Optional[str] = Query(default=None),
):
    guides = engine.guides
    if category and category != "all_filter":
        guides = [g for g in guides if g["category_id"] == category]
    if model and model != "all_filter":
        guides = [g for g in guides if g["model"] == model]
    if q:
        ql = q.lower().strip()
        guides = [
            g for g in guides
            if ql in g["title"].lower()
            or ql in g["category"].lower()
            or ql in g["excerpt"].lower()
            or ql in g["category_id"].lower()
            or any(ql in k for k in g.get("keywords", []))
        ]
    return {"count": len(guides), "guides": guides}


@app.post("/api/feedback")
def submit_feedback(req: FeedbackRequest):
    ts = datetime.now(timezone.utc).isoformat()
    payload = {
        "created_at": ts,
        "query": req.query,
        "model_id": req.model_id or "",
        "doc_id": req.doc_id or "",
        "status": req.status or "",
        "rating": req.rating,
        "comment": (req.comment or "").strip(),
    }
    fs = get_firestore_client()
    if fs is not None:
        _, doc_ref = fs.collection("feedback").add(payload)
        return {"ok": True, "id": doc_ref.id, "created_at": ts}

    if os.getenv("K_SERVICE"):
        return {"ok": False, "error": "Feedback store temporarily unavailable", "created_at": ts}

    import sqlite3
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.execute(
            """
            INSERT INTO feedback (created_at, query, model_id, doc_id, status, rating, comment)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (ts, req.query, req.model_id, req.doc_id, req.status, req.rating, payload["comment"]),
        )
        conn.commit()
        row_id = cur.lastrowid
    return {"ok": True, "id": row_id, "created_at": ts}


@app.get("/api/feedback")
def get_feedback():
    fs = get_firestore_client()
    if fs is not None:
        from google.cloud import firestore
        docs = (
            fs.collection("feedback")
            .order_by("created_at", direction=firestore.Query.DESCENDING)
            .limit(50)
            .stream()
        )
        entries = []
        summary = {"helpful": 0, "unhelpful": 0}
        for d in docs:
            row = d.to_dict() or {}
            row["id"] = d.id
            rating = row.get("rating")
            if rating in summary:
                summary[rating] += 1
            entries.append(row)
        return {"summary": summary, "entries": entries}

    if os.getenv("K_SERVICE"):
        return {"summary": {"helpful": 0, "unhelpful": 0}, "entries": []}

    import sqlite3
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT * FROM feedback ORDER BY id DESC LIMIT 50").fetchall()
        counts = conn.execute(
            "SELECT rating, COUNT(*) as cnt FROM feedback GROUP BY rating"
        ).fetchall()
    summary = {"helpful": 0, "unhelpful": 0}
    for c in counts:
        summary[c["rating"]] = c["cnt"]
    return {"summary": summary, "entries": [dict(r) for r in rows]}


@app.get("/api/eval")
def get_eval():
    if EVAL_PATH.exists():
        with open(EVAL_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return run_evaluation(save_json=True)


@app.post("/api/eval/run")
def trigger_eval():
    return run_evaluation(save_json=True)


if STATIC_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


@app.get("/manifest.json")
def serve_manifest():
    mf = STATIC_DIR / "manifest.json"
    if not mf.exists():
        raise HTTPException(status_code=404, detail="Manifest not found")
    return FileResponse(str(mf), media_type="application/manifest+json")


@app.get("/sw.js")
def serve_sw():
    sw = STATIC_DIR / "sw.js"
    if not sw.exists():
        raise HTTPException(status_code=404, detail="Service worker not found")
    return FileResponse(
        str(sw),
        media_type="application/javascript",
        headers={"Service-Worker-Allowed": "/", "Cache-Control": "no-cache"},
    )


@app.get("/")
def serve_index():
    idx = STATIC_DIR / "index.html"
    if not idx.exists():
        raise HTTPException(status_code=404, detail="UI not built yet")
    return FileResponse(str(idx))
