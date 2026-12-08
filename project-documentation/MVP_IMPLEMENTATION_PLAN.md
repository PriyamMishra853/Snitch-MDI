# Snitch Now 2.0 — Localhost MVP Prototype Implementation Plan

**Project:** Snitch Now 2.0: Social-AI 60-Minute Style Engine  
**Purpose:** Interactive, full-stack localhost software prototype showcasing the complete 12-page business, product, and AI architecture proposal (`project-documentation/proposal_12_page/Snitch_Now_12_Page_Proposal.pdf`).  
**Date:** December 2026

---

## 1. Strategic Mapping: Proposal Concepts → Live Software Features

Every core innovation from the 12-page proposal is implemented as an interactive, stateful workflow in the localhost application:

| Proposal Pillar | Software Module in Localhost MVP | Key Demonstrated Capabilities |
|---|---|---|
| **A. Group Shopping ("Squad Rooms")** | **Squad Rooms Tab + Shareable URLs (`?squad=CODE`)** | Create occasion rooms (College Fest, Farewell, Trip, Birthday); invite friends via shareable link (works across browser tabs); per-member size, color vibe, style & budget; AI coordinated non-identical outfit solver; Squad Visual Preview Grid; Split UPI vs Host Consolidated checkout. |
| **B. AI Fashion Stylist + LLM Search** | **AI Stylist & Discovery Tab** | Natural-language mission queries (*"I need a complete outfit for a college farewell under ₹2,500"*); intent/constraint extraction; complete-outfit assembly (Shirt + Trouser + Accessory); styling rationale; conversational refinement; zero-hallucination OMS/inventory grounding. |
| **C. Lenskart-Inspired Virtual Try-On** | **Snitch Mirror (VTON) Tab** | Upload full-length photo (or select sample model); swap tops, trousers, overshirts, and complete outfits; server-side/canvas visual garment preview; A/B look comparison; push look to Squad Room; **explicit Visual Simulation ≠ Physical Fit disclaimer**; DPDP 24h auto-purge & 1-tap erase. |
| **D. Intelligent Product Discovery** | **Hybrid Retrieval Engine (`backend/ai_engine.py`)** | Combines token sparse matching (BM25-style) + dense attribute/style cosine similarity + visual-search color/silhouette matching + Qdrant-style pre-filtering (`hub_id <= 4 km AND stock_qty >= 2`) + 1P Fit-Vault compatibility reranking with live p95 latency readout. |
| **E. EBO-as-Hub, Try-2-Fit & Co-opetition** | **60-Min Ops, Drop Club & QR Bridge Tab** | City/Hub selector (**Bengaluru, Mumbai MMR, Delhi-NCR**); **Reserve-1 Safety Rule** (auto-hides SKU when EBO qty ≤ 1); **Thu 6 PM 14-Day Early Drop Club**; **Blinkit/Zepto Bag QR Style Pass** simulator; **Try-2-Fit UPI Pre-Auth** hold → 7-min trial → exact kept settlement. |
| **F. North Star Metrics & Guardrails** | **Executive & CM2 Telemetry Console** | Live metrics bound to SQLite transactions: Snitch Now share (`15.0% → 42.5%`), Q-Comm partner guardrail (`+5.9%`), live CM2 calculator (`₹1,030 vs ₹241 = 4.27x`), Monsoon Rain-Shield radius toggle (`4 km → 2.5 km`), and ₹30 Cr budget tracker. |

---

## 2. Technology Stack & Design Rationale

To guarantee **instant, zero-friction localhost execution** for any competition evaluator (no external database servers, no fragile cloud keys required, 100% offline-resilient):

- **Backend Runtime:** Python 3 (`http.server.ThreadingHTTPServer`) — single-command startup (`python3 mvp/server.py`), multi-threaded JSON REST API + static file server.
- **Persistence Layer:** SQLite 3 (`mvp/snitch_mvp.db`) — persists hubs, catalog, live EBO inventory, Squad Rooms, Fit-Vault profiles, VTON consent/purge states, orders, and analytics events across browser refreshes and tabs.
- **Hybrid AI & Retrieval Engine (`mvp/ai_engine.py`):**
  - **Intent & Constraint Parser:** Extracts occasion, max budget, preferred fabric/color, style vibe, and target garment categories from natural-language prompts (with optional `GEMINI_API_KEY` enhancement if provided, seamlessly falling back to deterministic structured parser + BM25/cosine hybrid scorer).
  - **Pre-Filtered Hybrid Ranker:** Enforces `hub_id == selected_hub AND qty >= 2` (Reserve-1 safety rule) *before* scoring dense style vectors + sparse exact specs (`GSM`, `linen`, `Korean`, `boxy`, etc.) + 1P Fit-Vault compatibility.
  - **Group Outfit Constraint Solver:** Solves across `N` Squad members simultaneously, assigning non-identical, palette-harmonized outfits that satisfy each member's individual size, budget ceiling, and live hub stock.
