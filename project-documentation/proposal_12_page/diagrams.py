"""Precision SVG diagram and chart generators for Snitch Now 2.0 (12-page deliverable)."""

FONT_SANS = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
FONT_MONO = "'SF Mono', 'JetBrains Mono', ui-monospace, monospace"

# Palette
NAVY = "#0F172A"
NAVY_2 = "#1E293B"
SLATE = "#475569"
MUTED = "#64748B"
BORDER = "#CBD5E1"
BG_LIGHT = "#F8FAFC"
EMERALD = "#059669"
EMERALD_BG = "#ECFDF5"
AMBER = "#D97706"
AMBER_BG = "#FFFBEB"
INDIGO = "#4F46E5"
INDIGO_BG = "#EEF2FF"
ROSE = "#E11D48"
ROSE_BG = "#FFF1F2"
CYAN = "#0284C7"
CYAN_BG = "#F0F9FF"


def _defs():
    return """
    <defs>
      <marker id="arrow-dark" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#334155"/>
      </marker>
      <marker id="arrow-emerald" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#059669"/>
      </marker>
      <marker id="arrow-indigo" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#4F46E5"/>
      </marker>
      <marker id="arrow-amber" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#D97706"/>
      </marker>
      <marker id="arrow-rose" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#E11D48"/>
      </marker>
    </defs>
    """


def svg_flywheel_p1() -> str:
    """Page 1 Strategic Co-opetition + Social-AI Flywheel."""
    return f"""
    <svg viewBox="0 0 580 390" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:{FONT_SANS};">
      {_defs()}
      <rect x="2" y="2" width="576" height="386" rx="14" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
      <text x="20" y="28" font-size="11.5" font-weight="800" fill="{NAVY}" letter-spacing="0.5">STRATEGIC FLYWHEEL: CO-OPETITION TO OWNED 1P HABIT</text>
      <text x="20" y="44" font-size="10" fill="{MUTED}">Turning Q-Commerce daily opens into high-margin Snitch Now occasion &amp; group orders</text>

      <!-- Center Hub -->
      <circle cx="290" cy="208" r="68" fill="{NAVY}" stroke="{EMERALD}" stroke-width="3"/>
      <text x="290" y="193" text-anchor="middle" font-size="10.5" font-weight="800" fill="#34D399">CORE ENGINE</text>
      <text x="290" y="210" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">Snitch Now 2.0</text>
      <text x="290" y="226" text-anchor="middle" font-size="9" fill="#CBD5E1">40 EBOs + 6 Pods</text>
      <text x="290" y="239" text-anchor="middle" font-size="8.4" fill="#CBD5E1">60-Min SLA | 46.8% CM2</text>

      <!-- Node 1: Top -->
      <rect x="175" y="64" width="230" height="58" rx="10" fill="{AMBER_BG}" stroke="{AMBER}" stroke-width="1.5"/>
      <text x="290" y="83" text-anchor="middle" font-size="10.5" font-weight="800" fill="#92400E">1. Q-COMM BASICS + QR BRIDGE</text>
      <text x="290" y="98" text-anchor="middle" font-size="9.5" fill="#78350F">60-80 basics on Blinkit/Zepto/Instamart</text>
      <text x="290" y="112" text-anchor="middle" font-size="9.5" fill="#78350F">Woven QR Style Pass (~Rs 20 CAC)</text>

      <!-- Node 2: Right -->
      <rect x="394" y="168" width="166" height="80" rx="10" fill="{INDIGO_BG}" stroke="{INDIGO}" stroke-width="1.5"/>
      <text x="477" y="187" text-anchor="middle" font-size="10.5" font-weight="800" fill="#3730A3">2. AI STYLIST + VTON</text>
      <text x="477" y="203" text-anchor="middle" font-size="9.5" fill="#312E81">Complete farewell/party</text>
      <text x="477" y="216" text-anchor="middle" font-size="9.5" fill="#312E81">looks from live hub stock</text>
      <text x="477" y="229" text-anchor="middle" font-size="9.5" fill="#312E81">+ Lenskart-style visual</text>
      <text x="477" y="241" text-anchor="middle" font-size="9.5" fill="#312E81">outfit preview on user</text>

      <!-- Node 3: Bottom -->
      <rect x="165" y="298" width="250" height="64" rx="10" fill="{EMERALD_BG}" stroke="{EMERALD}" stroke-width="1.5"/>
      <text x="290" y="317" text-anchor="middle" font-size="10.5" font-weight="800" fill="#065F46">3. SQUAD ROOMS + TRY-2-FIT</text>
      <text x="290" y="333" text-anchor="middle" font-size="9.5" fill="#064E3B">Coordinated friend outfits (1 host -> 3-5 peers)</text>
      <text x="290" y="347" text-anchor="middle" font-size="9.5" fill="#064E3B">+ UPI Pre-Auth backup size (0% discount war)</text>

      <!-- Node 4: Left -->
      <rect x="20" y="168" width="166" height="80" rx="10" fill="{CYAN_BG}" stroke="{CYAN}" stroke-width="1.5"/>
      <text x="103" y="187" text-anchor="middle" font-size="10.5" font-weight="800" fill="#075985">4. 1P FIT VAULT + DROPS</text>
      <text x="103" y="203" text-anchor="middle" font-size="9.5" fill="#0C4A6E">Thu 6 PM 14-day early</text>
      <text x="103" y="216" text-anchor="middle" font-size="9.5" fill="#0C4A6E">access to 200+ drops/mo</text>
      <text x="103" y="229" text-anchor="middle" font-size="9.5" fill="#0C4A6E">+ 25-sec Fit-Vault reorder</text>
      <text x="103" y="241" text-anchor="middle" font-size="9.5" fill="#0C4A6E">(>=32% D30 repeat)</text>

      <!-- Curved Arrows -->
      <path d="M 405 95 Q 477 110 477 162" fill="none" stroke="{AMBER}" stroke-width="2.2" marker-end="url(#arrow-amber)"/>
      <path d="M 477 248 Q 477 320 420 328" fill="none" stroke="{INDIGO}" stroke-width="2.2" marker-end="url(#arrow-indigo)"/>
      <path d="M 165 328 Q 103 320 103 254" fill="none" stroke="{EMERALD}" stroke-width="2.2" marker-end="url(#arrow-emerald)"/>
      <path d="M 103 168 Q 103 110 170 95" fill="none" stroke="{CYAN}" stroke-width="2.2" marker-end="url(#arrow-dark)"/>

      <!-- Inner Spokes -->
      <line x1="290" y1="122" x2="290" y2="138" stroke="{SLATE}" stroke-width="1.5" stroke-dasharray="3,2"/>
      <line x1="394" y1="208" x2="361" y2="208" stroke="{SLATE}" stroke-width="1.5" stroke-dasharray="3,2"/>
      <line x1="290" y1="298" x2="290" y2="278" stroke="{SLATE}" stroke-width="1.5" stroke-dasharray="3,2"/>
      <line x1="186" y1="208" x2="219" y2="208" stroke="{SLATE}" stroke-width="1.5" stroke-dasharray="3,2"/>
    </svg>
    """


def svg_snitch_growth_and_benchmarks_p2() -> str:
    """Page 2: Two side-by-side labelled charts (Snitch Revenue Ramp + Channel Return/Margin Benchmark)."""
    return f"""
    <svg viewBox="0 0 860 245" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:{FONT_SANS};">
      {_defs()}
      <!-- Left Chart: Snitch Operating Revenue -->
      <rect x="2" y="2" width="416" height="241" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/>
      <text x="16" y="23" font-size="11" font-weight="800" fill="{NAVY}">Chart 2A: Snitch Operating Revenue Ramp (FY24-FY26)</text>
      <text x="16" y="37" font-size="9" fill="{MUTED}">Unit: INR Crore | Source: RoC Filings via Entrackr (Nov 2026) &amp; Inc42</text>

      <!-- Y Axis -->
      <line x1="56" y1="54" x2="56" y2="188" stroke="#94A3B8" stroke-width="1"/>
      <line x1="56" y1="188" x2="395" y2="188" stroke="#94A3B8" stroke-width="1"/>
      <!-- Gridlines: 0, 250, 500, 750, 1000 -->
      <line x1="56" y1="154.5" x2="395" y2="154.5" stroke="#F1F5F9" stroke-width="1"/>
      <line x1="56" y1="121" x2="395" y2="121" stroke="#F1F5F9" stroke-width="1"/>
      <line x1="56" y1="87.5" x2="395" y2="87.5" stroke="#F1F5F9" stroke-width="1"/>
      <line x1="56" y1="54" x2="395" y2="54" stroke="#F1F5F9" stroke-width="1"/>
      <text x="49" y="191" text-anchor="end" font-size="8.5" fill="{MUTED}">0</text>
      <text x="49" y="158" text-anchor="end" font-size="8.5" fill="{MUTED}">250</text>
      <text x="49" y="124" text-anchor="end" font-size="8.5" fill="{MUTED}">500</text>
      <text x="49" y="91" text-anchor="end" font-size="8.5" fill="{MUTED}">750</text>
      <text x="49" y="57" text-anchor="end" font-size="8.5" fill="{MUTED}">1,000</text>
      <text x="16" y="124" text-anchor="middle" font-size="8.5" font-weight="700" fill="{SLATE}" transform="rotate(-90 16 124)">INR Crore</text>

      <!-- Bars: scale 134px = 1000 Cr -> 0.134 px/Cr -->
      <!-- FY24: 240 -> h=32.2, y=155.8 -->
      <rect x="92" y="155.8" width="60" height="32.2" rx="4" fill="#64748B"/>
      <text x="122" y="149" text-anchor="middle" font-size="10" font-weight="800" fill="{NAVY}">Rs 240 Cr</text>
      <text x="122" y="203" text-anchor="middle" font-size="9.5" font-weight="700" fill="{SLATE}">FY24</text>

      <!-- FY25: 498 -> h=66.7, y=121.3 -->
      <rect x="195" y="121.3" width="60" height="66.7" rx="4" fill="{CYAN}"/>
      <text x="225" y="114" text-anchor="middle" font-size="10" font-weight="800" fill="{NAVY}">Rs 498 Cr</text>
      <text x="225" y="203" text-anchor="middle" font-size="9.5" font-weight="700" fill="{SLATE}">FY25 (+108%)</text>

      <!-- FY26: 835 -> h=111.9, y=76.1 -->
      <rect x="298" y="76.1" width="60" height="111.9" rx="4" fill="{EMERALD}"/>
      <text x="328" y="69" text-anchor="middle" font-size="10" font-weight="800" fill="{EMERALD}">Rs 835 Cr</text>
      <text x="328" y="203" text-anchor="middle" font-size="9.5" font-weight="700" fill="{NAVY}">FY26 (+68%)</text>

      <text x="16" y="229" font-size="8.5" fill="{SLATE}"><tspan font-weight="700">Takeaway:</tspan> Rapid scale (+68% YoY) + 142 EBOs, yet FY26 net loss Rs 27 Cr shows margin pressure.</text>

      <!-- Right Chart: Return Rate & Margin Comparison -->
      <rect x="434" y="2" width="424" height="241" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/>
      <text x="448" y="23" font-size="11" font-weight="800" fill="{NAVY}">Chart 2B: Post-Delivery Return Rate vs. Fit Confidence (%)</text>
      <text x="448" y="37" font-size="9" fill="{MUTED}">Unit: % of Shipped Orders | Source: Bain/Redseer 2025, Lenskart DRHP/Case, Model Est.</text>

      <!-- Horizontal Bars -->
      <line x1="600" y1="58" x2="600" y2="188" stroke="#94A3B8" stroke-width="1"/>
      <line x1="600" y1="188" x2="835" y2="188" stroke="#94A3B8" stroke-width="1"/>
      <text x="600" y="201" text-anchor="middle" font-size="8.5" fill="{MUTED}">0%</text>
      <text x="665" y="201" text-anchor="middle" font-size="8.5" fill="{MUTED}">10%</text>
      <text x="730" y="201" text-anchor="middle" font-size="8.5" fill="{MUTED}">20%</text>
      <text x="795" y="201" text-anchor="middle" font-size="8.5" fill="{MUTED}">30%</text>
      <text x="718" y="214" text-anchor="middle" font-size="8.5" font-weight="700" fill="{SLATE}">Return / RTO Rate (%)</text>

      <!-- 1% = 6.5px -->
      <!-- Std Fashion D2C: 30% -> 195px -->
      <text x="594" y="79" text-anchor="end" font-size="9" font-weight="700" fill="{NAVY}">Standard D2C Fashion</text>
      <rect x="600" y="66" width="195" height="18" rx="4" fill="{ROSE}"/>
      <text x="801" y="79" font-size="9" font-weight="800" fill="{ROSE}">25-35%</text>

      <!-- Lenskart Pre-3D -> Post-3D -->
      <text x="594" y="109" text-anchor="end" font-size="9" font-weight="700" fill="{NAVY}">Lenskart Pre-VTON</text>
      <rect x="600" y="96" width="130" height="18" rx="4" fill="#94A3B8"/>
      <text x="736" y="109" font-size="9" font-weight="800" fill="{SLATE}">~20%</text>

      <text x="594" y="139" text-anchor="end" font-size="9" font-weight="700" fill="{NAVY}">Lenskart w/ 3D Try-On</text>
      <rect x="600" y="126" width="78" height="18" rx="4" fill="{INDIGO}"/>
      <text x="684" y="139" font-size="9" font-weight="800" fill="{INDIGO}">~12%</text>

      <!-- Q-Comm Basics -->
      <text x="594" y="169" text-anchor="end" font-size="9" font-weight="700" fill="{NAVY}">Snitch Now 2.0 (Target)</text>
      <rect x="600" y="156" width="17" height="18" rx="4" fill="{EMERALD}"/>
      <text x="624" y="169" font-size="9" font-weight="800" fill="{EMERALD}">&lt; 2.5% (VTON + Try-2-Fit)</text>

      <text x="448" y="229" font-size="8.5" fill="{SLATE}"><tspan font-weight="700">Takeaway:</tspan> Visual look certainty + optional doorstep backup size cuts apparel return leakage &gt;85%.</text>
    </svg>
    """


