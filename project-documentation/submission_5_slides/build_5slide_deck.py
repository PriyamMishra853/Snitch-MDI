"""Build an institutional, editorial-grade 5-slide competition submission PDF for Snitch Now 2.0."""

import os
import subprocess

BASE_DIR = "/Users/priyammishra/.gemini/antigravity/scratch/Snitch-MDI/project-documentation/submission_5_slides"
ASSETS_DIR = "/Users/priyammishra/.gemini/antigravity/scratch/Snitch-MDI/mvp/static/assets"
HTML_PATH = os.path.join(BASE_DIR, "Snitch_Now_5_Slide_Case_Deck.html")
PDF_PATH = os.path.join(BASE_DIR, "Snitch_Now_5_Slide_Case_Deck.pdf")
PREVIEW_DIR = os.path.join(BASE_DIR, "preview")
CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
GITHUB_URL = "https://github.com/PriyamMishra853/Snitch-MDI"

FONT_SANS = "'Helvetica Neue', 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
FONT_SERIF = "'Georgia', 'Times New Roman', serif"

CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
@page { size: 1440px 810px; margin: 0; }
body {
  font-family: 'Helvetica Neue', 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  color: #18181B;
  background: #D6D3CD;
  font-variant-numeric: tabular-nums;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}
.slide {
  width: 1440px;
  height: 810px;
  background: #F6F4EF;
  position: relative;
  overflow: hidden;
  padding: 20px 34px 34px 34px;
  page-break-after: always;
  display: flex;
  flex-direction: column;
}
.slide:last-child { page-break-after: auto; }
.slide.cover {
  background: #141413;
  color: #F6F4EF;
  padding: 22px 34px 36px 34px;
}

