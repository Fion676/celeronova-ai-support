# Celeronova v8.6.0 — Universal Open-World Device, Gaming & Software Support AI (RAG + $0 Commercial-Safe Adapters + Safety Guardrails)

**Samsung Innovation Campus (SIC 2.0-17) · AI Capstone Project**

> **Disclaimer:** Student concept prototype built for the Samsung Innovation Campus (SIC) AI course. Educational reference only — not an official manufacturer service manual, CAD file, warranty promise, price quote, or endorsement of any listed brand.

---

## Live Demo, Presentation & Team
- **Live Web App (Open in Chrome / Samsung Internet):** https://celeronova-app.cloud.run
- **View Slides Directly in GitHub (Mobile & Desktop):** [`PRESENTATION.md`](./PRESENTATION.md) *(all 14 official SIC-template slides as crisp images!)*
- **Presentation PDF (GitHub Web, Phone, Print):** [`Celeronova_RAG_Assistant_SIC_Capstone.pdf`](./Celeronova_RAG_Assistant_SIC_Capstone.pdf)
- **Editable PowerPoint (PPTX):** [`Celeronova_RAG_Assistant_SIC_Capstone.pptx`](./Celeronova_RAG_Assistant_SIC_Capstone.pptx) *(download and open in PowerPoint / Google Slides / WPS Office)*
- **Automated Benchmark Results:** [`eval_results.json`](./eval_results.json) (**120 / 120 passed — 100.0%**) · **Unit Tests:** `python3 -m unittest discover -s tests -v` *(25 / 25 passed)*

### Team Members & Roles
1. **Aryan Sharma** — **Team Leader**: Coordinates the team and ensures everyone participates
2. **Yash Kakkar** — **Data Lead**: Collects, cleans and prepares the data
3. **Aditya Singh Bisht** — **Model Builder**: Designs, trains and tunes the model
4. **Sidharth Prakash** — **Research and Testing**: Studies the domain and tests the results
5. **Balwinder Singh** — **Presentation and Demo**: Prepares the PPT and presents the demo

---

## The Problem & The Idea
Customers struggle to troubleshoot phones, tablets, laptops, PCs, games, software, and home appliances because manuals are buried, generic web advice misses device-specific steps, and everyday users don't know cryptic error codes.

**Celeronova** solves this with a grounded **Retrieval-Augmented Generation (RAG)** support assistant built for **both Normal Users (layman) and Technicians**:
- **Universal Open-World Tech Support Engine (v8.6–v8.7):** Hybrid parser (`device_parser.py`) identifies **any device worldwide** (including unlisted brands like ZTE, TP-Link, Canon, etc.), auto-fixes typos, strips symptoms/error codes before lookup, separates `app_or_game` from hardware, and handles pure software/gaming errors (`VAN 9001`, `0x80070002`, `DirectX 0x887A0005`). `universal_tutorial.py` delivers engine- & OEM-aware steps (`ASUS Armoury Crate`/`G-Helper`, `Lenovo Vantage`, `Alienware Command Center`, `Unreal Engine 5`, `Unity`) with a `Tools / Time / Risk` summary box and zero fabricated hardware specs.
- **100% Commercial-Safe $0 Data Stack (`spec_adapters.py` + `device_resolver.py`, v8.5–v8.7):** Runs `Repair.wiki` (`CC BY 3.0`), `Wikimedia` (Wikipedia + Wikidata `CC0` / `CC BY-SA 4.0` with anti-namesake & model-number lock), optional `EU EPREL` (`EPREL_API_KEY`, skipped silently when unset), and `SoftwareIntelAdapter` (Wikipedia/Wikidata SW/game `P408`/`P856` + free **Apple iTunes Search API** with App Store link attribution — never Google Play scraping) **concurrently** (`ThreadPoolExecutor`, `3.5s` timeout). Optional **`ENABLE_GEMINI_SEARCH_GROUNDING`** (default `false` in `.env.example`) detects brand-new releases (e.g., Dec 2026+ launches like *Silver Palace* before Wikipedia pages exist), caches grounded results for **14 days** in `ttl_cache.py`, and degrades silently to the free stack when `false` or when `GEMINI_API_KEY` is unset. Backed by a pure-Python JSON TTL cache (`14d` public sources, `24h` normalized queries/tutorials). Zero paid or non-commercial API dependencies.
- **Deterministic Safety Middleware (`safety_guardrails.py`, v8.3–v8.6):** Pre-check & post-check interceptor (`check_safety_hazard()`) runs **before** adapters/RAG/LLM calls on `/api/chat` and `/api/chat/image` to force `ESCALATE_CERTIFIED_TECH` with external safe checks only for refrigerant/gas leaks, 110–240 V mains/inverter boards, microwave HV capacitors, PC PSU high-voltage capacitors, laser-printer fuser hazards, and swollen/punctured lithium-ion batteries.
- **One-Time Terms & Liability Gate (`static/compliance_ui.js`, v8.3):** Requires users to acknowledge safety & OEM-verification terms once (persisted in `localStorage`).
- **Dual Mode + Model-Accurate Blueprints (v8.0–v8.2):** Toggle between **Normal User** and **Technician** modes with external + internal teardown schematics covering all **27 `BRAND_PROFILES`**, **OPPO Find X10 / Pro Max**, and **Tablets (`Galaxy Tab S9`, `iPad Air 11" M3`)**, plus `GET /api/specs/lookup`.
- Describe an issue in **plain everyday words** or **speak with the mic** in **31 languages** (incl. English, Hindi, Marwari, Tamil, Telugu, Gujarati, Punjabi, Japanese, Chinese, French, German, Russian, Arabic RTL & more) — **or** enter an **exact error code** (`VAN 9001`, `0x887A0005`, `VCRUNTIME140.dll`, `Aw, Snap!`, `EADDRINUSE`, `OE`, `4E`, `BSOD`, `nvlddmkm`, `FASTBOOT`, etc.) **or** snap/upload a photo via **Camera / Gallery**.
- Follow an **interactive step-by-step checklist** with live progress bar (Tools needed, Estimated time, Data risk, numbered checkboxes, **Listen** read-aloud TTS, Verify fix, When to stop), **`Both` / `Visual` / `Written`** view modes, **80 technical schematics**, **`❓ Guide` modal & 6-step spotlight tour**, **Dark & Light theme**, **optional Google Sign-In + History**, **Native Share**, and **PWA install**.
- **Antigravity Rules:** `AGENTS.md`, `.agents/rules/verified-data-and-legal.md`, and `.agents/rules/safety-guardrails.md`.