def svg_squad_room_ui_p3() -> str:
    """Page 3: Snitch Squad Room (Group Shopping) Product Screen Mockup."""
    return f"""
    <svg viewBox="0 0 600 470" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:{FONT_SANS};">
      {_defs()}
      <!-- Phone / App Frame -->
      <rect x="6" y="6" width="588" height="458" rx="16" fill="{NAVY}" stroke="#334155" stroke-width="2"/>
      <!-- Top App Bar -->
      <rect x="18" y="18" width="564" height="54" rx="10" fill="{NAVY_2}"/>
      <text x="32" y="40" font-size="12" font-weight="800" fill="#FFFFFF">SNITCH SQUAD ROOM  |  TechFest Farewell Night</text>
      <text x="32" y="57" font-size="9.5" fill="#94A3B8">Theme: Earth-Tone Smart Casual  •  Hub: Bandra Linking Rd EBO (1.9 km)  •  ETA: 48 mins</text>
      <rect x="442" y="29" width="128" height="28" rx="14" fill="{EMERALD}"/>
      <text x="506" y="47" text-anchor="middle" font-size="9.5" font-weight="800" fill="#FFFFFF">4 / 4 Joined • Live Stock</text>

      <!-- Coordinated Visual Preview Strip -->
      <rect x="18" y="82" width="564" height="32" rx="7" fill="#1E1B4B" stroke="{INDIGO}" stroke-width="1"/>
      <text x="32" y="102" font-size="10" font-weight="700" fill="#C7D2FE">AI Squad Palette Lock: Olive, Ecru, Charcoal &amp; Rust (Cohesive, Non-Identical)</text>
      <rect x="466" y="88" width="104" height="20" rx="5" fill="{INDIGO}"/>
      <text x="518" y="101" text-anchor="middle" font-size="8.5" font-weight="700" fill="#FFFFFF">WhatsApp Invite</text>

      <!-- 4 Friend Cards (2x2) -->
      <!-- Card 1 -->
      <rect x="18" y="124" width="276" height="122" rx="10" fill="#FFFFFF"/>
      <rect x="28" y="134" width="54" height="82" rx="6" fill="#D1FAE5" stroke="{EMERALD}" stroke-width="1"/>
      <circle cx="55" cy="153" r="10" fill="#065F46"/>
      <rect x="42" y="166" width="26" height="24" rx="4" fill="#3F6212"/>
      <rect x="44" y="191" width="22" height="18" rx="3" fill="#1E293B"/>
      <text x="55" y="226" text-anchor="middle" font-size="8" font-weight="700" fill="{EMERALD}">VTON Preview</text>
      <text x="92" y="148" font-size="11" font-weight="800" fill="{NAVY}">Rohan (Host) • Size M / 32</text>
      <text x="92" y="164" font-size="9.5" fill="{SLATE}">Olive Linen Overshirt + Black Chinos</text>
      <text x="92" y="179" font-size="9.5" font-weight="700" fill="{EMERALD}">Rs 2,398  (Budget: &lt;=Rs 2,500)</text>
      <rect x="92" y="190" width="110" height="19" rx="5" fill="{EMERALD_BG}"/>
      <text x="147" y="203" text-anchor="middle" font-size="8.5" font-weight="700" fill="{EMERALD}">12 left at Bandra EBO</text>
      <rect x="92" y="214" width="188" height="22" rx="5" fill="{NAVY}"/>
      <text x="186" y="228" text-anchor="middle" font-size="8.5" font-weight="700" fill="#FFFFFF">Paying Individually (UPI Ready)</text>

      <!-- Card 2 -->
      <rect x="306" y="124" width="276" height="122" rx="10" fill="#FFFFFF"/>
      <rect x="316" y="134" width="54" height="82" rx="6" fill="#E0E7FF" stroke="{INDIGO}" stroke-width="1"/>
      <circle cx="343" cy="153" r="10" fill="#312E81"/>
      <rect x="330" y="166" width="26" height="24" rx="4" fill="#D6D3D1"/>
      <rect x="332" y="191" width="22" height="18" rx="3" fill="#365314"/>
      <text x="343" y="226" text-anchor="middle" font-size="8" font-weight="700" fill="{INDIGO}">VTON Preview</text>
      <text x="380" y="148" font-size="11" font-weight="800" fill="{NAVY}">Kabir • Size L / 34</text>
      <text x="380" y="164" font-size="9.5" fill="{SLATE}">Ecru Cuban Shirt + Olive Cargo</text>
      <text x="380" y="179" font-size="9.5" font-weight="700" fill="{INDIGO}">Rs 2,498  (Budget: &lt;=Rs 2,600)</text>
      <rect x="380" y="190" width="110" height="19" rx="5" fill="{INDIGO_BG}"/>
      <text x="435" y="203" text-anchor="middle" font-size="8.5" font-weight="700" fill="{INDIGO}">8 left at Bandra EBO</text>
      <rect x="380" y="214" width="188" height="22" rx="5" fill="{NAVY}"/>
      <text x="474" y="228" text-anchor="middle" font-size="8.5" font-weight="700" fill="#FFFFFF">Paying Individually (UPI Ready)</text>

      <!-- Card 3 -->
      <rect x="18" y="256" width="276" height="122" rx="10" fill="#FFFFFF"/>
      <rect x="28" y="266" width="54" height="82" rx="6" fill="#FEF3C7" stroke="{AMBER}" stroke-width="1"/>
      <circle cx="55" cy="285" r="10" fill="#78350F"/>
      <rect x="42" y="298" width="26" height="24" rx="4" fill="#9A3412"/>
      <rect x="44" y="323" width="22" height="18" rx="3" fill="#E7E5E4"/>
      <text x="55" y="358" text-anchor="middle" font-size="8" font-weight="700" fill="{AMBER}">VTON Preview</text>
      <text x="92" y="280" font-size="11" font-weight="800" fill="{NAVY}">Arjun • Size XL / 36</text>
      <text x="92" y="296" font-size="9.5" fill="{SLATE}">Rust Textured Polo + Sand Pleated Pant</text>
      <text x="92" y="311" font-size="9.5" font-weight="700" fill="{AMBER}">Rs 2,198  (Budget: &lt;=Rs 2,200)</text>
      <rect x="92" y="322" width="132" height="19" rx="5" fill="{AMBER_BG}"/>
      <text x="158" y="335" text-anchor="middle" font-size="8.5" font-weight="700" fill="{AMBER}">+ Try-2-Fit Backup Size XXL</text>
      <rect x="92" y="346" width="188" height="22" rx="5" fill="{NAVY}"/>
      <text x="186" y="360" text-anchor="middle" font-size="8.5" font-weight="700" fill="#FFFFFF">Paying Individually (UPI Ready)</text>

      <!-- Card 4 -->
      <rect x="306" y="256" width="276" height="122" rx="10" fill="#FFFFFF"/>
      <rect x="316" y="266" width="54" height="82" rx="6" fill="#F1F5F9" stroke="{SLATE}" stroke-width="1"/>
      <circle cx="343" cy="285" r="10" fill="#1E293B"/>
      <rect x="330" y="298" width="26" height="24" rx="4" fill="#1E293B"/>
      <rect x="332" y="323" width="22" height="18" rx="3" fill="#475569"/>
      <text x="343" y="358" text-anchor="middle" font-size="8" font-weight="700" fill="{SLATE}">VTON Preview</text>
      <text x="380" y="280" font-size="11" font-weight="800" fill="{NAVY}">Dev • Size S / 30</text>
      <text x="380" y="296" font-size="9.5" fill="{SLATE}">Charcoal Relaxed Shirt + Grey Trouser</text>
      <text x="380" y="311" font-size="9.5" font-weight="700" fill="{NAVY}">Rs 2,298  (Budget: &lt;=Rs 2,400)</text>
      <rect x="380" y="322" width="132" height="19" rx="5" fill="#F1F5F9"/>
      <text x="446" y="335" text-anchor="middle" font-size="8.5" font-weight="700" fill="{SLATE}">AI Swap: Add Loafers (+Rs 999)</text>
      <rect x="380" y="346" width="188" height="22" rx="5" fill="{INDIGO}"/>
      <text x="474" y="360" text-anchor="middle" font-size="8.5" font-weight="700" fill="#FFFFFF">Paid via Host Consolidated Cart</text>

      <!-- Bottom Action Bar -->
      <rect x="18" y="390" width="564" height="60" rx="10" fill="{NAVY_2}" stroke="{EMERALD}" stroke-width="1.5"/>
      <text x="32" y="414" font-size="10.5" font-weight="800" fill="#FFFFFF">Squad Total: Rs 9,392 (4 Outfits)  •  0% Deep Discounting</text>
      <text x="32" y="433" font-size="9.2" fill="#34D399">Synced 48-Min Delivery to Bandra Drop-Off  |  Split or Host Pay</text>
      <rect x="434" y="403" width="136" height="34" rx="8" fill="{EMERALD}"/>
      <text x="502" y="424" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">Lock &amp; Dispatch →</text>
    </svg>
    """


def svg_ai_stylist_ui_p4() -> str:
    """Page 4: Conversational AI Fashion Stylist + Catalogue-Grounded Complete Outfit UI."""
    return f"""
    <svg viewBox="0 0 600 470" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:{FONT_SANS};">
      {_defs()}
      <rect x="6" y="6" width="588" height="458" rx="16" fill="{NAVY}" stroke="#334155" stroke-width="2"/>
      <!-- Header -->
      <rect x="18" y="18" width="564" height="48" rx="10" fill="{NAVY_2}"/>
      <text x="32" y="39" font-size="12" font-weight="800" fill="#FFFFFF">SNITCH AI STYLIST  •  Catalogue-Grounded Copilot</text>
      <text x="32" y="55" font-size="9.5" fill="#34D399">Hub Locked: Indiranagar 100ft Rd (1.8 km)  •  1,420 Live SKUs  •  p95 Search: 280 ms</text>
      <rect x="462" y="29" width="106" height="26" rx="13" fill="{INDIGO}"/>
      <text x="515" y="46" text-anchor="middle" font-size="9" font-weight="700" fill="#FFFFFF">Visual Search 📷</text>

      <!-- User Prompt Bubble -->
      <rect x="148" y="78" width="434" height="44" rx="10" fill="{INDIGO}"/>
      <text x="164" y="97" font-size="10.5" font-weight="700" fill="#FFFFFF">"I need a complete outfit for a college farewell under Rs 2,500."</text>
      <text x="164" y="113" font-size="8.5" fill="#C7D2FE">Parsed JSON: occasion=farewell | max_budget=2500 | hub=BLR-IND-04 | size_hint=M/32</text>

      <!-- AI Response Card -->
      <rect x="18" y="132" width="564" height="236" rx="12" fill="#FFFFFF"/>
      <text x="32" y="153" font-size="11" font-weight="800" fill="{NAVY}">Curated Look #1: "Midnight Crisp Farewell" — Total Rs 2,498 (In Stock, 44-Min Delivery)</text>
      <rect x="32" y="162" width="536" height="40" rx="7" fill="{EMERALD_BG}"/>
      <text x="42" y="176" font-size="9.2" font-weight="700" fill="#065F46">Why it works for a farewell:</text>
      <text x="42" y="189" font-size="8.6" fill="#064E3B">Breathable black structured linen balances evening formality with relaxed Gen Z drape;</text>
      <text x="42" y="199" font-size="8.6" fill="#064E3B">tapered charcoal pleated trouser photographs cleanly under warm rooftop lighting.</text>

      <!-- 3 Outfit Pieces -->
      <rect x="32" y="208" width="170" height="106" rx="8" fill="{BG_LIGHT}" stroke="#CBD5E1"/>
      <text x="42" y="226" font-size="9" font-weight="800" fill="{INDIGO}">TOP (PRIMARY)</text>
      <text x="42" y="242" font-size="10" font-weight="800" fill="{NAVY}">Black Structured Linen</text>
      <text x="42" y="255" font-size="9" fill="{SLATE}">SKU: SN-LN-402 • Size M</text>
      <text x="42" y="272" font-size="11" font-weight="800" fill="{NAVY}">Rs 1,299</text>
      <text x="42" y="289" font-size="8.5" font-weight="700" fill="{EMERALD}">9 units live at Indiranagar</text>
      <text x="42" y="303" font-size="8" fill="{MUTED}">+ Free Try-2-Fit Size L</text>

      <rect x="215" y="208" width="170" height="106" rx="8" fill="{BG_LIGHT}" stroke="#CBD5E1"/>
      <text x="225" y="226" font-size="9" font-weight="800" fill="{INDIGO}">BOTTOM (MATCHED)</text>
      <text x="225" y="242" font-size="10" font-weight="800" fill="{NAVY}">Charcoal Pleated Pant</text>
      <text x="225" y="255" font-size="9" fill="{SLATE}">SKU: SN-KR-118 • Waist 32</text>
      <text x="225" y="272" font-size="11" font-weight="800" fill="{NAVY}">Rs 1,199</text>
      <text x="225" y="289" font-size="8.5" font-weight="700" fill="{EMERALD}">6 units live at Indiranagar</text>
      <text x="225" y="303" font-size="8" fill="{MUTED}">96% Fit-Vault Waist Match</text>

      <rect x="398" y="208" width="170" height="106" rx="8" fill="{AMBER_BG}" stroke="#F59E0B"/>
      <text x="408" y="226" font-size="9" font-weight="800" fill="{AMBER}">OPTIONAL ADD-ON</text>
      <text x="408" y="242" font-size="10" font-weight="800" fill="{NAVY}">Matte Belt / Loafers</text>
      <text x="408" y="255" font-size="9" fill="{SLATE}">Verified compatible tones</text>
      <text x="408" y="272" font-size="11" font-weight="800" fill="{NAVY}">+Rs 499 / +Rs 1,199</text>
      <text x="408" y="289" font-size="8.5" font-weight="700" fill="#92400E">Toggle keeps look &lt;=Rs 2.5k</text>
      <text x="408" y="303" font-size="8" fill="#78350F">Zero out-of-stock risk</text>

      <!-- Action Buttons inside Card -->
      <rect x="32" y="324" width="165" height="32" rx="7" fill="{INDIGO}"/>
      <text x="114" y="344" text-anchor="middle" font-size="9.5" font-weight="800" fill="#FFFFFF">Try Outfit On My Photo →</text>
      <rect x="208" y="324" width="165" height="32" rx="7" fill="{EMERALD}"/>
      <text x="290" y="344" text-anchor="middle" font-size="9.5" font-weight="800" fill="#FFFFFF">Add Complete Look (Rs 2,498)</text>
      <rect x="384" y="324" width="184" height="32" rx="7" fill="{NAVY}"/>
      <text x="476" y="344" text-anchor="middle" font-size="9.5" font-weight="800" fill="#FFFFFF">Send to Squad Room</text>

      <!-- Conversational Refinement Chips -->
      <text x="18" y="392" font-size="9.5" font-weight="700" fill="#CBD5E1">CONVERSATIONAL REFINEMENT (1-TAP OR VOICE/TEXT):</text>
      <rect x="18" y="402" width="176" height="28" rx="14" fill="{NAVY_2}" stroke="#475569"/>
      <text x="106" y="420" text-anchor="middle" font-size="9" fill="#E2E8F0">"Swap shirt to Olive or Ivory"</text>
      <rect x="202" y="402" width="188" height="28" rx="14" fill="{NAVY_2}" stroke="#475569"/>
      <text x="296" y="420" text-anchor="middle" font-size="9" fill="#E2E8F0">"Match my white Nike sneakers"</text>
      <rect x="398" y="402" width="184" height="28" rx="14" fill="{NAVY_2}" stroke="#475569"/>
      <text x="490" y="420" text-anchor="middle" font-size="9" fill="#E2E8F0">"Show semi-formal blazer look"</text>
      <text x="18" y="450" font-size="8.5" fill="#94A3B8">Strict Grounding Rule: Every SKU, price &amp; stock count is validated against live OMS + Qdrant payload index (0% hallucination).</text>
    </svg>
    """


