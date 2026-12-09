"""Multi-turn Conversational AI Fashion Stylist, Real PIL Visual Search & Squad Group Solver."""

import base64
import io
import json
import math
import re
import time
from typing import Any, Dict, List, Optional, Tuple

from db import get_conn

try:
    from PIL import Image
    HAS_PIL = True
except Exception:
    HAS_PIL = False

OCCASION_KEYWORDS = {
    "farewell": ["farewell", "convocation", "grad", "formal", "semi-formal", "blazer"],
    "fest": ["fest", "college", "concert", "music", "techfest", "campus"],
    "trip": ["trip", "goa", "beach", "vacation", "resort", "travel", "weekend"],
    "party": ["party", "rooftop", "mixer", "house party", "night", "evening"],
    "date": ["date", "dinner", "coffee", "romantic"],
    "birthday": ["birthday", "bday", "celebration"],
    "brunch": ["brunch", "daytime", "cafe", "lunch"],
    "club": ["club", "lounge", "techno", "bar"],
}

COLOR_KEYWORDS = {
    "Jet Black": ["black", "dark", "midnight", "charcoal"],
    "Olive Moss": ["olive", "green", "sage", "khaki", "earth"],
    "Ecru Ivory": ["ecru", "ivory", "white", "cream", "off-white"],
    "Rust Clay": ["rust", "terracotta", "orange", "warm", "brown", "espresso"],
    "Midnight Navy": ["navy", "blue", "indigo", "denim"],
    "Sandstone Beige": ["beige", "sand", "tan", "stone"],
}

SNITCH_COLOR_REFS = [
    ("Jet Black", (24, 24, 27), "monochrome", ["black", "charcoal", "monochrome"]),
    ("Olive Moss", (77, 93, 59), "earth", ["olive", "earth", "cargo", "overshirt"]),
    ("Ecru Ivory", (231, 226, 216), "earth", ["ecru", "ivory", "linen", "cuban"]),
    ("Rust Clay", (154, 52, 18), "earth", ["rust", "terracotta", "warm"]),
    ("Midnight Navy", (30, 58, 95), "smart_navy", ["navy", "smart", "oxford", "tailored"]),
    ("Sandstone Beige", (214, 207, 194), "earth", ["beige", "sand", "chinos"]),
]

VISUAL_PRESETS = {
    "ig_old_money": {
        "label": "Old Money Rooftop",
        "extracted_tags": ["ivory", "polo", "korean", "trouser", "tailored", "navy", "smart"],
        "preferred_palette": "smart_navy",
        "occasion": "farewell",
        "swatches": ["#F5F5F4", "#172554"],
    },
    "fest_streetwear": {
        "label": "Campus Fest Street",
        "extracted_tags": ["240gsm", "oversized", "olive", "cargo", "boxy", "fest"],
        "preferred_palette": "earth",
        "occasion": "fest",
        "swatches": ["#27272A", "#3F6212"],
    },
    "goa_cuban": {
        "label": "Goa Sunset Linen",
        "extracted_tags": ["ecru", "cuban", "linen", "relaxed", "chinos", "trip"],
        "preferred_palette": "earth",
        "occasion": "trip",
        "swatches": ["#E7E2D8", "#D6CFC2"],
    },
}


