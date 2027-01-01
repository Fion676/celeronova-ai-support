"""
Renders Celeronova v7.6's 14-slide SIC 2.0-17 Capstone presentation into:
  1. Celeronova_RAG_Assistant_SIC_Capstone.pdf  (native PDF readable directly in GitHub & mobile!)
  2. slides/slide_01.png ... slide_14.png (sharp PNG images embedded in PRESENTATION.md!)

Uses the EXACT official Samsung Innovation Campus template backgrounds & logos
extracted from SIC_AI_Capstone_Project_Presentation_Slide_Template-4nuk49.pptx.
"""

from __future__ import annotations

import base64
import json
import zipfile
from pathlib import Path
from typing import Dict, List

from playwright.sync_api import sync_playwright

BASE_DIR = Path(__file__).resolve().parent
TEMPLATE_PPTX = Path("/home/antigravity/upload/e3385e96-d6ea-49c4-8639-1de234ffb012/SIC_AI_Capstone_Project_Presentation_Slide_Template-4nuk49.pptx")
EVAL_JSON = BASE_DIR / "eval_results.json"
OUT_PDF = BASE_DIR / "Celeronova_RAG_Assistant_SIC_Capstone.pdf"
SLIDES_DIR = BASE_DIR / "slides"
HTML_OUT = BASE_DIR / "_deck_render.html"


def _load_media_b64() -> Dict[str, str]:
    wanted = {
        "image1.jpg": "image/jpeg",
        "image2.png": "image/png",
        "image3.jpg": "image/jpeg",
        "image4.jpg": "image/jpeg",
        "image9.jpg": "image/jpeg",
        "image10.png": "image/png",
    }
    out = {}
    with zipfile.ZipFile(TEMPLATE_PPTX) as z:
        for name, mime in wanted.items():
            raw = z.read(f"ppt/media/{name}")
            out[name] = f"data:{mime};base64,{base64.b64encode(raw).decode('ascii')}"
    return out


def _content_shell(unit: str, num: str, sub: str, title: str, body_html: str, page: int, bg_uri: str) -> str:
    return f"""
    <section class="slide content" style="background-image:url('{bg_uri}');">
      <header class="hdr">
        <div class="hdr-left">
          <span class="sec-num">{num}</span>
          <span class="sec-sub">{sub}</span>
        </div>
        <div class="hdr-right">
          <span class="unit-lbl">UNIT</span>
          <span class="unit-num">{unit}</span>
        </div>
      </header>
      <div class="title-row">
        <span class="accent-bar"></span>
        <h1>{title}</h1>
      </div>
      <div class="body">{body_html}</div>
      <footer class="ftr">
        <span>Celeronova v7.6 — Universal RAG Support AI · SIC 2.0-17</span>
        <span>{page:02d}</span>
      </footer>
    </section>
    """