def svg_vton_mirror_ui_p5() -> str:
    """Page 5: Lenskart-Inspired AI Virtual Try-On ('Snitch Mirror') UI + Fit Guardrail."""
    return f"""
    <svg viewBox="0 0 600 415" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:{FONT_SANS};">
      {_defs()}
      <rect x="6" y="6" width="588" height="403" rx="16" fill="{NAVY}" stroke="#334155" stroke-width="2"/>
      <rect x="18" y="18" width="564" height="44" rx="10" fill="{NAVY_2}"/>
      <text x="32" y="38" font-size="11.5" font-weight="800" fill="#FFFFFF">SNITCH MIRROR  |  AI Virtual Outfit Preview (Lenskart-Inspired)</text>
      <text x="32" y="53" font-size="9" fill="#94A3B8">Upload 1 full-length photo  •  Swap tops, bottoms, jackets &amp; compare looks in ~6-10s</text>

      <!-- Left: User Photo vs AI Preview Comparison -->
      <rect x="18" y="72" width="170" height="248" rx="10" fill="#1E293B" stroke="#475569"/>
      <text x="103" y="92" text-anchor="middle" font-size="9.5" font-weight="700" fill="#CBD5E1">LOOK A: Linen + Cargo</text>
      <!-- Stylized figure -->
      <circle cx="103" cy="124" r="16" fill="#E2E8F0"/>
      <rect x="75" y="144" width="56" height="58" rx="8" fill="#1E293B" stroke="#94A3B8" stroke-width="1.5"/>
      <rect x="81" y="204" width="44" height="72" rx="6" fill="#3F6212"/>
      <text x="103" y="294" text-anchor="middle" font-size="8.5" font-weight="700" fill="#34D399">Black Linen + Olive Cargo</text>
      <text x="103" y="309" text-anchor="middle" font-size="8" fill="#94A3B8">Rs 2,498 • 44 mins</text>

      <rect x="198" y="72" width="170" height="248" rx="10" fill="#1E293B" stroke="{INDIGO}" stroke-width="2"/>
      <text x="283" y="92" text-anchor="middle" font-size="9.5" font-weight="700" fill="#C7D2FE">LOOK B: Overshirt + Korean</text>
      <circle cx="283" cy="124" r="16" fill="#E2E8F0"/>
      <rect x="255" y="144" width="56" height="58" rx="8" fill="#D6D3D1"/>
      <rect x="261" y="204" width="44" height="72" rx="6" fill="#334155"/>
      <text x="283" y="294" text-anchor="middle" font-size="8.5" font-weight="700" fill="#A5B4FC">Ecru Overshirt + Pleated Pant</text>
      <text x="283" y="309" text-anchor="middle" font-size="8" fill="#C7D2FE">Rs 2,598 • Selected Look</text>

      <!-- Right: Controls & Switcher -->
      <rect x="378" y="72" width="204" height="248" rx="10" fill="#FFFFFF"/>
      <text x="390" y="92" font-size="10.5" font-weight="800" fill="{NAVY}">Garment Layer Switcher</text>
      <rect x="390" y="102" width="180" height="34" rx="6" fill="{INDIGO_BG}" stroke="{INDIGO}"/>
      <text x="398" y="117" font-size="8.5" font-weight="800" fill="{INDIGO}">TOP / JACKET</text>
      <text x="398" y="130" font-size="9" fill="{NAVY}">Ecru Linen Overshirt (Rs 1,399)</text>

      <rect x="390" y="143" width="180" height="34" rx="6" fill="{BG_LIGHT}" stroke="#CBD5E1"/>
      <text x="398" y="158" font-size="8.5" font-weight="800" fill="{SLATE}">BOTTOM</text>
      <text x="398" y="171" font-size="9" fill="{NAVY}">Charcoal Pleated Pant (Rs 1,199)</text>

      <rect x="390" y="184" width="180" height="34" rx="6" fill="{BG_LIGHT}" stroke="#CBD5E1"/>
      <text x="398" y="199" font-size="8.5" font-weight="800" fill="{SLATE}">FIT &amp; SIZE CONFIDENCE</text>
      <text x="398" y="212" font-size="9" font-weight="700" fill="{EMERALD}">Fit-Vault Rec: Size L + Free M</text>

      <rect x="390" y="230" width="180" height="36" rx="7" fill="{EMERALD}"/>
      <text x="480" y="252" text-anchor="middle" font-size="9.5" font-weight="800" fill="#FFFFFF">Checkout w/ Try-2-Fit →</text>

      <rect x="390" y="274" width="180" height="34" rx="7" fill="{NAVY}"/>
      <text x="480" y="295" text-anchor="middle" font-size="9" font-weight="700" fill="#FFFFFF">Share Look to Squad Poll</text>

      <!-- Mandatory Honest Disclaimer Banner -->
      <rect x="18" y="330" width="564" height="68" rx="9" fill="{AMBER_BG}" stroke="{AMBER}" stroke-width="1.5"/>
      <text x="30" y="349" font-size="9.5" font-weight="800" fill="#92400E">ARCHITECTURAL GUARDRAIL: VISUAL SIMULATION != PHYSICAL SIZE PREDICTION</text>
      <text x="30" y="365" font-size="8.8" fill="#78350F">• VTON renders color harmony, silhouette &amp; drape on your photo only — never claims body measurements or guaranteed fit.</text>
      <text x="30" y="380" font-size="8.8" fill="#78350F">• Physical fit certainty comes from 1P Fit-Vault history + garment spec tables + Try-2-Fit backup size at doorstep.</text>
    </svg>
    """