---

## Supported Devices, Brands, Chips, Gaming & Software Library
**27 brand/chip/OS profiles · 80 step-by-step tutorials · 213 error-code aliases · 60 plain-English symptom rules · 37 curated RAG guides** (plus freeform support for **any custom device name**):

| Category | Covered Brands / Chips / Examples |
| :--- | :--- |
| **Smartphones** | Honor, Huawei, Xiaomi, Redmi, POCO, Samsung Galaxy, Apple iPhone, RedMagic, Fairphone, Nothing Phone, BlackBerry, OnePlus, Realme, OPPO, Vivo, Google Pixel |
| **Laptops & Gaming PCs** | ASUS, ASUS TUF, ASUS ROG, Dell, Alienware, Acer, Lenovo, MSI, HP, Apple MacBook |
| **Chips & OS** | AMD Ryzen/Radeon, NVIDIA GeForce, Intel Core/Arc, Windows 10/11 (incl. 24H2), macOS |
| **Gaming Errors (v7.6)** | DirectX/D3D11/12 (`0x887A0005`), missing `VCRUNTIME140.dll`, Riot Vanguard (`VAN 9001`/`9003`/`1067`), Easy Anti-Cheat / BattlEye (`30005`), Steam Disk Write Error, Low FPS / stutter, High ping / packet loss, UE5 Out of Video Memory, Controller / stick drift, Game won't launch / black screen |
| **Software & OS (v7.6)** | Chrome/Edge `Aw, Snap!` & SSL errors, Microsoft Office `Unlicensed Product` & crashes, Windows Update stuck (`0x80070002`), PC audio crackling, USB `Device Descriptor Request Failed`, `100% Disk Usage`, Dev `EADDRINUSE` / `EACCES`, Zoom/Teams/Meet camera & mic |
| **Audio & TVs** | AirPods, Sony, JBL, Galaxy Buds, Bose, Bluetooth headphones, Smart TVs & HDMI/HDCP |
| **Home Appliances** | LG, Samsung, Bosch, Whirlpool, IFB, Haier, Siemens washing machines, dishwashers, AC & refrigerators *(external safe checks only + strict electrical/gas escalation)* |

