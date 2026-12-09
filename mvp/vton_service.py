"""Lenskart-inspired AI Virtual Try-On simulation service with interactive layering, lighting & DPDP compliance."""

import base64
import io
import json
import os
import time
import uuid
from typing import Any, Dict, Optional

from db import get_conn

try:
    from PIL import Image, ImageDraw, ImageEnhance
    HAS_PIL = True
except Exception:
    HAS_PIL = False

ASSETS_DIR = os.path.join(os.path.dirname(__file__), "static", "assets")


def _extract_garment_rgba(sku_id: str, target_w: int, target_h: int) -> Optional["Image.Image"]:
    path = os.path.join(ASSETS_DIR, f"{sku_id}.jpg")
    if not os.path.isfile(path):
        return None
    src = Image.open(path).convert("RGBA")
    px = src.load()
    w, h = src.size
    min_x, min_y, max_x, max_y = w, h, 0, 0
    for y in range(h):
        for x in range(w):
            r, g, b, _ = px[x, y]
            dist = abs(r - 245) + abs(g - 243) + abs(b - 236)
            if dist > 38:
                if x < min_x: min_x = x
                if x > max_x: max_x = x
                if y < min_y: min_y = y
                if y > max_y: max_y = y
                alpha = min(255, int((dist - 38) * 6))
                px[x, y] = (r, g, b, max(215, alpha) if dist > 75 else alpha)
            else:
                px[x, y] = (r, g, b, 0)
    if max_x > min_x and max_y > min_y:
        src = src.crop((max(0, min_x - 4), max(0, min_y - 4), min(w, max_x + 4), min(h, max_y + 4)))
    return src.resize((target_w, target_h), Image.Resampling.LANCZOS)


def _apply_lighting_mood(img: "Image.Image", mood: str) -> "Image.Image":
    if mood == "evening":
        rgb = img.convert("RGB")
        rgb = ImageEnhance.Brightness(rgb).enhance(0.86)
        rgb = ImageEnhance.Contrast(rgb).enhance(1.12)
        return rgb.convert("RGBA")
    if mood == "resort":
        rgb = img.convert("RGB")
        r, g, b = rgb.split()
        r = ImageEnhance.Brightness(r).enhance(1.07)
        b = ImageEnhance.Brightness(b).enhance(0.93)
        return Image.merge("RGB", (r, g, b)).convert("RGBA")
    return img


