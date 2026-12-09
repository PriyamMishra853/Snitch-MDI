# Snitch Now 2.0 — Social-AI 60-Minute Style Engine

> **Scaling Snitch's own fast-delivery order share from 15.0% to 42.5% in 12 months** without exiting Q-Commerce partners (Blinkit, Zepto, Swiggy Instamart) or sparking a deep-discount war — powered by **Squad Rooms (Group Shopping)**, a **Catalogue-Grounded AI Fashion Stylist**, **Lenskart-Inspired Virtual Try-On**, and **40 EBOs + 6 Micro-Pods** across 3 metros within a **₹30 Cr** cap.

---

## Repository Structure

```text
Snitch-MDI/
├── README.md                                  # Project overview & localhost MVP quickstart
├── project-documentation/
│   ├── MVP_IMPLEMENTATION_PLAN.md             # Full MVP architecture, DB schema & API plan
│   ├── RESEARCH_AND_FACT_AUDIT.md             # Cross-verified financials & audit log
│   ├── submission_5_slides/                   # ★ Competition Submission (Strict ≤5 Slides)
│   │   ├── Snitch_Now_5_Slide_Case_Deck.pdf   # Executive 5-slide competition deck + ops/mgmt moat
│   │   ├── Snitch_Now_5_Slide_Case_Deck.html  # Compiled HTML source
│   │   ├── build_5slide_deck.py               # 5-slide builder script
│   │   └── preview/                           # PNG renders of Slides 1–5
│   └── proposal_12_page/
│       ├── Snitch_Now_12_Page_Proposal.pdf    # Full 12-page deep technical PDF appendix
│       ├── Snitch_Now_12_Page_Proposal.html   # Compiled HTML source
│       ├── build_12page_pdf.py                # PDF builder
│       ├── diagrams.py                        # Draw.io-grade SVG diagrams & charts
│       └── preview/                           # PNG renders of Pages 1–12
└── mvp/
    ├── server.py                              # Zero-dependency Python HTTP + SQLite server
    ├── db.py                                  # 3-city hubs, 24+ Snitch SKUs, Reserve-1 stock & Squad DB
    ├── ai_engine.py                           # Hybrid BM25+Cosine AI Stylist, Visual Search & Squad Solver
    ├── vton_service.py                        # Lenskart-style VTON preview + DPDP consent/purge ledger
    ├── requirements.txt                       # Python stdlib (optional Pillow for photo compositing)
    └── static/                                # Interactive 5-tab SPA (HTML5 / CSS3 / ES6 JS)
```

---

## Run the Localhost MVP Prototype

Zero external database or Node build step is required. Python 3.9+ runs the entire full-stack application out of the box:

```bash
python3 mvp/server.py
```

Then open **[http://localhost:8080](http://localhost:8080)** in your browser.

### What You Can Demo Live on Localhost
1. **AI Fashion Stylist & Hybrid Discovery:** Type `"I need a complete outfit for a college farewell under ₹2,500"` (or test Visual Search presets) — see intent extraction, `<320ms` hybrid retrieval pre-filtered on live `≤4 km` EBO stock (`qty >= 2`), complete outfit assembly, styling rationale, and conversational refinements.
2. **Snitch Squad Rooms (Group Shopping):** Create an occasion room, copy the shareable `?squad=ROOM_CODE` URL into a second browser tab, join as friends with different sizes/budgets, run the AI Group Coordinator, inspect the Squad Preview Grid, and test **Split UPI vs Host Consolidated Checkout**.
3. **Snitch Mirror (Lenskart-Inspired AI Virtual Try-On):** Upload a full-length photo (or pick a sample model), switch shirts/overshirts/trousers/outfits, compare Look A vs Look B, push to Squad Room, and verify the explicit **Visual Simulation ≠ Physical Fit Prediction** guardrail + DPDP 1-tap photo purge.
4. **60-Min Ops, Try-2-Fit & QR Style Pass:** Toggle **Reserve-1 Safety Rule**, trigger **Monsoon Rain-Shield (`4 km → 2.5 km`)**, simulate a **Blinkit/Zepto Bag QR Style Pass** scan, browse **Thu 6 PM 14-Day Early Drops**, and settle a **Try-2-Fit UPI Pre-Auth** doorstep trial.
5. **Executive & CM2 Telemetry Console:** Live SQLite-backed metrics tracking `15.0% → 42.5%` share, Q-Commerce `+5.9%` partner guardrail, `4.27x` CM2 uplift (`₹1,030 vs ₹241`), and the `₹30.00 Cr` budget breakdown.
