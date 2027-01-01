"""
Celeronova v6.0 — Offline Image OCR & Preprocessing Module
Reads screenshots, phone/laptop error screens, BSODs, and glowing appliance LED displays
using Pillow preprocessing + Tesseract 5 OCR (100% offline, zero API cost).
Also prepares base64 payloads for live Gemini 2.0 Flash Vision when GEMINI_API_KEY is set.
"""

from __future__ import annotations

import base64
import io
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any, Dict, List

from PIL import Image, ImageOps

ALLOWED_MIME = {"image/png", "image/jpeg", "image/jpg", "image/webp", "image/gif", "image/bmp"}
MAX_IMAGE_BYTES = 15 * 1024 * 1024  # 15 MB (modern phone camera photos)


def tesseract_available() -> bool:
    return shutil.which("tesseract") is not None


def _run_tesseract(img: Image.Image, psm: int = 6) -> str:
    with tempfile.NamedTemporaryFile(suffix=".png", delete=True) as tmp:
        img.save(tmp.name, format="PNG")
        res = subprocess.run(
            ["tesseract", tmp.name, "stdout", "--psm", str(psm), "-l", "eng"],
            capture_output=True,
            text=True,
            timeout=12,
        )
        return (res.stdout or "").strip()


def _clean_ocr_text(raw: str) -> str:
    # Keep useful error punctuation (underscores, colons, hyphens, hex codes)
    text = re.sub(r"[^\w\s:\-\./?()%]+", " ", raw)
    text = re.sub(r"\s+", " ", text).strip()
    # Fix common OCR confusion on 7-segment washing machine displays
    text = re.sub(r"\b0E\b", "OE", text)
    return text


def extract_text_from_image(image_bytes: bytes, filename: str = "upload.png", content_type: str = "image/png") -> Dict[str, Any]:
    if not image_bytes:
        return {"ok": False, "error": "Empty image file.", "text": "", "status": "error"}
    if len(image_bytes) > MAX_IMAGE_BYTES:
        return {"ok": False, "error": "Image too large (max 15 MB).", "text": "", "status": "error"}

    try:
        im = Image.open(io.BytesIO(image_bytes))
        # CRITICAL for phone gallery photos: auto-rotate upright from EXIF Orientation tag!
        im = ImageOps.exif_transpose(im)
        fmt = (im.format or "JPEG").upper()
        width, height = im.size
        rgb = im.convert("RGB")
    except Exception:
        return {"ok": False, "error": "Could not decode image — upload a valid PNG, JPG, or WEBP photo.", "text": "", "status": "error"}

    if not tesseract_available():
        return {
            "ok": True,
            "filename": filename,
            "content_type": content_type if content_type in ALLOWED_MIME else f"image/{fmt.lower()}",
            "format": fmt,
            "width": width,
            "height": height,
            "status": "unavailable",
            "text": "",
            "raw_passes": 0,
            "b64": base64.b64encode(image_bytes).decode("ascii"),
        }

    # Resize huge 12MP+ phone photos down for fast live OCR; upscale tiny screenshots slightly
    gray = ImageOps.grayscale(rgb)
    if max(width, height) > 1800:
        gray.thumbnail((1800, 1800), Image.Resampling.LANCZOS)
    elif max(width, height) < 900:
        scale = min(3.0, 900 / max(width, height, 1))
        gray = gray.resize((int(width * scale), int(height * scale)), Image.Resampling.LANCZOS)

    pass_normal = ImageOps.autocontrast(gray, cutoff=1)
    # Inverted pass helps read white/red/green glowing LED codes on dark washer/AC/TV screens!
    pass_inverted = ImageOps.invert(pass_normal)
    pass_thresh = pass_normal.point(lambda p: 255 if p > 150 else 0)

    chunks: List[str] = []
    seen = set()
    for variant, psm in ((pass_normal, 6), (pass_normal, 11), (pass_inverted, 11), (pass_thresh, 6)):
        try:
            out = _clean_ocr_text(_run_tesseract(variant, psm=psm))
            if out and out.lower() not in seen:
                seen.add(out.lower())
                chunks.append(out)
        except Exception:
            continue

    # Pick concise merged text (deduplicate repeated words/lines cleanly)
    merged_tokens: List[str] = []
    tok_seen = set()
    for ch in chunks:
        for tok in ch.split():
            tl = tok.lower()
            if len(tl) >= 2 and tl not in tok_seen:
                tok_seen.add(tl)
                merged_tokens.append(tok)
    merged = " ".join(merged_tokens)[:600]

    # Prefer the cleanest single pass when readable
    best_text = max(chunks, key=lambda s: sum(c.isalnum() for c in s), default="")[:500]
    final_text = best_text if len(best_text) >= 4 else merged

    return {
        "ok": True,
        "filename": filename,
        "content_type": content_type if content_type in ALLOWED_MIME else f"image/{fmt.lower()}",
        "format": fmt,
        "width": width,
        "height": height,
        "status": "ok" if final_text else "empty",
        "text": final_text,
        "merged_text": merged,
        "raw_passes": len(chunks),
        "b64": base64.b64encode(image_bytes).decode("ascii"),
    }
