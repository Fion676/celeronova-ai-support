# Tom v7.0 — Capstone Presentation Slide Deck (SIC 2.0-17)

> **Why this file is here:** The **GitHub mobile app** cannot preview binary `.pptx` files (it shows raw ZIP characters instead of slides).
> - **To open the real formatted PowerPoint (14 slides, official SIC template):** download [`Tom_RAG_Assistant_SIC_Capstone.pptx`](./Tom_RAG_Assistant_SIC_Capstone.pptx) on desktop/phone and open it in **Microsoft PowerPoint**, **Google Slides**, or **WPS Office**.
> - **To read every slide quickly right here on GitHub mobile:** scroll below!

---

## Team Members & Roles
| # | Name | Role | Responsibilities |
| :-: | :--- | :--- | :--- |
| 1 | **Aryan Sharma** | **Team Lead & Demo Lead** | Project scope, milestones, PPTX deck integration, live judge demo & Batch Captain coordination |
| 2 | **Yash Kakkar** | **AI / RAG Engineer** | `rag_engine.py`, BM25 + TF-IDF hybrid ranker, plain-English symptom rules, counter-Q&A engine & auto handoff logic |
| 3 | **Aditya Singh Bisht** | **Frontend & Mobile UX** | `static/` chat UI, Samsung S25 Camera & Gallery capture, Technician Handoff Card & responsive mobile design |
| 4 | **Sidharth Prakash** | **Backend, Cloud & OCR** | FastAPI `app.py`, Google Cloud Run deployment, Firestore Enterprise (`tom-support-db`) & Tesseract / Tesseract.js OCR |
| 5 | **Balwinder Singh** | **KB, Testing & Safety** | `error_tutorials.py` (62 tutorials), `brand_knowledge.py` (27 profiles), `eval.py` (102/102 benchmark) & safety audits |

---

## Slide-by-Slide Outline (14 Slides)

### Slide 1 — Cover
- **Tom v7.0 — Universal RAG Support AI**
- SIC 2.0-17 · AI Product Support Assistant · Team: **Aryan Sharma · Yash Kakkar · Aditya Singh Bisht · Sidharth Prakash · Balwinder Singh**
- *Plain-English & error-code troubleshooting + Camera/OCR + Technician Handoff — live on Cloud Run.*

### Slide 2 — Table of Contents
- **Unit 1. The Problem & The Idea:** 1.1 The Problem · 1.2 The Idea · 1.3 Users & Universal Scope
- **Unit 2. How Tom Works:** 2.1 User Journey & Core Features · 2.2 Inside Hybrid RAG · 2.3 Technical Architecture (v7.0)
- **Unit 3. Safety, Proof & Team Plan:** 3.1 Trust & Safety · 3.2 Evaluation (102/102) · 3.3 Live Demo · 3.4 Risks & Controls · 3.5 Team Roles & 4-Week Plan

### Slide 3 — 1.1 The Problem: Why Troubleshooting Breaks Today
- Manuals are buried in PDFs; generic search mixes up models/brands; everyday users don't know cryptic error codes; unsafe DIY advice can damage hardware or cause injury.

### Slide 4 — 1.2 The Idea: Source-Backed Fixes for Any Device
- Generic AI blends steps, invents prices/buttons, lacks citations, and ignores hardware safety.
- **Tom v7.0** retrieves verified guides, accepts plain English + error codes + Camera/Gallery photos, answers counter-questions, and auto-generates a Technician Handoff Card when needed.

### Slide 5 — 1.3 Users & Universal Scope
- Covers **7 device categories · 27 brand/chip/OS profiles · 62 tutorials · 131 error codes · 37 curated RAG guides** (Honor, Huawei, Xiaomi, Redmi, Samsung, Apple, RedMagic, Fairphone, Nothing, BlackBerry, ASUS TUF/ROG, Dell, Alienware, Acer, Lenovo, MSI, HP, MacBook, AMD, NVIDIA, Intel, Windows 10/11, macOS, LG/Samsung/Bosch/Whirlpool/IFB appliances).