def svg_system_architecture_p6() -> str:
    """Page 6: Draw.io / Lucidchart-grade Multi-Layer End-to-End System Architecture (13 components)."""
    return f"""
    <svg viewBox="0 0 1340 530" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:{FONT_SANS};">
      {_defs()}
      <!-- Background & Outer Frame -->
      <rect x="2" y="2" width="1336" height="526" rx="12" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>

      <!-- LAYER BANDS -->
      <!-- Layer 1: Client & Edge (x=14..210) -->
      <rect x="14" y="14" width="215" height="502" rx="10" fill="#FFFFFF" stroke="#94A3B8" stroke-dasharray="5,3"/>
      <text x="26" y="34" font-size="10" font-weight="800" fill="{NAVY}">LAYER 1: CLIENT &amp; EDGE</text>

      <!-- Layer 2: Gateway, Auth & Session (x=242..470) -->
      <rect x="242" y="14" width="236" height="502" rx="10" fill="#FFFFFF" stroke="#94A3B8" stroke-dasharray="5,3"/>
      <text x="254" y="34" font-size="10" font-weight="800" fill="{NAVY}">LAYER 2: GATEWAY, AUTH &amp; GROUP</text>

      <!-- Layer 3: AI Orchestration & Search (x=491..880) -->
      <rect x="491" y="14" width="388" height="502" rx="10" fill="#EEF2FF" stroke="{INDIGO}" stroke-dasharray="5,3"/>
      <text x="503" y="34" font-size="10" font-weight="800" fill="{INDIGO}">LAYER 3: AI ORCHESTRATION, VECTOR &amp; VTON</text>

      <!-- Layer 4: Commerce, Inventory, Fulfilment & Analytics (x=892..1326) -->
      <rect x="892" y="14" width="434" height="502" rx="10" fill="#ECFDF5" stroke="{EMERALD}" stroke-dasharray="5,3"/>
      <text x="904" y="34" font-size="10" font-weight="800" fill="#065F46">LAYER 4: INVENTORY, CHECKOUT, 60M OPS &amp; BI</text>

      <!-- COMPONENT 1: Frontend & Mobile App -->
      <rect x="26" y="54" width="190" height="172" rx="8" fill="{NAVY}" stroke="{NAVY}"/>
      <text x="36" y="74" font-size="10.5" font-weight="800" fill="#FFFFFF">1. Frontend &amp; Mobile App</text>
      <text x="36" y="90" font-size="9" fill="#94A3B8">React Native (iOS/Android) + Next.js</text>
      <rect x="36" y="102" width="170" height="22" rx="4" fill="#1E293B"/>
      <text x="44" y="117" font-size="8.8" fill="#E2E8F0">• AI Stylist Chat + Visual Upload</text>
      <rect x="36" y="128" width="170" height="22" rx="4" fill="#1E293B"/>
      <text x="44" y="143" font-size="8.8" fill="#E2E8F0">• Squad Room Live Voting UI</text>
      <rect x="36" y="154" width="170" height="22" rx="4" fill="#1E293B"/>
      <text x="44" y="169" font-size="8.8" fill="#E2E8F0">• Snitch Mirror VTON Viewer</text>
      <rect x="36" y="180" width="170" height="22" rx="4" fill="#1E293B"/>
      <text x="44" y="195" font-size="8.8" fill="#34D399">• Live ≤4km Hub ETA &amp; Try-2-Fit</text>

      <!-- External Entry: Q-Comm QR Bridge -->
      <rect x="26" y="256" width="190" height="82" rx="8" fill="{AMBER_BG}" stroke="{AMBER}" stroke-width="1.5"/>
      <text x="36" y="276" font-size="10" font-weight="800" fill="#92400E">Q-Comm QR Style Pass</text>
      <text x="36" y="292" font-size="8.8" fill="#78350F">Deep-link from Blinkit/Zepto pack</text>
      <text x="36" y="306" font-size="8.8" fill="#78350F">→ Launches 1P Onboarding &amp;</text>
      <text x="36" y="320" font-size="8.8" fill="#78350F">14-Day Early Drop Club</text>

      <!-- CDN / WAF -->
      <rect x="26" y="368" width="190" height="72" rx="8" fill="#FFFFFF" stroke="{SLATE}" stroke-width="1.3"/>
      <text x="36" y="388" font-size="10" font-weight="800" fill="{NAVY}">Cloudflare CDN + WAF</text>
      <text x="36" y="404" font-size="8.8" fill="{SLATE}">TLS 1.3, DDoS shield, signed</text>
      <text x="36" y="418" font-size="8.8" fill="{SLATE}">ephemeral S3/GCS URLs for VTON</text>
      <text x="36" y="432" font-size="8.8" fill="{SLATE}">WebSocket edge termination</text>

      <!-- COMPONENT 2: API Gateway -->
      <rect x="256" y="54" width="208" height="92" rx="8" fill="{CYAN_BG}" stroke="{CYAN}" stroke-width="1.5"/>
      <text x="268" y="74" font-size="10.5" font-weight="800" fill="#075985">2. API Gateway (Kong)</text>
      <text x="268" y="90" font-size="8.8" fill="#0C4A6E">• REST / gRPC / WebSocket routing</text>
      <text x="268" y="104" font-size="8.8" fill="#0C4A6E">• Rate-limit (VTON quota guard)</text>
      <text x="268" y="118" font-size="8.8" fill="#0C4A6E">• Geo-polygon header injection</text>
      <text x="268" y="132" font-size="8.8" fill="#0C4A6E">• JWT validation &amp; circuit breaker</text>

      <!-- COMPONENT 3: Auth & User Profiles -->
      <rect x="256" y="168" width="208" height="122" rx="8" fill="#FFFFFF" stroke="{NAVY}" stroke-width="1.3"/>
      <text x="268" y="188" font-size="10.5" font-weight="800" fill="{NAVY}">3. Auth, Fit Vault &amp; Privacy</text>
      <text x="268" y="204" font-size="8.8" fill="{SLATE}">• Phone OTP + OAuth2 + JWT</text>
      <text x="268" y="218" font-size="8.8" fill="{SLATE}">• 1P Fit-Vault DNA (kept/returned</text>
      <text x="268" y="230" font-size="8.8" fill="{SLATE}">  size curve per fabric &amp; silhouette)</text>
      <text x="268" y="246" font-size="8.8" font-weight="700" fill="{ROSE}">• DPDP Consent Ledger (Nov 2025):</text>
      <text x="268" y="259" font-size="8.5" fill="{SLATE}">  Explicit photo opt-in, 24h TTL purge</text>
      <text x="268" y="272" font-size="8.5" fill="{SLATE}">  &amp; 1-tap erase API</text>

      <!-- COMPONENT 10: Group Session Management -->
      <rect x="256" y="314" width="208" height="126" rx="8" fill="{INDIGO_BG}" stroke="{INDIGO}" stroke-width="1.5"/>
      <text x="268" y="334" font-size="10.5" font-weight="800" fill="#3730A3">10. Group Session Service</text>
      <text x="268" y="350" font-size="8.8" fill="#312E81">• Squad Room state (Redis Pub/Sub)</text>
      <text x="268" y="364" font-size="8.8" fill="#312E81">• Shareable invite tokens (TTL 24h)</text>
      <text x="268" y="378" font-size="8.8" fill="#312E81">• Per-member size/budget/vibe state</text>
      <text x="268" y="392" font-size="8.8" fill="#312E81">• Live voting &amp; lookbook sync</text>
      <text x="268" y="406" font-size="8.8" fill="#312E81">• Split vs Consolidated cart lock</text>
      <text x="268" y="424" font-size="8.5" font-weight="700" fill="{INDIGO}">WebSockets &lt;50ms broadcast</text>

      <!-- COMPONENT 4: LLM Orchestration Layer -->
      <rect x="505" y="54" width="180" height="132" rx="8" fill="#FFFFFF" stroke="{INDIGO}" stroke-width="1.6"/>
      <text x="515" y="74" font-size="10.5" font-weight="800" fill="{INDIGO}">4. LLM Orchestration</text>
      <text x="515" y="90" font-size="8.8" fill="{NAVY}">• Redis Semantic Cache (&lt;20ms)</text>
      <text x="515" y="104" font-size="8.8" fill="{NAVY}">• SetFit Intent Router (&lt;25ms)</text>
      <text x="515" y="118" font-size="8.8" fill="{NAVY}">• Gemini Flash JSON Extractor</text>
      <text x="515" y="132" font-size="8.8" fill="{NAVY}">• Group Palette Constraint Solver</text>
      <text x="515" y="146" font-size="8.8" fill="{NAVY}">• Strict OMS ID &amp; Price Guardrail</text>
      <text x="515" y="164" font-size="8.5" font-weight="700" fill="{ROSE}">Fallback: &gt;180ms → BM25 Rules</text>

      <!-- COMPONENT 5: Vector DB & Semantic Search -->
      <rect x="700" y="54" width="166" height="132" rx="8" fill="#FFFFFF" stroke="{INDIGO}" stroke-width="1.6"/>
      <text x="710" y="74" font-size="10.5" font-weight="800" fill="{INDIGO}">5. Vector DB (Qdrant)</text>
      <text x="710" y="90" font-size="8.8" fill="{NAVY}">• 1024-d Domain Text HNSW</text>
      <text x="710" y="104" font-size="8.8" fill="{NAVY}">• 512-d Fashion-CLIP Visual</text>
      <text x="710" y="118" font-size="8.8" fill="{NAVY}">• SPLADE / BM25 Sparse Index</text>
      <text x="710" y="132" font-size="8.8" fill="{NAVY}">• RRF Hybrid Fusion (&lt;35ms)</text>
      <text x="710" y="148" font-size="8.5" font-weight="700" fill="{EMERALD}">Pre-Filter: hub≤4km &amp; qty≥2</text>
      <text x="710" y="164" font-size="8.5" fill="{SLATE}">Zero out-of-stock surfacing</text>

      <!-- COMPONENT 6: Product Catalogue -->
      <rect x="505" y="210" width="180" height="114" rx="8" fill="#FFFFFF" stroke="{SLATE}" stroke-width="1.3"/>
      <text x="515" y="230" font-size="10.5" font-weight="800" fill="{NAVY}">6. Product Catalogue</text>
      <text x="515" y="246" font-size="8.8" fill="{SLATE}">• PostgreSQL Master Catalog</text>
      <text x="515" y="260" font-size="8.8" fill="{SLATE}">• 200+ Monthly Drops Pipeline</text>
      <text x="515" y="274" font-size="8.8" fill="{SLATE}">• VLM Auto-Tagging (GSM, collar,</text>
      <text x="515" y="286" font-size="8.8" fill="{SLATE}">  fit curve, occasion, drape)</text>
      <text x="515" y="302" font-size="8.5" font-weight="700" fill="{CYAN}">14-Day Drop Club Flag (Thu 6PM)</text>

      <!-- COMPONENT 7: Recommendation Engine -->
      <rect x="700" y="210" width="166" height="114" rx="8" fill="#FFFFFF" stroke="{INDIGO}" stroke-width="1.5"/>
      <text x="710" y="230" font-size="10.5" font-weight="800" fill="{INDIGO}">7. Recommendation Engine</text>
      <text x="710" y="246" font-size="8.8" fill="{NAVY}">• Cross-Encoder Reranker (&lt;45ms)</text>
      <text x="710" y="260" font-size="8.8" fill="{NAVY}">• Outfit Compatibility Graph</text>
      <text x="710" y="274" font-size="8.8" fill="{NAVY}">  (Shirt ↔ Trouser ↔ Shoe)</text>
      <text x="710" y="288" font-size="8.8" fill="{NAVY}">• P(Keep) by Size via Fit Vault</text>
      <text x="710" y="304" font-size="8.5" font-weight="700" fill="{EMERALD}">Squad Harmony Scoring</text>

      <!-- COMPONENT 9: Virtual Try-On Service -->
      <rect x="505" y="346" width="361" height="114" rx="8" fill="{NAVY}" stroke="{AMBER}" stroke-width="1.6"/>
      <text x="517" y="367" font-size="10.2" font-weight="800" fill="#FBBF24">9. AI Virtual Try-On Service ("Snitch Mirror")</text>
      <text x="517" y="384" font-size="8.3" fill="#E2E8F0">• Commercial VTON API (Vertex AI / FASHN AI in private VPC)</text>
      <text x="517" y="399" font-size="8.3" fill="#E2E8F0">• Async Queue + Webhook Push (5–12s render, ~Rs 5.10/img)</text>
      <text x="517" y="414" font-size="8.3" fill="#E2E8F0">• Pose/lighting gate + C2PA watermark + NSFW/minor filter</text>
      <text x="517" y="431" font-size="8.2" font-weight="700" fill="#FDE68A">Guardrail: Visual Look Preview Only (Never predicts physical fit)</text>

      <!-- COMPONENT 8: Inventory Management -->
      <rect x="906" y="54" width="200" height="134" rx="8" fill="#FFFFFF" stroke="{EMERALD}" stroke-width="1.6"/>
      <text x="916" y="74" font-size="10.5" font-weight="800" fill="#065F46">8. Inventory Management</text>
      <text x="916" y="90" font-size="8.8" fill="{NAVY}">• Unicommerce / Increff OMS</text>
      <text x="916" y="104" font-size="8.8" fill="{NAVY}">• Kafka &lt;60s CDC POS-ERP Sync</text>
      <text x="916" y="118" font-size="8.8" fill="{NAVY}">• Reserve-1 Safety Rule (hide</text>
      <text x="916" y="130" font-size="8.8" fill="{NAVY}">  SKU online if EBO qty ≤ 1)</text>
      <text x="916" y="146" font-size="8.8" fill="{NAVY}">• Soft 8-min Cart Stock Lock</text>
      <text x="916" y="164" font-size="8.5" font-weight="700" fill="{EMERALD}">8 AM DC Milk-Run Replenishment</text>

      <!-- COMPONENT 11: Payment & Checkout -->
      <rect x="1120" y="54" width="194" height="134" rx="8" fill="#FFFFFF" stroke="{EMERALD}" stroke-width="1.6"/>
      <text x="1130" y="74" font-size="10.5" font-weight="800" fill="#065F46">11. Payment &amp; Checkout</text>
      <text x="1130" y="90" font-size="8.8" fill="{NAVY}">• Razorpay / Cashfree Gateway</text>
      <text x="1130" y="104" font-size="8.8" fill="{NAVY}">• UPI Pre-Auth Mandate Hold</text>
      <text x="1130" y="118" font-size="8.8" fill="{NAVY}">  (Try-2-Fit settles kept items)</text>
      <text x="1130" y="132" font-size="8.8" fill="{NAVY}">• Squad Split-Pay Ledger</text>
      <text x="1130" y="146" font-size="8.8" fill="{NAVY}">• Sub-Rs 1,499 Rs 49 fee logic</text>
      <text x="1130" y="164" font-size="8.5" font-weight="700" fill="{SLATE}">NPCI / PCI-DSS Compliant</text>

      <!-- COMPONENT 12: Snitch Now Fulfilment & Delivery -->
      <rect x="906" y="212" width="408" height="128" rx="8" fill="#FFFFFF" stroke="{EMERALD}" stroke-width="1.6"/>
      <text x="918" y="232" font-size="10.2" font-weight="800" fill="#065F46">12. Snitch Now 60-Min Fulfilment &amp; Delivery Network</text>
      <text x="918" y="249" font-size="8.4" fill="{NAVY}">• 40 Flagship EBOs + 6 Micro-Pods (BLR, MUM, DEL-NCR | ≤4 km)</text>
      <text x="918" y="264" font-size="8.4" fill="{NAVY}">• Store Picker (+Rs 25 SLA) → RFID → Steam → Zip Pouch (6–8 min)</text>
      <text x="918" y="279" font-size="8.4" fill="{NAVY}">• Multi-3PL Auto-Bid (Shadowfax / Porter / Borzo) + Peak Retainers</text>
      <text x="918" y="294" font-size="8.4" fill="{NAVY}">• 7-Min Door Trial (or 60m Swap) → RFID UPI Capture → &lt;120m Restock</text>
      <text x="918" y="314" font-size="8.2" font-weight="700" fill="{CYAN}">Monsoon Rain-Shield: Shrinks 4 km → 2.5 km when live ETA &gt; 48 mins</text>

      <!-- COMPONENT 13: Analytics & Feedback Loops -->
      <rect x="906" y="362" width="408" height="98" rx="8" fill="{NAVY}" stroke="{CYAN}" stroke-width="1.5"/>
      <text x="918" y="382" font-size="10.5" font-weight="800" fill="#38BDF8">13. Analytics, Telemetry &amp; Closed-Loop Learning</text>
      <text x="918" y="399" font-size="8.8" fill="#E2E8F0">• BigQuery + Amplitude + Prometheus/Grafana (SLA, p95 latency, CM2 &amp; QR Bridge funnel)</text>
      <text x="918" y="414" font-size="8.8" fill="#E2E8F0">• Doorstep Keep/Reject RFID events → Feed 1P Fit Vault + Nightly EBO Size-Depth Forecast</text>
      <text x="918" y="429" font-size="8.8" fill="#E2E8F0">• Offline NDCG@10, Hallucination Eval &amp; VTON Quality Drift Monitoring</text>
      <text x="918" y="446" font-size="8.5" font-weight="700" fill="#34D399">Feedback Loop: Updates User Profiles (3) &amp; Recommendation Reranker (7)</text>

      <!-- ARROWS / DATA FLOWS (Routed strictly through gutters) -->
      <!-- App -> API Gateway -->
      <line x1="216" y1="100" x2="254" y2="100" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow-dark)"/>
      <!-- QR -> App -->
      <line x1="121" y1="256" x2="121" y2="228" stroke="{AMBER}" stroke-width="1.8" marker-end="url(#arrow-amber)"/>
      <!-- App <-> Group Session via gutter x=235 -->
      <path d="M 216 196 L 235 196 L 235 376 L 254 376" fill="none" stroke="{INDIGO}" stroke-width="1.8" marker-end="url(#arrow-indigo)"/>
      <!-- Gateway -> Auth -->
      <line x1="360" y1="146" x2="360" y2="166" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow-dark)"/>
      <!-- Gateway -> LLM Orchestrator -->
      <line x1="464" y1="100" x2="503" y2="100" stroke="{INDIGO}" stroke-width="2" marker-end="url(#arrow-indigo)"/>
      <!-- Group Session -> LLM Orchestrator via gutter x=482 -->
      <path d="M 464 345 L 482 345 L 482 145 L 503 145" fill="none" stroke="{INDIGO}" stroke-width="1.8" marker-end="url(#arrow-indigo)"/>
      <!-- LLM <-> Vector DB -->
      <line x1="685" y1="115" x2="698" y2="115" stroke="{INDIGO}" stroke-width="1.8" marker-end="url(#arrow-indigo)"/>
      <!-- Catalogue -> Vector DB (Ingestion) -->
      <path d="M 685 250 L 693 250 L 693 155 L 698 155" fill="none" stroke="#334155" stroke-width="1.5" marker-end="url(#arrow-dark)"/>
      <!-- Vector DB -> Reranker -->
      <line x1="783" y1="186" x2="783" y2="208" stroke="{INDIGO}" stroke-width="1.8" marker-end="url(#arrow-indigo)"/>
      <!-- LLM -> VTON -->
      <line x1="595" y1="186" x2="595" y2="208" stroke="{AMBER}" stroke-width="1.5"/>
      <path d="M 498 168 L 498 400 L 503 400" fill="none" stroke="{AMBER}" stroke-width="1.7" marker-end="url(#arrow-amber)"/>
      <!-- Inventory -> Vector DB (Kafka <60s sync) -->
      <path d="M 906 96 L 868 96" fill="none" stroke="{EMERALD}" stroke-width="2" marker-end="url(#arrow-emerald)"/>
      <text x="887" y="88" text-anchor="middle" font-size="7.8" font-weight="800" fill="{EMERALD}">&lt;60s</text>
      <!-- Reranker -> Inventory/Checkout via gutter x=884 -->
      <path d="M 866 265 L 884 265 L 884 125 L 904 125" fill="none" stroke="{EMERALD}" stroke-width="1.8" marker-end="url(#arrow-emerald)"/>
      <!-- Inventory -> Payment -->
      <line x1="1106" y1="120" x2="1118" y2="120" stroke="{EMERALD}" stroke-width="1.8" marker-end="url(#arrow-emerald)"/>
      <!-- Payment -> Fulfilment -->
      <line x1="1217" y1="188" x2="1217" y2="210" stroke="{EMERALD}" stroke-width="1.8" marker-end="url(#arrow-emerald)"/>
      <!-- Inventory -> Fulfilment -->
      <line x1="1006" y1="188" x2="1006" y2="210" stroke="{EMERALD}" stroke-width="1.8" marker-end="url(#arrow-emerald)"/>
      <!-- Fulfilment -> Analytics -->
      <line x1="1110" y1="340" x2="1110" y2="360" stroke="{CYAN}" stroke-width="1.8" marker-end="url(#arrow-dark)"/>
      <!-- Analytics feedback cleanly along bottom gutter y=482 and up gutter x=235/x=884 -->
      <path d="M 906 482 L 248 482 L 248 228 L 254 228" fill="none" stroke="{CYAN}" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#arrow-dark)"/>
      <path d="M 906 435 L 884 435 L 884 295 L 868 295" fill="none" stroke="{CYAN}" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#arrow-dark)"/>
      <text x="580" y="497" text-anchor="middle" font-size="8.5" font-weight="700" fill="{CYAN}">Closed-Loop Keep/Reject Telemetry Updates 1P Fit Vault (3) &amp; Recommendation Reranker (7)</text>
    </svg>
    """


