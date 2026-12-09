/* Editorial Fashion Garment SVG Renderer for Snitch Now 2.0 */

export function renderGarmentSVG(product, size = 130) {
  if (!product) return "";
  const hex = product.color_hex || "#1E293B";
  const cat = product.category || "top";
  const name = (product.name || "").toLowerCase();
  const isLight = isLightHex(hex);
  const stroke = isLight ? "#94A3B8" : "rgba(255,255,255,0.22)";
  const detail = isLight ? "#475569" : "rgba(255,255,255,0.45)";

  let inner = "";
  if (cat === "top" && name.includes("polo")) {
    inner = `
      <path d="M44 26 L68 20 L80 28 L92 20 L116 26 L138 54 L120 68 L108 54 L108 134 L52 134 L52 54 L40 68 L22 54 Z" fill="${hex}" stroke="${stroke}" stroke-width="2" stroke-linejoin="round"/>
      <path d="M66 20 L80 38 L94 20" fill="none" stroke="${detail}" stroke-width="2"/>
      <line x1="80" y1="36" x2="80" y2="58" stroke="${detail}" stroke-width="2"/>
      <circle cx="80" cy="44" r="1.6" fill="${detail}"/><circle cx="80" cy="52" r="1.6" fill="${detail}"/>
      <line x1="52" y1="126" x2="108" y2="126" stroke="${detail}" stroke-width="1.2" stroke-dasharray="3,2"/>
    `;
  } else if (cat === "top" && (name.includes("tee") || product.category === "basic")) {
    inner = `
      <path d="M44 28 L64 22 Q80 34 96 22 L116 28 L142 58 L122 74 L108 58 L108 134 L52 134 L52 58 L38 74 L18 58 Z" fill="${hex}" stroke="${stroke}" stroke-width="2" stroke-linejoin="round"/>
      <path d="M64 22 Q80 35 96 22" fill="none" stroke="${detail}" stroke-width="2.2"/>
      <rect x="64" y="54" width="32" height="14" rx="2" fill="none" stroke="${detail}" stroke-width="1" opacity="0.5"/>
    `;
  } else if (cat === "outerwear" && name.includes("jacket")) {
    inner = `
      <path d="M42 26 L66 18 L94 18 L118 26 L142 62 L134 114 L116 114 L110 62 L110 134 L50 134 L50 62 L44 114 L26 114 L18 62 Z" fill="${hex}" stroke="${stroke}" stroke-width="2" stroke-linejoin="round"/>
      <line x1="80" y1="22" x2="80" y2="134" stroke="${detail}" stroke-width="2.2"/>
      <line x1="50" y1="126" x2="110" y2="126" stroke="${detail}" stroke-width="4" opacity="0.6"/>
      <line x1="58" y1="92" x2="66" y2="106" stroke="${detail}" stroke-width="2"/>
      <line x1="102" y1="92" x2="94" y2="106" stroke="${detail}" stroke-width="2"/>
    `;
  } else if (cat === "top" || cat === "outerwear") {
    // Cuban / Linen / Overshirt / Oxford Shirt
    const hasPocket = name.includes("overshirt") || name.includes("cuban") || name.includes("camp");
    inner = `
      <path d="M44 26 L67 19 L80 26 L93 19 L116 26 L140 60 L132 114 L116 114 L110 62 L110 136 L50 136 L50 62 L44 114 L28 114 L20 60 Z" fill="${hex}" stroke="${stroke}" stroke-width="2" stroke-linejoin="round"/>
      <path d="M67 19 L80 38 L93 19" fill="none" stroke="${detail}" stroke-width="2"/>
      <line x1="80" y1="36" x2="80" y2="135" stroke="${detail}" stroke-width="1.5"/>
      <circle cx="80" cy="52" r="1.6" fill="${detail}"/><circle cx="80" cy="72" r="1.6" fill="${detail}"/><circle cx="80" cy="92" r="1.6" fill="${detail}"/><circle cx="80" cy="112" r="1.6" fill="${detail}"/>
      ${hasPocket ? `<rect x="57" y="54" width="16" height="19" rx="2" fill="none" stroke="${detail}" stroke-width="1.5"/>` : ""}
      ${cat === "outerwear" ? `<rect x="87" y="54" width="16" height="19" rx="2" fill="none" stroke="${detail}" stroke-width="1.5"/>` : ""}
    `;
  } else if (cat === "bottom") {
    const isCargo = name.includes("cargo");
    inner = `
      <path d="M48 20 L112 20 L118 138 L88 138 L80 68 L72 138 L42 138 Z" fill="${hex}" stroke="${stroke}" stroke-width="2" stroke-linejoin="round"/>
      <line x1="48" y1="30" x2="112" y2="30" stroke="${detail}" stroke-width="1.6"/>
      <line x1="80" y1="22" x2="80" y2="54" stroke="${detail}" stroke-width="1.4"/>
      <line x1="65" y1="30" x2="63" y2="54" stroke="${detail}" stroke-width="1.2" opacity="0.7"/>
      <line x1="95" y1="30" x2="97" y2="54" stroke="${detail}" stroke-width="1.2" opacity="0.7"/>
      ${isCargo ? `<rect x="44" y="72" width="16" height="22" rx="2" fill="none" stroke="${detail}" stroke-width="1.5"/><rect x="100" y="72" width="16" height="22" rx="2" fill="none" stroke="${detail}" stroke-width="1.5"/>` : ""}
    `;
  } else if (cat === "footwear") {
    inner = `
      <path d="M26 96 Q30 62 56 62 L76 74 Q96 82 132 88 Q140 94 138 108 L26 108 Z" fill="${hex}" stroke="${stroke}" stroke-width="2" stroke-linejoin="round"/>
      <rect x="25" y="106" width="114" height="10" rx="4" fill="#E2E8F0" stroke="#94A3B8" stroke-width="1.4"/>
      <line x1="64" y1="70" x2="84" y2="82" stroke="${detail}" stroke-width="2"/>
    `;
  } else {
    // Accessory (belt / sunglasses)
    if (name.includes("sunglass")) {
      inner = `
        <rect x="24" y="60" width="46" height="30" rx="8" fill="${hex}" stroke="#111111" stroke-width="3"/>
        <rect x="90" y="60" width="46" height="30" rx="8" fill="${hex}" stroke="#111111" stroke-width="3"/>
        <path d="M70 70 Q80 64 90 70" fill="none" stroke="#111111" stroke-width="3"/>
      `;
    } else {
      inner = `
        <ellipse cx="80" cy="80" rx="52" ry="28" fill="none" stroke="${hex}" stroke-width="12"/>
        <rect x="22" y="66" width="22" height="28" rx="4" fill="#CBD5E1" stroke="#475569" stroke-width="2"/>
      `;
    }
  }

  return `<svg viewBox="0 0 160 155" width="${size}" height="${size}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">${inner}</svg>`;
}

function isLightHex(hex) {
  const c = hex.replace("#", "");
  if (c.length !== 6) return false;
  const r = parseInt(c.substr(0, 2), 16);
  const g = parseInt(c.substr(2, 2), 16);
  const b = parseInt(c.substr(4, 2), 16);
  return (r * 299 + g * 587 + b * 114) / 1000 > 180;
}