.hdr {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  border-bottom: 1.5px solid #18181B;
  padding-bottom: 7px;
  margin-bottom: 10px;
  flex-shrink: 0;
}
.kicker {
  font-size: 9.2px; font-weight: 700; letter-spacing: 1.2px;
  text-transform: uppercase; color: #57534E; margin-bottom: 2px;
}
.h1 {
  font-size: 19.5px; font-weight: 800; color: #18181B;
  letter-spacing: -0.35px; line-height: 1.15;
}
.sub { font-size: 10.8px; color: #57534E; margin-top: 2px; }
.hdr-meta {
  font-size: 9.3px; font-weight: 700; letter-spacing: 0.4px;
  text-transform: uppercase; color: #14532D;
  border: 1px solid #14532D; padding: 4px 10px; background: #FFFFFF; white-space: nowrap;
}

.ftr {
  position: absolute; left: 34px; right: 34px; bottom: 10px;
  display: flex; justify-content: space-between; align-items: center;
  font-size: 9.2px; color: #57534E; border-top: 1px solid #D6D3CD; padding-top: 5px;
}
.cover .ftr { color: #A8A29E; border-top-color: #2E2D2A; }
a.lnk { color: #14532D; text-decoration: underline; text-underline-offset: 2px; font-weight: 700; }
.cover a.lnk, .panel.obsidian a.lnk { color: #D4A359; }

.grid { display: grid; gap: 11px; }
.g2 { grid-template-columns: 1fr 1fr; }
.g3 { grid-template-columns: 1fr 1fr 1fr; }
.g4 { grid-template-columns: repeat(4, 1fr); }
.g-12-8 { grid-template-columns: 1.18fr 0.82fr; }
.g-11-9 { grid-template-columns: 1.06fr 0.94fr; }

.panel {
  background: #FFFFFF;
  border: 1px solid #DDD8CE;
  border-radius: 3px;
  padding: 9px 12px;
}
.panel.top-ink { border-top: 2.5px solid #18181B; }
.panel.top-forest { border-top: 2.5px solid #14532D; }
.panel.top-ochre { border-top: 2.5px solid #B45309; }
.panel.top-rust { border-top: 2.5px solid #991B1B; }
.panel.tinted { background: #EFECE6; border-color: #D6D3CD; }
.panel.obsidian { background: #18181B; color: #F6F4EF; border-color: #27272A; }

.ptitle {
  font-size: 11.2px; font-weight: 800; color: #18181B;
  margin-bottom: 5px; padding-bottom: 4px; border-bottom: 1px solid #ECEAE4;
  display: flex; justify-content: space-between; align-items: baseline; gap: 8px;
}
.obsidian .ptitle { color: #F6F4EF; border-bottom-color: #2E2D2A; }
.ptag {
  font-size: 8.6px; font-weight: 700; letter-spacing: 0.5px;
  text-transform: uppercase; color: #57534E; white-space: nowrap;
}
.ptag.forest { color: #14532D; }
.ptag.ochre { color: #B45309; }
.ptag.rust { color: #991B1B; }
.obsidian .ptag { color: #D4A359; }

ul.clean { list-style: none; }
ul.clean li {
  position: relative; padding-left: 11px; font-size: 10px;
  line-height: 1.38; color: #27272A; margin-bottom: 4px;
}
ul.clean li:last-child { margin-bottom: 0; }
ul.clean li::before { content: "–"; position: absolute; left: 0; color: #14532D; font-weight: 800; }
.obsidian ul.clean li { color: #D6D3CD; }
.obsidian ul.clean li::before { color: #D4A359; }
p.body { font-size: 10px; line-height: 1.38; color: #27272A; }
.obsidian p.body { color: #D6D3CD; }

table.tbl { width: 100%; border-collapse: collapse; font-size: 9.4px; }
table.tbl th {
  background: #EFECE6; color: #18181B; text-align: left;
  padding: 4.5px 7px; font-weight: 800; font-size: 8.9px;
  text-transform: uppercase; letter-spacing: 0.4px;
  border-top: 1.5px solid #18181B; border-bottom: 1px solid #18181B;
}
table.tbl td {
  padding: 4.2px 7px; border-bottom: 1px solid #E7E5E0;
  color: #18181B; line-height: 1.29; vertical-align: top;
}
table.tbl tr:nth-child(even) td { background: #FAF9F6; }
table.tbl tr.hl td { background: #EDF5F0; font-weight: 700; color: #14532D; border-top: 1px solid #14532D; border-bottom: 1.5px solid #14532D; }
.obsidian table.tbl th { background: #27272A; color: #D4A359; border-top-color: #52525B; border-bottom-color: #52525B; }
.obsidian table.tbl td { background: #18181B; color: #E7E5E4; border-bottom-color: #2E2D2A; }
.obsidian table.tbl tr:nth-child(even) td { background: #222220; }
.mono { font-family: 'SF Mono', 'JetBrains Mono', ui-monospace, monospace; font-size: 8.9px; }
"""


def footer(n: int) -> str:
    return (
        f'<div class="ftr">'
        f'<span>Snitch Now 2.0 Case Study &bull; Repository &amp; Working Prototype: <a class="lnk" href="{GITHUB_URL}">{GITHUB_URL}</a></span>'
        f'<span>₹30 Crore Cap &bull; 3 Cities (Bengaluru, Mumbai MMR, Delhi-NCR) &bull; 60-Minute Delivery &bull; Quick-Commerce +5.9% &bull; Zero Deep Discounts</span>'
        f'<span style="font-weight:800;">{n} / 5</span>'
        f'</div>'
    )


def svg_cm2_bridge() -> str:
    """Slide 2 Chart: Clean FT/McKinsey-style Net Contribution Margin 2 Comparison."""
    return f"""
    <svg viewBox="0 0 680 182" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:{FONT_SANS};">
      <rect x="0.5" y="0.5" width="679" height="181" rx="3" fill="#FFFFFF" stroke="#DDD8CE"/>
      <text x="14" y="19" font-size="10.4" font-weight="800" fill="#18181B">EXHIBIT 1: Per-Order Net Contribution Margin 2 (INR / Order)</text>
      <text x="14" y="31" font-size="8.3" fill="#57534E">Units: Indian Rupees &amp; % of Order Value | Reconciled P&amp;L Model (includes 18% Goods &amp; Services Tax on marketplace commission)</text>

      <!-- Clean horizontal gridlines -->
      <line x1="56" y1="50" x2="652" y2="50" stroke="#F0EDE6" stroke-width="1"/>
      <line x1="56" y1="82.7" x2="652" y2="82.7" stroke="#F0EDE6" stroke-width="1"/>
      <line x1="56" y1="115.3" x2="652" y2="115.3" stroke="#F0EDE6" stroke-width="1"/>
      <line x1="56" y1="148" x2="652" y2="148" stroke="#18181B" stroke-width="1"/>

      <text x="48" y="151" text-anchor="end" font-size="8" fill="#57534E">0</text>
      <text x="48" y="118" text-anchor="end" font-size="8" fill="#57534E">500</text>
      <text x="48" y="85" text-anchor="end" font-size="8" fill="#57534E">1,000</text>
      <text x="48" y="53" text-anchor="end" font-size="8" fill="#57534E">1,400</text>

      <!-- Scale: 1400 Rs = 98px -> 0.07 px/Rs -->
      <!-- Quick-Commerce -->
      <rect x="108" y="89.2" width="46" height="58.8" fill="#D6D3CD"/>
      <text x="131" y="84" text-anchor="middle" font-size="8" font-weight="700" fill="#57534E">Gross ₹840</text>
      <rect x="164" y="131.1" width="46" height="16.9" fill="#B45309"/>
      <text x="187" y="125" text-anchor="middle" font-size="9" font-weight="800" fill="#B45309">₹241</text>
      <text x="159" y="160" text-anchor="middle" font-size="8.4" font-weight="700" fill="#18181B">Quick-Commerce (16.1% Net)</text>

      <!-- Difference callout -->
      <line x1="226" y1="76" x2="446" y2="76" stroke="#14532D" stroke-width="1" stroke-dasharray="3,2"/>
      <rect x="256" y="65" width="160" height="20" fill="#EDF5F0" stroke="#14532D" stroke-width="0.9"/>
      <text x="336" y="78" text-anchor="middle" font-size="8.4" font-weight="800" fill="#14532D">4.27x Profit Uplift (+₹789/order)</text>

      <!-- Snitch Now Direct -->
      <rect x="466" y="58.7" width="46" height="89.3" fill="#A8A29E"/>
      <text x="489" y="53" text-anchor="middle" font-size="8" font-weight="700" fill="#57534E">Gross ₹1,276</text>
      <rect x="522" y="75.9" width="46" height="72.1" fill="#14532D"/>
      <text x="545" y="70" text-anchor="middle" font-size="9.5" font-weight="800" fill="#14532D">₹1,030</text>
      <text x="517" y="160" text-anchor="middle" font-size="8.4" font-weight="700" fill="#18181B">Snitch Now Direct (46.8% Net)</text>

      <text x="14" y="174" font-size="7.9" fill="#57534E"><tspan font-weight="700" fill="#18181B">Source:</tspan> Reconciled per-order P&amp;L. Eliminates 33.6% marketplace fee + ad tax while complete-outfit bundling increases Average Order Value ₹1,500 &rarr; ₹2,200.</text>
    </svg>
    """


def svg_lifecycle_arch_s3() -> str:
    """Slide 3 Diagram: Consulting-Grade Orthogonal Process & Data Loop."""
    return f"""
    <svg viewBox="0 0 1372 170" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:{FONT_SANS};">
      <defs>
        <marker id="arw3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">
          <path d="M 0 1.5 L 8.5 5 L 0 8.5 z" fill="#18181B"/>
        </marker>
      </defs>
      <rect x="0.5" y="0.5" width="1371" height="169" rx="3" fill="#FFFFFF" stroke="#DDD8CE"/>
      <text x="16" y="18" font-size="9.8" font-weight="800" fill="#18181B" letter-spacing="0.4">EXHIBIT 2: INTEGRATED COMMERCIAL FUNNEL &amp; GROUNDED ARTIFICIAL INTELLIGENCE WORKFLOW (LIVE IN PROTOTYPE)</text>

      <!-- 6 Crisp Architectural Process Blocks -->
      <rect x="16" y="29" width="200" height="90" rx="2" fill="#18181B"/>
      <text x="116" y="46" text-anchor="middle" font-size="9.2" font-weight="800" fill="#D4A359">01. Demand &amp; Acquisition</text>
      <text x="116" y="61" text-anchor="middle" font-size="8" fill="#E7E5E4">In-Bag QR Pass (~₹20 Acquisition Cost)</text>
      <text x="116" y="74" text-anchor="middle" font-size="8" fill="#E7E5E4">Thursday 6 PM Exclusive Drops</text>
      <text x="116" y="87" text-anchor="middle" font-size="8" fill="#E7E5E4">WhatsApp Group Room Invitation Link</text>
      <text x="116" y="100" text-anchor="middle" font-size="8" fill="#D4A359">Natural-Language or Photo Query</text>

      <rect x="236" y="29" width="206" height="90" rx="2" fill="#FAF9F6" stroke="#18181B" stroke-width="1"/>
      <line x1="236" y1="29" x2="442" y2="29" stroke="#18181B" stroke-width="2.5"/>
      <text x="339" y="46" text-anchor="middle" font-size="9.2" font-weight="800" fill="#18181B">02. Intent &amp; Style Memory</text>
      <text x="339" y="61" text-anchor="middle" font-size="8" fill="#27272A">Extracts Event, Size, Style &amp; Budget</text>
      <text x="339" y="74" text-anchor="middle" font-size="8" fill="#27272A">Multi-Turn Conversation Memory</text>
      <text x="339" y="87" text-anchor="middle" font-size="8" fill="#27272A">Extracts Photo Colour Palette</text>
      <text x="339" y="100" text-anchor="middle" font-size="8" fill="#27272A">Tracks Group Member Preferences</text>

      <rect x="462" y="29" width="218" height="90" rx="2" fill="#EDF5F0" stroke="#14532D" stroke-width="1"/>
      <line x1="462" y1="29" x2="680" y2="29" stroke="#14532D" stroke-width="2.5"/>
      <text x="571" y="46" text-anchor="middle" font-size="9.2" font-weight="800" fill="#14532D">03. Live Store Pre-Filter</text>
      <text x="571" y="61" text-anchor="middle" font-size="8" fill="#18181B">Hybrid Text + Image Vector Search</text>
      <text x="571" y="74" text-anchor="middle" font-size="8" fill="#18181B">Under 320 ms 95th-Percentile Latency</text>
      <text x="571" y="87" text-anchor="middle" font-size="8" font-weight="700" fill="#14532D">Mandatory: Store &le;4 km &amp; Qty &ge;2</text>
      <text x="571" y="100" text-anchor="middle" font-size="8" fill="#18181B">Zero Fake Styles or Stockouts</text>

      <rect x="700" y="29" width="212" height="90" rx="2" fill="#FAF9F6" stroke="#18181B" stroke-width="1"/>
      <line x1="700" y1="29" x2="912" y2="29" stroke="#14532D" stroke-width="2.5"/>
      <text x="806" y="46" text-anchor="middle" font-size="9.2" font-weight="800" fill="#18181B">04. Complete-Outfit Solver</text>
      <text x="806" y="61" text-anchor="middle" font-size="8" fill="#27272A">Assembles Top + Trouser + Footwear</text>
      <text x="806" y="74" text-anchor="middle" font-size="8" fill="#27272A">Non-Identical Group Coordination</text>
      <text x="806" y="87" text-anchor="middle" font-size="8" fill="#27272A">Re-Ranks via Customer Fit Vault DNA</text>
      <text x="806" y="100" text-anchor="middle" font-size="8" fill="#27272A">Raises Basket to ₹2,200 Order Value</text>

      <rect x="932" y="29" width="210" height="90" rx="2" fill="#18181B"/>
      <text x="1037" y="46" text-anchor="middle" font-size="9.2" font-weight="800" fill="#D4A359">05. Virtual Try-On &amp; Privacy</text>
      <text x="1037" y="61" text-anchor="middle" font-size="8" fill="#E7E5E4">Commercial API (~₹5.10/image)</text>
      <text x="1037" y="74" text-anchor="middle" font-size="8" fill="#E7E5E4">Look A vs Look B &amp; Tucked Toggle</text>
      <text x="1037" y="87" text-anchor="middle" font-size="8" fill="#D4A359">Visual Preview &ne; Body Fit Guarantee</text>
      <text x="1037" y="100" text-anchor="middle" font-size="8" fill="#E7E5E4">24-Hour Auto-Delete Compliance</text>

      <rect x="1162" y="29" width="194" height="90" rx="2" fill="#FAF9F6" stroke="#B45309" stroke-width="1"/>
      <line x1="1162" y1="29" x2="1356" y2="29" stroke="#B45309" stroke-width="2.5"/>
      <text x="1259" y="46" text-anchor="middle" font-size="9.2" font-weight="800" fill="#92400E">06. Checkout &amp; 60-Min Loop</text>
      <text x="1259" y="61" text-anchor="middle" font-size="8" fill="#27272A">Split Friends vs Host Checkout</text>
      <text x="1259" y="74" text-anchor="middle" font-size="8" fill="#27272A">Unified Payments Interface Hold</text>
      <text x="1259" y="87" text-anchor="middle" font-size="8" fill="#27272A">7-Minute Doorstep Try-2-Fit</text>
      <text x="1259" y="100" text-anchor="middle" font-size="8" fill="#27272A">25-Second Monthly Reorders</text>

      <line x1="216" y1="74" x2="234" y2="74" stroke="#18181B" stroke-width="1.4" marker-end="url(#arw3)"/>
      <line x1="442" y1="74" x2="460" y2="74" stroke="#18181B" stroke-width="1.4" marker-end="url(#arw3)"/>
      <line x1="680" y1="74" x2="698" y2="74" stroke="#18181B" stroke-width="1.4" marker-end="url(#arw3)"/>
      <line x1="912" y1="74" x2="930" y2="74" stroke="#18181B" stroke-width="1.4" marker-end="url(#arw3)"/>
      <line x1="1142" y1="74" x2="1160" y2="74" stroke="#18181B" stroke-width="1.4" marker-end="url(#arw3)"/>

      <path d="M 1259 119 L 1259 146 L 116 146 L 116 121" fill="none" stroke="#14532D" stroke-width="1.2" stroke-dasharray="4,3" marker-end="url(#arw3)"/>
      <rect x="346" y="135" width="680" height="20" rx="2" fill="#EFECE6" stroke="#D6D3CD"/>
      <text x="686" y="148.5" text-anchor="middle" font-size="8.2" font-weight="700" fill="#18181B">Owned Data Loop: Every Doorstep Keep or Return Refines Customer Fit Vault &amp; Nightly Store Size Replenishment</text>
    </svg>
    """


def svg_ops_pipeline() -> str:
    """Slide 4 Diagram: Consulting-Grade 60-Min Store Operations & Restock Gantt."""
    return f"""
    <svg viewBox="0 0 1372 174" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:{FONT_SANS};">
      <defs>
        <marker id="arw4" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">
          <path d="M 0 1.5 L 8.5 5 L 0 8.5 z" fill="#18181B"/>
        </marker>
      </defs>
      <rect x="0.5" y="0.5" width="1371" height="173" rx="3" fill="#FFFFFF" stroke="#DDD8CE"/>
      <text x="16" y="18" font-size="9.8" font-weight="800" fill="#18181B" letter-spacing="0.4">EXHIBIT 3: END-TO-END 60-MINUTE STORE OPERATIONS &amp; REVERSE-RESTOCK CADENCE (46–52 MIN DOORSTEP MEDIAN)</text>

      <rect x="16" y="29" width="206" height="86" rx="2" fill="#FAF9F6" stroke="#B45309"/>
      <line x1="16" y1="29" x2="222" y2="29" stroke="#B45309" stroke-width="2.5"/>
      <text x="119" y="46" text-anchor="middle" font-size="9.1" font-weight="800" fill="#92400E">0–1 Min | Reserve &amp; Lock</text>
      <text x="119" y="61" text-anchor="middle" font-size="8" fill="#27272A">&bull; Nearest store &le;4 km selected</text>
      <text x="119" y="74" text-anchor="middle" font-size="8" fill="#27272A">&bull; &lt;60 sec Point-of-Sale stock sync</text>
      <text x="119" y="87" text-anchor="middle" font-size="8" fill="#27272A">&bull; Reserve-1 walk-in safety lock</text>
      <text x="119" y="100" text-anchor="middle" font-size="8" fill="#27272A">&bull; Unified Payments Interface hold</text>

      <rect x="244" y="29" width="206" height="86" rx="2" fill="#FAF9F6" stroke="#18181B"/>
      <line x1="244" y1="29" x2="450" y2="29" stroke="#18181B" stroke-width="2.5"/>
      <text x="347" y="46" text-anchor="middle" font-size="9.1" font-weight="800" fill="#18181B">1–8 Min | Store Pick &amp; Steam</text>
      <text x="347" y="61" text-anchor="middle" font-size="8" fill="#27272A">&bull; Picker alert (+₹25 speed bonus)</text>
      <text x="347" y="74" text-anchor="middle" font-size="8" fill="#27272A">&bull; Scan Primary + Backup garment</text>
      <text x="347" y="87" text-anchor="middle" font-size="8" fill="#27272A">&bull; 90-sec express steam &amp; pouch</text>
      <text x="347" y="100" text-anchor="middle" font-size="8" fill="#27272A">&bull; Front-desk courier staging bay</text>

      <rect x="472" y="29" width="206" height="86" rx="2" fill="#FAF9F6" stroke="#57534E"/>
      <line x1="472" y1="29" x2="678" y2="29" stroke="#57534E" stroke-width="2.5"/>
      <text x="575" y="46" text-anchor="middle" font-size="9.1" font-weight="800" fill="#18181B">8–15 Min | Fleet Dispatch</text>
      <text x="575" y="61" text-anchor="middle" font-size="8" fill="#27272A">&bull; Auto-bid lowest arrival estimate</text>
      <text x="575" y="74" text-anchor="middle" font-size="8" fill="#27272A">&bull; Shadowfax, Porter &amp; Borzo fleet</text>
      <text x="575" y="87" text-anchor="middle" font-size="8" fill="#27272A">&bull; Thu–Sun 5–10 PM peak retainers</text>
      <text x="575" y="100" text-anchor="middle" font-size="8" fill="#27272A">&bull; Under 10-min rider store pickup</text>

      <rect x="700" y="29" width="206" height="86" rx="2" fill="#EDF5F0" stroke="#14532D"/>
      <line x1="700" y1="29" x2="906" y2="29" stroke="#14532D" stroke-width="2.5"/>
      <text x="803" y="46" text-anchor="middle" font-size="9.1" font-weight="800" fill="#14532D">15–46 Min | Two-Wheeler Ride</text>
      <text x="803" y="61" text-anchor="middle" font-size="8" fill="#18181B">&bull; &le;4 km store delivery polygon</text>
      <text x="803" y="74" text-anchor="middle" font-size="8" fill="#18181B">&bull; Monsoon Shield shrinks to 2.5 km</text>
      <text x="803" y="87" text-anchor="middle" font-size="8" fill="#18181B">&bull; Group bags labelled per friend</text>
      <text x="803" y="100" text-anchor="middle" font-size="8" fill="#18181B">&bull; Live WhatsApp order tracking</text>

      <rect x="928" y="29" width="206" height="86" rx="2" fill="#18181B"/>
      <text x="1031" y="46" text-anchor="middle" font-size="9.1" font-weight="800" fill="#D4A359">46–53 Min | 7-Min Try-2-Fit</text>
      <text x="1031" y="61" text-anchor="middle" font-size="8" fill="#E7E5E4">&bull; 7-min doorstep fit verification</text>
      <text x="1031" y="74" text-anchor="middle" font-size="8" fill="#E7E5E4">&bull; Hard timer (₹30 fee over 10 min)</text>
      <text x="1031" y="87" text-anchor="middle" font-size="8" fill="#E7E5E4">&bull; Courier scans kept garment tag</text>
      <text x="1031" y="100" text-anchor="middle" font-size="8" fill="#D4A359">&bull; Settles only kept pieces instantly</text>

      <rect x="1156" y="29" width="200" height="86" rx="2" fill="#EFECE6" stroke="#A8A29E"/>
      <line x1="1156" y1="29" x2="1356" y2="29" stroke="#57534E" stroke-width="2.5"/>
      <text x="1256" y="46" text-anchor="middle" font-size="9.1" font-weight="800" fill="#18181B">&le;120 Min | Store Restock</text>
      <text x="1256" y="61" text-anchor="middle" font-size="8" fill="#27272A">&bull; +₹25 return leg to origin store</text>
      <text x="1256" y="74" text-anchor="middle" font-size="8" fill="#27272A">&bull; &lt;3 min steam QC back to live rack</text>
      <text x="1256" y="87" text-anchor="middle" font-size="8" fill="#27272A">&bull; 8:00 AM warehouse milk-run van</text>
      <text x="1256" y="100" text-anchor="middle" font-size="8" fill="#27272A">&bull; Zero dead-stock write-offs</text>

      <line x1="222" y1="72" x2="242" y2="72" stroke="#18181B" stroke-width="1.4" marker-end="url(#arw4)"/>
      <line x1="450" y1="72" x2="470" y2="72" stroke="#18181B" stroke-width="1.4" marker-end="url(#arw4)"/>
      <line x1="678" y1="72" x2="698" y2="72" stroke="#18181B" stroke-width="1.4" marker-end="url(#arw4)"/>
      <line x1="906" y1="72" x2="926" y2="72" stroke="#18181B" stroke-width="1.4" marker-end="url(#arw4)"/>
      <line x1="1134" y1="72" x2="1154" y2="72" stroke="#18181B" stroke-width="1.4" marker-end="url(#arw4)"/>

      <!-- Gantt Bar -->
      <rect x="16" y="126" width="1340" height="35" rx="2" fill="#EFECE6" stroke="#D6D3CD"/>
      <rect x="24" y="131" width="66" height="25" rx="2" fill="#B45309"/>
      <text x="57" y="147" text-anchor="middle" font-size="8.1" font-weight="800" fill="#FFFFFF">0–1 min</text>
      <rect x="94" y="131" width="175" height="25" rx="2" fill="#18181B"/>
      <text x="181" y="147" text-anchor="middle" font-size="8.1" font-weight="700" fill="#FFFFFF">1–8 min Pick &amp; Steam</text>
      <rect x="273" y="131" width="175" height="25" rx="2" fill="#57534E"/>
      <text x="360" y="147" text-anchor="middle" font-size="8.1" font-weight="700" fill="#FFFFFF">8–15 min Rider Pickup</text>
      <rect x="452" y="131" width="590" height="25" rx="2" fill="#14532D"/>
      <text x="747" y="147" text-anchor="middle" font-size="8.4" font-weight="800" fill="#FFFFFF">15–46 min Two-Wheeler Transit (&le;4 km Store Zone | 46–52 Minute Median)</text>
      <rect x="1046" y="131" width="302" height="25" rx="2" fill="#FFFFFF" stroke="#18181B"/>
      <text x="1197" y="147" text-anchor="middle" font-size="8.1" font-weight="800" fill="#18181B">46–53 min Try-2-Fit &amp; UPI Settlement</text>
    </svg>
    """


def svg_slide5_charts() -> str:
    """Slide 5 Charts: Economist/McKinsey-style Order Ramp + Reconciled Rs 30 Cr Budget."""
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
          <rect x="{x}" y="{y_qc:.1f}" width="36" height="{h_qc:.1f}" fill="#D6D3CD"/>
          <rect x="{x}" y="{y_sn:.1f}" width="36" height="{h_sn:.1f}" fill="#14532D"/>
          <text x="{x+18}" y="{y_qc-4.5:.1f}" text-anchor="middle" font-size="8.1" font-weight="700" fill="#18181B">{sn[i]+qc[i]:.1f}k</text>
          <text x="{x+18}" y="211" text-anchor="middle" font-size="8.5" font-weight="700" fill="#57534E">{m}</text>
        """
        ly = 198 - sh[i] * 2.6
        pts.append((x + 18, ly, sh[i]))

    poly = " ".join(f"{px:.1f},{py:.1f}" for px, py, _ in pts)
    dots = "".join(
        f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.4" fill="#18181B" stroke="#FFFFFF" stroke-width="1.3"/>'
        f'<rect x="{px-18:.1f}" y="{py+6:.1f}" width="36" height="13" rx="2" fill="#FFFFFF" stroke="#18181B" stroke-width="0.6"/>'
        f'<text x="{px:.1f}" y="{py+15.5:.1f}" text-anchor="middle" font-size="7.9" font-weight="800" fill="#18181B">{val:.1f}%</text>'
        for px, py, val in pts
    )

    return f"""
    <svg viewBox="0 0 1372 284" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:{FONT_SANS};">
      <!-- Chart 5A -->
      <rect x="0.5" y="0.5" width="675" height="283" rx="3" fill="#FFFFFF" stroke="#DDD8CE"/>
      <text x="16" y="21" font-size="10.6" font-weight="800" fill="#18181B">EXHIBIT 4A: Monthly Fast Orders &amp; Direct Order Share Ramp (Month 0 to Month 12)</text>
      <text x="16" y="34" font-size="8.3" fill="#57534E">Units: Thousand orders/month (Left Axis) &amp; Share % (Right Axis) | Illustrative projection from 15.0% baseline</text>

      <rect x="16" y="44" width="9" height="9" fill="#14532D"/><text x="29" y="52" font-size="8.3" font-weight="700" fill="#18181B">Snitch Now Direct (4.5k&rarr;19.95k)</text>
      <rect x="195" y="44" width="9" height="9" fill="#D6D3CD"/><text x="208" y="52" font-size="8.3" font-weight="700" fill="#57534E">Quick-Commerce Partners (+5.9%: 25.5k&rarr;27.0k)</text>
      <circle cx="465" cy="48.5" r="3.5" fill="#18181B"/><text x="473" y="52" font-size="8.3" font-weight="800" fill="#18181B">Share % (15%&rarr;42.5%)</text>

      <line x1="48" y1="68" x2="572" y2="68" stroke="#F0EDE6"/>
      <line x1="48" y1="133" x2="572" y2="133" stroke="#F0EDE6"/>
      <line x1="48" y1="68" x2="48" y2="198" stroke="#A8A29E"/>
      <line x1="48" y1="198" x2="572" y2="198" stroke="#18181B"/>
      <line x1="572" y1="68" x2="572" y2="198" stroke="#A8A29E"/>
      <text x="42" y="201" text-anchor="end" font-size="8" fill="#57534E">0</text>
      <text x="42" y="136" text-anchor="end" font-size="8" fill="#57534E">25k</text>
      <text x="42" y="72" text-anchor="end" font-size="8" fill="#57534E">50k</text>
      <text x="578" y="201" font-size="8" fill="#18181B">0%</text>
      <text x="578" y="136" font-size="8" fill="#18181B">25%</text>
      <text x="578" y="72" font-size="8" fill="#18181B">50%</text>
      <line x1="48" y1="94" x2="572" y2="94" stroke="#991B1B" stroke-dasharray="4,3"/>
      <text x="54" y="89" font-size="7.8" font-weight="800" fill="#991B1B">40% Case Target Line</text>

      {bars}
      <polyline points="{poly}" fill="none" stroke="#18181B" stroke-width="2"/>
      {dots}
      <text x="16" y="262" font-size="8.4" fill="#57534E"><tspan font-weight="700" fill="#18181B">Takeaway:</tspan> Clears 40% target in Month 11 and exits Month 12 at 42.5% direct share while total fast orders expand +56.5% (30.0k to 46.95k/month).</text>

      <!-- Chart 5B -->
      <rect x="691.5" y="0.5" width="680" height="283" rx="3" fill="#FFFFFF" stroke="#DDD8CE"/>
      <text x="708" y="21" font-size="10.6" font-weight="800" fill="#18181B">EXHIBIT 4B: Reconciled 12-Month Capital &amp; Operating Budget (₹30.00 Crore Ceiling)</text>
      <text x="708" y="34" font-size="8.3" fill="#57534E">Units: INR Crore &amp; % Allocation | ₹27.50 Crore Active Spend + ₹2.50 Crore Contingency Reserve = ₹30.00 Crore Cap (Zero Coupon Burn)</text>

      <line x1="1008.5" y1="58" x2="1008.5" y2="212" stroke="#F0EDE6"/>
      <line x1="1101" y1="58" x2="1101" y2="212" stroke="#F0EDE6"/>
      <line x1="1193.5" y1="58" x2="1193.5" y2="212" stroke="#F0EDE6"/>
      <line x1="916" y1="58" x2="916" y2="212" stroke="#18181B"/>
      <line x1="916" y1="212" x2="1348" y2="212" stroke="#A8A29E"/>
      <text x="916" y="226" text-anchor="middle" font-size="8" fill="#57534E">0</text>
      <text x="1008.5" y="226" text-anchor="middle" font-size="8" fill="#57534E">2.5</text>
      <text x="1101" y="226" text-anchor="middle" font-size="8" fill="#57534E">5.0</text>
      <text x="1193.5" y="226" text-anchor="middle" font-size="8" fill="#57534E">7.5</text>
      <text x="1286" y="226" text-anchor="middle" font-size="8" fill="#57534E">10.0 Cr</text>

      <text x="908" y="76" text-anchor="end" font-size="8.6" font-weight="700" fill="#18181B">1. Store Hubs, Pods &amp; Buffer Stock</text>
      <rect x="916" y="62" width="314.5" height="18" fill="#18181B"/>
      <text x="1237" y="75" font-size="8.5" font-weight="800" fill="#18181B">₹8.50 Cr (28.3%)</text>

      <text x="908" y="108" text-anchor="end" font-size="8.6" font-weight="700" fill="#18181B">2. QR Bridge, Squad &amp; Drop Marketing</text>
      <rect x="916" y="94" width="314.5" height="18" fill="#14532D"/>
      <text x="1237" y="107" font-size="8.5" font-weight="800" fill="#14532D">₹8.50 Cr (28.3%)</text>

      <text x="908" y="140" text-anchor="end" font-size="8.6" font-weight="700" fill="#18181B">3. AI Stylist, Try-On, Squad &amp; Store Sync</text>
      <rect x="916" y="126" width="196.1" height="18" fill="#57534E"/>
      <text x="1118" y="139" font-size="8.5" font-weight="800" fill="#57534E">₹5.30 Cr (17.7%)</text>

      <text x="908" y="172" text-anchor="end" font-size="8.6" font-weight="700" fill="#18181B">4. Pickers, Delivery Fleet &amp; Retainers</text>
      <rect x="916" y="158" width="192.4" height="18" fill="#78716C"/>
      <text x="1114" y="171" font-size="8.5" font-weight="800" fill="#57534E">₹5.20 Cr (17.3%)</text>

      <text x="908" y="204" text-anchor="end" font-size="8.6" font-weight="700" fill="#18181B">5. Monsoon &amp; Festive Delivery Buffer</text>
      <rect x="916" y="190" width="92.5" height="18" fill="#B45309"/>
      <text x="1015" y="203" font-size="8.5" font-weight="800" fill="#B45309">₹2.50 Cr (8.3%)</text>

      <text x="708" y="262" font-size="8.4" fill="#57534E"><tspan font-weight="700" fill="#18181B">Payback Discipline:</tspan> 146,000 Year-1 direct orders generate ₹15.04 Crore Contribution Profit; ₹27.50 Crore active spend pays back in ~18.1 months.</text>
    </svg>
    """


def build_slides() -> str:
    mvp_shot = f"file://{BASE_DIR}/mvp_live_preview.png"
    look_om = f"file://{ASSETS_DIR}/look_old_money.jpg"
    look_fs = f"file://{ASSETS_DIR}/look_fest_street.jpg"
    look_tp = f"file://{ASSETS_DIR}/look_trial_pouch.jpg"

    # SLIDE 1: EDITORIAL COVER — STRATEGY, CORE GAP, 4-FUNCTION MODEL & WORKING SOFTWARE
    s1 = f"""
    <section class="slide cover">
      <div style="display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid #2E2D2A; padding-bottom:8px; margin-bottom:11px;">
        <span style="font-size:9.8px; font-weight:800; letter-spacing:1.4px; color:#D4A359; text-transform:uppercase;">
          SNITCH NOW 2.0 &bull; EXECUTIVE CASE BRIEF &amp; WORKING LOCALHOST PROTOTYPE
        </span>
        <span style="color:#D6D3CD; font-size:10px; font-weight:600;">
          Source Code &amp; Documentation: <a class="lnk" href="{GITHUB_URL}">{GITHUB_URL}</a>
        </span>
      </div>

      <div class="grid g-11-9" style="gap:20px; flex:1; align-items:stretch;">
        <!-- Left Column -->
        <div style="display:flex; flex-direction:column; justify-content:space-between; gap:8px;">
          <div>
            <h1 style="font-family:{FONT_SERIF}; font-size:31px; font-weight:700; line-height:1.12; color:#F6F4EF; letter-spacing:-0.4px; margin-bottom:7px;">
              Turning 40 Brand Stores &amp; Social Styling Into an <span style="color:#D4A359;">Owned 60-Minute Fashion Engine</span>
            </h1>
            <p style="font-size:11.4px; line-height:1.42; color:#D6D3CD;">
              Scaling Snitch Now's fast-delivery order share from <strong style="color:#FFFFFF;">15.0% to 42.5%</strong> within 12 months across
              <strong style="color:#FFFFFF;">3 metropolitan cities</strong> under a <strong style="color:#FFFFFF;">₹30.00 Crore</strong> ceiling — fixing why occasion shoppers stay on Blinkit/Zepto while growing partner volume <strong style="color:#D4A359;">+5.9%</strong> with zero deep discounting.
            </p>
          </div>

          <div style="background:#1C1C1A; border:1px solid #2E2D2A; border-left:3px solid #D4A359; padding:9px 13px;">
            <div style="font-size:9px; font-weight:800; color:#D4A359; letter-spacing:0.9px; margin-bottom:3px;">ONE CORE BEHAVIOURAL GAP (SPEED IS NOT THE BARRIER)</div>
            <p style="font-size:10.7px; font-weight:700; color:#FFFFFF; margin-bottom:2px;">
              "The Occasion-Confidence &amp; Social-Styling Gap"
            </p>
            <p style="font-size:9.8px; line-height:1.36; color:#D6D3CD;">
              Gen Z opens grocery apps daily for safe basics, yet 45–60 minute apparel peers prove shoppers wait an hour for evening or campus outfits <em>when</em> complete look coordination, peer validation, and fit certainty are assured. Today Snitch Now functions as a slower flat product grid.
            </p>
          </div>

          <div class="grid g2" style="gap:8px;">
            <div style="background:#1C1C1A; border:1px solid #2E2D2A; border-top:2px solid #D4A359; padding:8px 10px;">
              <div style="font-size:9px; font-weight:800; color:#D4A359; letter-spacing:0.4px; margin-bottom:3px;">01. MARKETING &amp; DEMAND (ZERO COUPONS)</div>
              <p style="font-size:9.6px; line-height:1.34; color:#E7E5E4;">Compliant In-Bag QR Style Passes inside Quick-Commerce orders (~₹20 Customer Acquisition Cost), WhatsApp group links, and Thursday 6 PM Exclusive Drops (14 days ahead of marketplaces).</p>
            </div>
            <div style="background:#1C1C1A; border:1px solid #2E2D2A; border-top:2px solid #D4A359; padding:8px 10px;">
              <div style="font-size:9px; font-weight:800; color:#D4A359; letter-spacing:0.4px; margin-bottom:3px;">02. PRODUCT &amp; SOCIAL STYLING MOAT</div>
              <p style="font-size:9.6px; line-height:1.34; color:#E7E5E4;">Multi-player <strong>Squad Rooms</strong> (1 host invites 3.5 friends) + Live-Store Artificial Intelligence Stylist + Lenskart-style <strong>Virtual Try-On</strong> (strictly visual preview, never fake body sizing).</p>
            </div>
            <div style="background:#1C1C1A; border:1px solid #2E2D2A; border-top:2px solid #52A87C; padding:8px 10px;">
              <div style="font-size:9px; font-weight:800; color:#74C69D; letter-spacing:0.4px; margin-bottom:3px;">03. SALES &amp; MERCHANDISING UPLIFT</div>
              <p style="font-size:9.6px; line-height:1.34; color:#E7E5E4;">Complete 3-piece outfit selling lifts Average Order Value (AOV) from ₹1,500 basics to <strong>₹2,200</strong> (+47%), raising Net Contribution Margin 2 from ₹241 to <strong>₹1,030 per order</strong>.</p>
            </div>
            <div style="background:#1C1C1A; border:1px solid #2E2D2A; border-top:2px solid #52A87C; padding:8px 10px;">
              <div style="font-size:9px; font-weight:800; color:#74C69D; letter-spacing:0.4px; margin-bottom:3px;">04. STORE OPERATIONS &amp; DOORSTEP TRUST</div>
              <p style="font-size:9.6px; line-height:1.34; color:#E7E5E4;"><strong>40 Exclusive Brand Outlets (EBOs) + 6 Micro-Pods</strong> unlock 1,500+ styles within 4 km, protected by Reserve-1 stock guard, multi-fleet dispatch, and <strong>7-minute Try-2-Fit</strong> (&lt;2.5% returns).</p>
            </div>
          </div>

          <div style="border-top:1px solid #2E2D2A; border-bottom:1px solid #2E2D2A; padding:6px 2px; font-size:9.7px; color:#D6D3CD;">
            <strong style="color:#FFFFFF;">Target Customer &amp; Footprint:</strong> Urban Gen Z &amp; Young Millennials (18–28 years) dressing for college fests, date nights, nightlife &amp; trips across <strong style="color:#D4A359;">Bengaluru, Mumbai Metropolitan Region &amp; Delhi-NCR</strong> (46 active delivery nodes; Hyderabad deferred to Year 2).
          </div>

          <div class="grid g4" style="gap:8px;">
            <div style="background:#14532D; border:1px solid #2D6A4F; padding:7px 10px;">
              <div style="font-size:8.4px; font-weight:700; color:#B7E4C7; letter-spacing:0.4px;">DIRECT SHARE GOAL</div>
              <div style="font-size:18px; font-weight:800; color:#FFFFFF;">15% &rarr; 42.5%</div>
              <div style="font-size:8.6px; color:#D8F3DC;">Total fast market +56.5%</div>
            </div>
            <div style="background:#1C1C1A; border:1px solid #2E2D2A; padding:7px 10px;">
              <div style="font-size:8.4px; font-weight:700; color:#D4A359; letter-spacing:0.4px;">PROFIT PER ORDER</div>
              <div style="font-size:18px; font-weight:800; color:#FFFFFF;">4.27x (₹1,030)</div>
              <div style="font-size:8.6px; color:#A8A29E;">vs. ₹241 Quick-Commerce</div>
            </div>
            <div style="background:#1C1C1A; border:1px solid #2E2D2A; padding:7px 10px;">
              <div style="font-size:8.4px; font-weight:700; color:#D4A359; letter-spacing:0.4px;">12-MONTH BUDGET</div>
              <div style="font-size:18px; font-weight:800; color:#FFFFFF;">₹27.5 Crore</div>
              <div style="font-size:8.6px; color:#A8A29E;">+ ₹2.5 Cr Contingency</div>
            </div>
            <div style="background:#1C1C1A; border:1px solid #2E2D2A; padding:7px 10px;">
              <div style="font-size:8.4px; font-weight:700; color:#D4A359; letter-spacing:0.4px;">YEAR-1 VOLUME</div>
              <div style="font-size:18px; font-weight:800; color:#FFFFFF;">₹32.12 Crore</div>
              <div style="font-size:8.6px; color:#A8A29E;">146,000 Direct Orders</div>
            </div>
          </div>
        </div>

        <!-- Right Column: Editorial Framed Prototype + Localhost Reproduction -->
        <div style="display:flex; flex-direction:column; justify-content:space-between; gap:8px;">
          <div style="background:#F6F4EF; border:1px solid #3F3F46; padding:9px; display:flex; flex-direction:column;">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px; border-bottom:1px solid #DDD8CE; padding-bottom:5px;">
              <span style="font-size:9.5px; font-weight:800; color:#18181B; letter-spacing:0.4px;">WORKING LOCALHOST SOFTWARE PROTOTYPE (NOT CONCEPT ART)</span>
              <span style="font-size:8.8px; font-weight:800; color:#14532D; border:1px solid #14532D; padding:1.5px 7px; background:#FFFFFF;">7/7 API Tests Pass</span>
            </div>
            <div style="background:#FFFFFF; border:1px solid #DDD8CE; overflow:hidden; display:flex; justify-content:center; align-items:center;">
              <img src="{mvp_shot}" alt="Snitch Now 2.0 Localhost Storefront Prototype" style="width:100%; height:415px; object-fit:contain; object-position:center; background:#FFFFFF;"/>
            </div>
          </div>

          <div style="background:#1C1C1A; border:1px solid #2E2D2A; padding:9px 12px;">
            <div style="font-size:9px; font-weight:800; color:#D4A359; letter-spacing:0.6px; margin-bottom:4px;">LIVE PROTOTYPE CAPABILITIES &amp; 1-MINUTE LOCAL SETUP</div>
            <p style="font-size:9.4px; color:#F6F4EF; line-height:1.4; margin-bottom:5px;">
              <span class="mono" style="background:#09090B; padding:2px 6px; border:1px solid #3F3F46; color:#D4A359;">git clone {GITHUB_URL}.git &amp;&amp; cd Snitch-MDI &amp;&amp; python3 mvp/server.py</span>
            </p>
            <p style="font-size:9.4px; color:#D6D3CD; line-height:1.38;">
              Open <strong style="color:#FFFFFF;">http://localhost:8080</strong> &bull; Live SQLite 3-city store inventory, Reserve-1 walk-in guard, multi-turn Stylist chat, photo colour match, shared <span class="mono">?squad=CODE</span> Squad Rooms, real-photo Virtual Try-On &amp; 60-minute tracker.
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
          <div class="kicker">02 &mdash; Market Diagnosis, Channel Co-opetition, Merchandising Split &amp; Unit Economics</div>
          <div class="h1">Why Exiting Quick-Commerce Backfires &mdash; And How Co-opetition Delivers 4.27x Profit per Order</div>
          <div class="sub">Grounded in Snitch FY24–FY26 financial filings, Bain &amp; Redseer benchmarks, and 18% Goods &amp; Services Tax (GST) reconciled unit economics.</div>
        </div>
        <span class="hdr-meta">Facts vs. Assumptions Audited</span>
      </div>

      <div class="grid g3" style="margin-bottom:9px;">
        <div class="panel top-rust">
          <div class="ptitle"><span>1. "Rented Customer" Margin Bleed</span><span class="ptag rust">33.6% Fee Drain</span></div>
          <ul class="clean">
            <li>Snitch scaled FY24 ₹240 Cr &rarr; FY25 ₹498 Cr &rarr; <strong>FY26 ₹835 Crore Revenue</strong> (+68% Year-over-Year), yet posted ₹27 Cr net loss (Entrackr Nov 2026).</li>
            <li>Blinkit &amp; Zepto deduct <strong>20% commission + 18% GST (23.6%)</strong> plus <strong>10% ad spend</strong> and withhold 100% customer data, leaving only <strong>₹241 profit</strong>.</li>
          </ul>
        </div>
        <div class="panel top-ochre">
          <div class="ptitle"><span>2. "Tiny Rack" vs. 142 Brand Stores</span><span class="ptag ochre">Retail Asset</span></div>
          <ul class="clean">
            <li>Grocery dark stores (1,500–3,000 sq ft) restrict fashion racks to 15–40 basics. Snitch already owns <strong>142 Exclusive Brand Outlets (EBOs)</strong> ($40M Series B).</li>
            <li>Activating 40 metropolitan stores + 6 dark Micro-Pods unlocks <strong>1,200–1,500+ full S–XXL styles</strong> within 4 km at zero extra showroom lease rent.</li>
          </ul>
        </div>
        <div class="panel top-forest">
          <div class="ptitle"><span>3. Split-Catalog Co-opetition</span><span class="ptag forest">+5.9% Partner Growth</span></div>
          <ul class="clean">
            <li><strong>Partners Keep High-Turn Basics:</strong> 60–80 everyday tees, vests &amp; socks (₹499–₹999, &lt;6% returns) grow 25,500 &rarr; 27,000/month via daily grocery traffic.</li>
            <li><strong>Compliant Bag QR Bridge:</strong> Hangtag converts basics shoppers into Snitch Now occasion outfits at <strong>~₹20 Customer Acquisition Cost</strong> cleanly.</li>
          </ul>
        </div>
      </div>

      <div class="grid g-11-9" style="gap:12px; flex:1;">
        <div style="display:flex; flex-direction:column; justify-content:space-between; gap:8px;">
          <div style="height:184px;">{svg_cm2_bridge()}</div>

          <div class="panel top-ink" style="padding:8px 12px;">
            <div class="ptitle"><span>Full Per-Order Unit Economics Ledger (INR)</span><span class="ptag">18% GST Reconciled</span></div>
            <table class="tbl">
              <thead><tr><th>Profit &amp; Loss Line Item</th><th>Quick-Commerce</th><th>Snitch Now 2.0</th><th>Commercial &amp; Operations Driver</th></tr></thead>
              <tbody>
                <tr><td><strong>Average Order Value (AOV)</strong></td><td>₹1,500 (Single Basic)</td><td><strong>₹2,200 (3-Piece Outfit)</strong></td><td>AI Stylist completes full looks (+47% basket size)</td></tr>
                <tr><td><strong>Gross Product Margin (56% / 58%)</strong></td><td>₹840</td><td><strong>₹1,276</strong></td><td>Direct price integrity (zero deep-discount war)</td></tr>
                <tr><td><strong>Commission + 18% GST + Ads</strong></td><td style="color:#991B1B; font-weight:700;">-₹504 (33.6% drain)</td><td style="color:#14532D; font-weight:700;">₹0</td><td>Eliminates rented-channel commission &amp; ad tax</td></tr>
                <tr><td><strong>Delivery, Pick, AI &amp; Return Cost</strong></td><td>-₹95 (returns/shrink)</td><td>-₹246 (₹90 Delivery, ₹22 AI, Fees/Ret)</td><td>Try-2-Fit keeps returns &lt;2.5%; AI ~₹22/order</td></tr>
                <tr class="hl"><td><strong>Net Contribution Margin 2 (CM2)</strong></td><td>₹241 (16.1%)</td><td>₹1,030 (46.8% = 4.27x)</td><td><strong>+₹789 extra net cash profit per order</strong></td></tr>
              </tbody>
            </table>
          </div>

          <div class="panel tinted" style="padding:7px 12px;">
            <div class="ptitle" style="border-bottom-color:#D6D3CD;"><span>Audit Transparency: Verified Facts vs. Modelled Case Assumptions</span><span class="ptag">Strict Grounding</span></div>
            <table class="tbl">
              <tbody>
                <tr><td style="background:transparent;"><strong>Verified Public Facts:</strong> FY24 ₹240 Cr &rarr; FY26 ₹835 Cr; $40M Series B; 142 brand stores; Bain ~16–17% Quick-Commerce e-retail share; Lenskart Virtual Try-On cuts returns ~20%&rarr;12%.</td>
                <td style="background:transparent;"><strong>Case Assumptions:</strong> 15.0% baseline direct share (4,500 direct vs 25,500 partner orders/month); ₹30 Crore cap; ₹2,200 direct Average Order Value; &lt;2.5% post-trial returns.</td></tr>
              </tbody>
            </table>
          </div>
        </div>

        <div class="panel obsidian" style="display:flex; flex-direction:column; justify-content:space-between; gap:8px;">
          <div>
            <div class="ptitle"><span>Why Quick-Commerce &amp; Generic Clones Cannot Copy This</span><span class="ptag">Structural Moat</span></div>
            <table class="tbl" style="margin-top:4px;">
              <thead><tr><th>Competitive Dimension</th><th>Blinkit / Zepto / Generic Grid</th><th>Snitch Now 2.0 Direct Channel</th></tr></thead>
              <tbody>
                <tr><td>Assortment Within 4 km</td><td style="color:#FCA5A5;">15–40 safe basics</td><td style="color:#74C69D; font-weight:700;">1,200–1,500+ full-size styles</td></tr>
                <tr><td>Merchandising Drop Window</td><td style="color:#FCA5A5;">+14 days delayed</td><td style="color:#74C69D; font-weight:700;">Day-0 Thursday 6 PM Exclusive</td></tr>
                <tr><td>Social Group Coordination</td><td style="color:#FCA5A5;">Single-person cart only</td><td style="color:#74C69D; font-weight:700;">Squad Rooms + Split UPI</td></tr>
                <tr><td>Look &amp; Fit Assurance</td><td style="color:#FCA5A5;">Zero trial (2-min drop)</td><td style="color:#74C69D; font-weight:700;">Virtual Try-On + 7-Min Trial</td></tr>
                <tr><td>First-Party Data Owned</td><td style="color:#FCA5A5;">0% customer identity</td><td style="color:#74C69D; font-weight:700;">90,000+ Fit Vault size profiles</td></tr>
                <tr><td>Net Profit per Order</td><td style="color:#FCA5A5;">₹241 (16.1%)</td><td style="color:#74C69D; font-weight:700;">₹1,030 (46.8% = 4.27x)</td></tr>
              </tbody>
            </table>
          </div>

          <div style="background:#232321; border-left:3px solid #74C69D; padding:8px 11px;">
            <div style="font-size:9px; font-weight:800; color:#74C69D; letter-spacing:0.5px; margin-bottom:2px;">SPLIT-CATALOG MERCHANDISING RULE (ZERO CANNIBALISATION)</div>
            <p class="body" style="font-size:9.6px;">
              <strong>Partner Channels (60–80 SKUs):</strong> Everyday ₹499–₹999 basics capture impulse convenience traffic. <strong>Snitch Now 2.0 (1,200–1,500+ SKUs):</strong> Premium ₹1,800–₹3,000+ partywear, overshirts, cargos &amp; Day-0 weekly drops build owned loyalty.
            </p>
          </div>

          <div style="background:#232321; border-left:3px solid #D4A359; padding:8px 11px;">
            <div style="font-size:9px; font-weight:800; color:#D4A359; letter-spacing:0.5px; margin-bottom:2px;">OPERATIONAL PROOF: THE 10-MINUTE GROCERY RIDER CONSTRAINT</div>
            <p class="body" style="font-size:9.6px;">
              A 10-minute grocery rider carrying milk and ice cream across multiple stops <strong>cannot wait 7 minutes</strong> at a doorstep or return rejected trousers to a brand store within 120 minutes. Dedicated fashion riders dispatched from Snitch's own 40 brand stores can.
            </p>
          </div>
        </div>
      </div>
      {footer(2)}
    </section>
    """

    # SLIDE 3: MARKETING, DEMAND GENERATION, SALES FUNNEL & COHERENT PRODUCT
    s3 = f"""
    <section class="slide">
      <div class="hdr">
        <div>
          <div class="kicker">03 &mdash; Marketing, Organic Acquisition, Sales Conversion &amp; Coherent Product Experience</div>
          <div class="h1">Driving Direct Demand Without Deep Discounts: Squad Rooms + AI Stylist + Virtual Try-On</div>
          <div class="sub">Integrated 30-day customer lifecycle converting ~₹20 QR scans into ₹2,200 complete-outfit sales and 25-second monthly repeat orders.</div>
        </div>
        <span class="hdr-meta">Working End-to-End in MVP</span>
      </div>

      <div class="grid g3" style="margin-bottom:9px;">
        <div class="panel top-ink">
          <div style="display:flex; gap:9px; align-items:center; margin-bottom:5px;">
            <img src="{look_fs}" alt="Squad Room Group Look" style="width:46px; height:46px; object-fit:cover; border-radius:2px; border:1px solid #DDD8CE;"/>
            <div>
              <div style="font-size:8.4px; font-weight:800; color:#57534E; letter-spacing:0.5px;">MARKETING + VIRAL SALES</div>
              <div style="font-size:12.2px; font-weight:800; color:#18181B;">Snitch Squad Rooms</div>
            </div>
          </div>
          <ul class="clean">
            <li><strong>Organic Event Trigger:</strong> Host creates room for college fest, farewell, birthday or trip and shares link (<span class="mono">?squad=CODE</span>) via WhatsApp.</li>
            <li><strong>Multi-Friend AI Solver:</strong> Curates <em>complementary, non-identical outfits</em> per member's size, style &amp; budget from live nearby store racks.</li>
            <li><strong>Viral Acquisition Math:</strong> Individual Split Unified Payments Interface (UPI) or Host Pay + <strong>1 host recruits 3.5 friends</strong> at near-zero ad cost.</li>
          </ul>
        </div>

        <div class="panel top-forest">
          <div style="display:flex; gap:9px; align-items:center; margin-bottom:5px;">
            <img src="{look_om}" alt="AI Stylist Outfit" style="width:46px; height:46px; object-fit:cover; border-radius:2px; border:1px solid #DDD8CE;"/>
            <div>
              <div style="font-size:8.4px; font-weight:800; color:#14532D; letter-spacing:0.5px;">MERCHANDISING + BASKET GROWTH</div>
              <div style="font-size:12.2px; font-weight:800; color:#18181B;">Grounded AI Stylist &amp; Search</div>
            </div>
          </div>
          <ul class="clean">
            <li><strong>Text &amp; Visual Matching:</strong> Understands prompts like <em>"farewell outfit under ₹2,500"</em> or extracts colour palettes from uploaded inspiration photos.</li>
            <li><strong>Conversational Refinement:</strong> Users tweak styling (<em>"make shirt olive"</em>) or swap single pieces inline while keeping total strictly inside budget.</li>
            <li><strong>Zero Hallucination Rule:</strong> Pre-filters catalogue to live store inventory (&le;4 km, stock &ge;2) before ranking so shoppers never hit stockouts.</li>
          </ul>
        </div>

        <div class="panel top-ochre">
          <div style="display:flex; gap:9px; align-items:center; margin-bottom:5px;">
            <img src="{look_tp}" alt="Virtual Try-On and Trial Pouch" style="width:46px; height:46px; object-fit:cover; border-radius:2px; border:1px solid #DDD8CE;"/>
            <div>
              <div style="font-size:8.4px; font-weight:800; color:#B45309; letter-spacing:0.5px;">CONVERSION + RETURN CONTROL</div>
              <div style="font-size:12.2px; font-weight:800; color:#18181B;">Snitch Mirror Virtual Try-On</div>
            </div>
          </div>
          <ul class="clean">
            <li><strong>Lenskart-Style Confidence:</strong> Preview tucked/untucked drape, indoor/evening lighting, and side-by-side Look A vs Look B on user's own photo.</li>
            <li><strong>Strict Truth Guardrail:</strong> Explicitly clarifies <em>"Visual Preview Only &ne; Body Sizing"</em> — physical fit relies on First-Party Fit Vault + Try-2-Fit.</li>
            <li><strong>Privacy &amp; Licensing Rigor:</strong> Commercial API (~₹5.10/image) + Digital Personal Data Protection (DPDP) 24-hour photo auto-purge.</li>
          </ul>
        </div>
      </div>

      <div style="margin-bottom:9px;">{svg_lifecycle_arch_s3()}</div>

      <div class="grid g3" style="flex:1; gap:10px; align-items:stretch;">
        <div class="panel top-forest" style="display:flex; flex-direction:column; justify-content:space-between; padding:9px 12px;">
          <div>
            <div class="ptitle"><span>Brand Marketing &amp; Zero-Discount Loops</span><span class="ptag forest">~₹20 CAC</span></div>
            <ul class="clean">
              <li><strong>In-Bag QR Style Pass:</strong> Physical hangtag in 25,500+ monthly Blinkit/Zepto basics orders converts impulse buyers directly into AI Styling sessions.</li>
              <li><strong>Thursday 6 PM Drop Club:</strong> 200+ monthly new styles launch exclusively on Snitch Now 14 days ahead of marketplaces — scarcity without discounting.</li>
              <li><strong>Campus &amp; Creator Seeding:</strong> College fest &amp; fresher-party Squad sponsorships spark organic group rooms across Bengaluru, Mumbai &amp; Delhi campuses.</li>
            </ul>
          </div>
          <div style="background:#EDF5F0; border:1px solid #14532D; padding:5px 8px; font-size:9.1px; color:#14532D; font-weight:700;">
            Paid Social Ad Share Drops &lt;15% vs. ~40–50% Marketplace Reliance
          </div>
        </div>

        <div class="panel top-ink" style="display:flex; flex-direction:column; justify-content:space-between; padding:9px 12px;">
          <div>
            <div class="ptitle"><span>Illustrative 30-Day Customer &amp; Sales Loop</span><span class="ptag">Sales Funnel</span></div>
            <ul class="clean">
              <li><strong>Day 1 (Basics Scan):</strong> Buyer scans Blinkit hangtag QR &rarr; AI Stylist bundles matching cargos + tee &rarr; <strong>₹2,200</strong> Try-2-Fit order in 48 minutes.</li>
              <li><strong>Day 9 (Social Invite):</strong> Receives WhatsApp link to 4-friend Farewell Squad Room &rarr; locks non-identical sage palette &rarr; <strong>Split UPI checkout</strong>.</li>
              <li><strong>Day 22 (Habit Reorder):</strong> Thursday 6 PM Drop Club alert matches saved Fit-Vault size DNA &rarr; <strong>25-second 1-tap reorder</strong> (&ge;32% Day-30 repeat).</li>
            </ul>
          </div>
          <div style="background:#EFECE6; border:1px solid #D6D3CD; padding:5px 8px; font-size:9.1px; color:#18181B; font-weight:700;">
            Funnel Math: 100 Visitors &rarr; 42 AI/Try-On Sessions &rarr; 18 Orders @ ₹2,200
          </div>
        </div>

        <div class="panel obsidian" style="display:flex; flex-direction:column; justify-content:space-between; padding:9px 12px;">
          <div>
            <div class="ptitle"><span>Technology Stack &amp; Reliability Safeguards</span><span class="ptag">Enterprise Grade</span></div>
            <ul class="clean">
              <li><strong>Customer Layer:</strong> React Native Mobile + Responsive Web Storefront + Real-Time Squad Room Synchronisation.</li>
              <li><strong>Intelligence &amp; Commerce:</strong> Python FastAPI + Hybrid Vector Search (Text &amp; Image Embeddings) + &lt;60s Point-of-Sale Stock Sync.</li>
              <li><strong>Payments &amp; Logistics:</strong> Razorpay UPI Pre-Authorisation Hold + Shiprocket Quick Multi-Partner Courier Router.</li>
            </ul>
          </div>
          <div style="background:#27272A; border:1px solid #3F3F46; padding:5px 8px; font-size:9.1px; color:#D4A359; font-weight:700;">
            Fail-Safe Guarantee: If AI Latency &gt;180 ms, Auto-Fallback to Instant Fit Rules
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
          <div class="kicker">04 &mdash; Store Operations, Inventory Control, People Management &amp; 3-City Execution</div>
          <div class="h1">Operating 40 Stores + 6 Micro-Pods at &ge;92% 60-Minute Delivery Without Stockouts or Rider Chaos</div>
          <div class="sub">Store staff incentive alignment, real-time point-of-sale sync, fraud controls, monsoon resilience, and stage-gated management discipline.</div>
        </div>
        <span class="hdr-meta">46 Nodes &bull; 3 Cities Max</span>
      </div>

      <div style="margin-bottom:9px;">{svg_ops_pipeline()}</div>

      <div class="grid g-11-9" style="gap:12px; flex:1; align-items:stretch;">
        <div class="panel top-ink" style="display:flex; flex-direction:column; justify-content:space-between; gap:8px;">
          <div>
            <div class="ptitle"><span>Operations, People &amp; Risk Governance Controls</span><span class="ptag forest">6 Management Guards</span></div>
            <table class="tbl">
              <thead><tr><th>Operational / Management Risk</th><th>Engineered Policy &amp; Store Control</th></tr></thead>
              <tbody>
                <tr><td><strong>1. Walk-In vs. Online Clash</strong></td><td>&lt;60-second Point-of-Sale inventory sync + <strong>Reserve-1 Rule</strong> (auto-hides final store piece from online app) + 8:00 AM daily milk-run replenishment.</td></tr>
                <tr><td><strong>2. Store Staff Incentive Clash</strong></td><td>Store pickers earn <strong>+₹25 speed bonus</strong> per 8-min dispatched bag; store managers receive sales attribution credit so online bags never lag walk-ins.</td></tr>
                <tr><td><strong>3. Doorstep Trial Abuse</strong></td><td>Free Try-2-Fit above <strong>₹1,499</strong> (₹49 fee below), max 3 garments, UPI hold on full cart, hard <strong>7-minute timer</strong> (₹30 overrun fee over 10 mins) &amp; blocklist.</td></tr>
                <tr><td><strong>4. Rider Supply &amp; Monsoon</strong></td><td>Multi-partner auto-bid (Shadowfax, Porter, Borzo) + Thu–Sun 5–10 PM retainers; <strong>Monsoon Shield</strong> shrinks radius 4 km &rarr; 2.5 km when traffic slows.</td></tr>
                <tr><td><strong>5. Quick-Commerce Friction</strong></td><td>Hangtag strictly offers <em>"Size Guide, Care &amp; Drop Club"</em> (zero competitor coupons or anti-partner messaging); basics stay 100% stocked on partner apps.</td></tr>
                <tr><td><strong>6. Pre-Scale Validation Gates</strong></td><td>Pre-launch 5 sprints: 200-shopper intercept, 142-store heatmap, 100 live courier wait trials, partner legal audit, and 2-week 4-store silent A/B test.</td></tr>
              </tbody>
            </table>
          </div>

          <div style="background:#EDF5F0; border:1px solid #14532D; padding:8px 11px;">
            <div style="display:flex; justify-content:space-between; font-size:9.8px; font-weight:800; color:#14532D; margin-bottom:2px;">
              <span>SERVICE-LEVEL BUDGET MATH (46–52 MINUTE MEDIAN)</span>
              <span>TARGET &ge;92% ON-TIME</span>
            </div>
            <p class="body" style="color:#18181B; font-size:9.6px;">
              Order Validation (<strong>1 min</strong>) + Store Pick &amp; Steam (<strong>7 min</strong>) + Courier Arrival (<strong>7 min</strong>) + Two-Wheeler Transit within 4 km (<strong>31 min</strong>) = <strong>46 minutes at door</strong> (14-minute safety buffer inside 60-min promise; auto-reroutes if Store Pick &gt;9 min).
            </p>
          </div>
        </div>

        <div style="display:flex; flex-direction:column; justify-content:space-between; gap:8px;">
          <div class="panel top-ink" style="flex:1; display:flex; flex-direction:column; justify-content:space-between;">
            <div>
              <div class="ptitle"><span>3-City Phased Rollout &amp; Stage-Gates (Hyderabad Deferred to Year 2)</span><span class="ptag">3 Metros Cap</span></div>
              <table class="tbl">
                <thead><tr><th>Phase &amp; Metro</th><th>Active Footprint</th><th>Management Rationale &amp; Exit Gate</th></tr></thead>
                <tbody>
                  <tr><td><strong>Q1 (Months 1–3): Bengaluru</strong><br/>40% Volume</td><td>14 Brand Stores + 2 Pods<br/>(Indiranagar, HSR, Whitefield)</td><td>Snitch headquarters &amp; quick-pilot base; dense tech/college belts. <strong>Gate: 22.1% share, &ge;92% On-Time, &lt;3% returns.</strong></td></tr>
                  <tr><td><strong>Q2 (Months 4–6): Mumbai MMR</strong><br/>33% Volume</td><td>13 Brand Stores + 2 Pods<br/>(Bandra, Lower Parel, Powai)</td><td>Highest metropolitan Order Value (₹2,200+); two-wheelers beat car gridlock. <strong>Gate: 29.9% share, QR Bridge live.</strong></td></tr>
                  <tr><td><strong>Q3 (Months 7–9): Delhi-NCR</strong><br/>27% Volume</td><td>13 Brand Stores + 2 Pods<br/>(Connaught Place, CyberHub, Dwarka)</td><td>University &amp; IT hub demand scales Squad Rooms &amp; Virtual Try-On. <strong>Gate: 36.7% share, 30,000+ Fit Vaults.</strong></td></tr>
                  <tr class="hl"><td><strong>Q4 (Months 10–12): Peak &amp; Habit</strong></td><td>All 46 Local Nodes Live</td><td>Festive outerwear bundling + 25-sec Fit-Vault repeats. <strong>Year-1 Exit: 42.5% share (19,950 direct orders/month).</strong></td></tr>
                </tbody>
              </table>
            </div>
          </div>

          <div class="panel obsidian" style="padding:9px 12px;">
            <div class="ptitle"><span>Hub Coverage, Reverse Restock &amp; Weekly Store Rhythm</span><span class="ptag">Zero Dead-Stock</span></div>
            <ul class="clean">
              <li><strong>Network Density:</strong> 40 Brand Stores + 6 lean 400 sq ft Micro-Pods cover &ge;95% Gen Z pockets within 4 km without expensive new retail leases.</li>
              <li><strong>Closed-Loop Reverse Flow:</strong> Rejected trial items return in &lt;120 minutes, pass &lt;3-min steam inspection, and re-enter sellable racks same day.</li>
              <li><strong>Weekly Operating Rhythm:</strong> Thu 6 PM Drop Club launch &rarr; Fri–Sun Squad peak staffing &rarr; Daily 8 AM warehouse van size rebalancing.</li>
            </ul>
          </div>
        </div>
      </div>
      {footer(4)}
    </section>
    """

    # SLIDE 5: MANAGEMENT GOVERNANCE, ₹30 CR BUDGET, IMPACT & REPRODUCIBILITY
    s5 = f"""
    <section class="slide">
      <div class="hdr">
        <div>
          <div class="kicker">05 &mdash; Management Governance Metrics, ₹30 Crore Budget, Financial Impact &amp; Full Reproducibility</div>
          <div class="h1">15.0% &rarr; 42.5% Direct Order Share, +56.5% Total Fast Orders &amp; ₹15.04 Crore Year-1 Profit</div>
          <div class="sub">North Star &amp; partner-protection guardrails, reconciled ₹30.00 Crore budget, and complete evaluator access to GitHub, 12-page deep appendix &amp; localhost app.</div>
        </div>
        <span class="hdr-meta">100% Budget &amp; Constraint Audited</span>
      </div>

      <div class="grid g-12-8" style="gap:12px; margin-bottom:8px;">
        <div class="panel top-ink" style="padding:8px 12px;">
          <div class="ptitle"><span>Management North Star &amp; Partner-Safety Scorecard</span><span class="ptag">Executive Metrics</span></div>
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
                <td>Guarantees zero channel sabotage — Quick-Commerce basics volume keeps growing (+5.9%) while direct occasions expand the total pie.</td>
                <td>30,000/month<br/>(25,500 Partner)</td>
                <td><strong>46,950/mo (+56.5%)</strong><br/>(27,000 Partner)</td>
              </tr>
              <tr>
                <td><strong>Profit, Price &amp; Service Guards:</strong></td>
                <td>Net Contribution Margin 2 &ge;44% &bull; Discount Cap &lt;5% &bull; 60-Min On-Time &ge;92% &bull; Returns &le;3.5%.</td>
                <td>16.1% Partner Net</td>
                <td><strong>46.8% Net | &lt;2.5% Returns</strong></td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="grid g2" style="gap:8px;">
          <div class="panel top-forest" style="padding:8px 11px;">
            <div style="font-size:8.6px; font-weight:800; color:#14532D; letter-spacing:0.4px;">YEAR-1 DIRECT ORDERS &amp; SALES</div>
            <div style="font-size:19.5px; font-weight:800; color:#18181B;">146,000 Orders</div>
            <div style="font-size:9.3px; color:#57534E;">₹32.12 Crore Gross Merchandise Value</div>
          </div>
          <div class="panel top-ink" style="padding:8px 11px;">
            <div style="font-size:8.6px; font-weight:800; color:#57534E; letter-spacing:0.4px;">MONTH 12 ANNUAL RUN-RATE</div>
            <div style="font-size:19.5px; font-weight:800; color:#18181B;">₹52.67 Crore</div>
            <div style="font-size:9.3px; color:#57534E;">₹2.05 Crore/month Exit Net Profit</div>
          </div>
          <div class="panel top-forest" style="padding:8px 11px;">
            <div style="font-size:8.6px; font-weight:800; color:#14532D; letter-spacing:0.4px;">YEAR-1 CONTRIBUTION PROFIT</div>
            <div style="font-size:19.5px; font-weight:800; color:#14532D;">₹15.04 Crore</div>
            <div style="font-size:9.3px; color:#57534E;">+₹7.39 Cr incremental vs Quick-Commerce</div>
          </div>
          <div class="panel top-ochre" style="padding:8px 11px;">
            <div style="font-size:8.6px; font-weight:800; color:#B45309; letter-spacing:0.4px;">CAPITAL PAYBACK &amp; OWNED DATA</div>
            <div style="font-size:19.5px; font-weight:800; color:#18181B;">~18.1 Months</div>
            <div style="font-size:9.3px; color:#57534E;">90,000+ First-Party Fit-Vault Profiles</div>
          </div>
        </div>
      </div>

      <div style="margin-bottom:8px;">{svg_slide5_charts()}</div>

      <div class="panel obsidian" style="padding:9px 14px; flex:1; display:flex; align-items:center;">
        <div class="grid g3" style="width:100%; gap:16px; align-items:start;">
          <div>
            <div style="font-size:9px; font-weight:800; color:#D4A359; letter-spacing:0.5px; margin-bottom:2px;">1. GITHUB REPOSITORY &amp; DEEP APPENDIX</div>
            <p style="font-size:9.2px; color:#E7E5E4; line-height:1.36;">
              <a class="lnk" href="{GITHUB_URL}">{GITHUB_URL}</a><br/>
              Includes 5-Slide Deck (<span class="mono">submission_5_slides/</span>), 12-Page Technical Appendix (<span class="mono">proposal_12_page/</span>), and Audit Log (<span class="mono">RESEARCH_AND_FACT_AUDIT.md</span>).
            </p>
          </div>
          <div>
            <div style="font-size:9px; font-weight:800; color:#D4A359; letter-spacing:0.5px; margin-bottom:2px;">2. ONE-COMMAND LOCALHOST SETUP (PYTHON 3.9+)</div>
            <p style="font-size:9.2px; color:#E7E5E4; line-height:1.36;">
              <span class="mono" style="color:#FFFFFF;">git clone {GITHUB_URL}.git &amp;&amp; cd Snitch-MDI &amp;&amp; python3 mvp/server.py</span><br/>
              Open <strong>http://localhost:8080</strong> &bull; Run <span class="mono">python3 mvp/test_mvp.py</span> (7/7 API &amp; business checks pass; optional <span class="mono">pip install pillow</span>).
            </p>
          </div>
          <div>
            <div style="font-size:9px; font-weight:800; color:#D4A359; letter-spacing:0.5px; margin-bottom:2px;">3. FIVE LIVE WORKFLOWS TO TEST ON LOCALHOST</div>
            <p style="font-size:9.2px; color:#E7E5E4; line-height:1.36;">
              (1) AI Stylist + Visual Colour Match &bull; (2) <span class="mono">?squad=CODE</span> Multi-Friend Room &amp; Split UPI &bull; (3) Photo Virtual Try-On &bull; (4) Reserve-1, Rain-Shield &amp; QR Scan &bull; (5) Live Executive Telemetry.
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
  <title>Snitch Now 2.0 — Editorial 5-Slide Case Competition Deck</title>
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