def svg_ai_workflows_p7() -> str:
    """Page 7: Two detailed technical workflows: (A) Individual AI Stylist + VTON Pipeline, (B) Group Shopping Squad Workflow."""
    return f"""
    <svg viewBox="0 0 1340 565" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:{FONT_SANS};">
      {_defs()}
      <!-- TOP PANEL: AI STYLING & VTON PIPELINE -->
      <rect x="2" y="2" width="1336" height="274" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
      <text x="18" y="24" font-size="11.5" font-weight="800" fill="{NAVY}">WORKFLOW A: AI STYLIST, VECTOR RETRIEVAL &amp; VIRTUAL TRY-ON PROCESSING PIPELINE (p95 SEARCH &lt; 320 ms)</text>

      <!-- Row 1 boxes (y=42, h=72) -->
      <!-- 1. User Query/Photo -->
      <rect x="16" y="44" width="118" height="76" rx="7" fill="{NAVY}"/>
      <text x="75" y="63" text-anchor="middle" font-size="9.5" font-weight="800" fill="#FFFFFF">1. Query / Photo</text>
      <text x="75" y="78" text-anchor="middle" font-size="8.3" fill="#CBD5E1">Text prompt or IG</text>
      <text x="75" y="91" text-anchor="middle" font-size="8.3" fill="#CBD5E1">screenshot + Geo</text>
      <text x="75" y="104" text-anchor="middle" font-size="8.3" fill="#34D399">+ Fit Vault ID</text>

      <!-- 2. Intent Extraction -->
      <rect x="152" y="44" width="132" height="76" rx="7" fill="{INDIGO_BG}" stroke="{INDIGO}" stroke-width="1.3"/>
      <text x="218" y="63" text-anchor="middle" font-size="9.5" font-weight="800" fill="#3730A3">2. Intent Extraction</text>
      <text x="218" y="78" text-anchor="middle" font-size="8.3" fill="#312E81">Redis Cache (&lt;20ms)</text>
      <text x="218" y="91" text-anchor="middle" font-size="8.3" fill="#312E81">SetFit Router (&lt;25ms)</text>
      <text x="218" y="104" text-anchor="middle" font-size="8.3" fill="#312E81">Occasion/Budget/Size</text>

      <!-- 3. LLM Orchestration -->
      <rect x="302" y="44" width="136" height="76" rx="7" fill="{INDIGO_BG}" stroke="{INDIGO}" stroke-width="1.3"/>
      <text x="370" y="63" text-anchor="middle" font-size="9.5" font-weight="800" fill="#3730A3">3. LLM Orchestrator</text>
      <text x="370" y="78" text-anchor="middle" font-size="8.3" fill="#312E81">Gemini Flash (&lt;90ms)</text>
      <text x="370" y="91" text-anchor="middle" font-size="8.3" fill="#312E81">JSON Schema + HyDE</text>
      <text x="370" y="104" text-anchor="middle" font-size="8.3" fill="#312E81">CLIP Image Embed</text>

      <!-- 4. Catalogue Retrieval -->
      <rect x="456" y="44" width="146" height="76" rx="7" fill="{CYAN_BG}" stroke="{CYAN}" stroke-width="1.3"/>
      <text x="529" y="63" text-anchor="middle" font-size="9.5" font-weight="800" fill="#075985">4. Catalogue Retrieval</text>
      <text x="529" y="78" text-anchor="middle" font-size="8.3" fill="#0C4A6E">Qdrant Hybrid Search</text>
      <text x="529" y="91" text-anchor="middle" font-size="8.3" fill="#0C4A6E">1024d Text + 512d CLIP</text>
      <text x="529" y="104" text-anchor="middle" font-size="8.3" fill="#0C4A6E">+ SPLADE + RRF (&lt;35ms)</text>

      <!-- 5. Inventory Filtering -->
      <rect x="620" y="44" width="146" height="76" rx="7" fill="{EMERALD_BG}" stroke="{EMERALD}" stroke-width="1.5"/>
      <text x="693" y="63" text-anchor="middle" font-size="9.5" font-weight="800" fill="#065F46">5. Inventory Filter</text>
      <text x="693" y="78" text-anchor="middle" font-size="8.3" fill="#064E3B">hub_id IN (&lt;=4 km)</text>
      <text x="693" y="91" text-anchor="middle" font-size="8.3" fill="#064E3B">AND stock_qty &gt;= 2</text>
      <text x="693" y="104" text-anchor="middle" font-size="8.3" fill="#064E3B">(&lt;60s CDC + Reserve-1)</text>

      <!-- 6. Recommendation Engine -->
      <rect x="784" y="44" width="146" height="76" rx="7" fill="{INDIGO_BG}" stroke="{INDIGO}" stroke-width="1.3"/>
      <text x="857" y="63" text-anchor="middle" font-size="9.5" font-weight="800" fill="#3730A3">6. Rec. &amp; Reranker</text>
      <text x="857" y="78" text-anchor="middle" font-size="8.3" fill="#312E81">Cross-Encoder (&lt;45ms)</text>
      <text x="857" y="91" text-anchor="middle" font-size="8.3" fill="#312E81">P(Keep) Fit-Vault Score</text>
      <text x="857" y="104" text-anchor="middle" font-size="8.3" fill="#312E81">Drop-First Boost</text>

      <!-- 7. Outfit Generation -->
      <rect x="948" y="44" width="142" height="76" rx="7" fill="#FFFFFF" stroke="{NAVY}" stroke-width="1.5"/>
      <text x="1019" y="63" text-anchor="middle" font-size="9.5" font-weight="800" fill="{NAVY}">7. Outfit Assembly</text>
      <text x="1019" y="78" text-anchor="middle" font-size="8.3" fill="{SLATE}">Top + Bottom + Add-on</text>
      <text x="1019" y="91" text-anchor="middle" font-size="8.3" fill="{SLATE}">Budget Check &lt;= Cap</text>
      <text x="1019" y="104" text-anchor="middle" font-size="8.3" fill="{EMERALD}">OMS Price/ID Verified</text>

      <!-- Decision Diamond: Try-On? -->
      <polygon points="1165,44 1222,82 1165,120 1108,82" fill="{AMBER_BG}" stroke="{AMBER}" stroke-width="1.5"/>
      <text x="1165" y="79" text-anchor="middle" font-size="8.5" font-weight="800" fill="#92400E">Try-On</text>
      <text x="1165" y="91" text-anchor="middle" font-size="8.5" font-weight="800" fill="#92400E">Photo?</text>

      <!-- Row 2 inside Panel A: Fallback + VTON + Selection + Checkout -->
      <!-- Fallback Box -->
      <rect x="136" y="156" width="320" height="44" rx="7" fill="{ROSE_BG}" stroke="{ROSE}" stroke-width="1.2"/>
      <text x="296" y="174" text-anchor="middle" font-size="8.8" font-weight="800" fill="{ROSE}">Latency / Timeout Guardrail (&gt;180ms LLM timeout)</text>
      <text x="296" y="189" text-anchor="middle" font-size="8.1" fill="#881337">Auto-degrades to BM25 lexical search + Fit-Twin rules (zero downtime)</text>

      <!-- 8. Virtual Try-On -->
      <rect x="650" y="152" width="236" height="86" rx="8" fill="{NAVY}" stroke="{AMBER}" stroke-width="1.5"/>
      <text x="768" y="171" text-anchor="middle" font-size="9.5" font-weight="800" fill="#FBBF24">8. AI Virtual Try-On (5–12s Async)</text>
      <text x="768" y="186" text-anchor="middle" font-size="8.3" fill="#E2E8F0">DPDP Consent Check → Pose Gate</text>
      <text x="768" y="199" text-anchor="middle" font-size="8.3" fill="#E2E8F0">Vertex AI / FASHN Commercial API</text>
      <text x="768" y="212" text-anchor="middle" font-size="8.3" fill="#FDE68A">Visual Simulation Only (C2PA tagged)</text>
      <text x="768" y="226" text-anchor="middle" font-size="8" fill="#94A3B8">24h auto-purge / 1-tap delete</text>

      <!-- 9. User Selection & Refine -->
      <rect x="914" y="152" width="186" height="86" rx="8" fill="{BG_LIGHT}" stroke="{SLATE}" stroke-width="1.4"/>
      <text x="1007" y="171" text-anchor="middle" font-size="9.5" font-weight="800" fill="{NAVY}">9. User Selection</text>
      <text x="1007" y="186" text-anchor="middle" font-size="8.3" fill="{SLATE}">Compare A vs B looks</text>
      <text x="1007" y="199" text-anchor="middle" font-size="8.3" fill="{SLATE}">Conversational swap or</text>
      <text x="1007" y="212" text-anchor="middle" font-size="8.3" fill="{EMERALD}">+ Try-2-Fit Backup Size</text>
      <text x="1007" y="226" text-anchor="middle" font-size="8" fill="{MUTED}">Soft 8-min cart lock</text>

      <!-- 10. Checkout -->
      <rect x="1126" y="152" width="194" height="86" rx="8" fill="{EMERALD}" stroke="{EMERALD}"/>
      <text x="1223" y="173" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">10. Checkout &amp; 60m Run</text>
      <text x="1223" y="189" text-anchor="middle" font-size="8.5" fill="#ECFDF5">UPI Pre-Auth Mandate Hold</text>
      <text x="1223" y="203" text-anchor="middle" font-size="8.5" fill="#ECFDF5">EBO Pick+Steam → 3PL Bid</text>
      <text x="1223" y="217" text-anchor="middle" font-size="8.5" fill="#ECFDF5">7m Trial → Keep/Restock</text>

      <!-- Arrows Top Row -->
      <line x1="134" y1="82" x2="150" y2="82" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow-dark)"/>
      <line x1="284" y1="82" x2="300" y2="82" stroke="{INDIGO}" stroke-width="1.6" marker-end="url(#arrow-indigo)"/>
      <line x1="438" y1="82" x2="454" y2="82" stroke="{INDIGO}" stroke-width="1.6" marker-end="url(#arrow-indigo)"/>
      <line x1="602" y1="82" x2="618" y2="82" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow-dark)"/>
      <line x1="766" y1="82" x2="782" y2="82" stroke="{EMERALD}" stroke-width="1.6" marker-end="url(#arrow-emerald)"/>
      <line x1="930" y1="82" x2="946" y2="82" stroke="{INDIGO}" stroke-width="1.6" marker-end="url(#arrow-indigo)"/>
      <line x1="1090" y1="82" x2="1106" y2="82" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow-dark)"/>
      <!-- LLM timeout arrow -->
      <line x1="370" y1="120" x2="370" y2="154" stroke="{ROSE}" stroke-width="1.4" stroke-dasharray="3,2" marker-end="url(#arrow-rose)"/>
      <!-- Try-On Yes / No -->
      <path d="M 1165 120 L 1165 136 L 768 136 L 768 150" fill="none" stroke="{AMBER}" stroke-width="1.7" marker-end="url(#arrow-amber)"/>
      <text x="970" y="133" text-anchor="middle" font-size="8" font-weight="800" fill="{AMBER}">YES: Render VTON Preview</text>
      <path d="M 1222 82 L 1280 82 L 1280 136 L 1007 136 L 1007 150" fill="none" stroke="#334155" stroke-width="1.5"/>
      <text x="1286" y="112" font-size="8" font-weight="700" fill="{SLATE}">NO</text>
      <!-- 8 -> 9 -> 10 -->
      <line x1="886" y1="195" x2="912" y2="195" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow-dark)"/>
      <line x1="1100" y1="195" x2="1124" y2="195" stroke="{EMERALD}" stroke-width="1.8" marker-end="url(#arrow-emerald)"/>
      <!-- Refine loop 9 -> 3 -->
      <path d="M 960 238 L 960 258 L 529 258 L 529 122" fill="none" stroke="{INDIGO}" stroke-width="1.4" stroke-dasharray="4,3" marker-end="url(#arrow-indigo)"/>
      <text x="745" y="254" text-anchor="middle" font-size="8" font-weight="700" fill="{INDIGO}">Conversational Refine Loop ("Swap color / Lower budget")</text>

      <!-- BOTTOM PANEL: SEPARATE GROUP SHOPPING WORKFLOW -->
      <rect x="2" y="290" width="1336" height="272" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
      <text x="18" y="313" font-size="11.5" font-weight="800" fill="{NAVY}">WORKFLOW B: SEPARATE GROUP-SHOPPING ("SNITCH SQUAD ROOM") ORCHESTRATION &amp; CHECKOUT FLOW</text>

      <!-- Step G1 -->
      <rect x="16" y="332" width="138" height="96" rx="8" fill="{NAVY}"/>
      <text x="85" y="352" text-anchor="middle" font-size="9.5" font-weight="800" fill="#FFFFFF">G1. Room Creation</text>
      <text x="85" y="368" text-anchor="middle" font-size="8.3" fill="#CBD5E1">Host picks occasion,</text>
      <text x="85" y="381" text-anchor="middle" font-size="8.3" fill="#CBD5E1">theme &amp; delivery pin</text>
      <text x="85" y="394" text-anchor="middle" font-size="8.3" fill="#34D399">Generates shareable</text>
      <text x="85" y="407" text-anchor="middle" font-size="8.3" fill="#34D399">WhatsApp/IG link</text>

      <!-- Step G2 (Parallel Member Lanes) -->
      <rect x="174" y="332" width="166" height="96" rx="8" fill="{INDIGO_BG}" stroke="{INDIGO}" stroke-width="1.4"/>
      <text x="257" y="350" text-anchor="middle" font-size="9.5" font-weight="800" fill="#3730A3">G2. Member Inputs (N≤6)</text>
      <rect x="184" y="358" width="146" height="18" rx="4" fill="#FFFFFF"/>
      <text x="257" y="370" text-anchor="middle" font-size="8" fill="{NAVY}">Friend 1: Size M • Olive • ₹2.5k</text>
      <rect x="184" y="380" width="146" height="18" rx="4" fill="#FFFFFF"/>
      <text x="257" y="392" text-anchor="middle" font-size="8" fill="{NAVY}">Friend 2: Size L • Ecru • ₹2.6k</text>
      <rect x="184" y="402" width="146" height="18" rx="4" fill="#FFFFFF"/>
      <text x="257" y="414" text-anchor="middle" font-size="8" fill="{NAVY}">Friend 3..N: Own photo/budget</text>

      <!-- Step G3 -->
      <rect x="360" y="332" width="192" height="96" rx="8" fill="{CYAN_BG}" stroke="{CYAN}" stroke-width="1.4"/>
      <text x="456" y="352" text-anchor="middle" font-size="9.5" font-weight="800" fill="#075985">G3. Group AI Solver</text>
      <text x="456" y="368" text-anchor="middle" font-size="8.3" fill="#0C4A6E">• Intersects live EBO stock</text>
      <text x="456" y="381" text-anchor="middle" font-size="8.3" fill="#0C4A6E">  across all members' sizes</text>
      <text x="456" y="394" text-anchor="middle" font-size="8.3" fill="#0C4A6E">• Palette Harmony (non-identical</text>
      <text x="456" y="407" text-anchor="middle" font-size="8.3" fill="#0C4A6E">  complementary color matrix)</text>

      <!-- Step G4 -->
      <rect x="572" y="332" width="184" height="96" rx="8" fill="{NAVY}" stroke="{AMBER}" stroke-width="1.4"/>
      <text x="664" y="352" text-anchor="middle" font-size="9.5" font-weight="800" fill="#FBBF24">G4. Coordinated Preview</text>
      <text x="664" y="368" text-anchor="middle" font-size="8.3" fill="#E2E8F0">Parallel VTON renders per</text>
      <text x="664" y="381" text-anchor="middle" font-size="8.3" fill="#E2E8F0">opted-in member → Assembles</text>
      <text x="664" y="394" text-anchor="middle" font-size="8.3" fill="#E2E8F0">side-by-side Squad Lookbook</text>
      <text x="664" y="407" text-anchor="middle" font-size="8.3" fill="#34D399">Real-time WebSocket votes</text>

      <!-- Decision Diamond: Consensus? -->
      <polygon points="822,332 882,380 822,428 762,380" fill="{AMBER_BG}" stroke="{AMBER}" stroke-width="1.5"/>
      <text x="822" y="377" text-anchor="middle" font-size="8.5" font-weight="800" fill="#92400E">Squad</text>
      <text x="822" y="389" text-anchor="middle" font-size="8.5" font-weight="800" fill="#92400E">Locked?</text>

      <!-- Decision Diamond: Checkout Mode -->
      <polygon points="964,332 1028,380 964,428 900,380" fill="{INDIGO_BG}" stroke="{INDIGO}" stroke-width="1.5"/>
      <text x="964" y="377" text-anchor="middle" font-size="8.5" font-weight="800" fill="#3730A3">Pay</text>
      <text x="964" y="389" text-anchor="middle" font-size="8.5" font-weight="800" fill="#3730A3">Mode?</text>

      <!-- Two Checkout Paths -->
      <rect x="1054" y="328" width="126" height="46" rx="7" fill="{BG_LIGHT}" stroke="{INDIGO}" stroke-width="1.3"/>
      <text x="1117" y="347" text-anchor="middle" font-size="8.8" font-weight="800" fill="#3730A3">Individual Split UPI</text>
      <text x="1117" y="362" text-anchor="middle" font-size="8" fill="{SLATE}">Each pays own pre-auth</text>

      <rect x="1054" y="386" width="126" height="46" rx="7" fill="{BG_LIGHT}" stroke="{NAVY}" stroke-width="1.3"/>
      <text x="1117" y="405" text-anchor="middle" font-size="8.8" font-weight="800" fill="{NAVY}">Host Consolidated</text>
      <text x="1117" y="420" text-anchor="middle" font-size="8" fill="{SLATE}">1 cart / split later</text>

      <!-- Step G7: Synced Dispatch -->
      <rect x="1198" y="332" width="124" height="96" rx="8" fill="{EMERALD}"/>
      <text x="1260" y="354" text-anchor="middle" font-size="9.5" font-weight="800" fill="#FFFFFF">G6. Synced 60m</text>
      <text x="1260" y="370" text-anchor="middle" font-size="8.5" fill="#ECFDF5">Tagged garment</text>
      <text x="1260" y="383" text-anchor="middle" font-size="8.5" fill="#ECFDF5">bags per member</text>
      <text x="1260" y="396" text-anchor="middle" font-size="8.5" fill="#ECFDF5">Single/dual 2W</text>
      <text x="1260" y="409" text-anchor="middle" font-size="8.5" fill="#ECFDF5">before event time</text>

      <!-- Group Flow Arrows -->
      <line x1="154" y1="380" x2="172" y2="380" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow-dark)"/>
      <line x1="340" y1="380" x2="358" y2="380" stroke="{INDIGO}" stroke-width="1.6" marker-end="url(#arrow-indigo)"/>
      <line x1="552" y1="380" x2="570" y2="380" stroke="{CYAN}" stroke-width="1.6" marker-end="url(#arrow-dark)"/>
      <line x1="756" y1="380" x2="760" y2="380" stroke="{AMBER}" stroke-width="1.6" marker-end="url(#arrow-amber)"/>
      <line x1="882" y1="380" x2="898" y2="380" stroke="{EMERALD}" stroke-width="1.6" marker-end="url(#arrow-emerald)"/>
      <path d="M 1028 380 L 1040 380 L 1040 351 L 1052 351" fill="none" stroke="{INDIGO}" stroke-width="1.5" marker-end="url(#arrow-indigo)"/>
      <path d="M 1028 380 L 1040 380 L 1040 409 L 1052 409" fill="none" stroke="#334155" stroke-width="1.5" marker-end="url(#arrow-dark)"/>
      <line x1="1180" y1="351" x2="1196" y2="365" stroke="{EMERALD}" stroke-width="1.5" marker-end="url(#arrow-emerald)"/>
      <line x1="1180" y1="409" x2="1196" y2="395" stroke="{EMERALD}" stroke-width="1.5" marker-end="url(#arrow-emerald)"/>

      <!-- Swap Loop on Consensus No -->
      <path d="M 822 428 L 822 452 L 456 452 L 456 430" fill="none" stroke="{AMBER}" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#arrow-amber)"/>
      <text x="639" y="466" text-anchor="middle" font-size="8.2" font-weight="700" fill="{AMBER}">NO (Swap / Re-roll Piece): Re-solve remaining member outfits while preserving locked members</text>

      <!-- Footer bar inside Panel B -->
      <rect x="16" y="476" width="1306" height="70" rx="8" fill="#F1F5F9" stroke="#CBD5E1"/>
      <text x="30" y="497" font-size="9.5" font-weight="800" fill="{NAVY}">DPDP ACT (NOV 2025) &amp; TECHNICAL PRIVACY CONTROLS ACROSS BOTH WORKFLOWS</text>
      <text x="30" y="514" font-size="8.8" fill="{SLATE}">1. Explicit Unbundled Consent: VTON photo upload is 100% optional; non-photo outfit browsing &amp; Try-2-Fit remain equally functional.</text>
      <text x="30" y="530" font-size="8.8" fill="{SLATE}">2. Zero Model Training &amp; Ephemeral Retention: Customer photos process via zero-retention VPC/API contracts, auto-purge in ≤24h, and never train base models.</text>
    </svg>
    """