- **Virtual Try-On Simulation Engine (`mvp/vton_service.py` + Frontend Canvas Preview):**
  - Validates DPDP explicit opt-in consent and image constraints.
  - Composites selected Snitch garments onto uploaded/sample full-length photos (via Pillow/PIL or high-precision layered SVG/Canvas preview) with C2PA-style `"AI Visual Simulation Only"` badge and 24-hour TTL / 1-tap purge ledger.
- **Frontend SPA (`mvp/static/`):**
  - Clean, editorial HTML5 + CSS3 + modular ES6 JavaScript (`app.js`, `styles.css`, `index.html`) inspired by modern Indian D2C fashion + technical telemetry consoles — zero CDN dependencies so every asset loads reliably on `http://localhost:8080`.

---

## 3. Directory & File Architecture

```text
Snitch-MDI/
├── README.md                                  # Quickstart, repo overview & localhost launch guide
├── project-documentation/
│   ├── MVP_IMPLEMENTATION_PLAN.md             # This architectural & implementation plan
│   ├── RESEARCH_AND_FACT_AUDIT.md             # Cross-verification & financial fact-audit log
│   └── proposal_12_page/
│       ├── Snitch_Now_12_Page_Proposal.pdf    # Final 12-page evaluator-ready PDF
│       ├── Snitch_Now_12_Page_Proposal.html   # Compiled HTML source
│       ├── build_12page_pdf.py                # PDF builder script
│       ├── diagrams.py                        # Precision SVG diagram & chart generators
│       └── preview/                           # Page 01–12 PNG visual audit renders
└── mvp/
    ├── server.py                              # HTTP REST API & static server (port 8080)
    ├── db.py                                  # SQLite schema, seed data (3 cities, 24+ SKUs, hubs)
    ├── ai_engine.py                           # Hybrid search, AI Stylist, Visual Search & Squad solver
    ├── vton_service.py                        # Virtual Try-On simulation, DPDP consent & purge ledger
    ├── requirements.txt                       # Standard library + Pillow (PIL) optional enhancement
    └── static/
        ├── index.html                         # 5-tab interactive Snitch Now 2.0 MVP shell
        ├── styles.css                         # Polished dark/light hybrid Snitch editorial UI
        └── app.js                             # Stateful SPA controller, Squad sync, Canvas VTON & charts
```

---

## 4. Database Schema & Seed Data Design (`mvp/db.py`)

1. **`hubs`** (6 representative hubs across the **3 target metros**):
   - Bengaluru: `BLR-IND-04` (Indiranagar 100ft EBO, 1.8 km, 44m ETA), `BLR-HSR-100` (HSR Layout 100th Store, 2.6 km, 49m ETA), `BLR-POD-01` (Whitefield Micro-Pod, 3.1 km, 52m ETA)
   - Mumbai MMR: `MUM-BND-01` (Bandra Linking Rd EBO, 1.9 km, 46m ETA), `MUM-POW-01` (Powai Micro-Pod, 2.8 km, 51m ETA)
   - Delhi-NCR: `DEL-CP-01` (Connaught Place EBO, 2.2 km, 48m ETA), `DEL-GGM-01` (Gurugram CyberHub EBO, 2.9 km, 53m ETA)
2. **`products`** (24 realistic Snitch SKUs across Tops, Bottoms, Jackets/Overshirts, Footwear, Accessories + Basics):
   - Attributes: `sku_id`, `name`, `category` (`top`, `bottom`, `outerwear`, `footwear`, `accessory`, `basic`), `price`, `color_hex`, `color_family`, `palette_group` (`earth`, `monochrome`, `pastel`, `street`), `fabric`, `gsm`, `fit_type`, `occasions` (JSON list), `is_drop_exclusive` (14-day Thu 6 PM Drop flag), `image_meta` (SVG garment rendering specs).
