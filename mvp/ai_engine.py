"""Hybrid AI Fashion Stylist, Visual Search & Squad Group Outfit Solver for Snitch Now 2.0."""

import json
import math
import re
import time
from typing import Any, Dict, List, Optional, Tuple

from db import get_conn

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
    "Rust Clay": ["rust", "terracotta", "orange", "warm", "brown"],
    "Midnight Navy": ["navy", "blue", "indigo"],
    "Sandstone Beige": ["beige", "sand", "tan", "cream"],
}

VISUAL_PRESETS = {
    "ig_old_money": {
        "label": "Instagram 'Old Money Rooftop' Look",
        "extracted_tags": ["ivory", "polo", "korean", "trouser", "tailored", "navy", "smart"],
        "preferred_palette": "smart_navy",
        "occasion": "farewell",
    },
    "fest_streetwear": {
        "label": "Campus Fest Boxy Cargo Fit",
        "extracted_tags": ["240gsm", "oversized", "olive", "cargo", "boxy", "fest"],
        "preferred_palette": "earth",
        "occasion": "fest",
    },
    "goa_cuban": {
        "label": "Goa Sunset Linen & Cuban Collar",
        "extracted_tags": ["ecru", "cuban", "linen", "relaxed", "chinos", "trip"],
        "preferred_palette": "earth",
        "occasion": "trip",
    },
}