def svg_budget_chart_p8() -> str:
    """Page 8: Labelled Horizontal Budget Allocation Chart (<= Rs 30 Cr)."""
    return f"""
    <svg viewBox="0 0 640 245" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:{FONT_SANS};">
      {_defs()}
      <rect x="2" y="2" width="636" height="241" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/>
      <text x="16" y="22" font-size="11" font-weight="800" fill="{NAVY}">Chart 8A: 12-Month Capital &amp; Opex Allocation (Rs 30.00 Cr Cap)</text>
      <text x="16" y="36" font-size="9" fill="{MUTED}">Unit: INR Crore &amp; % Share | Assumption: 3 Metros (40 EBOs + 6 Pods), 146,000 Y1 Orders, 0% Deep Discounting</text>

      <line x1="185" y1="52" x2="185" y2="186" stroke="#94A3B8" stroke-width="1"/>
      <line x1="185" y1="186" x2="610" y2="186" stroke="#94A3B8" stroke-width="1"/>
      <!-- Scale: 10 Cr = 380px -> 38 px/Cr -->
      <text x="185" y="199" text-anchor="middle" font-size="8.5" fill="{MUTED}">0</text>
      <text x="280" y="199" text-anchor="middle" font-size="8.5" fill="{MUTED}">2.5</text>
      <text x="375" y="199" text-anchor="middle" font-size="8.5" fill="{MUTED}">5.0</text>
      <text x="470" y="199" text-anchor="middle" font-size="8.5" fill="{MUTED}">7.5</text>
      <text x="565" y="199" text-anchor="middle" font-size="8.5" fill="{MUTED}">10.0 Cr</text>

      <!-- Bar 1: Hubs & Buffer Stock: 8.50 Cr -> 323px -->
      <text x="178" y="69" text-anchor="end" font-size="9" font-weight="700" fill="{NAVY}">Hubs, Pods &amp; Stock Buffer</text>
      <rect x="185" y="56" width="323" height="18" rx="4" fill="{NAVY}"/>
      <text x="515" y="69" font-size="9" font-weight="800" fill="{NAVY}">Rs 8.50 Cr (28.3%)</text>

      <!-- Bar 2: Non-Discount Demand: 8.50 Cr -> 323px -->
      <text x="178" y="96" text-anchor="end" font-size="9" font-weight="700" fill="{NAVY}">QR Bridge &amp; Non-Discount GTM</text>
      <rect x="185" y="83" width="323" height="18" rx="4" fill="{EMERALD}"/>
      <text x="515" y="96" font-size="9" font-weight="800" fill="{EMERALD}">Rs 8.50 Cr (28.3%)</text>

      <!-- Bar 3: AI, VTON, Squad & POS Tech: 5.30 Cr -> 201.4px -->
      <text x="178" y="123" text-anchor="end" font-size="9" font-weight="700" fill="{NAVY}">AI, VTON, Squad &amp; POS Tech</text>
      <rect x="185" y="110" width="201.4" height="18" rx="4" fill="{INDIGO}"/>
      <text x="394" y="123" font-size="9" font-weight="800" fill="{INDIGO}">Rs 5.30 Cr (17.7%)</text>

      <!-- Bar 4: Pickers, 3PL & Peak Retainers: 5.20 Cr -> 197.6px -->
      <text x="178" y="150" text-anchor="end" font-size="9" font-weight="700" fill="{NAVY}">Pickers, 3PL &amp; Retainers</text>
      <rect x="185" y="137" width="197.6" height="18" rx="4" fill="{CYAN}"/>
      <text x="390" y="150" font-size="9" font-weight="800" fill="{CYAN}">Rs 5.20 Cr (17.3%)</text>

      <!-- Bar 5: Contingency Reserve: 2.50 Cr -> 95px -->
      <text x="178" y="177" text-anchor="end" font-size="9" font-weight="700" fill="{NAVY}">Monsoon/Festive Reserve</text>
      <rect x="185" y="164" width="95" height="18" rx="4" fill="{AMBER}"/>
      <text x="287" y="177" font-size="9" font-weight="800" fill="{AMBER}">Rs 2.50 Cr (8.3%)</text>

      <text x="16" y="226" font-size="8.5" fill="{SLATE}"><tspan font-weight="700">Interpretation:</tspan> Rs 27.50 Cr planned active spend + Rs 2.50 Cr SLA buffer = Rs 30.00 Cr hard cap; 0% margin-eroding coupon burn.</text>
    </svg>
    """


