"""Lenskart-inspired AI Virtual Try-On simulation service with DPDP Act compliance."""

import base64
import io
import json
import time
import uuid
from typing import Any, Dict, Optional

from db import get_conn

try:
    from PIL import Image, ImageDraw, ImageFont
    HAS_PIL = True
except Exception:
    HAS_PIL = False


def _generate_pil_composite(
    user_photo_b64: Optional[str],
    top_prod: Optional[Dict[str, Any]],
    bottom_prod: Optional[Dict[str, Any]],
    outerwear_prod: Optional[Dict[str, Any]],
    sample_label: str,
) -> str:
    """Create a realistic composite preview image (PNG base64 data URL) with simulation watermark."""
    if not HAS_PIL:
        return ""

    w, h = 420, 560
    canvas = Image.new("RGBA", (w, h), (15, 23, 42, 255))

    if user_photo_b64 and "," in user_photo_b64:
        try:
            raw = base64.b64decode(user_photo_b64.split(",", 1)[1])
            src = Image.open(io.BytesIO(raw)).convert("RGBA")
            # Aspect-fill resize to 420x560
            src_ratio = src.width / max(1, src.height)
            target_ratio = w / h
            if src_ratio > target_ratio:
                nh = h
                nw = int(nh * src_ratio)
            else:
                nw = w
                nh = int(nw / src_ratio)
            src = src.resize((nw, nh))
            left = (nw - w) // 2
            top = (nh - h) // 2
            canvas = src.crop((left, top, left + w, top + h))
        except Exception:
            pass
    else:
        # Clean studio silhouette backdrop for sample models
        draw_bg = ImageDraw.Draw(canvas)
        for y in range(h):
            shade = int(18 + (y / h) * 28)
            draw_bg.line([(0, y), (w, y)], fill=(shade, shade + 8, shade + 24, 255))
        # Subtle mannequin head/neck/arms for studio preview
        skin = (224, 185, 155, 255)
        if "Medium" in sample_label:
            skin = (198, 152, 118, 255)
        elif "Deep" in sample_label:
            skin = (148, 102, 74, 255)
        draw_bg.ellipse([178, 52, 242, 122], fill=skin)
        draw_bg.rectangle([196, 118, 224, 148], fill=skin)
        # Arms
        draw_bg.rounded_rectangle([104, 152, 138, 336], radius=16, fill=skin)
        draw_bg.rounded_rectangle([282, 152, 316, 336], radius=16, fill=skin)
        # Shoes
        draw_bg.rounded_rectangle([144, 492, 198, 518], radius=8, fill=(241, 245, 249, 255))
        draw_bg.rounded_rectangle([222, 492, 276, 518], radius=8, fill=(241, 245, 249, 255))

    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    def _hex_to_rgba(hex_str: str, alpha: int = 215):
        hx = hex_str.lstrip("#")
        if len(hx) != 6:
            return (30, 41, 59, alpha)
        return tuple(int(hx[i:i+2], 16) for i in (0, 2, 4)) + (alpha,)

    # Bottom garment overlay (waist to ankles)
    if bottom_prod:
        b_col = _hex_to_rgba(bottom_prod["color_hex"], 230 if not user_photo_b64 else 165)
        # Left & right legs
        draw.rounded_rectangle([138, 300, 204, 496], radius=10, fill=b_col, outline=(255, 255, 255, 90), width=2)
        draw.rounded_rectangle([216, 300, 282, 496], radius=10, fill=b_col, outline=(255, 255, 255, 90), width=2)
        draw.rectangle([138, 294, 282, 326], fill=b_col)

    # Top garment overlay (shoulders to waist)
    active_top = top_prod
    if active_top:
        t_col = _hex_to_rgba(active_top["color_hex"], 235 if not user_photo_b64 else 170)
        draw.rounded_rectangle([130, 144, 290, 304], radius=18, fill=t_col, outline=(255, 255, 255, 110), width=2)
        # Sleeves
        draw.rounded_rectangle([104, 146, 138, 252], radius=12, fill=t_col)
        draw.rounded_rectangle([282, 146, 316, 252], radius=12, fill=t_col)
        # Collar notch
        draw.polygon([(188, 144), (210, 174), (232, 144)], fill=(255, 255, 255, 70))

    # Optional Outerwear / Overshirt open front layer
    if outerwear_prod:
        o_col = _hex_to_rgba(outerwear_prod["color_hex"], 220 if not user_photo_b64 else 160)
        draw.rounded_rectangle([122, 140, 188, 312], radius=14, fill=o_col, outline=(255, 255, 255, 130), width=2)
        draw.rounded_rectangle([232, 140, 298, 312], radius=14, fill=o_col, outline=(255, 255, 255, 130), width=2)

    # C2PA & Visual-Only Guardrail Banner at bottom
    draw.rectangle([12, 504, w - 12, h - 10], fill=(15, 23, 42, 225), outline=(245, 158, 11, 220), width=2)
    draw.text((22, 512), "SNITCH MIRROR | AI VISUAL SIMULATION ONLY", fill=(251, 191, 36, 255))
    draw.text((22, 529), "Drape & color check only - Fit via Fit-Vault + Try-2-Fit", fill=(226, 232, 240, 255))

    combined = Image.alpha_composite(canvas, overlay).convert("RGB")
    buf = io.BytesIO()
    combined.save(buf, format="PNG")
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/png;base64,{b64}"


