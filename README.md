# Snitch Now 2.0 — Omnichannel Strategy, Store Operations & Working Prototype

> **Business Mandate:** Grow Snitch Now's own fast-delivery order share from **15.0% to 42.5% in 12 months** across **Bengaluru, Mumbai Metropolitan Region, and Delhi-NCR** within a **₹30.00 Crore** budget — without exiting Quick-Commerce partners (**Blinkit, Zepto, Swiggy Instamart**) and without deep discounting.

---

## 1. Executive Summary & Strategic Thesis

Speed alone is **not** why young buyers stay on Blinkit or Zepto for fashion. Customers gladly wait 45–60 minutes for party, college fest, or date-night outfits **when complete outfit styling, peer approval, and size certainty are guaranteed**. Today, Snitch Now behaves like a slower flat product catalogue.

**Snitch Now 2.0** solves this **Occasion-Confidence & Social-Styling Gap** by turning Snitch's physical footprint (**142 Exclusive Brand Outlets**, with **40 activated in 3 metropolitan cities + 6 dark Micro-Pods**) into an owned **60-minute fashion style engine**:

| Strategic Pillar | Business / Management Lever | Commercial Outcome |
|---|---|---|
| **Marketing & Zero-Discount Growth** | Compliant **In-Bag QR Style Pass** inside ~25,500–27,000 monthly partner bags (~₹20 acquisition cost) + **Thursday 6 PM Exclusive Drop Club** (14 days ahead of marketplaces) | Organic first-party demand without burning ₹350–₹500 paid ads or coupons |
| **Product & Social Moat** | **Snitch Squad Rooms** (multi-friend room coordination via `?squad=CODE`), **Live-Stock AI Fashion Stylist**, and Lenskart-style **Snitch Mirror Virtual Try-On** | 1 host recruits **3.5 friends** on average; explicit visual simulation ≠ body sizing honesty |
| **Sales & Merchandising Uplift** | Split-catalogue co-opetition (Blinkit/Zepto keep `60–80` everyday basics `₹499–₹999`; Snitch Now owns `1,200–1,500+` full S–XXL outfits `₹1,800–₹3,000+`) | Average Order Value climbs **₹1,500 → ₹2,200**; Net Contribution Profit rises **₹241 → ₹1,030 (4.27×)** |
| **Store Operations & People Governance** | `<60 sec` Point-of-Sale inventory sync + **Reserve-1 walk-in protection**, `+₹25` picker SLA bonus + manager sales attribution, multi-fleet dispatch (`Shadowfax / Porter / Borzo`), **Monsoon Rain-Shield** (`4 km → 2.5 km`), and **7-minute Try-2-Fit** | **≥92%** on-time 60-minute delivery (median **46–52 minutes**), **<2.5%** returns, **zero** stockout chaos |
| **Financial & Partner Impact** | Year-1 **146,000 direct orders** (`₹32.12 Cr` sales, `₹15.04 Cr` net Contribution Profit, `₹52.67 Cr` Month-12 exit run-rate); `₹27.50 Cr` active spend + `₹2.50 Cr` contingency reserve | **~18.1-month** payback; Quick-Commerce partner volume still grows **+5.9%** (`25.5k → 27.0k/month`) |

---

## 2. Repository Structure & Competition Deliverables

```text
Snitch-MDI/
├── README.md                                  # Executive overview, business case & localhost setup
├── project-documentation/
│   ├── submission_5_slides/                   # ★ Primary 5-Slide Case Competition Deck (Strict ≤5 Slides)
│   │   ├── Snitch_Now_5_Slide_Case_Deck.pdf   # Executive 5-slide submission (strategy, ops, marketing, financials)
│   │   ├── Snitch_Now_5_Slide_Case_Deck.html  # Compiled HTML source
│   │   ├── build_5slide_deck.py               # Reproducible deck builder
│   │   └── preview/                           # High-resolution PNG renders of Slides 1–5
│   ├── proposal_12_page/                      # Deep Technical, Operations & Financial Appendix (12 Pages)
│   │   ├── Snitch_Now_12_Page_Proposal.pdf    # Complete 12-page detailed report & architecture diagrams
│   │   ├── Snitch_Now_12_Page_Proposal.html   # Compiled HTML source
│   │   ├── build_12page_pdf.py                # 12-page PDF builder
│   │   ├── diagrams.py                        # Draw.io-grade system architecture & financial charts
│   │   └── preview/                           # PNG renders of Pages 1–12
│   ├── RESEARCH_AND_FACT_AUDIT.md             # Cross-verified Snitch FY24–FY26 data, Bain/Redseer benchmarks & GST P&L math
│   └── MVP_IMPLEMENTATION_PLAN.md             # Full software architecture, SQLite schema & API specification
└── mvp/                                       # Full-Stack Working Prototype (Python 3.9+ & SQLite)
    ├── server.py                              # Zero-framework HTTP REST API & static SPA server
    ├── db.py                                  # 3-city hubs, 24+ Snitch styles, Reserve-1 guard & Squad persistence
    ├── ai_engine.py                           # Multi-turn AI Stylist, RGB Visual Search & non-identical Squad solver
    ├── vton_service.py                        # Virtual Try-On compositing + DPDP 24-hour consent/purge ledger
    ├── test_mvp.py                            # 7-suite end-to-end API & business-rule test runner
    ├── requirements.txt                       # Standard library + optional Pillow for live photo compositing
    └── static/                                # Editorial web app (HTML5 / CSS3 / ES6 JS + photography assets)
```