### Slide 6 — 2.1 User Journey & Features
- Input plain words / error code / photo → Safety triage → Device & brand resolver → Step-by-step Tutorial Card (Tools, Time, Data risk, Steps, Verify, Stop if) → Proactive counter-questions → Auto Technician Handoff Card.

### Slide 7 — 2.2 Inside Tom's Hybrid RAG Pipeline
- Synonym & typo expansion → 3-level device resolver → Hybrid BM25 + TF-IDF + symptom boost → Confidence gating → Grounded multi-turn follow-up engine.

### Slide 8 — 2.3 Implemented Technical Architecture (v7.0)
- **Frontend UI & Camera:** `static/index.html`, `styles.css`, `app.js` (Samsung S25 Camera & Gallery, Handoff Card, RAG Trace)
- **API Backend:** `app.py` (FastAPI v7.0, Cloud Run HTTPS)
- **RAG & Counter-Q Engine:** `rag_engine.py` (BM25 + TF-IDF + auto handoff)
- **Knowledge & Tutorials:** `error_tutorials.py` (62), `brand_knowledge.py` (27), `knowledge_base.json` (37)
- **Dual-Engine OCR / Vision:** Pillow EXIF + Tesseract (local) + browser Tesseract.js (Cloud Run) + optional Gemini 2.0 Flash Vision
- **Data & Testing:** Firestore Enterprise (`tom-support-db`, 5/5 audited rules) + offline SQLite fallback + `eval.py` (102/102)

### Slide 9 — 3.1 Trust & Safety Guardrails
- Safety triage runs **before** device lookup (swollen battery, liquid spills, sparks/gas leaks, internal TV wiring, hinge superglue, bleach + vinegar). Never fabricates prices, warranty terms, or support phone numbers.

### Slide 10 — 3.2 Evaluation: 102-Case v7.0 Benchmark
- **Overall:** **102 / 102 (100.0%)** · avg `6.77 ms` offline hybrid RAG · `0` dead counter-question chips
- Phones 10/10 · Laptops & Chips 10/10 · Error Tutorials 38/38 · Layman Mode 10/10 · Recent & Niche 13/13 · Custom & Scope 4/4 · Safety 4/4 · Multi-Turn 6/6 · Counter-Q & Handoff 7/7.

### Slide 11 — 3.3 Live Demo Stories
- **Live URL:** https://tom-ai-support-698413946984.asia-southeast1.run.app
- **GitHub Repo:** https://github.com/Fion676/tom-ai-support
- Demo 1: `ASUS TUF` losing Wi-Fi → counter-question → 2 failed attempts → Technician Handoff Card
- Demo 2: Samsung S25 Camera/Gallery photo upload → live OCR → `OE` washer tutorial
- Demo 3: Safety escalation (`hinge superglue` / `swollen battery`)

### Slide 12 — 3.4 Risks & Controls
- Hallucinations, wrong-device advice, coverage gaps, copyright/source rights, API cost/Wi-Fi outage, and unsafe DIY hazards — all controlled via grounding gates, citations, offline RAG + Tesseract.js OCR, and explicit student-prototype disclaimers.

### Slide 13 — 3.5 Team Roles & 4-Week Build Plan
- **Aryan Sharma** (Team Lead & Demo) · **Yash Kakkar** (AI / RAG Engineer) · **Aditya Singh Bisht** (Frontend & Mobile UX) · **Sidharth Prakash** (Backend, Cloud & OCR) · **Balwinder Singh** (KB, Testing & Safety)
- Weeks 1–4: Scope & KB → RAG & 62 Tutorials → UI, Camera & Cloud Run → 102/102 Eval, GitHub & Stage Demo.

### Slide 14 — Closing
- Thank you! Q&A & Live Demo on Samsung S25.