def svg_individual_journey_p9() -> str:
    """Page 9: Individual 30-Day Customer Journey Swimlane (Aarav, 24, Bengaluru)."""
    return f"""
    <svg viewBox="0 0 1340 315" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:{FONT_SANS};">
      {_defs()}
      <rect x="2" y="2" width="1336" height="311" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
      <text x="18" y="24" font-size="11" font-weight="800" fill="{NAVY}">30-DAY INDIVIDUAL CUSTOMER SWIMLANE: AARAV (24, PRODUCT ANALYST, BENGALURU)</text>

      <!-- Swimlane Headers (Left) -->
      <rect x="14" y="40" width="130" height="44" rx="6" fill="{NAVY}"/>
      <text x="79" y="66" text-anchor="middle" font-size="9.5" font-weight="800" fill="#FFFFFF">STAGE &amp; DAY</text>

      <rect x="14" y="92" width="130" height="66" rx="6" fill="#F1F5F9"/>
      <text x="79" y="128" text-anchor="middle" font-size="9.5" font-weight="800" fill="{NAVY}">User Action</text>

      <rect x="14" y="166" width="130" height="72" rx="6" fill="{INDIGO_BG}"/>
      <text x="79" y="206" text-anchor="middle" font-size="9.5" font-weight="800" fill="{INDIGO}">AI &amp; Ops Engine</text>

      <rect x="14" y="246" width="130" height="52" rx="6" fill="{EMERALD_BG}"/>
      <text x="79" y="276" text-anchor="middle" font-size="9.5" font-weight="800" fill="#065F46">Business Outcome</text>

      <!-- 5 Columns: x = 156, 392, 628, 864, 1100; width = 224 -->
      <!-- Stage 1 -->
      <rect x="156" y="40" width="224" height="44" rx="6" fill="{AMBER}"/>
      <text x="268" y="59" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">1. Discovery (Day 1)</text>
      <text x="268" y="74" text-anchor="middle" font-size="8.5" fill="#FEF3C7">Blinkit Pack QR Bridge</text>
      <rect x="156" y="92" width="224" height="66" rx="6" fill="#FFFFFF" stroke="#E2E8F0"/>
      <text x="166" y="110" font-size="8.8" fill="{NAVY}">Orders groceries + ₹599 plain tee</text>
      <text x="166" y="124" font-size="8.8" fill="{NAVY}">on Blinkit; scans woven QR Style</text>
      <text x="166" y="138" font-size="8.8" fill="{NAVY}">Pass hangtag inside pack.</text>
      <rect x="156" y="166" width="224" height="72" rx="6" fill="#FFFFFF" stroke="#C7D2FE"/>
      <text x="166" y="185" font-size="8.8" fill="#312E81">15-sec deep-link onboarding saves</text>
      <text x="166" y="199" font-size="8.8" fill="#312E81">Shirt M / Waist 32 in Fit Vault;</text>
      <text x="166" y="213" font-size="8.8" fill="#312E81">enables Thu 6 PM Drop alerts.</text>
      <rect x="156" y="246" width="224" height="52" rx="6" fill="{AMBER_BG}" stroke="{AMBER}"/>
      <text x="268" y="269" text-anchor="middle" font-size="9" font-weight="800" fill="#92400E">1P App Acquired: ~₹20 CAC</text>
      <text x="268" y="284" text-anchor="middle" font-size="8.2" fill="#78350F">vs ₹350+ Meta Ads | Blinkit kept</text>

      <!-- Stage 2 -->
      <rect x="392" y="40" width="224" height="44" rx="6" fill="{INDIGO}"/>
      <text x="504" y="59" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">2. AI Stylist (Day 5, 5:15 PM)</text>
      <text x="504" y="74" text-anchor="middle" font-size="8.5" fill="#E0E7FF">Occasion Prompt</text>
      <rect x="392" y="92" width="224" height="66" rx="6" fill="#FFFFFF" stroke="#E2E8F0"/>
      <text x="402" y="110" font-size="8.8" fill="{NAVY}">Last-minute rooftop invite. Asks:</text>
      <text x="402" y="124" font-size="8.8" fill="{NAVY}">"Complete breathable black outfit</text>
      <text x="402" y="138" font-size="8.8" fill="{NAVY}">under ₹2,500" on Snitch Now.</text>
      <rect x="392" y="166" width="224" height="72" rx="6" fill="#FFFFFF" stroke="#C7D2FE"/>
      <text x="402" y="185" font-size="8.8" fill="#312E81">Qdrant filters Indiranagar EBO</text>
      <text x="402" y="199" font-size="8.8" fill="#312E81">(1.8 km, qty≥2) in 275ms; curates</text>
      <text x="402" y="213" font-size="8.8" fill="#312E81">Linen Shirt + Pleated Pant (₹2,498).</text>
      <rect x="392" y="246" width="224" height="52" rx="6" fill="{INDIGO_BG}" stroke="{INDIGO}"/>
      <text x="504" y="269" text-anchor="middle" font-size="9" font-weight="800" fill="#3730A3">Zero Scrolling / Zero Stockouts</text>
      <text x="504" y="284" text-anchor="middle" font-size="8.2" fill="#312E81">Complete-look AOV vs single tee</text>

      <!-- Stage 3 -->
      <rect x="628" y="40" width="224" height="44" rx="6" fill="#7C3AED"/>
      <text x="740" y="59" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">3. Virtual Try-On (5:18 PM)</text>
      <text x="740" y="74" text-anchor="middle" font-size="8.5" fill="#EDE9FE">Lenskart-Style Look Check</text>
      <rect x="628" y="92" width="224" height="66" rx="6" fill="#FFFFFF" stroke="#E2E8F0"/>
      <text x="638" y="110" font-size="8.8" fill="{NAVY}">Uploads full-length photo; previews</text>
      <text x="638" y="124" font-size="8.8" fill="{NAVY}">Black Linen vs Olive Overshirt;</text>
      <text x="638" y="138" font-size="8.8" fill="{NAVY}">picks Black Linen + Size L backup.</text>
      <rect x="628" y="166" width="224" height="72" rx="6" fill="#FFFFFF" stroke="#C7D2FE"/>
      <text x="638" y="185" font-size="8.8" fill="#312E81">Commercial VTON renders look in</text>
      <text x="638" y="199" font-size="8.8" fill="#312E81">7s (Visual Simulation badge);</text>
      <text x="638" y="213" font-size="8.8" fill="#312E81">Try-2-Fit adds free backup Size L.</text>
      <rect x="628" y="246" width="224" height="52" rx="6" fill="#F5F3FF" stroke="#7C3AED"/>
      <text x="740" y="269" text-anchor="middle" font-size="9" font-weight="800" fill="#5B21B6">Look + Fit Anxiety Eliminated</text>
      <text x="740" y="284" text-anchor="middle" font-size="8.2" fill="#6D28D9">Converts fence-sitter in &lt;4 mins</text>

      <!-- Stage 4 -->
      <rect x="864" y="40" width="224" height="44" rx="6" fill="{EMERALD}"/>
      <text x="976" y="59" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">4. Checkout &amp; 60m Drop (6:04 PM)</text>
      <text x="976" y="74" text-anchor="middle" font-size="8.5" fill="#D1FAE5">UPI Pre-Auth + 7m Door Trial</text>
      <rect x="864" y="92" width="224" height="66" rx="6" fill="#FFFFFF" stroke="#E2E8F0"/>
      <text x="874" y="110" font-size="8.8" fill="{NAVY}">Authorizes UPI Pre-Auth hold;</text>
      <text x="874" y="124" font-size="8.8" fill="{NAVY}">tries M &amp; L in 7-min window;</text>
      <text x="874" y="138" font-size="8.8" fill="{NAVY}">keeps Size L + Pant 32, returns M.</text>
      <rect x="864" y="166" width="224" height="72" rx="6" fill="#FFFFFF" stroke="#C7D2FE"/>
      <text x="874" y="185" font-size="8.8" fill="#312E81">EBO RFID pick (6m) → Shadowfax</text>
      <text x="874" y="199" font-size="8.8" fill="#312E81">46m drop → Rider scans kept RFID;</text>
      <text x="874" y="213" font-size="8.8" fill="#312E81">captures ₹2,498; restocks M in 90m.</text>
      <rect x="864" y="246" width="224" height="52" rx="6" fill="{EMERALD_BG}" stroke="{EMERALD}"/>
      <text x="976" y="269" text-anchor="middle" font-size="9" font-weight="800" fill="#065F46">Kept ₹2,498 | Post-Return ₹0</text>
      <text x="976" y="284" text-anchor="middle" font-size="8.2" fill="#064E3B">~₹1,160 CM2 on order #1</text>

      <!-- Stage 5 -->
      <rect x="1100" y="40" width="226" height="44" rx="6" fill="{CYAN}"/>
      <text x="1213" y="59" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">5. Feedback &amp; Reorder (Wks 2-4)</text>
      <text x="1213" y="74" text-anchor="middle" font-size="8.5" fill="#E0F2FE">Fit Vault + Drop Club Habit</text>
      <rect x="1100" y="92" width="226" height="66" rx="6" fill="#FFFFFF" stroke="#E2E8F0"/>
      <text x="1110" y="110" font-size="8.8" fill="{NAVY}">Wk 3 Thu 6 PM: Taps Drop #44</text>
      <text x="1110" y="124" font-size="8.8" fill="{NAVY}">alert paired with his Pant 32.</text>
      <text x="1110" y="138" font-size="8.8" fill="{NAVY}">Wk 4: Joins friend's Squad Room.</text>
      <rect x="1100" y="166" width="226" height="72" rx="6" fill="#FFFFFF" stroke="#C7D2FE"/>
      <text x="1110" y="185" font-size="8.8" fill="#312E81">Fit Vault learned "Relaxed Linen = L";</text>
      <text x="1110" y="199" font-size="8.8" fill="#312E81">reranks compatible Drop-First shirts;</text>
      <text x="1110" y="213" font-size="8.8" fill="#312E81">25-sec 1-tap 45-min reorder.</text>
      <rect x="1100" y="246" width="226" height="52" rx="6" fill="{CYAN_BG}" stroke="{CYAN}"/>
      <text x="1213" y="269" text-anchor="middle" font-size="9" font-weight="800" fill="#075985">3 Direct Orders in 30 Days</text>
      <text x="1213" y="284" text-anchor="middle" font-size="8.2" fill="#0C4A6E">₹6,496 GMV | Zero Q-Comm fee</text>

      <!-- Connecting Arrows -->
      <line x1="380" y1="62" x2="390" y2="62" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow-dark)"/>
      <line x1="616" y1="62" x2="626" y2="62" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow-dark)"/>
      <line x1="852" y1="62" x2="862" y2="62" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow-dark)"/>
      <line x1="1088" y1="62" x2="1098" y2="62" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow-dark)"/>
    </svg>
    """


def svg_squad_funnel_p10() -> str:
    """Page 10: Squad Room Viral Acquisition & Conversion Funnel Chart."""
    return f"""
    <svg viewBox="0 0 600 260" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:{FONT_SANS};">
      {_defs()}
      <rect x="2" y="2" width="596" height="256" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/>
      <text x="16" y="23" font-size="11" font-weight="800" fill="{NAVY}">Chart 10A: Squad Room Viral Funnel (Per 100 Hosts Created)</text>
      <text x="16" y="37" font-size="9" fill="{MUTED}">Unit: Users / Orders | Assumption: Illustrative cohort model (3.5 invites/room, 60% join, 48% checkout)</text>

      <line x1="195" y1="54" x2="195" y2="198" stroke="#94A3B8" stroke-width="1"/>
      <line x1="195" y1="198" x2="570" y2="198" stroke="#94A3B8" stroke-width="1"/>
      <text x="195" y="211" text-anchor="middle" font-size="8.5" fill="{MUTED}">0</text>
      <text x="295" y="211" text-anchor="middle" font-size="8.5" fill="{MUTED}">100</text>
      <text x="395" y="211" text-anchor="middle" font-size="8.5" fill="{MUTED}">200</text>
      <text x="495" y="211" text-anchor="middle" font-size="8.5" fill="{MUTED}">300</text>
      <text x="555" y="211" text-anchor="middle" font-size="8.5" fill="{MUTED}">360</text>

      <!-- 1 unit = 1px -->
      <text x="188" y="72" text-anchor="end" font-size="9" font-weight="700" fill="{NAVY}">1. Friend Invites Sent</text>
      <rect x="195" y="59" width="350" height="19" rx="4" fill="{NAVY}"/>
      <text x="551" y="72" font-size="9" font-weight="800" fill="{NAVY}">350</text>

      <text x="188" y="100" text-anchor="end" font-size="9" font-weight="700" fill="{NAVY}">2. Friends Join Squad Room</text>
      <rect x="195" y="87" width="210" height="19" rx="4" fill="{INDIGO}"/>
      <text x="412" y="100" font-size="9" font-weight="800" fill="{INDIGO}">210 (60%)</text>

      <text x="188" y="128" text-anchor="end" font-size="9" font-weight="700" fill="{NAVY}">3. Run AI Stylist / VTON</text>
      <rect x="195" y="115" width="168" height="19" rx="4" fill="{CYAN}"/>
      <text x="370" y="128" font-size="9" font-weight="800" fill="{CYAN}">168 (80%)</text>

      <text x="188" y="156" text-anchor="end" font-size="9" font-weight="700" fill="{NAVY}">4. Complete 60m Order (w/ Host)</text>
      <rect x="195" y="143" width="165" height="19" rx="4" fill="{EMERALD}"/>
      <text x="367" y="156" font-size="9" font-weight="800" fill="{EMERALD}">165 orders</text>

      <text x="188" y="184" text-anchor="end" font-size="9" font-weight="700" fill="{NAVY}">5. New Solo Repeat in D30</text>
      <rect x="195" y="171" width="58" height="19" rx="4" fill="{AMBER}"/>
      <text x="260" y="184" font-size="9" font-weight="800" fill="{AMBER}">58 new 1P repeaters</text>

      <text x="16" y="238" font-size="8.5" fill="{SLATE}"><tspan font-weight="700">Interpretation:</tspan> 100 Squad Hosts generate 165 immediate 60-min outfits + 58 new D30 solo repeat buyers at near-zero CAC.</text>
    </svg>
    """