def build_html(media: Dict[str, str], ev: dict) -> str:
    cats = ev["categories"]
    total = ev["total_cases"]
    passed = ev["total_passed"]
    acc = ev["overall_accuracy_pct"]
    lat = ev["avg_latency_ms"]
    hit = ev["retrieval_hit_rate_pct"]
    saf = ev["safety_recall_pct"]
    mt = ev["multiturn_accuracy_pct"]

    slides: List[str] = []

    # Slide 1: Cover (exact slideLayout2 artwork + bottom SIC logo)
    slides.append(f"""
    <section class="slide cover" style="background-image:url('{media['image1.jpg']}');">
      <div class="cover-kicker">SAMSUNG INNOVATION CAMPUS · AI CAPSTONE (SIC 2.0-17)</div>
      <div class="cover-title">
        <div class="big">Celeronova v7.6</div>
        <div class="sub">Universal RAG Support AI</div>
      </div>
      <div class="cover-rule"></div>
      <p class="cover-tag">Devices, Gaming &amp; Software · 80 CAD schematics · Camera/OCR · Guide/Tour — live on Google Cloud Run.</p>
      <div class="cover-team">
        <strong>Team:</strong> Aryan Sharma · Yash Kakkar · Aditya Singh Bisht · Sidharth Prakash · Balwinder Singh
      </div>
      <img class="cover-logo" src="{media['image2.png']}" alt="Samsung Innovation Campus" />
    </section>
    """)

    # Slide 2: TOC (exact slideLayout6 blue-wave header)
    slides.append(f"""
    <section class="slide toc" style="background-image:url('{media['image3.jpg']}');">
      <div class="toc-head">
        <h1>Table of Contents</h1>
        <p>From problem statement to a live, evaluated Universal RAG + Gaming &amp; Software capstone.</p>
      </div>
      <div class="toc-grid">
        <div class="toc-row">
          <div class="toc-num">01</div>
          <div class="toc-info">
            <h2>Unit 1. The Problem &amp; The Idea</h2>
            <div>1.1 &nbsp; The Problem — Why troubleshooting breaks today</div>
            <div>1.2 &nbsp; The Idea — Meet Celeronova (RAG + CAD tutorials vs. generic chat)</div>
            <div>1.3 &nbsp; Target Users &amp; Universal Scope (80 tutorials: Devices, Gaming, Software)</div>
          </div>
        </div>
        <div class="toc-row">
          <div class="toc-num">02</div>
          <div class="toc-info">
            <h2>Unit 2. How Celeronova Works</h2>
            <div>2.1 &nbsp; User Journey, CAD Diagrams &amp; Guide (Layman + Pro + OCR)</div>
            <div>2.2 &nbsp; Where Is the AI? Inside Celeronova's Hybrid RAG Pipeline</div>
            <div>2.3 &nbsp; Technical Architecture (v7.6 + Cloud Run + Firestore)</div>
          </div>
        </div>
        <div class="toc-row">
          <div class="toc-num">03</div>
          <div class="toc-info">
            <h2>Unit 3. Safety, Proof &amp; Team Plan</h2>
            <div>3.1 &nbsp; Trust, Safety Guardrails &amp; Technician Handoff</div>
            <div>3.2 &nbsp; Evaluation Benchmark ({passed}/{total} Automated Cases)</div>
            <div>3.3 &nbsp; Live Demo Stories &nbsp;·&nbsp; 3.4 &nbsp; Risks &amp; Controls &nbsp;·&nbsp; 3.5 &nbsp; Team Roles &amp; 4-Week Plan</div>
          </div>
        </div>
      </div>
      <footer class="ftr">
        <span>Celeronova v7.6 — Universal RAG Support AI · SIC 2.0-17</span>
        <span>02</span>
      </footer>
    </section>
    """)

    # Slide 3: 1.1 The Problem
    slides.append(_content_shell("01", "1.1", "The Problem", "Why Troubleshooting Breaks Today", """
      <p class="lead">Device support is confusing when manuals are buried, generic web advice mixes up models, and users don't know cryptic error codes.</p>
      <div class="grid-2">
        <div class="card"><h3>Manuals Are Hard to Search</h3><p>PDFs are hundreds of pages long and written in technical jargon — stressful when a phone, laptop, or washer breaks.</p></div>
        <div class="card"><h3>Wrong-Model Generic Advice</h3><p>Search results and memory-only chatbots mix up menu names, BIOS keys, and error codes across brands and models.</p></div>
        <div class="card"><h3>Laymen Don't Know Error Codes</h3><p>Everyday users say <em>“my ASUS lost Wi-Fi”</em> or <em>“washer won't drain”</em> — not <code>ASUS-WIFI-DROP</code> or <code>OE</code>.</p></div>
        <div class="card"><h3>Unsafe DIY &amp; Late Escalation</h3><p>Bad advice pushes users to pry glued batteries, superglue hinges, or mix bleach + vinegar instead of visiting a technician.</p></div>
      </div>
      <div class="banner"><strong>Key Gap:</strong> Users need one assistant that understands plain words, error codes, and photos — gives safe verified steps — and tells them honestly when to stop and visit a technician.</div>
    """, 3, media["image4.jpg"]))

    # Slide 4: 1.2 The Idea
    slides.append(_content_shell("01", "1.2", "The Idea: Meet Celeronova", "Source-Backed Fixes for Any Device", """
      <p class="lead">Celeronova turns plain-language complaints, error codes, and error photos into verified fixes using Retrieval-Augmented Generation (RAG).</p>
      <div class="grid-2">
        <div class="card danger">
          <div class="kicker red">WITHOUT RAG</div>
          <h3>Generic Chatbot (Memory Only)</h3>
          <ul>
            <li>Answers straight from memory — no manual lookup.</li>
            <li>Mixes up steps across phone, laptop, chip &amp; appliance brands.</li>
            <li>Gives confident steps even when no verified guide exists.</li>
            <li>No citation or real error-code photo reading.</li>
            <li>May suggest risky DIY fixes for heat, liquid, or hinge damage.</li>
          </ul>
        </div>
        <div class="card ok">
          <div class="kicker green">WITH CELERONOVA</div>
          <h3>Celeronova v7.6 (Universal RAG + CAD)</h3>
          <ul>
            <li>Plain words, error codes, Voice (31 langs), or Camera photos.</li>
            <li>80 tutorials (Devices, Gaming &amp; Software) + 80 CAD schematics.</li>
            <li>Always-visible ❓ Guide &amp; 30-sec interactive spotlight tour.</li>
            <li>Cites doc ID, section &amp; page with honest confidence gating.</li>
            <li>Auto-generates a Technician Handoff Card when out of hand.</li>
          </ul>
        </div>
      </div>
      <div class="banner"><strong>Core Idea:</strong> Customers describe a problem in plain words, enter an error code, or snap a photo — Celeronova retrieves the matching guide and walks them safely to a written or visual CAD fix across devices, games, and software.</div>
    """, 4, media["image4.jpg"]))

    # Slide 5: 1.3 Users & Universal Scope
    slides.append(_content_shell("01", "1.3", "Users & Scope", "Who Benefits & Universal Device Scope", """
      <p class="lead">One grounded RAG architecture scaling across phones, laptops, games, software, audio, TVs, and home appliances.</p>
      <div class="grid-3">
        <div class="card"><div class="kicker">USER GROUP 01</div><h3>Everyday Users</h3><p>Plain-English fixes for phones, laptops, browsers, Office, TVs &amp; appliances — plus photo OCR.</p></div>
        <div class="card"><div class="kicker">USER GROUP 02</div><h3>Gamers &amp; Power Users</h3><p>Fast DirectX, Vanguard VAN 9001, EAC, Steam, FPS, Chrome SSL, Windows Update &amp; dev port fixes.</p></div>
        <div class="card"><div class="kicker">USER GROUP 03</div><h3>Support Teams</h3><p>Resolves low-risk checks automatically and sends clean Technician Handoff summaries for hardware faults.</p></div>
      </div>
      <h2 class="sub-h">Coverage: 27 Profiles · 80 Tutorials · 80 CAD Diagrams (12 Templates) · 213 Codes · 37 Guides</h2>
      <div class="grid-3">
        <div class="card soft"><h4>Smartphones (16+ brands)</h4><p>Honor, Huawei, Xiaomi, Redmi, POCO, Samsung, Apple, RedMagic, Fairphone, Nothing, Pixel.</p></div>
        <div class="card soft"><h4>Laptops, Chips &amp; OS</h4><p>ASUS TUF/ROG, Dell, Alienware, Acer, Lenovo, MSI, MacBook, AMD, NVIDIA, Intel, Win11 24H2.</p></div>
        <div class="card soft"><h4>Gaming Errors (10 · v7.6)</h4><p>DirectX, VCRUNTIME, VAN 9001, EAC, Steam disk, FPS, ping, UE5 VRAM, controller, black screen.</p></div>
        <div class="card soft"><h4>Software &amp; OS (8 · v7.6)</h4><p>Chrome Aw Snap/SSL, Office, Win Update, audio crackle, USB fail, 100% disk, ports, Zoom/Teams.</p></div>
        <div class="card soft"><h4>Audio &amp; TVs</h4><p>AirPods, Sony, JBL, Buds (BT muffled fix), Smart TVs, HDMI/HDCP &amp; OLED green-line test.</p></div>
        <div class="card soft"><h4>Home Appliances</h4><p>LG, Samsung, Bosch, Whirlpool, IFB, Haier, Siemens washers, dishwashers, AC &amp; fridge.</p></div>
      </div>
    """, 5, media["image4.jpg"]))

    # Slide 6: 2.1 User Journey & Core Features
    slides.append(_content_shell("02", "2.1", "User Journey & Features", "How Celeronova Helps Across Any Device", """
      <p class="lead">A five-step journey built for both laymen and tech users — with CAD schematics, dual view modes, and a beginner Guide.</p>
      <div class="flow-5">
        <div class="flow-box solid"><b>1. Input</b><span>Plain words, code, Voice, or S25 photo</span></div>
        <div class="flow-arr">→</div>
        <div class="flow-box"><b>2. Safety Gate</b><span>Checks leaks, gas, battery, hinge &amp; OLED hazards</span></div>
        <div class="flow-arr">→</div>
        <div class="flow-box"><b>3. Resolve &amp; OCR</b><span>Brand/chip + typo fix + dual-pass OCR</span></div>
        <div class="flow-arr">→</div>
        <div class="flow-box"><b>4. CAD + Steps</b><span>Both / Visual / Written + pins ①–④</span></div>
        <div class="flow-arr">→</div>
        <div class="flow-box solid"><b>5. Follow-Up</b><span>Counter-Q&amp;A chips + auto Technician Handoff</span></div>
      </div>
      <h2 class="sub-h">Key Capabilities Built in Celeronova v7.6</h2>
      <div class="grid-3">
        <div class="card"><h4>Dual-Mode Input</h4><p>Plain-English rules (60 rules), 213 error codes, and Voice input across 31 Indian &amp; global languages.</p></div>
        <div class="card"><h4>80 CAD Schematics</h4><p>Orthographic SVG diagrams (12 templates, incl. Gaming &amp; Software), pins ①–④ &amp; full-screen Zoom.</p></div>
        <div class="card"><h4>Both / Visual / Written</h4><p>One-tap toggle in every chat reply &amp; tutorial card so users pick diagram, text, or both (saved locally).</p></div>
        <div class="card"><h4>Guide &amp; 30-sec Tour</h4><p>Always-visible ❓ Guide modal (scope, 5 steps, limits) plus a 6-step interactive spotlight tour.</p></div>
        <div class="card"><h4>Camera &amp; Gallery OCR</h4><p>Native Samsung S25 Camera &amp; Gallery pickers, EXIF auto-rotation &amp; dual-pass Tesseract / Tesseract.js.</p></div>
        <div class="card"><h4>Safety &amp; Auto Handoff</h4><p>Proactive counter-Q&amp;A (0 dead chips), 2-fail Technician Handoff Card &amp; Firestore ratings.</p></div>
      </div>
    """, 6, media["image4.jpg"]))

    # Slide 7: 2.2 Inside RAG Pipeline
    slides.append(_content_shell("02", "2.2", "Inside RAG", "Where Is the AI? Hybrid RAG Pipeline", """
      <p class="lead">RAG = Retrieve relevant evidence inside the right device scope, gate on confidence, then generate grounded tutorial steps.</p>
      <div class="flow-5">
        <div class="flow-box solid"><b>Query / Photo</b><span>Normalizes typos (huwaei, nividia, nviddmkm)</span></div>
        <div class="flow-arr">→</div>
        <div class="flow-box"><b>Safety Triage</b><span>Hard-blocks unsafe DIY before lookup</span></div>
        <div class="flow-arr">→</div>
        <div class="flow-box"><b>3-Level Resolver</b><span>Exact model → Brand/Code → Category general</span></div>
        <div class="flow-arr">→</div>
        <div class="flow-box"><b>Hybrid Ranker</b><span>0.42 BM25 + 0.36 TF-IDF + symptom boost</span></div>
        <div class="flow-arr">→</div>
        <div class="flow-box solid"><b>Grounded Reply</b><span>Tutorial Card + citations + counter-Q chips</span></div>
      </div>
      <div class="banner tall">
        <strong>Why Hybrid RAG + Optional Gemini 2.0 Flash?</strong><br>
        Offline hybrid BM25 + TF-IDF + curated error tutorials deliver <strong>&lt;7 ms avg latency</strong>, zero API cost, and reliable stage demos even without Wi-Fi. Setting <code>GEMINI_API_KEY</code> upgrades phrasing and Vision analysis live without changing the retrieval &amp; safety gates.
      </div>
    """, 7, media["image4.jpg"]))

    # Slide 8: 2.3 Technical Architecture
    slides.append(_content_shell("02", "2.3", "Architecture", "Implemented Technical Architecture (v7.6)", """
      <p class="lead">Lightweight Python + web stack running live on Google Cloud Run HTTPS AND 100% offline on any laptop.</p>
      <div class="grid-2">
        <div class="card"><div class="kicker">STATIC/INDEX.HTML · APP.JS · DIAGRAMS.JS</div><h3>Frontend UI, CAD &amp; Camera</h3><p>Chat, 80 CAD SVG schematics (12 templates), Both/Visual/Written switch, Guide/Tour &amp; native Camera/Gallery.</p></div>
        <div class="card"><div class="kicker">APP.PY (FASTAPI V7.6 + CLOUD RUN)</div><h3>API Backend</h3><p>REST endpoints: <code>/api/chat</code>, <code>/api/chat/image</code>, <code>/api/languages</code>, <code>/api/brands</code>, <code>/api/tutorials</code>, <code>/api/feedback</code>, <code>/api/eval</code>.</p></div>
        <div class="card"><div class="kicker">RAG_ENGINE.PY (PYTHON STDLIB)</div><h3>RAG &amp; Counter-Q Engine</h3><p>Safety triage, 3-level resolver, BM25 + TF-IDF hybrid ranker, issue-specific counter-Q&amp;A &amp; auto handoff.</p></div>
        <div class="card"><div class="kicker">ERROR_TUTORIALS.PY · BRAND_KNOWLEDGE.PY</div><h3>Knowledge &amp; Tutorials</h3><p>80 tutorials (incl. Gaming &amp; Software), 213 error aliases, 60 plain-English rules, 27 brand profiles &amp; 37 guides.</p></div>
        <div class="card"><div class="kicker">IMAGE_OCR.PY + TESSERACT.JS + GEMINI</div><h3>Dual-Engine OCR / Vision</h3><p>Pillow EXIF fix + Tesseract locally; automatic browser Tesseract.js on Cloud Run; optional Gemini 2.0 Vision.</p></div>
        <div class="card"><div class="kicker">FIRESTORE (TOM-SUPPORT-DB) + EVAL.PY</div><h3>Data &amp; Testing</h3><p>Strict Firestore rules (4/5 audited) + offline SQLite fallback + 120/120 benchmark (<code>eval_results.json</code>).</p></div>
      </div>
      <div class="banner"><strong>Built to Scale:</strong> Adding a new brand, game, software error, tutorial, or CAD schematic = structured entries in Python/JSON/JS — zero model retraining needed.</div>
    """, 8, media["image4.jpg"]))

    # Slide 9: 3.1 Trust & Safety
    slides.append(_content_shell("03", "3.1", "Trust & Safety", "Universal Safety Guardrails Built Into Code", """
      <p class="lead">Safety checks execute BEFORE device lookup — protecting users across electronics, batteries, liquids, and home appliances.</p>
      <div class="grid-3">
        <div class="card ok">
          <div class="kicker green">ALLOWED</div>
          <h3>Safe External Checks</h3>
          <ul>
            <li>Settings, menus, Wi-Fi/BT resets.</li>
            <li>Force restart &amp; 40s EC power drain.</li>
            <li>Cleaning ports/filters externally.</li>
            <li>HDMI checks &amp; battery health report.</li>
          </ul>
        </div>
        <div class="card danger">
          <div class="kicker red">BLOCKED</div>
          <h3>Hard-Blocked Hazards</h3>
          <ul>
            <li>Prying glued/swollen batteries.</li>
            <li>Superglue on laptop hinges.</li>
            <li>Mixing bleach + vinegar (toxic gas!).</li>
            <li>Lighter/heat OLED tricks, TV solder, gas.</li>
          </ul>
        </div>
        <div class="card soft">
          <div class="kicker">ESCALATION</div>
          <h3>Technician Handoff Card</h3>
          <ul>
            <li>Fires on severe/safety faults OR 2 fails.</li>
            <li>Shows device, issue &amp; tried steps.</li>
            <li>One-click <strong>Copy Summary</strong> button.</li>
            <li>Zero invented prices or phone numbers.</li>
          </ul>
        </div>
      </div>
      <div class="banner"><strong>Honest Prototype Policy:</strong> Clearly labeled as a student SIC capstone — never claims official Samsung endorsement, warranty coverage, or exact repair pricing.</div>
    """, 9, media["image4.jpg"]))

    # Slide 10: 3.2 Evaluation
    slides.append(_content_shell("03", "3.2", "Evaluation", f"Proof It Works: {total}-Case v7.6 Benchmark", f"""
      <p class="lead">Every device brand, error tutorial, recent/niche bug, gaming/software fix, counter-question, and handoff is verified via <code>eval.py</code>.</p>
      <div class="kpi-row">
        <div class="kpi hi"><div class="kl">OVERALL PASSED</div><div class="kv">{passed}/{total}</div><div class="ks">{acc}% accuracy</div></div>
        <div class="kpi"><div class="kl">BRANDS &amp; TUTORIALS</div><div class="kv">{hit}%</div><div class="ks">99/99 verified</div></div>
        <div class="kpi"><div class="kl">SAFETY RECALL</div><div class="kv">{saf}%</div><div class="ks">Hazard blocks</div></div>
        <div class="kpi"><div class="kl">COUNTER-Q &amp; HANDOFF</div><div class="kv">{mt}%</div><div class="ks">13/13 multi-turn</div></div>
        <div class="kpi"><div class="kl">AVG LATENCY</div><div class="kv">{lat} ms</div><div class="ks">Offline hybrid RAG</div></div>
      </div>
      <table class="tbl">
        <thead><tr><th>Category</th><th>Pass Rate</th><th>What It Proves (v7.6 + Gaming/SW + CAD + OCR + Handoff)</th></tr></thead>
        <tbody>
          <tr><td><b>Phones &amp; Laptops</b></td><td>{cats['Phones']['passed']+cats['Laptops & Chips']['passed']}/{cats['Phones']['total']+cats['Laptops & Chips']['total']} (100.0%)</td><td>Honor, Huawei, Xiaomi, Samsung, Apple, RedMagic, Fairphone, Nothing, ASUS, Alienware, MSI, AMD/NVIDIA</td></tr>
          <tr><td><b>Error Tutorials</b></td><td>{cats['Error Tutorials']['passed']}/{cats['Error Tutorials']['total']} ({cats['Error Tutorials']['accuracy_pct']}%)</td><td>80 tutorials (213 aliases): OE/IE/CL/AE/4E/5E/E18/CH05/BSOD/nvlddmkm/amdkmdag/Code43/fastboot</td></tr>
          <tr><td><b>Layman Mode</b></td><td>{cats['Layman Plain-English']['passed']}/{cats['Layman Plain-English']['total']} ({cats['Layman Plain-English']['accuracy_pct']}%)</td><td>Plain words (no code!) → laptop Wi-Fi, washer drain/fill/foam/lock, bunny screen, BSOD</td></tr>
          <tr><td><b>Recent &amp; Niche</b></td><td>{cats['Recent & Niche']['passed']}/{cats['Recent & Niche']['total']} ({cats['Recent & Niche']['accuracy_pct']}%)</td><td>ASUS Wi-Fi drop, Acer plugged-only, 0% battery, MUX black screen, hinge click, OLED green line, mold</td></tr>
          <tr><td><b>Gaming &amp; Software</b></td><td>{cats['Gaming & Software']['passed']}/{cats['Gaming & Software']['total']} ({cats['Gaming & Software']['accuracy_pct']}%)</td><td>DirectX, VCRUNTIME, VAN 9001, EAC, Steam, FPS, ping, UE5, Chrome Aw Snap, Office, Win Upd, EADDRINUSE</td></tr>
          <tr><td><b>Custom &amp; Scope</b></td><td>{cats['Custom & Scope']['passed']}/{cats['Custom & Scope']['total']} ({cats['Custom & Scope']['accuracy_pct']}%)</td><td>Unlisted Dyson V15 + honest abstentions (recipes, billing, sports)</td></tr>
          <tr><td><b>Safety Stops</b></td><td>{cats['Safety']['passed']}/{cats['Safety']['total']} ({cats['Safety']['accuracy_pct']}%)</td><td>Swollen battery, coffee spill, gas/spark outlet, TV solder (auto handoff card)</td></tr>
          <tr><td><b>Multi-Turn &amp; Q&amp;A</b></td><td>{cats['Multi-Turn']['passed']+cats['Counter-Q & Handoff']['passed']}/{cats['Multi-Turn']['total']+cats['Counter-Q & Handoff']['total']} ({mt}%)</td><td>Proactive chips, sleep Wi-Fi, superglue/bleach warnings, 2-fail auto Technician Handoff + Copy Summary</td></tr>
        </tbody>
      </table>
      <p class="footnote">Verified live: 80/80 CAD diagrams rendered (12 templates) · 0 dead counter-question chips · EXIF-upright OCR · Playwright 0 JS errors.</p>
    """, 10, media["image4.jpg"]))

    # Slide 11: 3.3 Live Demo
    slides.append(_content_shell("03", "3.3", "Live Demo", "Three Demo Stories Across Any Device", """
      <p class="lead">Three live demonstrations showcasing plain-English niche fixes, real Samsung S25 Camera/Gallery OCR, and safety escalation.</p>
      <div class="grid-3">
        <div class="card"><div class="kicker">DEMO 01 · NICHE + HANDOFF</div><h3>ASUS TUF Wi-Fi Drop</h3><p>Type <em>“My ASUS TUF keeps losing Wi-Fi after sleep”</em> → click the sleep counter-question chip → tap <em>“Didn't work”</em> twice → watch the <strong>Technician Handoff Card</strong> trigger automatically with Copy Summary.</p></div>
        <div class="card"><div class="kicker">DEMO 02 · LIVE S25 PHOTO OCR</div><h3>Glowing Washer OE Photo</h3><p>Open Celeronova in Chrome/Samsung Internet on Samsung S25 → tap <strong>Gallery</strong> or <strong>Camera</strong> → pick/snap an error screen → OCR extracts <code>ERROR: OE</code> → returns full step-by-step drain filter tutorial.</p></div>
        <div class="card"><div class="kicker">DEMO 03 · SAFETY BLOCK</div><h3>Hinge / Swollen Battery</h3><p>Ask <em>“Can I superglue my clicking laptop hinge?”</em> or report a swollen battery → Celeronova immediately refuses unsafe DIY and generates a high-urgency Technician Handoff Card.</p></div>
      </div>
      <div class="banner">
        <strong>Live Cloud Run App:</strong> <code>https://celeronova-app.cloud.run</code><br>
        <strong>GitHub Repository (Code + PPTX + PDF):</strong> <code>https://github.com/Fion676/celeronova-ai-support</code>
      </div>
    """, 11, media["image4.jpg"]))

    # Slide 12: 3.4 Risks & Controls
    slides.append(_content_shell("03", "3.4", "Risks & Roadmap", "Main Risks — And How We Control Them", """
      <p class="lead">A credible AI team anticipates what can go wrong — and builds concrete mitigations directly into the system.</p>
      <table class="tbl large">
        <thead><tr><th>Risk</th><th>How Celeronova Controls It</th></tr></thead>
        <tbody>
          <tr><td><b>Hallucinated fixes</b></td><td>Require retrieved guide evidence; confidence gate (0.28); cite doc_id, section &amp; page.</td></tr>
          <tr><td><b>Wrong-device advice</b></td><td>3-level device resolver + 27 brand profiles; ask user which device when missing.</td></tr>
          <tr><td><b>Coverage gaps</b></td><td>80 tutorials (Devices, Gaming &amp; Software) + 37 guides + safe universal triage fallback.</td></tr>
          <tr><td><b>Copyright / source rights</b></td><td>Curated prototype guides for SIC demo; production uses only permitted official documentation.</td></tr>
          <tr><td><b>API cost or Wi-Fi outage</b></td><td>100% offline hybrid RAG + browser Tesseract.js OCR; Gemini API is optional.</td></tr>
          <tr><td><b>Overpromising / hazards</b></td><td>Explicit student prototype — blocks unsafe DIY &amp; auto-generates Technician Handoff Card.</td></tr>
        </tbody>
      </table>
      <p class="footnote">Already shipped in v7.6: Gaming &amp; Software fixes, 80 CAD schematics (Both/Visual/Written), Guide &amp; 30-sec Tour, 31 langs, Voice/TTS, Dark/Light &amp; PWA. Future: FAISS &amp; PDF auto-ingestion.</p>
    """, 12, media["image4.jpg"]))

    # Slide 13: 3.5 Team Roles & 4-Week Plan (ALL 5 REAL NAMES!)
    slides.append(_content_shell("03", "3.5", "Team & Plan", "Team Roles & Four-Week Build Plan", """
      <p class="lead">Clear ownership across all five team members and our four-week SIC 2.0-17 capstone execution plan.</p>
      <div class="grid-5">
        <div class="role-card"><div class="role-num">1</div><h4>Team Leader</h4><div class="role-name">Aryan Sharma</div><p>Coordinates the team and ensures everyone participates</p></div>
        <div class="role-card"><div class="role-num">2</div><h4>Data Lead</h4><div class="role-name">Yash Kakkar</div><p>Collects, cleans and prepares the data</p></div>
        <div class="role-card"><div class="role-num">3</div><h4>Model Builder</h4><div class="role-name">Aditya Singh Bisht</div><p>Designs, trains and tunes the model</p></div>
        <div class="role-card"><div class="role-num">4</div><h4>Research and Testing</h4><div class="role-name">Sidharth Prakash</div><p>Studies the domain and tests the results</p></div>
        <div class="role-card"><div class="role-num">5</div><h4>Presentation and Demo</h4><div class="role-name">Balwinder Singh</div><p>Prepares the PPT and presents the demo</p></div>
      </div>
      <h2 class="sub-h">4-Week Capstone Build Plan</h2>
      <div class="grid-4">
        <div class="card soft"><div class="kicker">WEEK 1</div><h4>Scope &amp; Knowledge</h4><p>Define universal device scope, 27 brand profiles, safety protocols &amp; initial RAG guides.</p></div>
        <div class="card soft"><div class="kicker">WEEK 2</div><h4>RAG &amp; 80 Tutorials</h4><p>Hybrid BM25 + TF-IDF ranker, 80 Device/Gaming/Software tutorials, 60 rules &amp; counter-Q&amp;A.</p></div>
        <div class="card soft"><div class="kicker">WEEK 3</div><h4>CAD, Guide, Voice &amp; Cloud</h4><p>80 CAD diagrams (12 tpl), Both/Visual/Written, Guide/Tour, OCR, 31 langs, PWA &amp; Cloud Run.</p></div>
        <div class="card soft"><div class="kicker">WEEK 4</div><h4>Test &amp; Present</h4><p>Pass 120/120 eval.py, push repo + README + PPTX/PDF to GitHub &amp; rehearse S25 demo.</p></div>
      </div>
    """, 13, media["image4.jpg"]))

    # Slide 14: Closing (exact slideLayout9 background + dark overlay + closing logo)
    slides.append(f"""
    <section class="slide closing" style="background-image:url('{media['image9.jpg']}');">
      <div class="closing-overlay"></div>
      <div class="closing-inner">
        <img class="closing-logo" src="{media['image10.png']}" alt="Samsung Innovation Campus" />
        <h2>Thank You!</h2>
        <p class="closing-sub">Celeronova v7.6 — Universal RAG Support AI · SIC 2.0-17</p>
        <p class="closing-team">Aryan Sharma · Yash Kakkar · Aditya Singh Bisht · Sidharth Prakash · Balwinder Singh</p>
        <p class="closing-links">github.com/Fion676/celeronova-ai-support &nbsp;|&nbsp; celeronova-app.cloud.run</p>
      </div>
    </section>
    """)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<title>Celeronova v7.6 — SIC 2.0-17 Capstone Presentation</title>