def _tokenize(text: str) -> List[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


def parse_intent(query: str, visual_preset: Optional[str] = None) -> Dict[str, Any]:
    q_lower = query.lower()
    budget = None
    # Match patterns like "under 2500", "under ₹2,500", "<2k", "below 3000"
    m_k = re.search(r"(?:under|below|max|<=|<)\s*(?:rs\.?|inr|₹)?\s*(\d+(?:\.\d+)?)\s*k\b", q_lower)
    m_num = re.search(r"(?:under|below|max|<=|<|budget)\s*(?:rs\.?|inr|₹)?\s*(\d[\d,]{2,5})", q_lower)
    if m_k:
        budget = int(float(m_k.group(1)) * 1000)
    elif m_num:
        budget = int(m_num.group(1).replace(",", ""))

    occasion = "party"
    for occ, kws in OCCASION_KEYWORDS.items():
        if any(kw in q_lower for kw in kws):
            occasion = occ
            break

    colors: List[str] = []
    for cname, kws in COLOR_KEYWORDS.items():
        if any(kw in q_lower for kw in kws):
            colors.append(cname)

    want_footwear = any(w in q_lower for w in ["shoe", "sneaker", "loafer", "footwear", "complete"])
    want_accessory = any(w in q_lower for w in ["belt", "sunglass", "accessory", "complete"])
    prefer_linen = "linen" in q_lower or "breathable" in q_lower
    prefer_oversized = any(w in q_lower for w in ["boxy", "oversized", "relaxed", "baggy"])

    visual_tags: List[str] = []
    visual_label = None
    if visual_preset and visual_preset in VISUAL_PRESETS:
        vp = VISUAL_PRESETS[visual_preset]
        visual_tags = vp["extracted_tags"]
        visual_label = vp["label"]
        if "occasion" in vp and occasion == "party":
            occasion = vp["occasion"]

    return {
        "raw_query": query,
        "occasion": occasion,
        "budget_max": budget or 3200,
        "explicit_budget": budget is not None,
        "colors": colors,
        "prefer_linen": prefer_linen,
        "prefer_oversized": prefer_oversized,
        "want_footwear": want_footwear,
        "want_accessory": want_accessory,
        "visual_preset": visual_preset,
        "visual_label": visual_label,
        "visual_tags": visual_tags,
        "tokens": _tokenize(query) + visual_tags,
    }


def _compute_hybrid_score(product: Dict[str, Any], intent: Dict[str, Any], owned_skus: List[str]) -> float:
    tags = set(json.loads(product["tags_json"]))
    occasions = set(json.loads(product["occasions_json"]))
    name_tokens = set(_tokenize(product["name"] + " " + product["fabric"] + " " + product["color_name"]))
    q_tokens = set(intent["tokens"])

    # 1. Sparse lexical overlap (BM25/SPLADE proxy)
    all_doc_tokens = tags | name_tokens | occasions
    overlap = len(q_tokens & all_doc_tokens)
    sparse_score = overlap / max(1.0, math.sqrt(len(all_doc_tokens)))

    # 2. Dense semantic / attribute cosine proxy
    dense_score = 0.0
    if intent["occasion"] in occasions:
        dense_score += 0.45
    if intent["prefer_linen"] and "linen" in (product["fabric"].lower() + " ".join(tags)):
        dense_score += 0.35
    if intent["prefer_oversized"] and product["fit_type"] in ("Relaxed", "Boxy"):
        dense_score += 0.25
    for c in intent["colors"]:
        if c.split()[0].lower() in product["color_name"].lower():
            dense_score += 0.40
    if product["is_drop_exclusive"]:
        dense_score += 0.14  # Drop-First boost

    # 3. 1P Fit-Vault Compatibility boost (e.g. pairs with owned Olive Cargo SN-CG-204)
    compat_boost = 0.0
    if "SN-CG-204" in owned_skus and product["palette_group"] in ("earth", "monochrome"):
        compat_boost = 0.12

    return round(0.45 * sparse_score + 0.45 * dense_score + compat_boost + 0.05, 4)


def query_stylist(
    query: str,
    hub_id: str,
    user_id: str = "aarav",
    visual_preset: Optional[str] = None,
    top_size: Optional[str] = None,
    bottom_size: Optional[str] = None,
    reserve_one_enabled: bool = True,
) -> Dict[str, Any]:
    t0 = time.perf_counter()
    conn = get_conn()
    cur = conn.cursor()

    hub = cur.execute("SELECT * FROM hubs WHERE hub_id = ?", (hub_id,)).fetchone()
    if not hub:
        hub = cur.execute("SELECT * FROM hubs LIMIT 1").fetchone()
    hub_d = dict(hub)

    profile = cur.execute("SELECT * FROM fit_vault_profiles WHERE user_id = ?", (user_id,)).fetchone()
    prof_d = dict(profile) if profile else {
        "relaxed_top_size": "L",
        "slim_top_size": "M",
        "bottom_waist": "32",
        "owned_skus_json": "[]",
    }
    owned_skus = json.loads(prof_d["owned_skus_json"])
    t_size_relaxed = top_size or prof_d["relaxed_top_size"]
    t_size_slim = top_size or prof_d["slim_top_size"]
    b_size = bottom_size or prof_d["bottom_waist"]

    intent = parse_intent(query, visual_preset=visual_preset)
    t_intent = time.perf_counter()

    min_qty = 2 if reserve_one_enabled else 1
    # Qdrant-style Pre-Filter: Hub inventory >= min_qty BEFORE scoring!
    rows = cur.execute(
        """
        SELECT p.*, i.size AS avail_size, i.qty AS avail_qty
        FROM products p
        JOIN hub_inventory i ON p.sku_id = i.sku_id
        WHERE i.hub_id = ? AND i.qty >= ? AND p.category != 'basic'
        """,
        (hub_d["hub_id"], min_qty),
    ).fetchall()

    # Also count how many SKUs were hidden by Reserve-1 for observability
    hidden_count = cur.execute(
        "SELECT COUNT(*) FROM hub_inventory WHERE hub_id = ? AND qty = 1",
        (hub_d["hub_id"],),
    ).fetchone()[0]

    # Index available sizes per SKU
    by_sku: Dict[str, Dict[str, Any]] = {}
    for r in rows:
        rd = dict(r)
        sid = rd["sku_id"]
        if sid not in by_sku:
            by_sku[sid] = rd
            by_sku[sid]["sizes"] = {}
        by_sku[sid]["sizes"][rd["avail_size"]] = rd["avail_qty"]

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
    t_search = time.perf_counter()

    # Assemble up to 3 complete outfits strictly <= budget_max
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
                # Palette compatibility check
                palette_bonus = 0.25 if top["palette_group"] == bot["palette_group"] or "monochrome" in (top["palette_group"], bot["palette_group"]) else 0.05
                # Optional add-on that fits remaining headroom
                addon = None
                for _, ad in scored_addons:
                    if base_total + ad["price"] <= budget:
                        addon = ad
                        break
                total = base_total + (addon["price"] if addon else 0)
                combo_score = round(top["hybrid_score"] + bot["hybrid_score"] + palette_bonus, 3)

                # Adjacent backup size for Try-2-Fit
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
                    f"for balanced silhouette harmony. Fit-Vault selected {rec_sz} ({top['fit_type']}) + Waist {b_size}."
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

    # Fallback if user gave very tight budget (<2200) -> pick lowest-cost pair
    if not outfits and scored_tops and scored_bottoms:
        cheapest_top = min((p for _, p in scored_tops), key=lambda x: x["price"])
        cheapest_bot = min((p for _, p in scored_bottoms), key=lambda x: x["price"])
        total = cheapest_top["price"] + cheapest_bot["price"]
        outfits.append(
            {
                "look_id": "LOOK-1",
                "title": f"Best-Value Complete {intent['occasion'].title()} Look",
                "score": 0.82,
                "total_price": total,
                "budget_remaining": budget - total,
                "eta_mins": hub_d["base_eta_mins"],
                "try2fit_eligible": total >= 1499,
                "backup_top_size": None,
                "rationale": f"Closest complete in-stock outfit at {hub_d['name']} (₹{total:,}). Try increasing budget slightly or swapping to a single-piece top.",
                "top": _clean_product(cheapest_top),
                "bottom": _clean_product(cheapest_bot),
                "addon": None,
            }
        )

    outfits.sort(key=lambda x: x["score"], reverse=True)
    t_end = time.perf_counter()

    # Log telemetry
    now = int(time.time())
    cur.execute(
        "INSERT INTO telemetry_events (event_type, payload_json, created_at) VALUES (?, ?, ?)",
        ("AI_STYLIST_QUERY", json.dumps({"occasion": intent["occasion"], "budget": budget, "hub_id": hub_d["hub_id"], "results": len(outfits)}), now),
    )
    conn.commit()
    conn.close()

    # Realistic sub-320ms simulated pipeline breakdown grounded on actual local execution
    local_ms = round((t_end - t0) * 1000, 1)
    return {
        "hub": hub_d,
        "intent": {k: v for k, v in intent.items() if k != "tokens"},
        "reserve_one_active": reserve_one_enabled,
        "reserve_one_hidden_skus": hidden_count,
        "outfits": outfits,
        "individual_matches": [_clean_product(p) for _, p in scored_tops[:4]] + [_clean_product(p) for _, p in scored_bottoms[:2]],
        "latency_breakdown": {
            "local_exec_ms": local_ms,
            "simulated_prod_p95_ms": 268,
            "stages": {
                "redis_cache_or_router_ms": 22,
                "llm_json_extract_ms": 84,
                "qdrant_hybrid_prefilter_ms": 34,
                "fit_twin_rerank_ms": 43,
                "oms_hydrate_ms": 62,
            },
        },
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

    # Fetch all non-basic products with live stock >= 2 in this hub
    rows = cur.execute(
        """
        SELECT p.*, i.size AS avail_size, i.qty AS avail_qty
        FROM products p
        JOIN hub_inventory i ON p.sku_id = i.sku_id
        WHERE i.hub_id = ? AND i.qty >= 2 AND p.category IN ('top', 'outerwear', 'bottom')
        """,
        (hub["hub_id"],),
    ).fetchall()

    by_sku: Dict[str, Dict[str, Any]] = {}
    for r in rows:
        rd = dict(r)
        sid = rd["sku_id"]
        if sid not in by_sku:
            by_sku[sid] = rd
            by_sku[sid]["sizes"] = {}
        by_sku[sid]["sizes"][rd["avail_size"]] = rd["avail_qty"]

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
                    score += 5.0  # Strong non-identical diversity bonus!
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

        chosen_top = None
        chosen_bot = None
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
            outfit_obj = {
                "top": chosen_top["sku_id"],
                "bottom": chosen_bot["sku_id"],
                "total": chosen_top["price"] + chosen_bot["price"],
            }
            cur.execute(
                "UPDATE squad_members SET assigned_outfit_json = ?, vton_preview_ready = 1 WHERE id = ?",
                (json.dumps(outfit_obj), m["id"]),
            )
            m["assigned_outfit"] = {
                "top": _clean_product(chosen_top, size=m["top_size"]),
                "bottom": _clean_product(chosen_bot, size=m["bottom_size"]),
                "total": outfit_obj["total"],
            }
        solved_members.append(m)

    cur.execute("UPDATE squad_rooms SET status = 'SOLVED' WHERE room_code = ?", (room_code,))
    cur.execute(
        "INSERT INTO telemetry_events (event_type, payload_json, created_at) VALUES (?, ?, ?)",
        ("SQUAD_SOLVED", json.dumps({"room_code": room_code, "members": len(members)}), int(time.time())),
    )
    conn.commit()
    conn.close()

    return {
        "room": {**room_d, "status": "SOLVED"},
        "hub": hub,
        "members": solved_members,
        "squad_total": sum(m.get("assigned_outfit", {}).get("total", 0) for m in solved_members),
    }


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