### Recent & Niche Tutorials Included (v7.0)
- `ASUS-WIFI-DROP` — ASUS TUF/ROG losing Wi-Fi after sleep (MediaTek MT7921 / Realtek / Intel)
- `ACER-BATT-PLUG` — Acer laptop only works plugged in / dies immediately unplugged
- `BATT-STUCK-0` — Laptop stuck at `0% available (plugged in, not charging)`
- `MUX-BLACK-SCREEN` — Gaming laptop black screen after switching Ultimate / dGPU mode
- `USBC-PD-DEAD` — Frozen USB-C / Thunderbolt PD port
- `WIN11-UPDATE-AUDIO-CAM` — Windows 11 24H2 update broke audio, mic, or webcam
- `BT-HANDSFREE-MUFFLED` — Bluetooth headphones muffled on Windows (Discord / Zoom)
- `LAPTOP-HINGE-CLICK` — Clicking hinge / popping bezel *(immediate technician escalation + no-superglue warning)*
- `OLED-GREEN-LINE` — Vertical green/pink OLED screen line *(screenshot test + technician escalation)*
- `PHONE-GHOST-TOUCH` — Phantom taps / charger ripple / swollen battery check
- `STORAGE-OTHER-BLOAT` — Bloated `Other` / `System data` storage (incl. HyperOS / Telegram / WhatsApp)
- `MAC-STUCK-1PCT` — MacBook stuck at `1%` / *Battery Is Not Charging*
- `WASHER-ODOR-MOLD` — Musty smell / black mold on front-load gasket *(no bleach + vinegar warning)*

---

## Technical CAD Diagrams, View Modes & Beginner Guide (v7.6)
- **All 80/80 tutorials + unlisted machine fallbacks** include crisp, zero-dependency orthographic SVG schematics styled like real service manuals (zero AI-generated images).
- **12 hardware & architecture templates:** `washer_front`, `dishwasher`, `ac_split`, `fridge`, `laptop_internal`, `laptop_software_gpu`, `smartphone_external`, `tv_hdmi`, `bluetooth_audio`, **`gaming_pipeline`**, **`software_stack`**, and `generic_device`.
- **Interactive pins & zoom:** Clickable callout pins (`①`–`④`) highlight the matching legend row and checklist step, light/dark blueprint themes adapt automatically, software/gaming schematics show `SAFE SOFTWARE` / `CAUTION / ADMIN` badges, and **`⤢ Zoom`** opens a full-screen lightbox (`Esc` to close).
- **`Both` / `Visual` / `Written` switch:** Available in every chat reply and in the **Tutorials & Brands** tab (global `#kb-mode-bar` + per-card toggle), saved in `localStorage('celeronova-view-mode')`.
- **Always-visible `❓ Guide` & 30-sec Tour (v7.4):** Plain-English modal explaining scope, 5 easy steps, and hard safety limits, plus a 6-step interactive spotlight tour of live controls.

---

## Camera, Gallery & Dual-Engine Photo OCR
- **Mobile-first direct native inputs:** **`📷 Camera`** opens the physical rear camera (`capture="environment"`), and **`🖼️ Gallery`** opens the phone's Photos/Gallery app directly (`accept="image/*"`).
- **Desktop webcam modal:** Live `getUserMedia` viewfinder with Switch Camera, Snap, Retake, and Use Photo (plus drag-and-drop and `Ctrl+V` paste).
- **Photo OCR pipeline:**
  - **Local backend:** Pillow (`ImageOps.exif_transpose` for upright phone photos) + **Tesseract OCR** (normal + inverted contrast passes for glowing LED codes like `OE`/`4E`).
  - **Cloud Run live web app:** Automatic browser-side **Tesseract.js OCR** fallback (normal + inverted canvas passes) — zero extra API key required!
  - **Optional live AI Vision:** Set `GEMINI_API_KEY` to enable **Gemini 2.0 Flash Vision + RAG**.

---

## Run Locally on Your Machine (Windows / macOS / Linux)

### Prerequisites
- Python **3.10+** (tested on Python 3.12 & 3.13)
- *(Optional)* `tesseract-ocr` for server-side offline OCR (without it, the browser automatically runs Tesseract.js OCR!)

### 1. Clone & Install
```bash
git clone https://github.com/Fion676/celeronova-ai-support.git
cd celeronova-ai-support
pip install -r requirements.txt
```

### 2. Run the Automated Evaluation Benchmark (120 Cases)
```bash
python eval.py
```

### 3. Start the Web App
```bash
uvicorn app:app --reload --port 8000
```
Open **http://localhost:8000** in your browser.

### 4. Test Live on Your Phone (Same Wi-Fi / Hotspot)
```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```
Find your laptop's IP (`ipconfig` on Windows, `ifconfig` / `ip a` on macOS/Linux) and open `http://<YOUR_LAPTOP_IP>:8000` in **Chrome** or **Samsung Internet**.