def svg_metrics_charts_p11() -> str:
    """Page 11: Three publication-grade charts: (1) M0-M12 Order & Share Ramp, (2) CM2 Unit Economics Bridge, (3) 12M GMV/CM2 Financial Curve."""
    # Monthly values for Chart 1
    months = ["M0", "M2", "M4", "M6", "M8", "M10", "M12"]
    sn = [4.5, 6.35, 8.6, 11.2, 14.0, 16.9, 19.95]
    qc = [25.5, 25.7, 25.93, 26.2, 26.47, 26.73, 27.0]
    sh = [15.0, 19.8, 24.9, 29.9, 34.6, 38.7, 42.5]

    bars_html = ""
    line_pts = []
    # Scale: Total max = 50k -> 140px height (y=215 base -> y=75 top). 1k = 2.8px.
    # Share line: 0%..50% -> y=215..75 -> 1% = 2.8px.
    for i, m in enumerate(months):
        x = 68 + i * 58
        h_sn = sn[i] * 2.8
        h_qc = qc[i] * 2.8
        y_sn = 215 - h_sn
        y_qc = y_sn - h_qc
        tot = sn[i] + qc[i]
        bars_html += f"""
          <rect x="{x}" y="{y_qc:.1f}" width="32" height="{h_qc:.1f}" rx="2" fill="#F59E0B" opacity="0.88"/>
          <rect x="{x}" y="{y_sn:.1f}" width="32" height="{h_sn:.1f}" rx="2" fill="{EMERALD}"/>
          <text x="{x+16}" y="{y_qc-5:.1f}" text-anchor="middle" font-size="8.2" font-weight="700" fill="{NAVY}">{tot:.1f}k</text>
          <text x="{x+16}" y="229" text-anchor="middle" font-size="8.5" font-weight="700" fill="{SLATE}">{m}</text>
        """
        ly = 215 - sh[i] * 2.8
        line_pts.append((x + 16, ly, sh[i]))

    poly = " ".join(f"{px:.1f},{py:.1f}" for px, py, _ in line_pts)
    dots = "".join(
        f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.8" fill="{INDIGO}" stroke="#FFFFFF" stroke-width="1.3"/>'
        f'<text x="{px:.1f}" y="{py-8:.1f}" text-anchor="middle" font-size="8.2" font-weight="800" fill="{INDIGO}">{val:.1f}%</text>'
        for px, py, val in line_pts
    )

    return f"""
    <svg viewBox="0 0 1340 310" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:{FONT_SANS};">
      {_defs()}
      <!-- CHART 1: 12-Month Order & Share Ramp (x=2..485) -->
      <rect x="2" y="2" width="488" height="306" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.3"/>
      <text x="16" y="23" font-size="11" font-weight="800" fill="{NAVY}">Chart 11A: Fast-Delivery Orders (k/mo) &amp; Snitch Now Share (%)</text>
      <text x="16" y="37" font-size="8.8" fill="{MUTED}">Units: Thousands of Orders/mo (Left) &amp; % Share (Right) | Source: Illustrative Model (M0=15%)</text>

      <!-- Legend -->
      <rect x="16" y="47" width="10" height="10" rx="2" fill="{EMERALD}"/>
      <text x="30" y="56" font-size="8.5" font-weight="700" fill="{NAVY}">Snitch Now (4.5k→19.95k)</text>
      <rect x="162" y="47" width="10" height="10" rx="2" fill="#F59E0B"/>
      <text x="176" y="56" font-size="8.5" font-weight="700" fill="{NAVY}">Q-Comm (+5.9%: 25.5k→27k)</text>
      <circle cx="348" cy="52" r="4" fill="{INDIGO}"/>
      <text x="357" y="56" font-size="8.5" font-weight="800" fill="{INDIGO}">Share % (15→42.5%)</text>

      <!-- Axes -->
      <line x1="52" y1="75" x2="52" y2="215" stroke="#94A3B8" stroke-width="1"/>
      <line x1="52" y1="215" x2="452" y2="215" stroke="#94A3B8" stroke-width="1"/>
      <line x1="452" y1="75" x2="452" y2="215" stroke="#94A3B8" stroke-width="1"/>
      <text x="46" y="218" text-anchor="end" font-size="8" fill="{MUTED}">0</text>
      <text x="46" y="148" text-anchor="end" font-size="8" fill="{MUTED}">25k</text>
      <text x="46" y="78" text-anchor="end" font-size="8" fill="{MUTED}">50k</text>
      <text x="458" y="218" font-size="8" fill="{INDIGO}">0%</text>
      <text x="458" y="148" font-size="8" fill="{INDIGO}">25%</text>
      <text x="458" y="78" font-size="8" fill="{INDIGO}">50%</text>
      <!-- 40% Target Dashed Line: 215 - 40*2.8 = 103 -->
      <line x1="52" y1="103" x2="452" y2="103" stroke="{ROSE}" stroke-width="1" stroke-dasharray="4,3"/>
      <text x="58" y="114" font-size="7.8" font-weight="800" fill="{ROSE}">40% Target Threshold</text>

      {bars_html}
      <polyline points="{poly}" fill="none" stroke="{INDIGO}" stroke-width="2.2"/>
      {dots}

      <text x="16" y="262" font-size="8.5" fill="{SLATE}"><tspan font-weight="700">Interpretation:</tspan> Share clears 40% in M11 and hits 42.5% by M12 while total fast orders</text>
      <text x="16" y="275" font-size="8.5" fill="{SLATE}">expand +56.5% (30k → 46.95k/mo) and Q-Comm partners grow +5.9%.</text>

      <!-- CHART 2: CM2 Unit Economics Comparison (x=502..910) -->
      <rect x="502" y="2" width="408" height="306" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.3"/>
      <text x="516" y="23" font-size="11" font-weight="800" fill="{NAVY}">Chart 11B: Per-Order Net CM2 Bridge (INR)</text>
      <text x="516" y="37" font-size="8.8" fill="{MUTED}">Unit: INR per Completed Order | Source: Reconciled P&amp;L Model (18% GST incl.)</text>

      <line x1="556" y1="70" x2="556" y2="215" stroke="#94A3B8" stroke-width="1"/>
      <line x1="556" y1="215" x2="885" y2="215" stroke="#94A3B8" stroke-width="1"/>
      <!-- Scale: 1400 Rs = 140px -> 0.1 px/Rs -->
      <text x="550" y="218" text-anchor="end" font-size="8" fill="{MUTED}">0</text>
      <text x="550" y="168" text-anchor="end" font-size="8" fill="{MUTED}">500</text>
      <text x="550" y="118" text-anchor="end" font-size="8" fill="{MUTED}">1,000</text>
      <text x="550" y="75" text-anchor="end" font-size="8" fill="{MUTED}">1,400</text>

      <!-- Q-Comm: GM 840 (y=131), Net CM2 241 (y=190.9) -->
      <rect x="595" y="131" width="44" height="84" rx="3" fill="#CBD5E1"/>
      <text x="617" y="125" text-anchor="middle" font-size="8.2" font-weight="700" fill="{SLATE}">GM ₹840</text>
      <rect x="647" y="190.9" width="44" height="24.1" rx="3" fill="{AMBER}"/>
      <text x="669" y="184" text-anchor="middle" font-size="9" font-weight="800" fill="{AMBER}">₹241</text>
      <text x="643" y="229" text-anchor="middle" font-size="8.8" font-weight="700" fill="{NAVY}">Q-Comm (16.1%)</text>

      <!-- Snitch Now: GM 1276 (y=87.4), Net CM2 1030 (y=112) -->
      <rect x="748" y="87.4" width="44" height="127.6" rx="3" fill="#94A3B8"/>
      <text x="770" y="81" text-anchor="middle" font-size="8.2" font-weight="700" fill="{SLATE}">GM ₹1,276</text>
      <rect x="800" y="112" width="44" height="103" rx="3" fill="{EMERALD}"/>
      <text x="822" y="105" text-anchor="middle" font-size="9.5" font-weight="800" fill="{EMERALD}">₹1,030</text>
      <text x="796" y="229" text-anchor="middle" font-size="8.8" font-weight="700" fill="{NAVY}">Snitch Now (46.8%)</text>

      <!-- Callout Badge -->
      <rect x="595" y="54" width="136" height="22" rx="6" fill="{EMERALD_BG}" stroke="{EMERALD}"/>
      <text x="663" y="69" text-anchor="middle" font-size="8.8" font-weight="800" fill="{EMERALD}">4.27x CM2 (+₹789/order)</text>

      <text x="516" y="262" font-size="8.5" fill="{SLATE}"><tspan font-weight="700">Interpretation:</tspan> Avoiding 23.6% comm+GST &amp; 10% ads, plus ₹2,200 outfit AOV</text>
      <text x="516" y="275" font-size="8.5" fill="{SLATE}">and &lt;2.5% returns, nets ₹1,030 CM2 even after ₹90 3PL &amp; ₹22 AI/VTON cost.</text>

      <!-- CHART 3: Quarterly Cumulative GMV & CM2 (x=922..1338) -->
      <rect x="922" y="2" width="416" height="306" rx="10" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.3"/>
      <text x="936" y="23" font-size="11" font-weight="800" fill="{NAVY}">Chart 11C: Cumulative Y1 GMV &amp; CM2 Ramp (INR Cr)</text>
      <text x="936" y="37" font-size="8.8" fill="{MUTED}">Unit: Cumulative INR Crore | Source: Modelled Y1 P&amp;L (146k Orders)</text>

      <line x1="974" y1="70" x2="974" y2="215" stroke="#94A3B8" stroke-width="1"/>
      <line x1="974" y1="215" x2="1312" y2="215" stroke="#94A3B8" stroke-width="1"/>
      <!-- Scale: 35 Cr = 140px -> 4 px/Cr -->
      <text x="968" y="218" text-anchor="end" font-size="8" fill="{MUTED}">0</text>
      <text x="968" y="175" text-anchor="end" font-size="8" fill="{MUTED}">10</text>
      <text x="968" y="135" text-anchor="end" font-size="8" fill="{MUTED}">20</text>
      <text x="968" y="95" text-anchor="end" font-size="8" fill="{MUTED}">30</text>

      <!-- Q1 Cum: 19,050 orders -> GMV 4.19 Cr, CM2 1.96 Cr -->
      <rect x="998" y="198.2" width="24" height="16.8" rx="2" fill="{INDIGO}"/>
      <rect x="1025" y="207.2" width="24" height="7.8" rx="2" fill="{EMERALD}"/>
      <text x="1023" y="192" text-anchor="middle" font-size="8" font-weight="700" fill="{NAVY}">₹4.2/2.0</text>
      <text x="1023" y="229" text-anchor="middle" font-size="8.5" font-weight="700" fill="{SLATE}">Q1</text>

      <!-- Q2 Cum: 48,750 orders -> GMV 10.73 Cr, CM2 5.02 Cr -->
      <rect x="1076" y="172.1" width="24" height="42.9" rx="2" fill="{INDIGO}"/>
      <rect x="1103" y="194.9" width="24" height="20.1" rx="2" fill="{EMERALD}"/>
      <text x="1101" y="166" text-anchor="middle" font-size="8" font-weight="700" fill="{NAVY}">₹10.7/5.0</text>
      <text x="1101" y="229" text-anchor="middle" font-size="8.5" font-weight="700" fill="{SLATE}">Q2</text>

      <!-- Q3 Cum: 90,750 orders -> GMV 19.97 Cr, CM2 9.35 Cr -->
      <rect x="1154" y="135.1" width="24" height="79.9" rx="2" fill="{INDIGO}"/>
      <rect x="1181" y="177.6" width="24" height="37.4" rx="2" fill="{EMERALD}"/>
      <text x="1179" y="129" text-anchor="middle" font-size="8" font-weight="700" fill="{NAVY}">₹20.0/9.3</text>
      <text x="1179" y="229" text-anchor="middle" font-size="8.5" font-weight="700" fill="{SLATE}">Q3</text>

      <!-- Q4 Cum: 146,000 orders -> GMV 32.12 Cr, CM2 15.04 Cr -->
      <rect x="1232" y="86.5" width="24" height="128.5" rx="2" fill="{INDIGO}"/>
      <rect x="1259" y="154.8" width="24" height="60.2" rx="2" fill="{EMERALD}"/>
      <text x="1257" y="80" text-anchor="middle" font-size="8.2" font-weight="800" fill="{INDIGO}">₹32.1 Cr</text>
      <text x="1288" y="148" text-anchor="middle" font-size="8.2" font-weight="800" fill="{EMERALD}">₹15.0 Cr</text>
      <text x="1257" y="229" text-anchor="middle" font-size="8.5" font-weight="700" fill="{NAVY}">Q4 (Y1)</text>

      <!-- Legend C3 -->
      <rect x="978" y="51" width="10" height="10" rx="2" fill="{INDIGO}"/>
      <text x="992" y="60" font-size="8.5" font-weight="700" fill="{NAVY}">Cum. GMV (₹32.12 Cr)</text>
      <rect x="1125" y="51" width="10" height="10" rx="2" fill="{EMERALD}"/>
      <text x="1139" y="60" font-size="8.5" font-weight="700" fill="{NAVY}">Cum. CM2 (₹15.04 Cr)</text>

      <text x="936" y="262" font-size="8.5" fill="{SLATE}"><tspan font-weight="700">Interpretation:</tspan> Exiting M12 at ₹52.67 Cr GMV ARR &amp; ₹2.05 Cr/mo CM2, the</text>
      <text x="936" y="275" font-size="8.5" fill="{SLATE}">full ₹27.50 Cr active investment reaches cash payback in ~18.1 months.</text>
    </svg>
    """