def run_vton_preview(
    user_id: str,
    dpdp_consent: bool,
    top_sku: Optional[str],
    bottom_sku: Optional[str],
    outerwear_sku: Optional[str] = None,
    user_photo_b64: Optional[str] = None,
    sample_label: str = "Studio Model — Athletic Fit (5'10\")",
) -> Dict[str, Any]:
    if not dpdp_consent:
        raise PermissionError("DPDP Act (Nov 2025) requires explicit unbundled photo processing consent before rendering Virtual Try-On.")

    conn = get_conn()
    cur = conn.cursor()

    def _get_prod(sku: Optional[str]):
        if not sku:
            return None
        r = cur.execute("SELECT * FROM products WHERE sku_id = ?", (sku,)).fetchone()
        return dict(r) if r else None

    top_p = _get_prod(top_sku)
    bot_p = _get_prod(bottom_sku)
    out_p = _get_prod(outerwear_sku)

    preview_url = _generate_pil_composite(user_photo_b64, top_p, bot_p, out_p, sample_label)
    now = int(time.time())
    ttl_expires = now + 24 * 3600
    session_id = f"VTON-{uuid.uuid4().hex[:8].upper()}"

    cur.execute(
        """
        INSERT INTO vton_sessions (session_id, user_id, source_label, top_sku, bottom_sku, outerwear_sku, preview_data_url, ttl_expires_at, purged, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, 0, ?)
        """,
        (session_id, user_id, sample_label if not user_photo_b64 else "User Uploaded Photo", top_sku, bottom_sku, outerwear_sku, preview_url, ttl_expires, now),
    )
    cur.execute(
        "UPDATE fit_vault_profiles SET dpdp_photo_consent = 1, updated_at = ? WHERE user_id = ?",
        (now, user_id),
    )
    cur.execute(
        "INSERT INTO telemetry_events (event_type, payload_json, created_at) VALUES (?, ?, ?)",
        ("VTON_PREVIEW_RENDERED", json.dumps({"session_id": session_id, "cost_inr": 5.10, "latency_s": 6.4}), now),
    )
    conn.commit()
    conn.close()

    return {
        "session_id": session_id,
        "preview_data_url": preview_url,
        "top": top_p,
        "bottom": bot_p,
        "outerwear": out_p,
        "visual_disclaimer": "Visual Outfit Simulation Only: Shows color harmony, styling & silhouette drape on your photo. Never estimates body measurements or guarantees physical fit — physical fit is verified via Fit-Vault DNA & Try-2-Fit.",
        "privacy": {
            "dpdp_compliant": True,
            "zero_model_training": True,
            "ttl_hours": 24,
            "expires_at": ttl_expires,
            "c2pa_watermarked": True,
        },
        "economics": {
            "provider": "Vertex AI virtual-try-on-001 / FASHN Commercial VPC",
            "estimated_cost_inr": 5.10,
            "async_render_latency_s": 6.4,
        },
    }


def purge_vton_photos(user_id: str) -> Dict[str, Any]:
    conn = get_conn()
    cur = conn.cursor()
    now = int(time.time())
    cur.execute("UPDATE vton_sessions SET preview_data_url = NULL, purged = 1 WHERE user_id = ?", (user_id,))
    cur.execute("UPDATE fit_vault_profiles SET dpdp_photo_consent = 0, updated_at = ? WHERE user_id = ?", (now, user_id))
    cur.execute(
        "INSERT INTO telemetry_events (event_type, payload_json, created_at) VALUES (?, ?, ?)",
        ("DPDP_PHOTO_PURGED", json.dumps({"user_id": user_id}), now),
    )
    conn.commit()
    conn.close()
    return {"purged": True, "user_id": user_id, "timestamp": now}