3. **`hub_inventory`** (`hub_id`, `sku_id`, `size`, `qty`):
   - Seeded realistically with occasional `qty = 1` items so evaluators can observe the **Reserve-1 Safety Rule** hiding low-stock items from 60-min checkout while keeping `qty >= 2` items live!
4. **`fit_vault_profiles`**:
   - Stores user size DNA (`relaxed_shirt: L`, `slim_shirt: M`, `trouser_waist: 32`), owned items (e.g., `Olive Korean Cargo 32`), and DPDP photo consent status (`consented`, `ttl_expires_at`).
5. **`squad_rooms` & `squad_members`**:
   - Real multi-member rooms identified by shareable `room_code` (e.g., `FEST-2026`), storing occasion, theme, hub, member size/color/style/budget, AI-selected outfit JSON, VTON status, and payment mode (`split_upi` | `host_consolidated`).
6. **`orders`**:
   - Tracks `order_id`, `channel` (`snitch_now` | `squad_room`), `hub_id`, `items_json`, `try2fit_enabled`, `upi_hold_amount`, `settled_amount`, `cm2_amount`, `status` (`PICKING` → `DISPATCHED` → `DOORSTEP_TRIAL` → `COMPLETED`), and `eta_mins`.

---

## 5. REST API Specification (`mvp/server.py`)

| Method & Endpoint | Purpose |
|---|---|
| `GET /api/health` | Server health, active port, DB row counts, AI mode (`hybrid-local` / `gemini+hybrid`) |
| `GET /api/hubs` | List 3-metro hubs, monsoon radius state, and live stock summary |
| `POST /api/hubs/toggle-monsoon` | Toggle monsoon rain-shield (`4.0 km` ↔ `2.5 km`) and observe live ETA/coverage update |
| `GET /api/catalog?hub_id=...&drop_only=...` | Live hub-filtered catalog applying **Reserve-1 (`qty >= 2`)** |
| `POST /api/stylist/query` | Run AI Fashion Stylist + Hybrid Search (supports text query, visual-search preset/tags, budget, hub, refinement) returning complete outfit(s), styling rationale, and latency breakdown |
| `POST /api/vton/preview` | Generate Visual Outfit Simulation preview (checks DPDP consent, logs simulation-only badge, returns composite preview & 24h TTL) |
| `DELETE /api/vton/purge` | DPDP 1-tap immediate deletion of uploaded user photo & previews |
| `POST /api/squads` | Create a new Squad Room & generate shareable `?squad=CODE` link |
| `GET /api/squads/<room_code>` | Fetch live Squad Room state & members (used for multi-tab / friend sync) |
| `POST /api/squads/<room_code>/join` | Friend joins room with size, color preference, style vibe & budget |
| `POST /api/squads/<room_code>/solve` | Run Group AI Coordinated Outfit Solver across all joined members against live EBO stock |
| `POST /api/squads/<room_code>/checkout` | Execute Split UPI or Host Consolidated checkout & create 60-min order(s) |
| `POST /api/orders/checkout` | Solo checkout with optional **Try-2-Fit UPI Pre-Auth** backup size |
| `POST /api/orders/<order_id>/settle` | Simulate 7-min doorstep trial outcome (Keep Primary vs Swap Backup) → settles exact UPI amount & restocks rejected item to EBO |
| `POST /api/qr-bridge/scan` | Simulate scanning Blinkit/Zepto pack QR Style Pass (~₹20 CAC) → updates 1P acquisition & Fit Vault |
| `GET /api/metrics` | Live North Star, Guardrail, CM2, and ₹30 Cr Budget telemetry |

---

## 6. Verification & Localhost Launch Plan

1. **Automated API & Logic Verification:** Run Python integration test script against all endpoints (`stylist/query`, `squads` create/join/solve/checkout, `vton/preview` + `purge`, `orders/checkout` + `settle`, `Reserve-1` enforcement, `CM2` math).
2. **Live Browser Verification:** Start `python3 mvp/server.py` on `http://localhost:8080`, open in headless Chrome / browser check, verify all 5 tabs render cleanly, test interactive flows, and ensure zero JS console errors or 500s.
3. **GitHub Push:** Stage `README.md`, `project-documentation/`, and `mvp/`, commit cleanly, and push to `https://github.com/PriyamMishra853/Snitch-MDI.git`.