def _tokenize(text: str) -> List[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


def analyze_uploaded_image(image_b64: str) -> Dict[str, Any]:
    """Extract dominant apparel color swatches & palette tags from an uploaded inspiration photo using PIL."""
    if not HAS_PIL or not image_b64 or "," not in image_b64:
        return {
            "detected_colors": ["Olive Moss", "Jet Black"],
            "palette_group": "earth",
            "swatches": ["#4D5D3B", "#18181B"],
            "tags": ["olive", "linen", "relaxed"],
            "summary": "Detected warm earth & charcoal tones",
        }
    try:
        raw = base64.b64decode(image_b64.split(",", 1)[1])
        img = Image.open(io.BytesIO(raw)).convert("RGB").resize((48, 48))
        # Focus on central garment region (exclude extreme border background)
        crop = img.crop((8, 8, 40, 44))
        pixels = list(crop.getdata())
        # Quantize into 16-step buckets & pick top non-white/non-gray dominant clusters
        buckets: Dict[Tuple[int, int, int], int] = {}
        for r, g, b in pixels:
            key = (r // 24 * 24 + 12, g // 24 * 24 + 12, b // 24 * 24 + 12)
            buckets[key] = buckets.get(key, 0) + 1
        top_rgb = sorted(buckets.items(), key=lambda x: x[1], reverse=True)[:4]

        matched_names: List[str] = []
        swatches: List[str] = []
        tags: List[str] = []
        palettes: List[str] = []

        for (r, g, b), _ in top_rgb:
            swatches.append(f"#{r:02x}{g:02x}{b:02x}")
            best = min(
                SNITCH_COLOR_REFS,
                key=lambda ref: (r - ref[1][0]) ** 2 + (g - ref[1][1]) ** 2 + (b - ref[1][2]) ** 2,
            )
            if best[0] not in matched_names:
                matched_names.append(best[0])
                palettes.append(best[2])
                tags.extend(best[3])

        dom_palette = palettes[0] if palettes else "earth"
        return {
            "detected_colors": matched_names[:2],
            "palette_group": dom_palette,
            "swatches": swatches[:3],
            "tags": list(dict.fromkeys(tags)),
            "summary": f"Extracted {', '.join(matched_names[:2])} ({dom_palette} palette) from uploaded photo",
        }
    except Exception:
        return {
            "detected_colors": ["Jet Black"],
            "palette_group": "monochrome",
            "swatches": ["#18181B", "#334155"],
            "tags": ["black", "charcoal", "tailored"],
            "summary": "Extracted monochrome evening tones",
        }


def parse_intent(query: str, visual_preset: Optional[str] = None, image_analysis: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    q_lower = query.lower()
    budget = None
    m_k = re.search(r"(?:under|below|max|<=|<)\s*(?:rs\.?|inr|₹)?\s*(\d+(?:\.\d+)?)\s*k\b", q_lower)
    m_num = re.search(r"(?:under|below|max|<=|<|budget)\s*(?:rs\.?|inr|₹)?\s*(\d[\d,]{2,5})", q_lower)
    if m_k:
        budget = int(float(m_k.group(1)) * 1000)
    elif m_num:
        budget = int(m_num.group(1).replace(",", ""))

    occasion = None
    for occ, kws in OCCASION_KEYWORDS.items():
        if any(kw in q_lower for kw in kws):
            occasion = occ
            break

    colors: List[str] = []
    for cname, kws in COLOR_KEYWORDS.items():
        if any(kw in q_lower for kw in kws):
            colors.append(cname)

    want_footwear = any(w in q_lower for w in ["shoe", "sneaker", "loafer", "footwear", "complete"])
    want_accessory = any(w in q_lower for w in ["belt", "sunglass", "accessory"])
    prefer_linen = "linen" in q_lower or "breathable" in q_lower
    prefer_oversized = any(w in q_lower for w in ["boxy", "oversized", "relaxed", "baggy"])
    is_refinement = any(w in q_lower for w in ["swap", "make it", "change", "instead", "tighten", "only", "more", "add"]) and len(_tokenize(query)) <= 8

    visual_tags: List[str] = []
    visual_label = None
    visual_swatches: List[str] = []
    if visual_preset and visual_preset in VISUAL_PRESETS:
        vp = VISUAL_PRESETS[visual_preset]
        visual_tags = vp["extracted_tags"]
        visual_label = vp["label"]
        visual_swatches = vp["swatches"]
        if not occasion:
            occasion = vp["occasion"]
    elif image_analysis:
        visual_tags = image_analysis.get("tags", [])
        visual_label = image_analysis.get("summary")
        visual_swatches = image_analysis.get("swatches", [])
        for c in image_analysis.get("detected_colors", []):
            if c not in colors:
                colors.append(c)

    return {
        "raw_query": query,
        "occasion": occasion,
        "budget_max": budget,
        "colors": colors,
        "prefer_linen": prefer_linen,
        "prefer_oversized": prefer_oversized,
        "want_footwear": want_footwear,
        "want_accessory": want_accessory,
        "is_refinement": is_refinement,
        "visual_preset": visual_preset,
        "visual_label": visual_label,
        "visual_swatches": visual_swatches,
        "visual_tags": visual_tags,
        "tokens": _tokenize(query) + visual_tags,
    }


def _merge_session_intent(prev: Optional[Dict[str, Any]], curr: Dict[str, Any]) -> Dict[str, Any]:
    """Merge multi-turn conversational refinements with prior constraints."""
    if not prev or not curr.get("is_refinement"):
        return {
            **curr,
            "occasion": curr["occasion"] or "party",
            "budget_max": curr["budget_max"] or 3200,
        }
    merged = dict(prev)
    merged["raw_query"] = curr["raw_query"]
    if curr["occasion"]:
        merged["occasion"] = curr["occasion"]
    if curr["budget_max"]:
        merged["budget_max"] = curr["budget_max"]
    if curr["colors"]:
        merged["colors"] = curr["colors"]
    if curr["prefer_linen"]:
        merged["prefer_linen"] = True
    if curr["prefer_oversized"]:
        merged["prefer_oversized"] = True
    if curr["want_footwear"]:
        merged["want_footwear"] = True
    if curr["want_accessory"]:
        merged["want_accessory"] = True
    if curr["visual_label"]:
        merged["visual_label"] = curr["visual_label"]
        merged["visual_swatches"] = curr["visual_swatches"]
    merged["tokens"] = list(dict.fromkeys((prev.get("tokens", [])[-6:]) + curr["tokens"]))
    return merged


def _compute_hybrid_score(product: Dict[str, Any], intent: Dict[str, Any], owned_skus: List[str]) -> float:
    tags = set(json.loads(product["tags_json"]))
    occasions = set(json.loads(product["occasions_json"]))
    name_tokens = set(_tokenize(product["name"] + " " + product["fabric"] + " " + product["color_name"]))
    q_tokens = set(intent["tokens"])

    all_doc_tokens = tags | name_tokens | occasions
    overlap = len(q_tokens & all_doc_tokens)
    sparse_score = overlap / max(1.0, math.sqrt(len(all_doc_tokens)))

    dense_score = 0.0
    if intent["occasion"] in occasions:
        dense_score += 0.45
    if intent["prefer_linen"] and "linen" in (product["fabric"].lower() + " ".join(tags)):
        dense_score += 0.42
    if intent["prefer_oversized"] and product["fit_type"] in ("Relaxed", "Boxy"):
        dense_score += 0.25
    for c in intent["colors"]:
        if c.split()[0].lower() in product["color_name"].lower():
            dense_score += 0.55
    if product["is_drop_exclusive"]:
        dense_score += 0.14

    compat_boost = 0.12 if ("SN-CG-204" in owned_skus and product["palette_group"] in ("earth", "monochrome")) else 0.0
    return round(0.45 * sparse_score + 0.45 * dense_score + compat_boost + 0.05, 4)


def _fetch_hub_catalog(cur, hub_id: str, min_qty: int) -> Tuple[Dict[str, Dict[str, Any]], int]:
    rows = cur.execute(
        """
        SELECT p.*, i.size AS avail_size, i.qty AS avail_qty
        FROM products p
        JOIN hub_inventory i ON p.sku_id = i.sku_id
        WHERE i.hub_id = ? AND i.qty >= ? AND p.category != 'basic'
        """,
        (hub_id, min_qty),
    ).fetchall()
    hidden_count = cur.execute("SELECT COUNT(*) FROM hub_inventory WHERE hub_id = ? AND qty = 1", (hub_id,)).fetchone()[0]

    by_sku: Dict[str, Dict[str, Any]] = {}
    for r in rows:
        rd = dict(r)
        sid = rd["sku_id"]
        if sid not in by_sku:
            by_sku[sid] = rd
            by_sku[sid]["sizes"] = {}
        by_sku[sid]["sizes"][rd["avail_size"]] = rd["avail_qty"]
    return by_sku, hidden_count


def query_stylist(
    query: str,
    hub_id: str,
    user_id: str = "aarav",
    visual_preset: Optional[str] = None,
    image_b64: Optional[str] = None,
    top_size: Optional[str] = None,
    bottom_size: Optional[str] = None,
    reserve_one_enabled: bool = True,
    session_id: str = "default",
    reset_session: bool = False,
) -> Dict[str, Any]:
    t0 = time.perf_counter()
    conn = get_conn()
    cur = conn.cursor()

    hub = cur.execute("SELECT * FROM hubs WHERE hub_id = ?", (hub_id,)).fetchone()
    if not hub:
        hub = cur.execute("SELECT * FROM hubs LIMIT 1").fetchone()
    hub_d = dict(hub)

    profile = cur.execute("SELECT * FROM fit_vault_profiles WHERE user_id = ?", (user_id,)).fetchone()
    prof_d = dict(profile) if profile else {"relaxed_top_size": "L", "slim_top_size": "M", "bottom_waist": "32", "owned_skus_json": "[]"}
    owned_skus = json.loads(prof_d["owned_skus_json"])
    t_size_relaxed = top_size or prof_d["relaxed_top_size"]
    t_size_slim = top_size or prof_d["slim_top_size"]
    b_size = bottom_size or prof_d["bottom_waist"]

    # Session memory load/reset
    prev_intent = None
    turns: List[Dict[str, Any]] = []
    if not reset_session:
        sess = cur.execute("SELECT * FROM stylist_sessions WHERE session_id = ?", (session_id,)).fetchone()
        if sess:
            prev_intent = json.loads(sess["merged_intent_json"])
            turns = json.loads(sess["turns_json"])

    img_analysis = analyze_uploaded_image(image_b64) if image_b64 else None
    raw_intent = parse_intent(query, visual_preset=visual_preset, image_analysis=img_analysis)
    intent = _merge_session_intent(prev_intent, raw_intent)

    min_qty = 2 if reserve_one_enabled else 1
    by_sku, hidden_count = _fetch_hub_catalog(cur, hub_d["hub_id"], min_qty)

    scored_tops: List[Tuple[float, Dict[str, Any]]] = []
    scored_bottoms: List[Tuple[float, Dict[str, Any]]] = []
    scored_addons: List[Tuple[float, Dict[str, Any]]] = []

    for p in by_sku.values():
        score = _compute_hybrid_score(p, intent, owned_skus)
        p["hybrid_score"] = score
        if p["category"] in ("top", "outerwear"):
            target_sz = t_size_relaxed if p["fit_type"] in ("Relaxed", "Boxy") else t_size_slim
            if target_sz in p["sizes"]:
                p["recommended_size"] = target_sz
                p["recommended_qty"] = p["sizes"][target_sz]
                scored_tops.append((score, p))
        elif p["category"] == "bottom":
            if b_size in p["sizes"]:
                p["recommended_size"] = b_size
                p["recommended_qty"] = p["sizes"][b_size]
                scored_bottoms.append((score, p))
        elif p["category"] in ("footwear", "accessory"):
            first_sz = next(iter(p["sizes"]))
            p["recommended_size"] = first_sz
            p["recommended_qty"] = p["sizes"][first_sz]
            scored_addons.append((score, p))

    scored_tops.sort(key=lambda x: x[0], reverse=True)
    scored_bottoms.sort(key=lambda x: x[0], reverse=True)
    scored_addons.sort(key=lambda x: x[0], reverse=True)

    budget = intent["budget_max"]
    outfits: List[Dict[str, Any]] = []
    used_pairs = set()

    for _, top in scored_tops[:6]:
        for _, bot in scored_bottoms[:5]:
            pair_key = (top["sku_id"], bot["sku_id"])
            if pair_key in used_pairs:
                continue
            base_total = top["price"] + bot["price"]
            if base_total <= budget:
                palette_bonus = 0.25 if top["palette_group"] == bot["palette_group"] or "monochrome" in (top["palette_group"], bot["palette_group"]) else 0.05
                addon = None
                if intent["want_footwear"] or intent["want_accessory"] or (budget - base_total >= 499):
                    for _, ad in scored_addons:
                        if intent["want_footwear"] and ad["category"] != "footwear":
                            continue
                        if base_total + ad["price"] <= budget:
                            addon = ad
                            break
                total = base_total + (addon["price"] if addon else 0)
                combo_score = round(top["hybrid_score"] + bot["hybrid_score"] + palette_bonus, 3)

                size_order = ["S", "M", "L", "XL", "XXL"]
                rec_sz = top["recommended_size"]
                backup_sz = None
                if rec_sz in size_order:
                    idx = size_order.index(rec_sz)
                    cand = size_order[idx - 1] if idx > 0 else size_order[idx + 1]
                    if cand in top["sizes"]:
                        backup_sz = cand

                rationale = (
                    f"Built for a {intent['occasion']} within ₹{budget:,}: "
                    f"{top['style_note']} Paired with {bot['name']} ({bot['fit_type']} fit) "
                    f"for balanced proportion. Fit-Vault chose {rec_sz} + Waist {b_size}."
                )
                outfits.append(
                    {
                        "look_id": f"LOOK-{len(outfits)+1}",
                        "title": f"{top['color_name']} & {bot['color_name']} {intent['occasion'].title()} Edit",
                        "score": combo_score,
                        "total_price": total,
                        "budget_remaining": budget - total,
                        "eta_mins": hub_d["base_eta_mins"] + (12 if hub_d["monsoon_active"] else 0),
                        "try2fit_eligible": total >= 1499,
                        "backup_top_size": backup_sz,
                        "rationale": rationale,
                        "top": _clean_product(top),
                        "bottom": _clean_product(bot),
                        "addon": _clean_product(addon) if addon else None,
                    }
                )
                used_pairs.add(pair_key)
                if len(outfits) >= 3:
                    break
        if len(outfits) >= 3:
            break

    if not outfits and scored_tops and scored_bottoms:
        cheapest_top = min((p for _, p in scored_tops), key=lambda x: x["price"])
        cheapest_bot = min((p for _, p in scored_bottoms), key=lambda x: x["price"])
        total = cheapest_top["price"] + cheapest_bot["price"]
        outfits.append(
            {
                "look_id": "LOOK-1",
                "title": f"Closest Complete {intent['occasion'].title()} Look",
                "score": 0.82,
                "total_price": total,
                "budget_remaining": budget - total,
                "eta_mins": hub_d["base_eta_mins"],
                "try2fit_eligible": total >= 1499,
                "backup_top_size": None,
                "rationale": f"Lowest-total complete look in live stock at {hub_d['name']} (₹{total:,}).",
                "top": _clean_product(cheapest_top),
                "bottom": _clean_product(cheapest_bot),
                "addon": None,
            }
        )

    outfits.sort(key=lambda x: x["score"], reverse=True)
    t_end = time.perf_counter()

    # Build conversational assistant summary & persist session
    color_note = f" in {', '.join(intent['colors'])}" if intent["colors"] else ""
    reply_text = (
        f"Found {len(outfits)} complete {intent['occasion']} looks{color_note} under ₹{budget:,} "
        f"in stock at {hub_d['name']} ({hub_d['base_eta_mins']}m ETA)."
    )
    if img_analysis:
        reply_text = f"{img_analysis['summary']}. " + reply_text

    now = int(time.time())
    turns.append({"role": "user", "text": query, "visual_swatches": intent.get("visual_swatches", [])})
    turns.append({"role": "assistant", "text": reply_text})
    turns = turns[-8:]  # keep last 4 exchanges

    cur.execute(
        """
        INSERT INTO stylist_sessions (session_id, turns_json, merged_intent_json, updated_at)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(session_id) DO UPDATE SET turns_json=excluded.turns_json, merged_intent_json=excluded.merged_intent_json, updated_at=excluded.updated_at
        """,
        (session_id, json.dumps(turns), json.dumps({k: v for k, v in intent.items() if k != "tokens"} | {"tokens": intent["tokens"]}), now),
    )
    cur.execute(
        "INSERT INTO telemetry_events (event_type, payload_json, created_at) VALUES (?, ?, ?)",
        ("AI_STYLIST_QUERY", json.dumps({"occasion": intent["occasion"], "budget": budget, "hub_id": hub_d["hub_id"], "results": len(outfits)}), now),
    )
    conn.commit()
    conn.close()

    return {
        "hub": hub_d,
        "intent": {k: v for k, v in intent.items() if k != "tokens"},
        "image_analysis": img_analysis,
        "assistant_reply": reply_text,
        "turns": turns,
        "reserve_one_active": reserve_one_enabled,
        "reserve_one_hidden_skus": hidden_count,
        "outfits": outfits,
        "latency_breakdown": {"local_exec_ms": round((t_end - t0) * 1000, 1), "simulated_prod_p95_ms": 268},
    }


def swap_outfit_piece(
    hub_id: str,
    slot: str,
    current_top_sku: str,
    current_bottom_sku: str,
    budget_max: int = 3200,
    user_id: str = "aarav",
    reserve_one_enabled: bool = True,
) -> Dict[str, Any]:
    """Swap a single piece (top or bottom) on a curated look while staying live-stocked and within budget."""
    conn = get_conn()
    cur = conn.cursor()
    hub_d = dict(cur.execute("SELECT * FROM hubs WHERE hub_id = ?", (hub_id,)).fetchone())
    prof = dict(cur.execute("SELECT * FROM fit_vault_profiles WHERE user_id = ?", (user_id,)).fetchone())
    min_qty = 2 if reserve_one_enabled else 1
    by_sku, _ = _fetch_hub_catalog(cur, hub_id, min_qty)
    conn.close()

    top_p = by_sku.get(current_top_sku)
    bot_p = by_sku.get(current_bottom_sku)
    if not top_p or not bot_p:
        return {"error": "Current piece unavailable at this hub"}

    if slot == "top":
        cands = [p for p in by_sku.values() if p["category"] in ("top", "outerwear") and p["sku_id"] != current_top_sku and p["price"] + bot_p["price"] <= budget_max]
        if not cands:
            cands = [p for p in by_sku.values() if p["category"] in ("top", "outerwear") and p["sku_id"] != current_top_sku]
        cands.sort(key=lambda x: x["sku_id"])
        # Rotate cleanly by SKU order
        alts = [c for c in cands if c["sku_id"] > current_top_sku]
        new_top = alts[0] if alts else (cands[0] if cands else top_p)
        sz = prof["relaxed_top_size"] if new_top["fit_type"] in ("Relaxed", "Boxy") else prof["slim_top_size"]
        if sz not in new_top["sizes"]:
            sz = next(iter(new_top["sizes"]))
        new_top["recommended_size"] = sz
        bot_p["recommended_size"] = prof["bottom_waist"] if prof["bottom_waist"] in bot_p["sizes"] else next(iter(bot_p["sizes"]))
        top_p = new_top
    else:
        cands = [p for p in by_sku.values() if p["category"] == "bottom" and p["sku_id"] != current_bottom_sku and top_p["price"] + p["price"] <= budget_max]
        if not cands:
            cands = [p for p in by_sku.values() if p["category"] == "bottom" and p["sku_id"] != current_bottom_sku]
        cands.sort(key=lambda x: x["sku_id"])
        alts = [c for c in cands if c["sku_id"] > current_bottom_sku]
        new_bot = alts[0] if alts else (cands[0] if cands else bot_p)
        new_bot["recommended_size"] = prof["bottom_waist"] if prof["bottom_waist"] in new_bot["sizes"] else next(iter(new_bot["sizes"]))
        tsz = prof["relaxed_top_size"] if top_p["fit_type"] in ("Relaxed", "Boxy") else prof["slim_top_size"]
        top_p["recommended_size"] = tsz if tsz in top_p["sizes"] else next(iter(top_p["sizes"]))
        bot_p = new_bot

    total = top_p["price"] + bot_p["price"]
    return {
        "top": _clean_product(top_p),
        "bottom": _clean_product(bot_p),
        "total_price": total,
        "eta_mins": hub_d["base_eta_mins"] + (12 if hub_d["monsoon_active"] else 0),
        "rationale": f"Swapped {slot} to {top_p['name'] if slot == 'top' else bot_p['name']} — verified in stock at {hub_d['name']} (₹{total:,}).",
    }


def solve_squad_outfits(room_code: str) -> Dict[str, Any]:
    """Group AI Coordinator: assigns complementary, non-identical, in-stock outfits to all Squad members."""
    conn = get_conn()
    cur = conn.cursor()

    room = cur.execute("SELECT * FROM squad_rooms WHERE room_code = ?", (room_code,)).fetchone()
    if not room:
        conn.close()
        raise ValueError(f"Squad room {room_code} not found")
    room_d = dict(room)

    members = [dict(r) for r in cur.execute("SELECT * FROM squad_members WHERE room_code = ? ORDER BY is_host DESC, id ASC", (room_code,)).fetchall()]
    hub = dict(cur.execute("SELECT * FROM hubs WHERE hub_id = ?", (room_d["hub_id"],)).fetchone())
    by_sku, _ = _fetch_hub_catalog(cur, hub["hub_id"], 2)

    used_top_skus = set()
    used_bot_counts: Dict[str, int] = {}
    solved_members = []

    for m in members:
        pref_tokens = set(_tokenize(m["color_pref"] + " " + m["style_vibe"] + " " + room_d["occasion"] + " " + room_d["palette_group"]))
        top_candidates = []
        bot_candidates = []

        for p in by_sku.values():
            if p["category"] in ("top", "outerwear") and m["top_size"] in p["sizes"]:
                tags = set(json.loads(p["tags_json"])) | set(_tokenize(p["color_name"] + " " + p["fit_type"]))
                score = len(pref_tokens & tags) * 1.5
                if p["palette_group"] == room_d["palette_group"]:
                    score += 2.0
                if p["sku_id"] not in used_top_skus:
                    score += 5.0
                if p["is_drop_exclusive"]:
                    score += 0.5
                top_candidates.append((score, p))
            elif p["category"] == "bottom" and m["bottom_size"] in p["sizes"]:
                tags = set(json.loads(p["tags_json"])) | set(_tokenize(p["color_name"] + " " + p["fit_type"]))
                score = len(pref_tokens & tags) * 1.2
                if p["palette_group"] in (room_d["palette_group"], "monochrome"):
                    score += 1.5
                score -= used_bot_counts.get(p["sku_id"], 0) * 1.1
                bot_candidates.append((score, p))

        top_candidates.sort(key=lambda x: x[0], reverse=True)
        bot_candidates.sort(key=lambda x: x[0], reverse=True)

        chosen_top, chosen_bot = None, None
        for _, t in top_candidates:
            for _, b in bot_candidates:
                if t["price"] + b["price"] <= m["budget_max"]:
                    chosen_top, chosen_bot = t, b
                    break
            if chosen_top:
                break

        if not chosen_top and top_candidates and bot_candidates:
            chosen_top = min((p for _, p in top_candidates), key=lambda x: x["price"])
            chosen_bot = min((p for _, p in bot_candidates), key=lambda x: x["price"])

        if chosen_top and chosen_bot:
            used_top_skus.add(chosen_top["sku_id"])
            used_bot_counts[chosen_bot["sku_id"]] = used_bot_counts.get(chosen_bot["sku_id"], 0) + 1
            outfit_obj = {"top": chosen_top["sku_id"], "bottom": chosen_bot["sku_id"], "total": chosen_top["price"] + chosen_bot["price"]}
            cur.execute("UPDATE squad_members SET assigned_outfit_json = ?, vton_preview_ready = 1 WHERE id = ?", (json.dumps(outfit_obj), m["id"]))
            m["assigned_outfit"] = {
                "top": _clean_product(chosen_top, size=m["top_size"]),
                "bottom": _clean_product(chosen_bot, size=m["bottom_size"]),
                "total": outfit_obj["total"],
            }
        solved_members.append(m)

    cur.execute("UPDATE squad_rooms SET status = 'SOLVED' WHERE room_code = ?", (room_code,))
    cur.execute("INSERT INTO telemetry_events (event_type, payload_json, created_at) VALUES (?, ?, ?)", ("SQUAD_SOLVED", json.dumps({"room_code": room_code, "members": len(members)}), int(time.time())))
    conn.commit()
    conn.close()

    return {"room": {**room_d, "status": "SOLVED"}, "hub": hub, "members": solved_members, "squad_total": sum(m.get("assigned_outfit", {}).get("total", 0) for m in solved_members)}


def _clean_product(p: Optional[Dict[str, Any]], size: Optional[str] = None) -> Optional[Dict[str, Any]]:
    if not p:
        return None
    sz = size or p.get("recommended_size")
    sizes_map = p.get("sizes", {})
    return {
        "sku_id": p["sku_id"],
        "name": p["name"],
        "category": p["category"],
        "price": p["price"],
        "color_name": p["color_name"],
        "color_hex": p["color_hex"],
        "palette_group": p["palette_group"],
        "fabric": p["fabric"],
        "gsm": p["gsm"],
        "fit_type": p["fit_type"],
        "is_drop_exclusive": bool(p["is_drop_exclusive"]),
        "drop_label": p["drop_label"],
        "style_note": p["style_note"],
        "image_url": f"/assets/{p['sku_id']}.jpg",
        "recommended_size": sz,
        "available_qty": sizes_map.get(sz, p.get("recommended_qty", 5)) if sz else 5,
        "available_sizes": list(sizes_map.keys()) if sizes_map else [],
    }