---

## 3. Run the Working Localhost Prototype (Under 30 Seconds)

No Node.js, Docker, or external database setup is required. Any machine with **Python 3.9+** can clone and run the complete full-stack prototype locally:

### Step 1 — Clone the Repository
```bash
git clone https://github.com/PriyamMishra853/Snitch-MDI.git
cd Snitch-MDI
```

### Step 2 — (Optional) Install Pillow for Live Photo Virtual Try-On & Visual Colour Extraction
```bash
pip3 install -r mvp/requirements.txt
```
*(The server runs cleanly even without Pillow, falling back to SVG garment overlay compositing.)*

### Step 3 — Start the Localhost Application & Open Browser
```bash
python3 mvp/server.py
```
Open **[http://localhost:8080](http://localhost:8080)** in Google Chrome, Safari, or Edge.

### Step 4 — Run Automated End-to-End Verification Tests (`7/7` Suites)
```bash
python3 mvp/test_mvp.py
```
Validates live hub stock lookup, Reserve-1 walk-in protection, multi-turn AI Stylist outfit generation, Visual Colour Search, Squad Room creation/joining/checkout, Virtual Try-On rendering & 24-hour purge ledger, and Executive Telemetry calculations.

---

## 4. What Evaluators Can Test Live at `http://localhost:8080`

1. **Shop & Grounded AI Stylist (`Tab 1`):**
   - Switch active metropolitan stores (**Bengaluru Indiranagar**, **Mumbai Bandra Linking Road**, **Delhi Connaught Place**).
   - Enter natural-language requests like `"I need a complete outfit for a college farewell under ₹2,500"` — refine conversationally (e.g., `"make shirt olive"`), swap individual tops or bottoms inline, or upload an inspiration photo to match store outfits by colour palette.
2. **Snitch Squad Rooms (`Tab 2`):**
   - Create an occasion room, copy the shareable `?squad=ROOM_CODE` URL into a second tab, add friends with individual sizes (`S–XXL`) and budgets, generate **coordinated non-identical outfits**, render the **Squad Virtual Try-On Grid**, and toggle **Split Individual UPI vs. Host Consolidated Checkout**.
3. **Snitch Mirror Virtual Try-On (`Tab 3`):**
   - Upload a full-length photo or pick a studio model, test shirts/overshirts/trousers/full outfits, toggle **Tucked vs. Untucked**, adjust lighting mood, compare **Look A vs. Look B**, inspect the explicit **"Visual Look Preview ≠ Physical Body Fit"** guardrail, and test the **DPDP 24-Hour Instant Purge**.
4. **Drop Club & 60-Minute Operations (`Tab 4`):**
   - Simulate scanning a **Blinkit / Zepto In-Bag QR Style Pass**, browse **Thursday 6 PM 14-Day Exclusive Drops**, toggle the **Reserve-1 Safety Rule** and **Monsoon Rain-Shield (`4 km → 2.5 km`)**, and complete a **7-Minute Try-2-Fit UPI Pre-Authorisation** doorstep order stepper.
5. **Strategy, Unit Economics & Guardrail Console (`Tab 5`):**
   - Inspect live SQLite-backed counters showing order share scaling (`15.0% → 42.5%`), Quick-Commerce partner safeguard (`+5.9%`), `4.27×` net profit per order (`₹1,030 vs. ₹241`), and full `₹30.00 Crore` capital + operating budget allocation.