### Optional: Enable Live Gemini 2.0 Flash (Text + Vision)
```bash
export GEMINI_API_KEY="your-api-key"     # Windows PowerShell: $env:GEMINI_API_KEY="your-api-key"
export CELERONOVA_USE_LLM=1
uvicorn app:app --reload --port 8000
```
*(By default, Celeronova runs fully offline with local SQLite feedback storage — no Google Cloud credentials needed on your laptop!)*

---

## Automated Evaluation Summary (`python eval.py`)
| Category | Passed | Accuracy |
| :--- | :---: | :---: |
| Phones (all requested brands) | 10 / 10 | 100.0% |
| Laptops & Chips (ASUS, Alienware, MSI, AMD, NVIDIA…) | 10 / 10 | 100.0% |
| Error-Code Tutorials | 38 / 38 | 100.0% |
| Layman Plain-English Mode | 10 / 10 | 100.0% |
| Recent & Niche Bugs (v7.0) | 13 / 13 | 100.0% |
| Gaming & Software Errors (v7.6) | 18 / 18 | 100.0% |
| Custom Devices & Honest Abstentions | 4 / 4 | 100.0% |
| Safety Escalations | 4 / 4 | 100.0% |
| Multi-Turn Tutorial Q&A | 6 / 6 | 100.0% |
| Counter-Q&A & Auto Technician Handoff | 7 / 7 | 100.0% |
| **Total** | **120 / 120** | **100.0%** |

---

## Project Structure
```text
celeronova-ai-support/
├── app.py                                 # FastAPI server (Cloud Run Firestore + offline SQLite fallback)
├── device_parser.py                       # Hybrid open-world device + symptom/error-code parser (v8.6)
├── universal_tutorial.py                  # Grounded Verified-Facts vs OS-tailored tutorial engine (v8.6)
├── device_resolver.py                     # Concurrent ThreadPoolExecutor multi-source resolver (v8.6)
├── spec_adapters.py                       # $0 commercial-safe Repair.wiki, Wikimedia, EPREL, OEM adapters
├── safety_guardrails.py                   # Deterministic ESCALATE_CERTIFIED_TECH hazard middleware
├── ttl_cache.py                           # Pure-Python atomic JSON TTL cache
├── rag_engine.py                          # Hybrid BM25 + TF-IDF RAG, multi-turn Q&A, Technician Handoff
├── error_tutorials.py                     # 80 tutorials, 213 error aliases, 60 plain-English symptom rules
├── brand_knowledge.py                     # 27 brand/chip/OS profiles & typo normalization
├── translator.py                          # 31-language translation layer (backend + browser CORS fallback)
├── image_ocr.py                           # EXIF-aware Pillow + Tesseract OCR preprocessing
├── knowledge_base.json                    # 7 device categories, 15 profiles, 37 curated guides
├── eval.py & eval_results.json            # 120-case automated benchmark
├── tests/                                 # Unit tests (test_universal_resolver, test_verified_architecture)
├── static/                                # Responsive PWA UI (Camera, Gallery, OCR, Theme, Auth, Guide/Tour)
│   ├── compliance_ui.js                   # Terms gate, SourceAttributionBadge, Verified Facts card
│   └── diagrams.js                        # 80 orthographic CAD SVG schematics (12 templates + Zoom + Pins)
├── Celeronova_RAG_Assistant_SIC_Capstone.pptx    # 14-slide editable SIC Capstone PPTX
├── Celeronova_RAG_Assistant_SIC_Capstone.pdf     # 14-slide PDF readable in GitHub & mobile
├── PRESENTATION.md & slides/              # GitHub-native image gallery of all 14 slides
├── build_deck.py & render_deck_pdf.py     # Reproducible PPTX + PDF/PNG deck generators
├── requirements.txt                       # Python dependencies
├── Procfile & .gcloudignore               # Google Cloud Run deployment config
├── firestore.rules & firebase-blueprint.json  # Strict Firestore Enterprise rules (audited 4/5)
└── README.md
```

---

## Safety & Honest Grounding Principles
- **Safety triage runs BEFORE device lookup** — blocks hazardous DIY advice (swollen batteries, coffee spills + hair dryers, sparks/gas leaks, internal TV wiring/soldering, hinge superglue, bleach + vinegar).
- **Never fabricates** repair prices, warranty promises, or support phone numbers.
- **Persistent feedback** uses Firestore Enterprise (`tom-support-db`) with strict server-only rules on Cloud Run, and falls back gracefully to local SQLite offline.
