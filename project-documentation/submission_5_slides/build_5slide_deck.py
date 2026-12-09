"""Build the executive, fully balanced 5-slide competition submission PDF for Snitch Now 2.0."""

import os
import subprocess

BASE_DIR = "/Users/priyammishra/.gemini/antigravity/scratch/Snitch-MDI/project-documentation/submission_5_slides"
ASSETS_DIR = "/Users/priyammishra/.gemini/antigravity/scratch/Snitch-MDI/mvp/static/assets"
HTML_PATH = os.path.join(BASE_DIR, "Snitch_Now_5_Slide_Case_Deck.html")
PDF_PATH = os.path.join(BASE_DIR, "Snitch_Now_5_Slide_Case_Deck.pdf")
PREVIEW_DIR = os.path.join(BASE_DIR, "preview")
CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
GITHUB_URL = "https://github.com/PriyamMishra853/Snitch-MDI"

FONT_SANS = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"

CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
@page { size: 1440px 810px; margin: 0; }
body {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  color: #0F172A;
  background: #CBD5E1;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}
.slide {
  width: 1440px;
  height: 810px;
  background: #F8FAFC;
  position: relative;
  overflow: hidden;
  padding: 20px 32px 35px 32px;
  page-break-after: always;
  display: flex;
  flex-direction: column;
}
.slide:last-child { page-break-after: auto; }
.slide.cover {
  background: linear-gradient(135deg, #090D16 0%, #0F172A 58%, #1E1B4B 100%);
  color: #F8FAFC;
  padding: 22px 34px 36px 34px;
}

.hdr {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  border-bottom: 1.5px solid #E2E8F0;
  padding-bottom: 7px;
  margin-bottom: 9px;
  flex-shrink: 0;
}
.eyebrow { font-size: 9.8px; font-weight: 800; letter-spacing: 0.85px; text-transform: uppercase; color: #4F46E5; margin-bottom: 2px; }
.h1 { font-size: 20px; font-weight: 900; color: #0F172A; letter-spacing: -0.35px; line-height: 1.15; }
.sub { font-size: 11px; color: #475569; margin-top: 2px; }
.pill {
  font-size: 9.8px; font-weight: 800; padding: 4px 11px; border-radius: 999px;
  border: 1px solid #CBD5E1; background: #FFFFFF; color: #0F172A; white-space: nowrap;
}
.pill.emerald { background: #ECFDF5; border-color: #059669; color: #065F46; }
.pill.indigo { background: #EEF2FF; border-color: #4F46E5; color: #3730A3; }
.pill.amber { background: #FFFBEB; border-color: #D97706; color: #92400E; }

.ftr {
  position: absolute; left: 32px; right: 32px; bottom: 10px;
  display: flex; justify-content: space-between; align-items: center;
  font-size: 9.4px; color: #64748B; border-top: 1px solid #E2E8F0; padding-top: 5px;
}
.cover .ftr { left: 34px; right: 34px; color: #94A3B8; border-top-color: #334155; }
a.lnk { color: #2563EB; text-decoration: none; font-weight: 700; }
.cover a.lnk, .dark a.lnk { color: #6EE7B7; }

.grid { display: grid; gap: 10px; }
.g2 { grid-template-columns: 1fr 1fr; }
.g3 { grid-template-columns: 1fr 1fr 1fr; }
.g4 { grid-template-columns: repeat(4, 1fr); }
.g-12-8 { grid-template-columns: 1.18fr 0.82fr; }
.g-11-9 { grid-template-columns: 1.06fr 0.94fr; }
.g-9-11 { grid-template-columns: 0.92fr 1.08fr; }

.card { background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 9px; padding: 9px 12px; }
.card.dark { background: #0F172A; color: #F8FAFC; border-color: #1E293B; }
.card.emerald { background: #ECFDF5; border-color: #A7F3D0; }
.card.indigo { background: #EEF2FF; border-color: #C7D2FE; }
.card.amber { background: #FFFBEB; border-color: #FDE68A; }
.card.rose { background: #FFF1F2; border-color: #FECDD3; }

.ctitle { font-size: 11.4px; font-weight: 800; color: #0F172A; margin-bottom: 5px; display: flex; justify-content: space-between; align-items: center; gap: 6px; }
.dark .ctitle { color: #FFFFFF; }
.badge { font-size: 8.8px; font-weight: 800; padding: 2px 7px; border-radius: 4px; background: #F1F5F9; color: #334155; white-space: nowrap; }
.badge.emerald { background: #D1FAE5; color: #065F46; }
.badge.indigo { background: #E0E7FF; color: #3730A3; }
.badge.amber { background: #FEF3C7; color: #92400E; }

ul.clean { list-style: none; }
ul.clean li { position: relative; padding-left: 11px; font-size: 10px; line-height: 1.38; color: #334155; margin-bottom: 4px; }
ul.clean li:last-child { margin-bottom: 0; }
ul.clean li::before { content: "▸"; position: absolute; left: 0; color: #4F46E5; font-weight: 800; }
.dark ul.clean li { color: #CBD5E1; }
.dark ul.clean li::before { color: #34D399; }
p.body { font-size: 10.1px; line-height: 1.38; color: #334155; }
.dark p.body { color: #CBD5E1; }

table.tbl { width: 100%; border-collapse: collapse; font-size: 9.5px; }
table.tbl th { background: #0F172A; color: #FFFFFF; text-align: left; padding: 4.5px 7px; font-weight: 700; }
table.tbl td { padding: 4.3px 7px; border-bottom: 1px solid #E2E8F0; color: #1E293B; line-height: 1.3; vertical-align: top; }
table.tbl tr:nth-child(even) td { background: #F8FAFC; }
table.tbl tr.hl td { background: #ECFDF5; font-weight: 700; color: #065F46; }
.mono { font-family: 'SF Mono', 'JetBrains Mono', ui-monospace, monospace; font-size: 9px; }
"""


def footer(n: int) -> str:
    return (
        f'<div class="ftr">'
        f'<span>Snitch Now 2.0 &bull; Repository &amp; Live Prototype: <a class="lnk" href="{GITHUB_URL}">{GITHUB_URL}</a></span>'
        f'<span>Budget Ceiling: ₹30 Crore &bull; 3 Cities (Bengaluru, Mumbai MMR, Delhi-NCR) &bull; 60-Minute Delivery &bull; Quick-Commerce Partner Growth +5.9% &bull; No Deep Discounts</span>'
        f'<span style="font-weight:800;">Slide {n} / 5</span>'
        f'</div>'
    )


def svg_cm2_bridge() -> str:
    """Slide 2 Chart: Per-Order Net Contribution Margin 2 Bridge (Quick-Commerce vs Snitch Now 2.0)."""
    return f"""
    <svg viewBox="0 0 680 182" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:{FONT_SANS};">
      <rect x="1" y="1" width="678" height="180" rx="9" fill="#FFFFFF" stroke="#E2E8F0"/>
      <text x="14" y="19" font-size="10.5" font-weight="800" fill="#0F172A">Chart 2A: Per-Order Net Contribution Margin 2 (INR / Order)</text>
      <text x="14" y="32" font-size="8.4" fill="#64748B">Units: Indian Rupees &amp; % of Order Value | Quick-Commerce includes 20% commission + 18% Goods &amp; Services Tax + 10% ads</text>

      <line x1="54" y1="46" x2="54" y2="148" stroke="#94A3B8"/>
      <line x1="54" y1="148" x2="650" y2="148" stroke="#94A3B8"/>
      <text x="48" y="151" text-anchor="end" font-size="8" fill="#64748B">0</text>
      <text x="48" y="116" text-anchor="end" font-size="8" fill="#64748B">500</text>
      <text x="48" y="81" text-anchor="end" font-size="8" fill="#64748B">1,000</text>
      <text x="48" y="51" text-anchor="end" font-size="8" fill="#64748B">1,400</text>

      <rect x="105" y="89.2" width="48" height="58.8" rx="3" fill="#CBD5E1"/>
      <text x="129" y="84" text-anchor="middle" font-size="8" font-weight="700" fill="#475569">Gross ₹840</text>
      <rect x="163" y="131.1" width="48" height="16.9" rx="3" fill="#D97706"/>
      <text x="187" y="125" text-anchor="middle" font-size="9" font-weight="800" fill="#D97706">₹241</text>
      <text x="158" y="161" text-anchor="middle" font-size="8.4" font-weight="700" fill="#0F172A">Quick-Commerce (16.1% Net)</text>

      <rect x="260" y="54" width="168" height="22" rx="5" fill="#ECFDF5" stroke="#059669"/>
      <text x="344" y="68.5" text-anchor="middle" font-size="8.6" font-weight="800" fill="#059669">4.27x Profit Uplift (+₹789/order)</text>

      <rect x="466" y="58.7" width="48" height="89.3" rx="3" fill="#94A3B8"/>
      <text x="490" y="53" text-anchor="middle" font-size="8" font-weight="700" fill="#475569">Gross ₹1,276</text>
      <rect x="524" y="75.9" width="48" height="72.1" rx="3" fill="#059669"/>
      <text x="548" y="70" text-anchor="middle" font-size="9.5" font-weight="800" fill="#059669">₹1,030</text>
      <text x="519" y="161" text-anchor="middle" font-size="8.4" font-weight="700" fill="#0F172A">Snitch Now Direct (46.8% Net)</text>

      <text x="14" y="174" font-size="8" fill="#475569"><tspan font-weight="700">Takeaway:</tspan> Own channel eliminates 33.6% marketplace fee + ad spend while 3-piece outfit selling lifts Average Order Value from ₹1,500 to ₹2,200.</text>
    </svg>
    """


def svg_lifecycle_arch_s3() -> str:
    """Slide 3 Diagram: Monthly Customer & AI System Workflow Loop."""
    return f"""
    <svg viewBox="0 0 1376 172" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:{FONT_SANS};">
      <defs>
        <marker id="arw3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#334155"/>
        </marker>
      </defs>
      <rect x="1" y="1" width="1374" height="170" rx="10" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.3"/>
      <text x="16" y="19" font-size="10.4" font-weight="800" fill="#0F172A">END-TO-END COMMERCIAL FUNNEL &amp; GROUNDED ARTIFICIAL INTELLIGENCE WORKFLOW (LIVE IN LOCALHOST PROTOTYPE)</text>

      <rect x="16" y="31" width="200" height="90" rx="8" fill="#0F172A"/>
      <text x="116" y="49" text-anchor="middle" font-size="9.3" font-weight="800" fill="#34D399">1. Demand &amp; Acquisition</text>
      <text x="116" y="64" text-anchor="middle" font-size="8.1" fill="#E2E8F0">In-Bag QR Pass (~₹20 Acquisition Cost)</text>
      <text x="116" y="77" text-anchor="middle" font-size="8.1" fill="#E2E8F0">Thursday 6 PM Exclusive Early Drops</text>
      <text x="116" y="90" text-anchor="middle" font-size="8.1" fill="#E2E8F0">WhatsApp Group Room Invitation Link</text>
      <text x="116" y="103" text-anchor="middle" font-size="8.1" fill="#FDE68A">Natural-Language or Photo Search</text>

      <rect x="236" y="31" width="206" height="90" rx="8" fill="#EEF2FF" stroke="#4F46E5" stroke-width="1.3"/>
      <text x="339" y="49" text-anchor="middle" font-size="9.3" font-weight="800" fill="#3730A3">2. Intent &amp; Memory</text>
      <text x="339" y="64" text-anchor="middle" font-size="8.1" fill="#312E81">Extracts Event, Size, Style &amp; Budget</text>
      <text x="339" y="77" text-anchor="middle" font-size="8.1" fill="#312E81">Multi-Turn Chat Refinement Memory</text>
      <text x="339" y="90" text-anchor="middle" font-size="8.1" fill="#312E81">Extracts Uploaded Photo Colour Vibe</text>
      <text x="339" y="103" text-anchor="middle" font-size="8.1" fill="#312E81">Syncs Shared Group Member Rules</text>

      <rect x="462" y="31" width="218" height="90" rx="8" fill="#F0F9FF" stroke="#0284C7" stroke-width="1.3"/>
      <text x="571" y="49" text-anchor="middle" font-size="9.3" font-weight="800" fill="#075985">3. Live Stock Pre-Filter</text>
      <text x="571" y="64" text-anchor="middle" font-size="8.1" fill="#0C4A6E">Hybrid Text + Image Catalogue Search</text>
      <text x="571" y="77" text-anchor="middle" font-size="8.1" fill="#0C4A6E">Under 320 ms 95th-Percentile Response</text>
      <text x="571" y="90" text-anchor="middle" font-size="8.1" font-weight="700" fill="#059669">Filter: Store &le;4 km &amp; Quantity &ge;2</text>
      <text x="571" y="103" text-anchor="middle" font-size="8.1" fill="#0C4A6E">Zero Fake Styles or Stockout Clashes</text>

      <rect x="700" y="31" width="212" height="90" rx="8" fill="#ECFDF5" stroke="#059669" stroke-width="1.3"/>
      <text x="806" y="49" text-anchor="middle" font-size="9.3" font-weight="800" fill="#065F46">4. Complete-Outfit Solver</text>
      <text x="806" y="64" text-anchor="middle" font-size="8.1" fill="#064E3B">Builds Shirt + Trouser + Footwear Set</text>
      <text x="806" y="77" text-anchor="middle" font-size="8.1" fill="#064E3B">Non-Identical Friends Group Harmony</text>
      <text x="806" y="90" text-anchor="middle" font-size="8.1" fill="#064E3B">Re-Ranks via Customer Fit Vault DNA</text>
      <text x="806" y="103" text-anchor="middle" font-size="8.1" fill="#064E3B">Lifts Order Value to ₹2,200 Basket</text>

      <rect x="932" y="31" width="210" height="90" rx="8" fill="#0F172A" stroke="#D97706" stroke-width="1.3"/>
      <text x="1037" y="49" text-anchor="middle" font-size="9.3" font-weight="800" fill="#FBBF24">5. Virtual Try-On &amp; Privacy</text>
      <text x="1037" y="64" text-anchor="middle" font-size="8.1" fill="#E2E8F0">Licensed Commercial Engine (~₹5.10/img)</text>
      <text x="1037" y="77" text-anchor="middle" font-size="8.1" fill="#E2E8F0">Side-by-Side Look A/B &amp; Drape Toggle</text>
      <text x="1037" y="90" text-anchor="middle" font-size="8.1" fill="#FDE68A">Look Preview &ne; Physical Fit Guarantee</text>
      <text x="1037" y="103" text-anchor="middle" font-size="8.1" fill="#E2E8F0">24-Hour Auto-Delete Data Compliance</text>

      <rect x="1162" y="31" width="196" height="90" rx="8" fill="#FFFBEB" stroke="#D97706" stroke-width="1.3"/>
      <text x="1260" y="49" text-anchor="middle" font-size="9.3" font-weight="800" fill="#92400E">6. Checkout &amp; 60-Min Loop</text>
      <text x="1260" y="64" text-anchor="middle" font-size="8.1" fill="#78350F">Split Friends Pay vs Host Checkout</text>
      <text x="1260" y="77" text-anchor="middle" font-size="8.1" fill="#78350F">Unified Payments Interface Hold</text>
      <text x="1260" y="90" text-anchor="middle" font-size="8.1" fill="#78350F">7-Minute Doorstep Try-2-Fit Window</text>
      <text x="1260" y="103" text-anchor="middle" font-size="8.1" fill="#78350F">25-Second Monthly Repeat Purchase</text>

      <line x1="216" y1="76" x2="234" y2="76" stroke="#334155" stroke-width="1.7" marker-end="url(#arw3)"/>
      <line x1="442" y1="76" x2="460" y2="76" stroke="#334155" stroke-width="1.7" marker-end="url(#arw3)"/>
      <line x1="680" y1="76" x2="698" y2="76" stroke="#334155" stroke-width="1.7" marker-end="url(#arw3)"/>
      <line x1="912" y1="76" x2="930" y2="76" stroke="#334155" stroke-width="1.7" marker-end="url(#arw3)"/>
      <line x1="1142" y1="76" x2="1160" y2="76" stroke="#334155" stroke-width="1.7" marker-end="url(#arw3)"/>

      <path d="M 1260 121 L 1260 147 L 116 147 L 116 123" fill="none" stroke="#059669" stroke-width="1.4" stroke-dasharray="4,3" marker-end="url(#arw3)"/>
      <rect x="355" y="136" width="666" height="20" rx="4" fill="#ECFDF5"/>
      <text x="688" y="149.5" text-anchor="middle" font-size="8.3" font-weight="800" fill="#065F46">Owned Data Compounding Loop: Every Doorstep Keep or Return Refines Customer Fit Vault &amp; Nightly Store Size Replenishment</text>
    </svg>
    """


def svg_ops_pipeline() -> str:
    """Slide 4 Diagram: End-to-End 60-Min Store-to-Doorstep & Restock Operations Pipeline."""
    return f"""
    <svg viewBox="0 0 1376 178" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:{FONT_SANS};">
      <defs>
        <marker id="arw4" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#334155"/>
        </marker>
      </defs>
      <rect x="1" y="1" width="1374" height="176" rx="10" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.3"/>
      <text x="16" y="19" font-size="10.4" font-weight="800" fill="#0F172A">END-TO-END 60-MINUTE STORE OPERATIONS &amp; REVERSE-RESTOCK WORKFLOW (AVERAGE 46–52 MINUTES TO DOORSTEP)</text>

      <rect x="16" y="30" width="206" height="88" rx="8" fill="#FFFBEB" stroke="#D97706" stroke-width="1.3"/>
      <text x="119" y="47" text-anchor="middle" font-size="9.3" font-weight="800" fill="#92400E">0–1 Min | Reserve &amp; Lock</text>
      <text x="119" y="62" text-anchor="middle" font-size="8.1" fill="#78350F">• Nearest store &le;4 km selected</text>
      <text x="119" y="75" text-anchor="middle" font-size="8.1" fill="#78350F">• &lt;60 sec Point-of-Sale stock sync</text>
      <text x="119" y="88" text-anchor="middle" font-size="8.1" fill="#78350F">• Reserve-1 walk-in safety lock</text>
      <text x="119" y="101" text-anchor="middle" font-size="8.1" fill="#78350F">• Unified Payments Interface hold</text>

      <rect x="244" y="30" width="206" height="88" rx="8" fill="#EEF2FF" stroke="#4F46E5" stroke-width="1.3"/>
      <text x="347" y="47" text-anchor="middle" font-size="9.3" font-weight="800" fill="#3730A3">1–8 Min | Store Pick &amp; Steam</text>
      <text x="347" y="62" text-anchor="middle" font-size="8.1" fill="#312E81">• Picker alert (+₹25 speed bonus)</text>
      <text x="347" y="75" text-anchor="middle" font-size="8.1" fill="#312E81">• Barcode scan Primary + Backup size</text>
      <text x="347" y="88" text-anchor="middle" font-size="8.1" fill="#312E81">• 90-sec express steam &amp; zip pouch</text>
      <text x="347" y="101" text-anchor="middle" font-size="8.1" fill="#312E81">• Front-desk courier staging bay</text>

      <rect x="472" y="30" width="206" height="88" rx="8" fill="#F0F9FF" stroke="#0284C7" stroke-width="1.3"/>
      <text x="575" y="47" text-anchor="middle" font-size="9.3" font-weight="800" fill="#075985">8–15 Min | Delivery Dispatch</text>
      <text x="575" y="62" text-anchor="middle" font-size="8.1" fill="#0C4A6E">• Auto-bid lowest arrival estimate</text>
      <text x="575" y="75" text-anchor="middle" font-size="8.1" fill="#0C4A6E">• Shadowfax, Porter &amp; Borzo fleet</text>
      <text x="575" y="88" text-anchor="middle" font-size="8.1" fill="#0C4A6E">• Peak Thu–Sun evening retainers</text>
      <text x="575" y="101" text-anchor="middle" font-size="8.1" fill="#0C4A6E">• Under 10-min rider store pickup</text>

      <rect x="700" y="30" width="206" height="88" rx="8" fill="#ECFDF5" stroke="#059669" stroke-width="1.3"/>
      <text x="803" y="47" text-anchor="middle" font-size="9.3" font-weight="800" fill="#065F46">15–46 Min | Two-Wheeler Ride</text>
      <text x="803" y="62" text-anchor="middle" font-size="8.1" fill="#064E3B">• &le;4 km store delivery polygon</text>
      <text x="803" y="75" text-anchor="middle" font-size="8.1" fill="#064E3B">• Monsoon Shield tightens to 2.5 km</text>
      <text x="803" y="88" text-anchor="middle" font-size="8.1" fill="#064E3B">• Group bags colour-tagged by name</text>
      <text x="803" y="101" text-anchor="middle" font-size="8.1" fill="#064E3B">• Live WhatsApp tracking link</text>

      <rect x="928" y="30" width="206" height="88" rx="8" fill="#0F172A"/>
      <text x="1031" y="47" text-anchor="middle" font-size="9.3" font-weight="800" fill="#34D399">46–53 Min | 7-Min Try-2-Fit</text>
      <text x="1031" y="62" text-anchor="middle" font-size="8.1" fill="#E2E8F0">• 7-min doorstep fit verification</text>
      <text x="1031" y="75" text-anchor="middle" font-size="8.1" fill="#E2E8F0">• Hard timer (₹30 wait fee &gt;10 min)</text>
      <text x="1031" y="88" text-anchor="middle" font-size="8.1" fill="#E2E8F0">• Courier scans kept garment tag</text>
      <text x="1031" y="101" text-anchor="middle" font-size="8.1" fill="#FDE68A">• Charges only kept items instantly</text>

      <rect x="1156" y="30" width="202" height="88" rx="8" fill="#F8FAFC" stroke="#475569" stroke-width="1.3"/>
      <text x="1257" y="47" text-anchor="middle" font-size="9.3" font-weight="800" fill="#0F172A">&le;120 Min | Store Restock</text>
      <text x="1257" y="62" text-anchor="middle" font-size="8.1" fill="#334155">• +₹25 return trip to origin store</text>
      <text x="1257" y="75" text-anchor="middle" font-size="8.1" fill="#334155">• &lt;3 min steam quality check to rack</text>
      <text x="1257" y="88" text-anchor="middle" font-size="8.1" fill="#334155">• 8:00 AM warehouse milk-run van</text>
      <text x="1257" y="101" text-anchor="middle" font-size="8.1" fill="#334155">• Zero dead-stock write-offs</text>

      <line x1="222" y1="74" x2="242" y2="74" stroke="#334155" stroke-width="1.7" marker-end="url(#arw4)"/>
      <line x1="450" y1="74" x2="470" y2="74" stroke="#334155" stroke-width="1.7" marker-end="url(#arw4)"/>
      <line x1="678" y1="74" x2="698" y2="74" stroke="#334155" stroke-width="1.7" marker-end="url(#arw4)"/>
      <line x1="906" y1="74" x2="926" y2="74" stroke="#334155" stroke-width="1.7" marker-end="url(#arw4)"/>
      <line x1="1134" y1="74" x2="1154" y2="74" stroke="#334155" stroke-width="1.7" marker-end="url(#arw4)"/>

      <rect x="16" y="129" width="1342" height="36" rx="7" fill="#0F172A"/>
      <rect x="24" y="135" width="66" height="24" rx="4" fill="#D97706"/>
      <text x="57" y="150.5" text-anchor="middle" font-size="8.2" font-weight="800" fill="#FFFFFF">0–1 min</text>
      <rect x="94" y="135" width="175" height="24" rx="4" fill="#4F46E5"/>
      <text x="181" y="150.5" text-anchor="middle" font-size="8.2" font-weight="800" fill="#FFFFFF">1–8 min Store Pick &amp; Steam</text>
      <rect x="273" y="135" width="175" height="24" rx="4" fill="#0284C7"/>
      <text x="360" y="150.5" text-anchor="middle" font-size="8.2" font-weight="800" fill="#FFFFFF">8–15 min Rider Pickup</text>
      <rect x="452" y="135" width="590" height="24" rx="4" fill="#059669"/>
      <text x="747" y="150.5" text-anchor="middle" font-size="8.5" font-weight="800" fill="#FFFFFF">15–46 min Two-Wheeler Transit (&le;4 km Store Zone | Avg 46–52 Minutes)</text>
      <rect x="1046" y="135" width="304" height="24" rx="4" fill="#1E293B" stroke="#34D399"/>
      <text x="1198" y="150.5" text-anchor="middle" font-size="8.2" font-weight="800" fill="#34D399">46–53 min Try-2-Fit + Instant Settlement</text>
    </svg>
    """


def svg_slide5_charts() -> str:
    """Slide 5 Charts: (5A) 12-Month Order & Share Ramp + (5B) Rs 30 Cr Budget Allocation."""
    months = ["M0", "M2", "M4", "M6", "M8", "M10", "M12"]
    sn = [4.5, 6.35, 8.6, 11.2, 14.0, 16.9, 19.95]
    qc = [25.5, 25.7, 25.93, 26.2, 26.47, 26.73, 27.0]
    sh = [15.0, 19.8, 24.9, 29.9, 34.6, 38.7, 42.5]

    bars = ""
    pts = []
    for i, m in enumerate(months):
        x = 64 + i * 74
        h_sn = sn[i] * 2.6
        h_qc = qc[i] * 2.6
        y_sn = 198 - h_sn
        y_qc = y_sn - h_qc
        bars += f"""
          <rect x="{x}" y="{y_qc:.1f}" width="36" height="{h_qc:.1f}" rx="2" fill="#F59E0B" opacity="0.88"/>
          <rect x="{x}" y="{y_sn:.1f}" width="36" height="{h_sn:.1f}" rx="2" fill="#059669"/>
          <text x="{x+18}" y="{y_qc-4.5:.1f}" text-anchor="middle" font-size="8.1" font-weight="700" fill="#0F172A">{sn[i]+qc[i]:.1f}k</text>
          <text x="{x+18}" y="211" text-anchor="middle" font-size="8.5" font-weight="700" fill="#475569">{m}</text>
        """
        ly = 198 - sh[i] * 2.6
        pts.append((x + 18, ly, sh[i]))

    poly = " ".join(f"{px:.1f},{py:.1f}" for px, py, _ in pts)
    dots = "".join(
        f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.6" fill="#4F46E5" stroke="#FFFFFF" stroke-width="1.3"/>'
        f'<rect x="{px-18:.1f}" y="{py+6:.1f}" width="36" height="13" rx="3" fill="#FFFFFF" fill-opacity="0.94" stroke="#C7D2FE" stroke-width="0.8"/>'
        f'<text x="{px:.1f}" y="{py+15.5:.1f}" text-anchor="middle" font-size="8" font-weight="800" fill="#3730A3">{val:.1f}%</text>'
        for px, py, val in pts
    )

    return f"""
    <svg viewBox="0 0 1376 262" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:{FONT_SANS};">
      <!-- Chart 5A -->
      <rect x="1" y="1" width="676" height="260" rx="10" fill="#FFFFFF" stroke="#E2E8F0"/>
      <text x="16" y="21" font-size="11" font-weight="800" fill="#0F172A">Chart 5A: Monthly Orders &amp; Snitch Now Share Ramp (Month 0 to Month 12)</text>
      <text x="16" y="34" font-size="8.5" fill="#64748B">Units: Thousand orders/month (Left) &amp; Share % (Right) | Illustrative projection from 15.0% baseline</text>

      <rect x="16" y="44" width="9" height="9" rx="2" fill="#059669"/><text x="29" y="52" font-size="8.4" font-weight="700" fill="#0F172A">Snitch Now Direct (4.5k&rarr;19.95k)</text>
      <rect x="195" y="44" width="9" height="9" rx="2" fill="#F59E0B"/><text x="208" y="52" font-size="8.4" font-weight="700" fill="#0F172A">Quick-Commerce (+5.9%: 25.5k&rarr;27.0k)</text>
      <circle cx="445" cy="48.5" r="3.8" fill="#4F46E5"/><text x="453" y="52" font-size="8.4" font-weight="800" fill="#4F46E5">Share % (15%&rarr;42.5%)</text>

      <line x1="48" y1="68" x2="48" y2="198" stroke="#94A3B8"/>
      <line x1="48" y1="198" x2="572" y2="198" stroke="#94A3B8"/>
      <line x1="572" y1="68" x2="572" y2="198" stroke="#94A3B8"/>
      <text x="42" y="201" text-anchor="end" font-size="8" fill="#64748B">0</text>
      <text x="42" y="136" text-anchor="end" font-size="8" fill="#64748B">25k</text>
      <text x="42" y="72" text-anchor="end" font-size="8" fill="#64748B">50k</text>
      <text x="578" y="201" font-size="8" fill="#4F46E5">0%</text>
      <text x="578" y="136" font-size="8" fill="#4F46E5">25%</text>
      <text x="578" y="72" font-size="8" fill="#4F46E5">50%</text>
      <line x1="48" y1="94" x2="572" y2="94" stroke="#E11D48" stroke-dasharray="4,3"/>
      <text x="54" y="90" font-size="7.8" font-weight="800" fill="#E11D48">40% Target Line</text>

      {bars}
      <polyline points="{poly}" fill="none" stroke="#4F46E5" stroke-width="2.1"/>
      {dots}
      <text x="16" y="241" font-size="8.5" fill="#475569"><tspan font-weight="700">Takeaway:</tspan> Clears 40% goal in Month 11 and exits Month 12 at 42.5% direct share while total fast orders grow +56.5% (30.0k to 46.95k/mo).</text>

      <!-- Chart 5B: Budget Allocation -->
      <rect x="692" y="1" width="683" height="260" rx="10" fill="#FFFFFF" stroke="#E2E8F0"/>
      <text x="708" y="21" font-size="11" font-weight="800" fill="#0F172A">Chart 5B: Reconciled 12-Month Capital &amp; Operating Budget (₹30.00 Crore Ceiling)</text>
      <text x="708" y="34" font-size="8.5" fill="#64748B">Units: INR Crore &amp; % Share | ₹27.50 Crore Active Spend + ₹2.50 Crore Service Reserve = ₹30.00 Crore Total (Zero Coupon Burn)</text>

      <line x1="916" y1="54" x2="916" y2="196" stroke="#94A3B8"/>
      <line x1="916" y1="196" x2="1352" y2="196" stroke="#94A3B8"/>
      <text x="916" y="210" text-anchor="middle" font-size="8" fill="#64748B">0</text>
      <text x="1008.5" y="210" text-anchor="middle" font-size="8" fill="#64748B">2.5</text>
      <text x="1101" y="210" text-anchor="middle" font-size="8" fill="#64748B">5.0</text>
      <text x="1193.5" y="210" text-anchor="middle" font-size="8" fill="#64748B">7.5</text>
      <text x="1286" y="210" text-anchor="middle" font-size="8" fill="#64748B">10.0 Cr</text>

      <text x="908" y="72" text-anchor="end" font-size="8.7" font-weight="700" fill="#0F172A">1. Store Hubs, Pods &amp; Buffer Stock</text>
      <rect x="916" y="59" width="314.5" height="18" rx="4" fill="#0F172A"/>
      <text x="1237" y="72" font-size="8.6" font-weight="800" fill="#0F172A">₹8.50 Cr (28.3%)</text>

      <text x="908" y="101" text-anchor="end" font-size="8.7" font-weight="700" fill="#0F172A">2. QR Bridge, Squad &amp; Drop Marketing</text>
      <rect x="916" y="88" width="314.5" height="18" rx="4" fill="#059669"/>
      <text x="1237" y="101" font-size="8.6" font-weight="800" fill="#059669">₹8.50 Cr (28.3%)</text>

      <text x="908" y="130" text-anchor="end" font-size="8.7" font-weight="700" fill="#0F172A">3. AI Stylist, Try-On, Squad &amp; Store Sync</text>
      <rect x="916" y="117" width="196.1" height="18" rx="4" fill="#4F46E5"/>
      <text x="1118" y="130" font-size="8.6" font-weight="800" fill="#4F46E5">₹5.30 Cr (17.7%)</text>

      <text x="908" y="159" text-anchor="end" font-size="8.7" font-weight="700" fill="#0F172A">4. Pickers, Delivery Fleet &amp; Retainers</text>
      <rect x="916" y="146" width="192.4" height="18" rx="4" fill="#0284C7"/>
      <text x="1114" y="159" font-size="8.6" font-weight="800" fill="#0284C7">₹5.20 Cr (17.3%)</text>

      <text x="908" y="188" text-anchor="end" font-size="8.7" font-weight="700" fill="#0F172A">5. Monsoon &amp; Festive Delivery Buffer</text>
      <rect x="916" y="175" width="92.5" height="18" rx="4" fill="#D97706"/>
      <text x="1015" y="188" font-size="8.6" font-weight="800" fill="#D97706">₹2.50 Cr (8.3%)</text>

      <text x="708" y="241" font-size="8.5" fill="#475569"><tspan font-weight="700">Payback Reality:</tspan> 146,000 Year-1 direct orders yield ₹15.04 Crore Contribution Profit (+₹7.39 Cr incremental); active spend pays back in ~18.1 months.</text>
    </svg>
    """


def build_slides() -> str:
    mvp_shot = f"file://{BASE_DIR}/mvp_live_preview.png"
    look_om = f"file://{ASSETS_DIR}/look_old_money.jpg"
    look_fs = f"file://{ASSETS_DIR}/look_fest_street.jpg"
    look_tp = f"file://{ASSETS_DIR}/look_trial_pouch.jpg"

    # SLIDE 1: EXECUTIVE THESIS, CORE GAP, FOUR-FUNCTION STRATEGY & UN-CROPPED WORKING SOFTWARE
    s1 = f"""
    <section class="slide cover">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:9px;">
        <span style="background:rgba(16,185,129,0.16); border:1px solid #10B981; color:#6EE7B7; padding:4px 12px; border-radius:999px; font-size:9.8px; font-weight:800; letter-spacing:0.6px;">
          SNITCH NOW 2.0 &bull; 5-SLIDE CASE COMPETITION SUBMISSION + WORKING LOCALHOST SOFTWARE
        </span>
        <span style="color:#CBD5E1; font-size:10.3px; font-weight:700;">
          GitHub Repository &amp; Full Code: <a class="lnk" href="{GITHUB_URL}">{GITHUB_URL}</a>
        </span>
      </div>

      <div class="grid g-11-9" style="gap:18px; flex:1; align-items:stretch;">
        <!-- Left Column -->
        <div style="display:flex; flex-direction:column; justify-content:space-between; gap:8px;">
          <div>
            <h1 style="font-size:30px; font-weight:900; line-height:1.1; color:#FFFFFF; margin-bottom:6px;">
              Turning 40 Brand Stores + Social Styling Into an<br/><span style="color:#34D399;">Owned 60-Minute Fashion Engine</span>
            </h1>
            <p style="font-size:11.6px; line-height:1.4; color:#CBD5E1;">
              Raising Snitch Now's fast-delivery order share from <strong style="color:#FFFFFF;">15.0% to 42.5%</strong> in 12 months across
              <strong style="color:#FFFFFF;">3 metropolitan cities</strong> within <strong style="color:#FFFFFF;">₹30 Crore</strong> — solving why occasion shoppers stay on
              Quick-Commerce apps while growing Blinkit/Zepto volume <strong style="color:#FBBF24;">+5.9%</strong> with <strong>zero deep discounting</strong>.
            </p>
          </div>

          <div style="background:rgba(255,255,255,0.06); border:1px solid #334155; border-left:4px solid #34D399; border-radius:8px; padding:9px 12px;">
            <div style="font-size:9.4px; font-weight:800; color:#34D399; letter-spacing:0.5px; margin-bottom:2px;">ONE CORE CUSTOMER BEHAVIOUR GAP (DELIVERY SPEED IS NOT THE BARRIER)</div>
            <p style="font-size:10.8px; font-weight:700; color:#FFFFFF; margin-bottom:2px;">
              "The Occasion-Confidence &amp; Social-Styling Gap"
            </p>
            <p style="font-size:9.9px; line-height:1.35; color:#CBD5E1;">
              Young buyers use Blinkit or Zepto daily for safe basics, yet 45–60 minute fashion peers prove buyers wait an hour for party or campus outfits <em>only when</em> complete outfit matching, friend approval, and exact fit are assured. Today Snitch Now feels like a slower flat product grid.
            </p>
          </div>

          <div class="grid g2" style="gap:8px;">
            <div style="background:rgba(16,185,129,0.12); border:1px solid #10B981; border-radius:8px; padding:8px 10px;">
              <div style="font-size:9.2px; font-weight:800; color:#6EE7B7; margin-bottom:2px;">1. MARKETING &amp; DEMAND ENGINE (ZERO COUPON WAR)</div>
              <p style="font-size:9.7px; line-height:1.33; color:#E2E8F0;">Compliant In-Bag QR Style Passes inside Quick-Commerce parcels (~₹20 Customer Acquisition Cost), WhatsApp group links, and Thursday 6 PM Exclusive Drop Club (14 days before marketplaces).</p>
            </div>
            <div style="background:rgba(79,70,229,0.18); border:1px solid #6366F1; border-radius:8px; padding:8px 10px;">
              <div style="font-size:9.2px; font-weight:800; color:#A5B4FC; margin-bottom:2px;">2. PRODUCT &amp; SOCIAL STYLING MOAT</div>
              <p style="font-size:9.7px; line-height:1.33; color:#E2E8F0;">Multi-player <strong>Squad Rooms</strong> (1 host invites 3.5 friends) + Live-Store Artificial Intelligence Stylist + Lenskart-inspired <strong>Virtual Try-On</strong> (visual preview strictly separated from body fit sizing).</p>
            </div>
            <div style="background:rgba(245,158,11,0.12); border:1px solid #D97706; border-radius:8px; padding:8px 10px;">
              <div style="font-size:9.2px; font-weight:800; color:#FDE68A; margin-bottom:2px;">3. SALES &amp; MERCHANDISING UPLIFT</div>
              <p style="font-size:9.7px; line-height:1.33; color:#E2E8F0;">Complete 3-piece outfit bundling lifts Average Order Value (AOV) from ₹1,500 basics to <strong>₹2,200</strong> (+47%), multiplying Net Contribution Profit from ₹241 to <strong>₹1,030 per order</strong>.</p>
            </div>
            <div style="background:rgba(255,255,255,0.06); border:1px solid #475569; border-radius:8px; padding:8px 10px;">
              <div style="font-size:9.2px; font-weight:800; color:#93C5FD; margin-bottom:2px;">4. STORE OPERATIONS &amp; DOORSTEP ASSURANCE</div>
              <p style="font-size:9.7px; line-height:1.33; color:#E2E8F0;"><strong>40 Exclusive Brand Outlets (EBOs) + 6 Micro-Pods</strong> unlock 1,500+ styles within 4 km, governed by Reserve-1 stock guard, multi-fleet delivery, and <strong>7-minute Try-2-Fit</strong> holding &lt;2.5% returns.</p>
            </div>
          </div>

          <div style="background:rgba(255,255,255,0.04); border:1px solid #334155; border-radius:8px; padding:7px 11px; font-size:9.8px; color:#CBD5E1;">
            <strong style="color:#FFFFFF;">Target Segment &amp; Footprint:</strong> Urban Gen Z &amp; Young Millennials (18–28 years) dressing for college fests, dates, nightlife &amp; trips across <strong style="color:#6EE7B7;">Bengaluru, Mumbai Metropolitan Region &amp; Delhi-NCR</strong> (46 active local nodes; Hyderabad deferred to Year 2).
          </div>

          <div class="grid g4" style="gap:8px;">
            <div style="background:#064E3B; border:1px solid #10B981; border-radius:8px; padding:7px 10px;">
              <div style="font-size:8.7px; font-weight:700; color:#6EE7B7;">ORDER SHARE GOAL</div>
              <div style="font-size:18px; font-weight:900; color:#FFFFFF;">15% &rarr; 42.5%</div>
              <div style="font-size:8.7px; color:#A7F3D0;">Total fast market +56.5%</div>
            </div>
            <div style="background:#1E293B; border:1px solid #475569; border-radius:8px; padding:7px 10px;">
              <div style="font-size:8.7px; font-weight:700; color:#93C5FD;">PROFIT PER ORDER</div>
              <div style="font-size:18px; font-weight:900; color:#FFFFFF;">4.27x (₹1,030)</div>
              <div style="font-size:8.7px; color:#CBD5E1;">vs. ₹241 Quick-Commerce</div>
            </div>
            <div style="background:#1E293B; border:1px solid #475569; border-radius:8px; padding:7px 10px;">
              <div style="font-size:8.7px; font-weight:700; color:#FCD34D;">12-MONTH BUDGET</div>
              <div style="font-size:18px; font-weight:900; color:#FFFFFF;">₹27.5 Crore</div>
              <div style="font-size:8.7px; color:#CBD5E1;">+ ₹2.5 Cr Contingency</div>
            </div>
            <div style="background:#1E293B; border:1px solid #475569; border-radius:8px; padding:7px 10px;">
              <div style="font-size:8.7px; font-weight:700; color:#C4B5FD;">YEAR-1 SCALE</div>
              <div style="font-size:18px; font-weight:900; color:#FFFFFF;">₹32.12 Crore</div>
              <div style="font-size:8.7px; color:#CBD5E1;">146,000 Direct Orders</div>
            </div>
          </div>
        </div>

        <!-- Right Column: Un-cropped Storefront Screenshot + Localhost Quickstart -->
        <div style="display:flex; flex-direction:column; justify-content:space-between; gap:8px;">
          <div style="background:#FFFFFF; border-radius:10px; padding:9px; border:1px solid #334155; display:flex; flex-direction:column;">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
              <span style="font-size:9.8px; font-weight:800; color:#0F172A;">BUILT &amp; TESTED WORKING PROTOTYPE (NOT A SLIDE-ONLY CONCEPT)</span>
              <span style="font-size:9px; font-weight:800; background:#ECFDF5; color:#065F46; padding:2px 8px; border-radius:999px;">7/7 API Tests Pass</span>
            </div>
            <div style="background:#F8FAFC; border:1px solid #E2E8F0; border-radius:6px; overflow:hidden; display:flex; justify-content:center; align-items:center;">
              <img src="{mvp_shot}" alt="Snitch Now 2.0 Localhost Storefront Prototype" style="width:100%; height:415px; object-fit:contain; object-position:center; background:#FFFFFF;"/>
            </div>
          </div>

          <div style="background:rgba(255,255,255,0.06); border:1px solid #334155; border-radius:9px; padding:9px 12px;">
            <div style="font-size:9.5px; font-weight:800; color:#6EE7B7; margin-bottom:4px;">LIVE WORKING FEATURES IN PROTOTYPE + 1-MINUTE LOCAL SETUP</div>
            <p style="font-size:9.6px; color:#E2E8F0; line-height:1.4; margin-bottom:5px;">
              <span class="mono" style="background:#0F172A; padding:2px 6px; border-radius:4px; color:#FDE68A;">git clone {GITHUB_URL}.git &amp;&amp; cd Snitch-MDI &amp;&amp; python3 mvp/server.py</span>
            </p>
            <p style="font-size:9.5px; color:#CBD5E1; line-height:1.38;">
              Open <strong style="color:#FFFFFF;">http://localhost:8080</strong> &bull; Interactive 3-city store inventory, Reserve-1 stock guard, multi-turn Stylist chat, photo colour matching, live <span class="mono">?squad=CODE</span> Group Rooms, real-photo Virtual Try-On compositing, 60-minute tracker &amp; Strategy Console.
            </p>
          </div>
        </div>
      </div>
      {footer(1)}
    </section>
    """

    # SLIDE 2: MARKET DIAGNOSIS, CHANNEL CO-OPETITION & UNIT ECONOMICS
    s2 = f"""
    <section class="slide">
      <div class="hdr">
        <div>
          <div class="eyebrow">02 | Market Diagnosis, Channel Co-opetition, Merchandising Split &amp; Unit Economics</div>
          <div class="h1">Why Exiting Quick-Commerce Backfires — And How Co-opetition Delivers 4.27x Profit per Order</div>
          <div class="sub">Grounded in Snitch FY24–FY26 filings, Bain &amp; Redseer retail benchmarks, and 18% Goods &amp; Services Tax (GST) reconciled P&amp;L economics.</div>
        </div>
        <span class="pill emerald">Facts vs. Assumptions Audited</span>
      </div>

      <div class="grid g3" style="margin-bottom:9px;">
        <div class="card rose">
          <div class="ctitle">1. "Rented Customer" Margin Bleed <span class="badge">33.6% Fee Drain</span></div>
          <ul class="clean">
            <li>Snitch scaled FY24 ₹240 Cr &rarr; FY25 ₹498 Cr &rarr; <strong>FY26 ₹835 Crore Revenue</strong> (+68% Year-over-Year), yet posted ₹27 Cr net loss (Entrackr Nov 2026).</li>
            <li>Blinkit &amp; Zepto deduct <strong>20% commission + 18% GST (23.6%)</strong> plus <strong>10% ad spend</strong> and withhold 100% customer data, leaving only <strong>₹241 profit</strong>.</li>
          </ul>
        </div>
        <div class="card amber">
          <div class="ctitle">2. "Tiny Rack" vs. 142 Brand Stores <span class="badge amber">Unfair Retail Asset</span></div>
          <ul class="clean">
            <li>Grocery dark stores (1,500–3,000 sq ft) restrict fashion racks to 15–40 basics. Snitch already owns <strong>142 Exclusive Brand Outlets (EBOs)</strong> ($40M Series B).</li>
            <li>Activating 40 metropolitan stores + 6 dark Micro-Pods unlocks <strong>1,200–1,500+ full S–XXL styles</strong> within 4 km at zero extra high-street rent.</li>
          </ul>
        </div>
        <div class="card emerald">
          <div class="ctitle">3. Split-Catalog Co-opetition <span class="badge emerald">+5.9% Partner Growth</span></div>
          <ul class="clean">
            <li><strong>Partners Keep High-Turn Basics:</strong> 60–80 everyday tees, vests &amp; socks (₹499–₹999, &lt;6% returns) grow 25,500 &rarr; 27,000/month via daily grocery visits.</li>
            <li><strong>Compliant Bag QR Bridge:</strong> Hangtag converts basics buyers into Snitch Now occasion outfits at <strong>~₹20 Customer Acquisition Cost</strong> cleanly.</li>
          </ul>
        </div>
      </div>

      <div class="grid g-11-9" style="gap:12px; flex:1;">
        <div style="display:flex; flex-direction:column; justify-content:space-between; gap:8px;">
          <div style="height:184px;">{svg_cm2_bridge()}</div>

          <div class="card" style="padding:8px 12px;">
            <div class="ctitle">Full Per-Order Unit Economics Ledger (INR) <span class="badge indigo">18% GST Reconciled</span></div>
            <table class="tbl">
              <thead><tr><th>Profit &amp; Loss Line Item</th><th>Quick-Commerce</th><th>Snitch Now 2.0</th><th>Commercial &amp; Operations Driver</th></tr></thead>
              <tbody>
                <tr><td><strong>Average Order Value (AOV)</strong></td><td>₹1,500 (Single Basic)</td><td><strong>₹2,200 (3-Piece Outfit)</strong></td><td>AI Stylist completes full looks (+47% basket size)</td></tr>
                <tr><td><strong>Gross Product Margin (56% / 58%)</strong></td><td>₹840</td><td><strong>₹1,276</strong></td><td>Direct price integrity (zero deep-discount war)</td></tr>
                <tr><td><strong>Commission + 18% GST + Ads</strong></td><td style="color:#DC2626;">-₹504 (33.6% drain)</td><td style="color:#059669;"><strong>₹0</strong></td><td>Saves rented marketplace tax &amp; sponsored bidding</td></tr>
                <tr><td><strong>Delivery, Pick, AI &amp; Return Cost</strong></td><td>-₹95 (returns/shrink)</td><td>-₹246 (₹90 Delivery, ₹22 AI, Fees/Ret)</td><td>Try-2-Fit keeps returns &lt;2.5%; AI ~₹22/order</td></tr>
                <tr class="hl"><td><strong>Net Contribution Margin 2 (CM2)</strong></td><td>₹241 (16.1%)</td><td>₹1,030 (46.8% = 4.27x)</td><td><strong>+₹789 extra net cash profit per order</strong></td></tr>
              </tbody>
            </table>
          </div>

          <div class="card" style="padding:7px 12px;">
            <div class="ctitle">Transparency: Verified Ground Truth vs. Modelled Case Assumptions <span class="badge">Audit Clean</span></div>
            <table class="tbl">
              <tbody>
                <tr><td><strong>Verified Public Facts:</strong> FY24 ₹240 Cr &rarr; FY26 ₹835 Cr; $40M Series B; 142 brand stores; Bain ~16–17% Quick-Commerce e-retail share; Lenskart Virtual Try-On cuts returns ~20%&rarr;12%.</td>
                <td><strong>Case Assumptions:</strong> 15.0% starting order share (4,500 direct vs 25,500 partner orders/month); ₹30 Crore cap; ₹2,200 direct Average Order Value; &lt;2.5% post-trial returns.</td></tr>
              </tbody>
            </table>
          </div>
        </div>

        <div class="card dark" style="display:flex; flex-direction:column; justify-content:space-between; gap:8px;">
          <div>
            <div class="ctitle">Why Quick-Commerce &amp; Generic AI Clones Cannot Replicate This <span class="badge amber">Structural Moat</span></div>
            <table class="tbl" style="color:#E2E8F0; margin-top:4px;">
              <thead><tr><th>Competitive Dimension</th><th>Blinkit / Zepto / Generic Grid</th><th>Snitch Now 2.0 Direct Channel</th></tr></thead>
              <tbody>
                <tr><td style="color:#CBD5E1; background:transparent;">Assortment Within 4 km</td><td style="color:#F87171; background:transparent;">15–40 safe basics</td><td style="color:#34D399; background:transparent; font-weight:700;">1,200–1,500+ full-size styles</td></tr>
                <tr><td style="color:#CBD5E1; background:transparent;">Merchandising Drop Timing</td><td style="color:#F87171; background:transparent;">+14 days delayed</td><td style="color:#34D399; background:transparent; font-weight:700;">Day-0 Thursday 6 PM Exclusive</td></tr>
                <tr><td style="color:#CBD5E1; background:transparent;">Social Group Buying</td><td style="color:#F87171; background:transparent;">Single-person cart only</td><td style="color:#34D399; background:transparent; font-weight:700;">Squad Rooms + Split UPI</td></tr>
                <tr><td style="color:#CBD5E1; background:transparent;">Look &amp; Fit Assurance</td><td style="color:#F87171; background:transparent;">Zero trial (2-min drop)</td><td style="color:#34D399; background:transparent; font-weight:700;">Virtual Try-On + 7-Min Trial</td></tr>
                <tr><td style="color:#CBD5E1; background:transparent;">First-Party Data Owned</td><td style="color:#F87171; background:transparent;">0% customer identity</td><td style="color:#34D399; background:transparent; font-weight:700;">90,000+ Fit Vault size profiles</td></tr>
                <tr><td style="color:#CBD5E1; background:transparent;">Net Profit per Order</td><td style="color:#F87171; background:transparent;">₹241 (16.1%)</td><td style="color:#34D399; background:transparent; font-weight:700;">₹1,030 (46.8% = 4.27x)</td></tr>
              </tbody>
            </table>
          </div>

          <div style="background:rgba(16,185,129,0.12); border:1px solid #10B981; border-radius:7px; padding:8px 11px;">
            <div style="font-size:9.3px; font-weight:800; color:#6EE7B7; margin-bottom:2px;">SPLIT-CATALOG MERCHANDISING RULE (ZERO CANNIBALISATION)</div>
            <p class="body" style="font-size:9.7px;">
              <strong>Partner Channels (60–80 SKUs):</strong> Everyday ₹499–₹999 essentials capture impulse convenience visits. <strong>Snitch Now 2.0 (1,200–1,500+ SKUs):</strong> Premium ₹1,800–₹3,000+ partywear, overshirts, cargos &amp; Day-0 weekly drops build direct habit.
            </p>
          </div>

          <div style="background:#1E293B; border-radius:8px; padding:9px 11px; border:1px solid #334155;">
            <div style="font-size:9.3px; font-weight:800; color:#FDE68A; margin-bottom:3px;">OPERATIONAL PROOF: THE 10-MINUTE GROCERY RIDER CONSTRAINT</div>
            <p class="body" style="font-size:9.7px;">
              A 10-minute grocery rider carrying milk and ice cream across multiple stops <strong>cannot wait 7 minutes</strong> at a doorstep or return rejected trousers to a brand store within 120 minutes. Dedicated fashion riders dispatched from Snitch's own 40 brand stores can.
            </p>
          </div>
        </div>
      </div>
      {footer(2)}
    </section>
    """

    # SLIDE 3: MARKETING, DEMAND ENGINE, SALES FUNNEL & COHERENT AI PRODUCT (BALANCED, ZERO EMPTY VOIDS)
    s3 = f"""
    <section class="slide">
      <div class="hdr">
        <div>
          <div class="eyebrow">03 | Marketing, Organic Acquisition, Sales Conversion &amp; Coherent Product Experience</div>
          <div class="h1">Driving Direct Demand Without Deep Discounts: Squad Rooms + AI Stylist + Virtual Try-On</div>
          <div class="sub">Integrated 30-day customer lifecycle converting ~₹20 QR scans into ₹2,200 complete-outfit sales and 25-second monthly repeat orders.</div>
        </div>
        <span class="pill indigo">Full Journey Working in Prototype</span>
      </div>

      <div class="grid g3" style="margin-bottom:9px;">
        <div class="card">
          <div style="display:flex; gap:9px; align-items:center; margin-bottom:5px;">
            <img src="{look_fs}" alt="Squad Room Group Look" style="width:46px; height:46px; object-fit:cover; border-radius:6px;"/>
            <div>
              <span class="badge indigo">MARKETING + VIRAL SALES</span>
              <div style="font-size:12.2px; font-weight:800;">Snitch Squad Rooms</div>
            </div>
          </div>
          <ul class="clean">
            <li><strong>Organic Event Trigger:</strong> Host creates room for college fest, farewell, birthday or trip and shares link (<span class="mono">?squad=CODE</span>) on WhatsApp.</li>
            <li><strong>Multi-Friend AI Solver:</strong> Curates <em>complementary, non-identical outfits</em> per member's size, style &amp; budget from live nearby store stock.</li>
            <li><strong>Viral Acquisition Math:</strong> Individual Split Unified Payments Interface (UPI) or Host Pay + <strong>1 host brings 3.5 friends</strong> at near-zero ad spend.</li>
          </ul>
        </div>

        <div class="card">
          <div style="display:flex; gap:9px; align-items:center; margin-bottom:5px;">
            <img src="{look_om}" alt="AI Stylist Outfit" style="width:46px; height:46px; object-fit:cover; border-radius:6px;"/>
            <div>
              <span class="badge emerald">MERCHANDISING + BASKET GROWTH</span>
              <div style="font-size:12.2px; font-weight:800;">Grounded AI Stylist &amp; Search</div>
            </div>
          </div>
          <ul class="clean">
            <li><strong>Text &amp; Visual Matching:</strong> Understands prompts like <em>"farewell outfit under ₹2,500"</em> or extracts colour palettes from uploaded outfit photos.</li>
            <li><strong>Conversational Refinement:</strong> Users tweak styling (<em>"make shirt olive"</em>) or swap single pieces inline while keeping total inside budget.</li>
            <li><strong>Zero Hallucination Rule:</strong> Pre-filters catalogue to live store inventory (&le;4 km, stock &ge;2) before ranking so shoppers never hit stockouts.</li>
          </ul>
        </div>

        <div class="card">
          <div style="display:flex; gap:9px; align-items:center; margin-bottom:5px;">
            <img src="{look_tp}" alt="Virtual Try-On and Trial Pouch" style="width:46px; height:46px; object-fit:cover; border-radius:6px;"/>
            <div>
              <span class="badge amber">CONVERSION + RETURN CONTROL</span>
              <div style="font-size:12.2px; font-weight:800;">Snitch Mirror Virtual Try-On</div>
            </div>
          </div>
          <ul class="clean">
            <li><strong>Lenskart-Style Confidence:</strong> Preview tucked/untucked drape, indoor/evening lighting, and side-by-side Look A vs Look B on user's own photo.</li>
            <li><strong>Strict Truth Guardrail:</strong> Explicitly clarifies <em>"Visual Preview Only &ne; Body Sizing"</em> — physical fit relies on First-Party Fit Vault + Try-2-Fit.</li>
            <li><strong>Privacy &amp; Commercial Licensing:</strong> Commercial API (~₹5.10/image) + Digital Personal Data Protection (DPDP) 24-hour photo auto-purge.</li>
          </ul>
        </div>
      </div>

      <div style="margin-bottom:9px;">{svg_lifecycle_arch_s3()}</div>

      <div class="grid g3" style="flex:1; gap:10px; align-items:stretch;">
        <div class="card emerald" style="display:flex; flex-direction:column; justify-content:space-between; padding:9px 12px;">
          <div>
            <div class="ctitle">Brand Marketing &amp; Non-Discount Growth <span class="badge emerald">~₹20 Acquisition Cost</span></div>
            <ul class="clean">
              <li><strong>In-Bag QR Style Pass:</strong> Physical hangtag in 25,500+ monthly Blinkit/Zepto basics orders converts impulse buyers directly into AI Styling sessions.</li>
              <li><strong>Thursday 6 PM Drop Club:</strong> 200+ monthly new styles launch exclusively on Snitch Now 14 days ahead of marketplaces — scarcity without discounting.</li>
              <li><strong>Campus &amp; Creator Seeding:</strong> College fest &amp; fresher-party Squad sponsorships drive organic group rooms across Bengaluru, Mumbai &amp; Delhi campuses.</li>
            </ul>
          </div>
          <div style="background:#FFFFFF; border:1px solid #A7F3D0; border-radius:6px; padding:5px 8px; font-size:9.3px; color:#065F46; font-weight:700;">
            Paid Social Ad Share Drops &lt;15% vs ~40–50% Marketplace Reliance
          </div>
        </div>

        <div class="card indigo" style="display:flex; flex-direction:column; justify-content:space-between; padding:9px 12px;">
          <div>
            <div class="ctitle">Illustrative 30-Day Customer &amp; Sales Journey <span class="badge indigo">Conversion Funnel</span></div>
            <ul class="clean">
              <li><strong>Day 1 (Basics Scan):</strong> Buyer scans Blinkit hangtag QR &rarr; AI Stylist bundles matching cargos + tee &rarr; <strong>₹2,200</strong> Try-2-Fit order in 48 minutes.</li>
              <li><strong>Day 9 (Social Invite):</strong> Receives WhatsApp link to 4-friend Farewell Squad Room &rarr; locks non-identical sage palette &rarr; <strong>Split UPI checkout</strong>.</li>
              <li><strong>Day 22 (Repeat Reorder):</strong> Thursday 6 PM Drop Club alert matches saved Fit-Vault size DNA &rarr; <strong>25-second 1-tap reorder</strong> (&ge;32% Day-30 repeat).</li>
            </ul>
          </div>
          <div style="background:#FFFFFF; border:1px solid #C7D2FE; border-radius:6px; padding:5px 8px; font-size:9.3px; color:#3730A3; font-weight:700;">
            Funnel Math: 100 Visitors &rarr; 42 AI/Try-On Sessions &rarr; 18 Orders @ ₹2,200
          </div>
        </div>

        <div class="card dark" style="display:flex; flex-direction:column; justify-content:space-between; padding:9px 12px;">
          <div>
            <div class="ctitle">Technology Stack &amp; Reliability Safeguards <span class="badge amber">Enterprise Grade</span></div>
            <ul class="clean">
              <li><strong>Customer Layer:</strong> React Native Mobile + Responsive Web Storefront + Real-Time Squad Room Synchronisation.</li>
              <li><strong>Intelligence &amp; Commerce Layer:</strong> Python FastAPI + Hybrid Vector Search (Text &amp; Image Embeddings) + &lt;60s Point-of-Sale Stock Sync.</li>
              <li><strong>Payments &amp; Logistics Integration:</strong> Razorpay UPI Pre-Authorisation Hold + Shiprocket Quick Multi-Partner Courier Router.</li>
            </ul>
          </div>
          <div style="background:#1E293B; border:1px solid #334155; border-radius:6px; padding:5px 8px; font-size:9.3px; color:#FDE68A; font-weight:700;">
            Fail-Safe SLA: If AI Latency &gt;180 ms, Auto-Fallback to Instant Fit Rules
          </div>
        </div>
      </div>
      {footer(3)}
    </section>
    """

    # SLIDE 4: STORE OPERATIONS, PEOPLE MANAGEMENT, RISK GOVERNANCE & 3-CITY ROLLOUT
    s4 = f"""
    <section class="slide">
      <div class="hdr">
        <div>
          <div class="eyebrow">04 | Store Operations, Inventory Control, People Management &amp; 3-City Execution (The Tie-Breaker)</div>
          <div class="h1">Operating 40 Brand Stores + 6 Micro-Pods at &ge;92% 60-Minute Delivery Without Stockouts or Rider Chaos</div>
          <div class="sub">Store staff incentive alignment, real-time point-of-sale sync, fraud controls, monsoon resilience, and stage-gated management discipline.</div>
        </div>
        <span class="pill emerald">46 Hubs &bull; 3 Cities Max &bull; 60-Minute Promise</span>
      </div>

      <div style="margin-bottom:9px;">{svg_ops_pipeline()}</div>

      <div class="grid g-11-9" style="gap:12px; flex:1; align-items:stretch;">
        <div class="card" style="display:flex; flex-direction:column; justify-content:space-between; gap:8px;">
          <div>
            <div class="ctitle">Operations, People &amp; Risk Governance Controls <span class="badge emerald">6 Management Guards</span></div>
            <table class="tbl">
              <thead><tr><th>Operational / Management Risk</th><th>Engineered Policy &amp; Store Control</th></tr></thead>
              <tbody>
                <tr><td><strong>1. Walk-In vs. Online Clash</strong></td><td>&lt;60-second Point-of-Sale inventory sync + <strong>Reserve-1 Rule</strong> (auto-hides last store piece from online app) + 8:00 AM daily milk-run replenishment.</td></tr>
                <tr><td><strong>2. Store Staff Incentive Clash</strong></td><td>Store pickers earn <strong>+₹25 speed bonus</strong> per 8-min dispatched bag; store managers receive sales attribution credit so online orders never lag walk-ins.</td></tr>
                <tr><td><strong>3. Doorstep Trial Abuse</strong></td><td>Free Try-2-Fit above <strong>₹1,499</strong> (₹49 fee below), max 3 garments, UPI payment hold on full cart, hard <strong>7-minute timer</strong> (₹30 overrun fee over 10 mins) &amp; blocklist.</td></tr>
                <tr><td><strong>4. Rider Supply &amp; Monsoon</strong></td><td>Multi-partner auto-bid (Shadowfax, Porter, Borzo) + Thu–Sun 5–10 PM retainers; <strong>Monsoon Shield</strong> shrinks radius 4 km &rarr; 2.5 km when traffic slows.</td></tr>
                <tr><td><strong>5. Quick-Commerce Friction</strong></td><td>Hangtag strictly offers <em>"Size Guide, Care &amp; Drop Club"</em> (zero competitor coupons or anti-partner messaging); basics stay 100% stocked on partner apps.</td></tr>
                <tr><td><strong>6. Pre-Scale Validation Gates</strong></td><td>Pre-launch 5 sprints: 200-shopper intercept, 142-store heatmap, 100 live courier wait trials, partner legal audit, and 2-week 4-store silent A/B test.</td></tr>
              </tbody>
            </table>
          </div>

          <div class="card emerald" style="padding:8px 11px;">
            <div class="ctitle" style="margin-bottom:3px;">Service-Level Budget Math (46–52 Min Doorstep Median) <span class="badge emerald">92%+ On-Time Target</span></div>
            <p class="body" style="color:#064E3B; font-size:9.8px;">
              <strong>Hard Time Allocation:</strong> Order Validation (<strong>1 min</strong>) + Store Pick &amp; Express Steam (<strong>7 min</strong>) + Rider Store Arrival (<strong>7 min</strong>) + Two-Wheeler Transit within 4 km (<strong>31 min</strong>) = <strong>46 minutes at door</strong> (14-minute buffer inside 60-min promise; fallback switches hub if Store Pick exceeds 9 min).
            </p>
          </div>
        </div>

        <div style="display:flex; flex-direction:column; justify-content:space-between; gap:8px;">
          <div class="card" style="flex:1; display:flex; flex-direction:column; justify-content:space-between;">
            <div>
              <div class="ctitle">3-City Phased Rollout &amp; Exit Stage-Gates (Hyderabad Deferred to Year 2) <span class="badge indigo">3 Metros Max</span></div>
              <table class="tbl">
                <thead><tr><th>Phase &amp; Metro</th><th>Active Footprint</th><th>Management Rationale &amp; Exit Gate</th></tr></thead>
                <tbody>
                  <tr><td><strong>Q1 (Months 1–3): Bengaluru</strong><br/>40% Volume</td><td>14 Brand Stores + 2 Pods<br/>(Indiranagar, HSR, Whitefield)</td><td>Snitch headquarters &amp; quick-pilot base; dense tech/college belts. <strong>Gate: 22.1% share, &ge;92% On-Time, &lt;3% returns.</strong></td></tr>
                  <tr><td><strong>Q2 (Months 4–6): Mumbai MMR</strong><br/>33% Volume</td><td>13 Brand Stores + 2 Pods<br/>(Bandra, Lower Parel, Powai)</td><td>Highest metropolitan Order Value (₹2,200+); two-wheelers beat traffic gridlock. <strong>Gate: 29.9% share, QR Bridge live.</strong></td></tr>
                  <tr><td><strong>Q3 (Months 7–9): Delhi-NCR</strong><br/>27% Volume</td><td>13 Brand Stores + 2 Pods<br/>(Connaught Place, CyberHub, Dwarka)</td><td>University &amp; IT hub demand scales Squad Rooms &amp; Virtual Try-On. <strong>Gate: 36.7% share, 30,000+ Fit Vaults.</strong></td></tr>
                  <tr class="hl"><td><strong>Q4 (Months 10–12): Peak &amp; Habit</strong></td><td>All 46 Local Nodes Live</td><td>Festive outerwear bundling + 25-sec Fit-Vault repeats. <strong>Year-1 Exit: 42.5% share (19,950 direct orders/month).</strong></td></tr>
                </tbody>
              </table>
            </div>
          </div>

          <div class="card dark" style="padding:9px 12px;">
            <div class="ctitle">Hub Coverage, Reverse Restock &amp; Weekly Merchandising Cadence <span class="badge amber">Zero Dead-Stock</span></div>
            <ul class="clean">
              <li><strong>Network Density:</strong> 40 Brand Stores + 6 lean 400 sq ft Micro-Pods cover &ge;95% Gen Z pockets within 4 km without new high-street leases.</li>
              <li><strong>Closed-Loop Reverse Flow:</strong> Rejected trial items return in &lt;120 minutes, pass &lt;3-min steam check, and re-enter sellable store racks same day.</li>
              <li><strong>Operating Rhythm:</strong> Thu 6 PM Drop Club launch &rarr; Fri–Sun Squad peak staffing &rarr; Daily 8 AM warehouse van size rebalancing.</li>
            </ul>
          </div>
        </div>
      </div>
      {footer(4)}
    </section>
    """

    # SLIDE 5: GOVERNANCE METRICS, ₹30 CR BUDGET, IMPACT & FULL REPRODUCIBILITY
    s5 = f"""
    <section class="slide">
      <div class="hdr">
        <div>
          <div class="eyebrow">05 | Management Governance Metrics, ₹30 Crore Budget, Financial Impact &amp; Full Reproducibility</div>
          <div class="h1">15.0% &rarr; 42.5% Direct Order Share, +56.5% Total Fast Orders &amp; ₹15.04 Crore Year-1 Profit</div>
          <div class="sub">North Star &amp; partner-protection guardrails, reconciled ₹30 Crore budget, and complete evaluator access to GitHub, 12-page deep appendix &amp; localhost app.</div>
        </div>
        <span class="pill emerald">100% Budget &amp; Constraint Audited</span>
      </div>

      <div class="grid g-12-8" style="gap:12px; margin-bottom:8px;">
        <div class="card" style="padding:8px 12px;">
          <div class="ctitle">Management North Star &amp; Partner-Safety Scorecard <span class="badge indigo">Executive Controls</span></div>
          <table class="tbl">
            <thead><tr><th>Metric Role</th><th>Definition &amp; Weekly Audit Source</th><th>Month 0 Base</th><th>Month 12 Goal</th></tr></thead>
            <tbody>
              <tr class="hl">
                <td><strong>Primary North Star:</strong><br/>Snitch Now Direct Share</td>
                <td><span class="mono">Direct Fast Orders &divide; Total Fast Orders Across All Channels</span><br/>Reconciled weekly across Snitch Store Order System + Partner Sell-Through.</td>
                <td><strong>15.0%</strong><br/>(4,500/month)</td>
                <td><strong>42.5%</strong><br/>(19,950/month)</td>
              </tr>
              <tr>
                <td><strong>Partner Guardrail:</strong><br/>Total &amp; Partner Fast Volume</td>
                <td>Guarantees zero channel sabotage — Quick-Commerce basics volume stays growing (+5.9%) while direct occasions expand total orders.</td>
                <td>30,000/month<br/>(25,500 Partner)</td>
                <td><strong>46,950/mo (+56.5%)</strong><br/>(27,000 Partner)</td>
              </tr>
              <tr>
                <td><strong>Profit, Price &amp; SLA Guards:</strong></td>
                <td>Net Contribution Profit &ge;44% &bull; Discount Cap &lt;5% &bull; 60-Min On-Time &ge;92% &bull; Returns &le;3.5%.</td>
                <td>16.1% Partner Net</td>
                <td><strong>46.8% Net | &lt;2.5% Returns</strong></td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="grid g2" style="gap:8px;">
          <div class="card emerald" style="padding:8px 11px;">
            <div style="font-size:8.9px; font-weight:800; color:#065F46;">YEAR-1 DIRECT ORDERS &amp; SALES</div>
            <div style="font-size:19.5px; font-weight:900; color:#065F46;">146,000 Orders</div>
            <div style="font-size:9.3px; color:#064E3B;">₹32.12 Crore Gross Merchandise Value</div>
          </div>
          <div class="card indigo" style="padding:8px 11px;">
            <div style="font-size:8.9px; font-weight:800; color:#3730A3;">MONTH 12 ANNUAL RUN-RATE</div>
            <div style="font-size:19.5px; font-weight:900; color:#3730A3;">₹52.67 Crore</div>
            <div style="font-size:9.3px; color:#312E81;">₹2.05 Crore/month Exit Net Profit</div>
          </div>
          <div class="card" style="padding:8px 11px;">
            <div style="font-size:8.9px; font-weight:800; color:#475569;">YEAR-1 CONTRIBUTION PROFIT</div>
            <div style="font-size:19.5px; font-weight:900; color:#0F172A;">₹15.04 Crore</div>
            <div style="font-size:9.3px; color:#475569;">+₹7.39 Cr incremental vs Quick-Commerce</div>
          </div>
          <div class="card" style="padding:8px 11px;">
            <div style="font-size:8.9px; font-weight:800; color:#475569;">CAPITAL PAYBACK &amp; DATA</div>
            <div style="font-size:19.5px; font-weight:900; color:#0F172A;">~18.1 Months</div>
            <div style="font-size:9.3px; color:#475569;">90,000+ First-Party Fit-Vault Profiles</div>
          </div>
        </div>
      </div>

      <div style="margin-bottom:8px;">{svg_slide5_charts()}</div>

      <!-- Compact, Rich 3-Column Evaluator Walkthrough Strip -->
      <div class="card dark" style="padding:9px 14px; flex:1; display:flex; align-items:center;">
        <div class="grid g3" style="width:100%; gap:14px; align-items:start;">
          <div>
            <div style="font-size:9.3px; font-weight:800; color:#34D399; margin-bottom:2px;">1. GITHUB REPOSITORY &amp; DOCUMENTATION</div>
            <p style="font-size:9.3px; color:#E2E8F0; line-height:1.35;">
              <a class="lnk" href="{GITHUB_URL}">{GITHUB_URL}</a><br/>
              Contains 5-Slide Deck (<span class="mono">submission_5_slides/</span>), 12-Page Deep Technical PDF (<span class="mono">proposal_12_page/</span>), and Research Audit (<span class="mono">RESEARCH_AND_FACT_AUDIT.md</span>).
            </p>
          </div>
          <div>
            <div style="font-size:9.3px; font-weight:800; color:#FDE68A; margin-bottom:2px;">2. ONE-COMMAND LOCALHOST SETUP (PYTHON 3.9+)</div>
            <p style="font-size:9.3px; color:#E2E8F0; line-height:1.35;">
              <span class="mono" style="color:#FDE68A;">git clone {GITHUB_URL}.git &amp;&amp; cd Snitch-MDI &amp;&amp; python3 mvp/server.py</span><br/>
              Open <strong>http://localhost:8080</strong> &bull; Verify with <span class="mono">python3 mvp/test_mvp.py</span> (7/7 pass; optional <span class="mono">pip install pillow</span>).
            </p>
          </div>
          <div>
            <div style="font-size:9.3px; font-weight:800; color:#A5B4FC; margin-bottom:2px;">3. FIVE LIVE JOURNEYS EVALUATORS CAN TEST</div>
            <p style="font-size:9.3px; color:#E2E8F0; line-height:1.35;">
              (1) Shop &amp; AI Stylist + Visual Colour Match &bull; (2) <span class="mono">?squad=CODE</span> Multi-Friend Group Room &amp; Split UPI &bull; (3) Real-Photo Virtual Try-On &bull; (4) Reserve-1, Rain-Shield &amp; QR Scan &bull; (5) Live Profit &amp; Share Telemetry.
            </p>
          </div>
        </div>
      </div>
      {footer(5)}
    </section>
    """

    return "\n".join([s1, s2, s3, s4, s5])


def main() -> None:
    os.makedirs(PREVIEW_DIR, exist_ok=True)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <title>Snitch Now 2.0 — 5-Slide Case Competition Deck</title>
  <style>{CSS}</style>
</head>
<body>
{build_slides()}
</body>
</html>
"""
    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(html)

    cmd = [
        CHROME_BIN,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--user-data-dir=/tmp/chrome-headless-profile",
        "--no-pdf-header-footer",
        "--allow-file-access-from-files",
        f"--print-to-pdf={PDF_PATH}",
        f"file://{HTML_PATH}",
    ]
    subprocess.run(cmd, check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "145", PDF_PATH, os.path.join(PREVIEW_DIR, "slide")], check=True)
    print(subprocess.check_output(["pdfinfo", PDF_PATH], text=True))


if __name__ == "__main__":
    main()