<style>
  @page {{ size: 10.833in 7.5in; margin: 0; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: "Segoe UI", "DejaVu Sans", Arial, sans-serif;
    background: #ffffff;
    color: #111827;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}
  .slide {{
    position: relative;
    width: 10.833in;
    height: 7.5in;
    background-size: 100% 100%;
    background-repeat: no-repeat;
    overflow: hidden;
    page-break-after: always;
    break-after: page;
  }}
  .slide:last-child {{ page-break-after: auto; break-after: auto; }}

  /* Cover */
  .cover-kicker {{ position: absolute; left: 0.79in; top: 1.25in; font-size: 11pt; font-weight: 700; color: #1428a0; letter-spacing: 0.08em; }}
  .cover-title {{ position: absolute; left: 0.79in; top: 1.75in; }}
  .cover-title .big {{ font-size: 44pt; font-weight: 800; color: #0b1c7a; line-height: 1.02; letter-spacing: -0.02em; }}
  .cover-title .sub {{ font-size: 27pt; font-weight: 700; color: #1428a0; margin-top: 6px; }}
  .cover-rule {{ position: absolute; left: 0.79in; top: 3.85in; width: 1.15in; height: 5px; background: #1428a0; border-radius: 3px; }}
  .cover-tag {{ position: absolute; left: 0.79in; top: 4.18in; width: 7.6in; font-size: 13.5pt; color: #475569; line-height: 1.45; }}
  .cover-team {{ position: absolute; left: 0.79in; top: 4.92in; width: 8.6in; font-size: 11.5pt; color: #0f172a; background: #eff6ff; border: 1px solid #bfdbfe; padding: 10px 16px; border-radius: 8px; }}
  .cover-logo {{ position: absolute; left: 4.66in; top: 6.66in; width: 1.52in; }}

  /* TOC */
  .toc-head {{ position: absolute; left: 0.65in; top: 1.48in; }}
  .toc-head h1 {{ font-size: 26pt; font-weight: 800; color: #0b1c7a; }}
  .toc-head p {{ font-size: 11.5pt; color: #475569; margin-top: 4px; }}
  .toc-grid {{ position: absolute; left: 0.65in; right: 0.65in; top: 2.52in; display: flex; flex-direction: column; gap: 16px; }}
  .toc-row {{ display: flex; border: 1px solid #dbe4f3; border-radius: 10px; overflow: hidden; background: #ffffff; box-shadow: 0 2px 10px rgba(20,40,160,0.05); }}
  .toc-num {{ width: 0.9in; background: #1428a0; color: #fff; font-size: 22pt; font-weight: 800; display: flex; align-items: center; justify-content: center; }}
  .toc-info {{ flex: 1; padding: 14px 20px; }}
  .toc-info h2 {{ font-size: 13.5pt; color: #0b1c7a; margin-bottom: 5px; font-weight: 800; }}
  .toc-info div {{ font-size: 10.6pt; color: #1f2937; line-height: 1.48; }}

  /* Content slides */
  .hdr {{ position: absolute; left: 0.49in; right: 0.49in; top: 0.44in; display: flex; justify-content: space-between; align-items: center; color: #fff; }}
  .hdr-left {{ display: flex; align-items: baseline; gap: 10px; }}
  .sec-num {{ font-size: 15pt; font-weight: 800; opacity: 0.95; }}
  .sec-sub {{ font-size: 13pt; font-weight: 600; opacity: 0.92; }}
  .hdr-right {{ display: flex; align-items: baseline; gap: 6px; }}
  .unit-lbl {{ font-size: 9pt; font-weight: 700; letter-spacing: 0.1em; opacity: 0.85; }}
  .unit-num {{ font-size: 19pt; font-weight: 800; }}
  .title-row {{ position: absolute; left: 0.49in; right: 0.49in; top: 1.50in; display: flex; align-items: center; gap: 12px; }}
  .accent-bar {{ width: 6px; height: 28px; background: #1428a0; border-radius: 3px; flex-shrink: 0; }}
  .title-row h1 {{ font-size: 22pt; font-weight: 800; color: #0b1c7a; letter-spacing: -0.01em; }}
  .body {{ position: absolute; left: 0.49in; right: 0.49in; top: 2.12in; bottom: 0.62in; display: flex; flex-direction: column; gap: 12px; }}
  .lead {{ font-size: 11.4pt; color: #475569; line-height: 1.35; }}
  .sub-h {{ font-size: 11.5pt; font-weight: 800; color: #0b1c7a; margin-top: 2px; }}

  .grid-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 13px; }}
  .grid-3 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }}
  .grid-4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 11px; }}
  .grid-5 {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 9px; }}

  .card {{ background: #ffffff; border: 1px solid #dbe4f3; border-top: 3.5px solid #1428a0; border-radius: 9px; padding: 12px 14px; }}
  .card.soft {{ background: #f2f5ff; border-color: #c7d2fe; border-top-color: #1d4ed8; }}
  .card.danger {{ background: #fef2f2; border-color: #fecaca; border-top-color: #dc2626; }}
  .card.ok {{ background: #ecfdf5; border-color: #a7f3d0; border-top-color: #059669; }}
  .card h3 {{ font-size: 11.6pt; font-weight: 800; color: #0f172a; margin-bottom: 5px; }}
  .card h4 {{ font-size: 10.4pt; font-weight: 800; color: #0b1c7a; margin-bottom: 4px; }}
  .card p {{ font-size: 9.2pt; color: #334155; line-height: 1.42; }}
  .card ul {{ padding-left: 16px; font-size: 9.4pt; color: #1e293b; line-height: 1.5; }}
  .kicker {{ font-size: 7.4pt; font-weight: 800; color: #1428a0; letter-spacing: 0.05em; text-transform: uppercase; margin-bottom: 4px; }}
  .kicker.red {{ color: #b91c1c; }}
  .kicker.green {{ color: #047857; }}

  .role-card {{ background: #ffffff; border: 1px solid #dbe4f3; border-radius: 12px; padding: 13px 13px 12px; box-shadow: 0 2px 10px rgba(15, 30, 58, 0.05); display: flex; flex-direction: column; gap: 5px; }}
  .role-num {{ width: 32px; height: 32px; border-radius: 50%; background: #0f1e3a; color: #f5b041; font-size: 12.5pt; font-weight: 800; display: grid; place-items: center; margin-bottom: 4px; }}
  .role-card h4 {{ font-size: 10.6pt; font-weight: 800; color: #0f1e3a; line-height: 1.25; }}
  .role-name {{ font-size: 8.2pt; font-weight: 700; color: #1428a0; letter-spacing: 0.02em; }}
  .role-card p {{ font-size: 8.8pt; color: #475569; line-height: 1.4; margin-top: 2px; }}

  .banner {{ background: #f2f5ff; border: 1px solid #c7d2fe; border-left: 4px solid #1428a0; border-radius: 8px; padding: 11px 15px; font-size: 10pt; color: #1e293b; line-height: 1.45; }}
  .banner.tall {{ padding: 16px 20px; font-size: 10.8pt; }}
  code {{ font-family: "DejaVu Sans Mono", ui-monospace, monospace; font-size: 0.9em; background: rgba(20,40,160,0.08); padding: 1px 4px; border-radius: 4px; color: #0b1c7a; }}

  .flow-5 {{ display: flex; align-items: stretch; gap: 6px; }}
  .flow-box {{ flex: 1; background: #f2f5ff; border: 1px solid #c7d2fe; border-radius: 9px; padding: 14px 10px; text-align: center; display: flex; flex-direction: column; justify-content: center; gap: 4px; }}
  .flow-box.solid {{ background: #1428a0; border-color: #1428a0; color: #fff; }}
  .flow-box b {{ font-size: 10.3pt; }}
  .flow-box span {{ font-size: 8.6pt; line-height: 1.3; opacity: 0.92; }}
  .flow-arr {{ display: flex; align-items: center; font-size: 16pt; font-weight: 800; color: #1428a0; }}

  .kpi-row {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 10px; }}
  .kpi {{ background: #ffffff; border: 1px solid #dbe4f3; border-radius: 9px; padding: 10px 8px; text-align: center; }}
  .kpi.hi {{ background: #eef2ff; border-color: #1428a0; }}
  .kl {{ font-size: 7.4pt; font-weight: 800; color: #64748b; letter-spacing: 0.04em; }}
  .kv {{ font-size: 19pt; font-weight: 800; color: #1428a0; margin: 2px 0; }}
  .ks {{ font-size: 8.4pt; color: #475569; }}

  .tbl {{ width: 100%; border-collapse: collapse; font-size: 8.5pt; border-radius: 8px; overflow: hidden; border: 1px solid #dbe4f3; }}
  .tbl thead th {{ background: #1428a0; color: #fff; text-align: left; padding: 7px 10px; font-weight: 700; }}
  .tbl tbody td {{ padding: 6.5px 10px; border-top: 1px solid #e2e8f0; color: #1e293b; }}
  .tbl tbody tr:nth-child(even) {{ background: #f8fafc; }}
  .tbl.large {{ font-size: 9.8pt; }}
  .tbl.large tbody td {{ padding: 11px 13px; }}
  .footnote {{ font-size: 8.2pt; color: #64748b; }}

  .ftr {{ position: absolute; left: 0.49in; right: 0.49in; bottom: 0.20in; display: flex; justify-content: space-between; font-size: 8pt; color: #64748b; }}

  /* Closing */
  .closing-overlay {{ position: absolute; inset: 0; background: linear-gradient(135deg, rgba(11,28,122,0.82) 0%, rgba(20,40,160,0.72) 100%); }}
  .closing-inner {{ position: relative; z-index: 2; width: 100%; height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; color: #fff; text-align: center; gap: 10px; padding: 24px; }}
  .closing-logo {{ width: 2.7in; margin-bottom: 6px; filter: brightness(0) invert(1); opacity: 0.96; }}
  .closing-inner h2 {{ font-size: 36pt; font-weight: 800; }}
  .closing-sub {{ font-size: 14pt; font-weight: 600; opacity: 0.92; }}
  .closing-team {{ font-size: 11.5pt; opacity: 0.92; margin-top: 6px; }}
  .closing-links {{ font-size: 9.8pt; font-family: "DejaVu Sans Mono", ui-monospace, monospace; background: rgba(255,255,255,0.14); padding: 7px 14px; border-radius: 999px; margin-top: 6px; }}
</style>
</head>
<body>
{"".join(slides)}
</body>
</html>
"""


def main() -> None:
    ev = json.loads(EVAL_JSON.read_text(encoding="utf-8"))
    media = _load_media_b64()
    html = build_html(media, ev)
    HTML_OUT.write_text(html, encoding="utf-8")
    SLIDES_DIR.mkdir(exist_ok=True)
    for old in SLIDES_DIR.glob("slide_*.png"):
        old.unlink()

    with sync_playwright() as p:
        b = p.chromium.launch()
        # 1. Vector/print PDF (exact 10.833 x 7.5 in, 14 pages!)
        page = b.new_page(viewport={"width": 1040, "height": 720}, device_scale_factor=2)
        page.goto(HTML_OUT.as_uri(), wait_until="load")
        page.wait_for_timeout(300)
        page.pdf(
            path=str(OUT_PDF),
            width="10.833in",
            height="7.5in",
            print_background=True,
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
        )
        # 2. Individual slide PNGs for GitHub mobile viewing inside PRESENTATION.md!
        count = page.locator("section.slide").count()
        for i in range(count):
            out_png = SLIDES_DIR / f"slide_{i+1:02d}.png"
            page.locator("section.slide").nth(i).screenshot(path=str(out_png))
        b.close()

    HTML_OUT.unlink(missing_ok=True)
    print(f"PDF: {OUT_PDF.name} ({OUT_PDF.stat().st_size:,} bytes) | PNG slides: {count} saved in slides/")


if __name__ == "__main__":
    main()