def _generate_pil_composite(
    user_photo_b64: Optional[str],
    top_prod: Optional[Dict[str, Any]],
    bottom_prod: Optional[Dict[str, Any]],
    outerwear_prod: Optional[Dict[str, Any]],
    sample_label: str,
    fit_style: str = "untucked",
    scale_pct: int = 100,
    lighting_mood: str = "studio",
) -> str:
    if not HAS_PIL:
        return ""

    w, h = 480, 640
    canvas = None

    if user_photo_b64 and "," in user_photo_b64:
        try:
            raw = base64.b64decode(user_photo_b64.split(",", 1)[1])
            src = Image.open(io.BytesIO(raw)).convert("RGBA")
            src_ratio = src.width / max(1, src.height)
            target_ratio = w / h
            if src_ratio > target_ratio:
                nh = h
                nw = int(nh * src_ratio)
            else:
                nw = w
                nh = int(nw / src_ratio)
            src = src.resize((nw, nh), Image.Resampling.LANCZOS)
            canvas = src.crop(((nw - w) // 2, (nh - h) // 2, (nw - w) // 2 + w, (nh - h) // 2 + h))
        except Exception:
            canvas = None

    if canvas is None:
        model_file = "vton_model_2.jpg" if "Medium" in sample_label else "vton_model_1.jpg"
        m_path = os.path.join(ASSETS_DIR, model_file)
        if os.path.isfile(m_path):
            canvas = Image.open(m_path).convert("RGBA").resize((w, h), Image.Resampling.LANCZOS)
        else:
            canvas = Image.new("RGBA", (w, h), (243, 239, 232, 255))

    sc = max(0.85, min(1.15, scale_pct / 100.0))
    bot_w = int(172 * sc)
    bot_h = 255
    top_w = int(212 * sc)
    top_h = 178 if fit_style == "tucked" else 206

    def _paste_layered():
        if fit_style == "tucked":
            # Top sits underneath trouser waistband
            if top_prod:
                t_img = _extract_garment_rgba(top_prod["sku_id"], top_w, top_h)
                if t_img:
                    canvas.alpha_composite(t_img, ((w - top_w) // 2, 134))
            if bottom_prod:
                b_img = _extract_garment_rgba(bottom_prod["sku_id"], bot_w, bot_h)
                if b_img:
                    canvas.alpha_composite(b_img, ((w - bot_w) // 2, 304))
        else:
            # Untucked relaxed drape over waistband
            if bottom_prod:
                b_img = _extract_garment_rgba(bottom_prod["sku_id"], bot_w, bot_h)
                if b_img:
                    canvas.alpha_composite(b_img, ((w - bot_w) // 2, 322))
            if top_prod:
                t_img = _extract_garment_rgba(top_prod["sku_id"], top_w, top_h)
                if t_img:
                    canvas.alpha_composite(t_img, ((w - top_w) // 2, 134))

        if outerwear_prod:
            out_w = int(224 * sc)
            out_h = 216
            o_img = _extract_garment_rgba(outerwear_prod["sku_id"], out_w, out_h)
            if o_img:
                canvas.alpha_composite(o_img, ((w - out_w) // 2, 130))

    _paste_layered()
    canvas = _apply_lighting_mood(canvas, lighting_mood)

    draw = ImageDraw.Draw(canvas)
    draw.rectangle([14, h - 46, w - 14, h - 12], fill=(17, 17, 17, 218))
    draw.text((24, h - 40), f"SNITCH MIRROR | {fit_style.upper()} | {lighting_mood.upper()} LIGHT", fill=(250, 249, 246, 255))
    draw.text((24, h - 25), "Visual preview only - Fit backed by Fit Vault & Try-2-Fit", fill=(214, 211, 209, 255))

    buf = io.BytesIO()
    canvas.convert("RGB").save(buf, format="JPEG", quality=90)
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/jpeg;base64,{b64}"


def run_vton_preview(
    user_id: str,
    dpdp_consent: bool,
    top_sku: Optional[str],
    bottom_sku: Optional[str],
    outerwear_sku: Optional[str] = None,
    user_photo_b64: Optional[str] = None,
    sample_label: str = "Studio Model — Athletic Fit (5'10\")",
    fit_style: str = "untucked",
    scale_pct: int = 100,
    lighting_mood: str = "studio",
) -> Dict[str, Any]:
    if not dpdp_consent:
        raise PermissionError("Please enable photo privacy consent (DPDP) to preview garments on your photo.")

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

    preview_url = _generate_pil_composite(
        user_photo_b64, top_p, bot_p, out_p, sample_label,
        fit_style=fit_style, scale_pct=int(scale_pct), lighting_mood=lighting_mood,
    )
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
    cur.execute("UPDATE fit_vault_profiles SET dpdp_photo_consent = 1, updated_at = ? WHERE user_id = ?", (now, user_id))
    cur.execute("INSERT INTO telemetry_events (event_type, payload_json, created_at) VALUES (?, ?, ?)", ("VTON_PREVIEW_RENDERED", json.dumps({"session_id": session_id, "cost_inr": 5.10}), now))
    conn.commit()
    conn.close()

    return {
        "session_id": session_id,
        "preview_data_url": preview_url,
        "top": top_p,
        "bottom": bot_p,
        "outerwear": out_p,
        "fit_style": fit_style,
        "scale_pct": scale_pct,
        "lighting_mood": lighting_mood,
        "visual_disclaimer": "Visual Outfit Simulation Only: Shows color, styling harmony & drape on photo. Physical sizing is verified via Fit Vault & free Try-2-Fit.",
        "privacy": {"dpdp_compliant": True, "zero_model_training": True, "ttl_hours": 24, "expires_at": ttl_expires, "c2pa_watermarked": True},
        "economics": {"provider": "Vertex AI virtual-try-on-001 / FASHN Commercial VPC", "estimated_cost_inr": 5.10, "async_render_latency_s": 6.4},
    }


def purge_vton_photos(user_id: str) -> Dict[str, Any]:
    conn = get_conn()
    cur = conn.cursor()
    now = int(time.time())
    cur.execute("UPDATE vton_sessions SET preview_data_url = NULL, purged = 1 WHERE user_id = ?", (user_id,))
    cur.execute("UPDATE fit_vault_profiles SET dpdp_photo_consent = 0, updated_at = ? WHERE user_id = ?", (now, user_id))
    cur.execute("INSERT INTO telemetry_events (event_type, payload_json, created_at) VALUES (?, ?, ?)", ("DPDP_PHOTO_PURGED", json.dumps({"user_id": user_id}), now))
    conn.commit()
    conn.close()
    return {"purged": True, "user_id": user_id, "timestamp": now}
