"""Zero-dependency Python ThreadingHTTPServer for Snitch Now 2.0 Localhost MVP."""

import json
import mimetypes
import os
import re
import time
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, Dict, List, Optional
from urllib.parse import parse_qs, urlparse

from ai_engine import query_stylist, solve_squad_outfits, swap_outfit_piece
from db import get_conn, init_db
from vton_service import HAS_PIL, purge_vton_photos, run_vton_preview

STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
PORT = int(os.environ.get("SNITCH_MVP_PORT", "8080"))


def compute_snitch_now_cm2(kept_aov: int) -> int:
    """Exact CM2 formula matching the 12-page financial model."""
    gm = 0.58 * kept_aov
    net_3pl = 90 if kept_aov >= 1499 else (105 - 49)  # free >=1499, else Rs 49 fee
    pick_pack = 35
    pg_fee = 0.02 * kept_aov
    ai_vton = 22
    post_returns = 0.025 * kept_aov
    return round(gm - net_3pl - pick_pack - pg_fee - ai_vton - post_returns)


class SnitchHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, format: str, *args: Any) -> None:
        # Keep console output crisp and readable
        pass

    def _send_json(self, data: Any, status: int = 200) -> None:
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self) -> Dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0:
            return {}
        raw = self.rfile.read(length)
        return json.loads(raw.decode("utf-8"))

    def do_OPTIONS(self) -> None:
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path
        qs = parse_qs(parsed.query)

        if path == "/api/health":
            conn = get_conn()
            counts = {
                "hubs": conn.execute("SELECT COUNT(*) FROM hubs").fetchone()[0],
                "products": conn.execute("SELECT COUNT(*) FROM products").fetchone()[0],
                "squad_rooms": conn.execute("SELECT COUNT(*) FROM squad_rooms").fetchone()[0],
                "orders": conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0],
            }
            conn.close()
            return self._send_json({"status": "ok", "port": PORT, "pil_vton_ready": HAS_PIL, "counts": counts})

        if path == "/api/hubs":
            conn = get_conn()
            hubs = [dict(r) for r in conn.execute("SELECT * FROM hubs ORDER BY city, hub_type").fetchall()]
            conn.close()
            return self._send_json({"hubs": hubs})

        if path == "/api/catalog":
            hub_id = qs.get("hub_id", ["BLR-IND-04"])[0]
            drop_only = qs.get("drop_only", ["0"])[0] == "1"
            reserve_one = qs.get("reserve_one", ["1"])[0] == "1"
            min_qty = 2 if reserve_one else 1
            conn = get_conn()
            rows = conn.execute(
                """
                SELECT p.*, i.size, i.qty
                FROM products p
                JOIN hub_inventory i ON p.sku_id = i.sku_id
                WHERE i.hub_id = ? AND i.qty >= ?
                """,
                (hub_id, min_qty),
            ).fetchall()
            hidden_reserve = conn.execute(
                "SELECT p.sku_id, p.name, i.size, i.qty FROM products p JOIN hub_inventory i ON p.sku_id = i.sku_id WHERE i.hub_id = ? AND i.qty = 1",
                (hub_id,),
            ).fetchall()
            conn.close()

            prods: Dict[str, Dict[str, Any]] = {}
            for r in rows:
                d = dict(r)
                if drop_only and not d["is_drop_exclusive"]:
                    continue
                sid = d["sku_id"]
                if sid not in prods:
                    prods[sid] = {
                        "sku_id": sid,
                        "name": d["name"],
                        "category": d["category"],
                        "price": d["price"],
                        "color_name": d["color_name"],
                        "color_hex": d["color_hex"],
                        "palette_group": d["palette_group"],
                        "fabric": d["fabric"],
                        "gsm": d["gsm"],
                        "fit_type": d["fit_type"],
                        "occasions": json.loads(d["occasions_json"]),
                        "is_drop_exclusive": bool(d["is_drop_exclusive"]),
                        "drop_label": d["drop_label"],
                        "style_note": d["style_note"],
                        "image_url": f"/assets/{sid}.jpg",
                        "sizes": {},
                    }
                prods[sid]["sizes"][d["size"]] = d["qty"]
            return self._send_json({
                "hub_id": hub_id,
                "reserve_one_active": reserve_one,
                "hidden_by_reserve_one": [dict(h) for h in hidden_reserve],
                "products": list(prods.values()),
            })

        if path == "/api/fit-vault":
            conn = get_conn()
            prof = conn.execute("SELECT * FROM fit_vault_profiles WHERE user_id = 'aarav'").fetchone()
            vtons = conn.execute(
                "SELECT session_id, source_label, top_sku, bottom_sku, outerwear_sku, preview_data_url, ttl_expires_at, purged, created_at FROM vton_sessions WHERE user_id = 'aarav' AND purged = 0 ORDER BY created_at DESC LIMIT 6"
            ).fetchall()
            conn.close()
            p = dict(prof) if prof else {}
            if p:
                p["owned_skus"] = json.loads(p["owned_skus_json"])
            return self._send_json({"profile": p, "vton_history": [dict(v) for v in vtons]})

        if path == "/api/squads":
            conn = get_conn()
            rooms = [dict(r) for r in conn.execute("SELECT * FROM squad_rooms ORDER BY created_at DESC").fetchall()]
            conn.close()
            return self._send_json({"rooms": rooms})

        m_squad = re.match(r"^/api/squads/([A-Za-z0-9_-]+)$", path)
        if m_squad:
            code = m_squad.group(1).upper()
            return self._send_json(self._get_squad_detail(code))

        if path == "/api/orders":
            conn = get_conn()
            rows = [dict(r) for r in conn.execute("SELECT * FROM orders ORDER BY created_at DESC LIMIT 20").fetchall()]
            for r in rows:
                r["items"] = json.loads(r["items_json"])
                r["backup_sku"] = json.loads(r["backup_sku_json"]) if r["backup_sku_json"] else None
            conn.close()
            return self._send_json({"orders": rows})

        if path == "/api/metrics":
            return self._send_json(self._build_metrics_payload())

        # Serve static frontend
        return self._serve_static(path)

    def do_POST(self) -> None:
        path = urlparse(self.path).path
        try:
            body = self._read_json()
        except Exception:
            return self._send_json({"error": "Invalid JSON body"}, 400)

        if path == "/api/hubs/toggle-monsoon":
            hub_id = body.get("hub_id", "BLR-IND-04")
            conn = get_conn()
            row = conn.execute("SELECT monsoon_active FROM hubs WHERE hub_id = ?", (hub_id,)).fetchone()
            if not row:
                conn.close()
                return self._send_json({"error": "Hub not found"}, 404)
            new_state = 0 if row["monsoon_active"] else 1
            new_radius = 2.5 if new_state else 4.0
            conn.execute("UPDATE hubs SET monsoon_active = ?, radius_km = ? WHERE hub_id = ?", (new_state, new_radius, hub_id))
            conn.commit()
            hub = dict(conn.execute("SELECT * FROM hubs WHERE hub_id = ?", (hub_id,)).fetchone())
            conn.close()
            return self._send_json({"hub": hub})

        if path == "/api/stylist/query":
            res = query_stylist(
                query=body.get("query", "I need a complete outfit for a college farewell under 2500"),
                hub_id=body.get("hub_id", "BLR-IND-04"),
                user_id=body.get("user_id", "aarav"),
                visual_preset=body.get("visual_preset"),
                image_b64=body.get("image_b64"),
                top_size=body.get("top_size"),
                bottom_size=body.get("bottom_size"),
                reserve_one_enabled=body.get("reserve_one", True),
                session_id=body.get("session_id", "default"),
                reset_session=bool(body.get("reset_session", False)),
            )
            return self._send_json(res)

        if path == "/api/stylist/swap-piece":
            res = swap_outfit_piece(
                hub_id=body.get("hub_id", "BLR-IND-04"),
                slot=body.get("slot", "top"),
                current_top_sku=body.get("top_sku", ""),
                current_bottom_sku=body.get("bottom_sku", ""),
                budget_max=int(body.get("budget_max", 3200)),
                reserve_one_enabled=bool(body.get("reserve_one", True)),
            )
            return self._send_json(res)

        if path == "/api/stylist/reset":
            conn = get_conn()
            conn.execute("DELETE FROM stylist_sessions WHERE session_id = ?", (body.get("session_id", "default"),))
            conn.commit()
            conn.close()
            return self._send_json({"reset": True})

        if path == "/api/vton/preview":
            try:
                res = run_vton_preview(
                    user_id=body.get("user_id", "aarav"),
                    dpdp_consent=bool(body.get("dpdp_consent", False)),
                    top_sku=body.get("top_sku"),
                    bottom_sku=body.get("bottom_sku"),
                    outerwear_sku=body.get("outerwear_sku"),
                    user_photo_b64=body.get("user_photo_b64"),
                    sample_label=body.get("sample_label", "Studio Model — Athletic Fit (5'10\")"),
                    fit_style=body.get("fit_style", "untucked"),
                    scale_pct=int(body.get("scale_pct", 100)),
                    lighting_mood=body.get("lighting_mood", "studio"),
                )
                return self._send_json(res)
            except PermissionError as e:
                return self._send_json({"error": str(e)}, 403)

        if path == "/api/squads":
            title = body.get("title", "Weekend Rooftop Squad")
            occasion = body.get("occasion", "party")
            theme = body.get("theme", "Earth-Tone & Charcoal Smart Casual")
            palette_group = body.get("palette_group", "earth")
            hub_id = body.get("hub_id", "BLR-IND-04")
            host_name = body.get("host_name", "Rohan")
            code = f"{occasion[:4].upper()}-{uuid.uuid4().hex[:4].upper()}"
            now = int(time.time())
            conn = get_conn()
            conn.execute(
                "INSERT INTO squad_rooms (room_code, title, occasion, theme, palette_group, hub_id, host_name, status, created_at) VALUES (?,?,?,?,?,?,?,?,?)",
                (code, title, occasion, theme, palette_group, hub_id, host_name, "OPEN", now),
            )
            conn.execute(
                """
                INSERT INTO squad_members (room_code, member_name, is_host, top_size, bottom_size, color_pref, style_vibe, budget_max, pay_mode)
                VALUES (?, ?, 1, ?, ?, ?, ?, ?, ?)
                """,
                (
                    code,
                    host_name,
                    body.get("top_size", "M"),
                    body.get("bottom_size", "32"),
                    body.get("color_pref", "Black / Olive"),
                    body.get("style_vibe", "Relaxed"),
                    int(body.get("budget_max", 2600)),
                    body.get("pay_mode", "split_upi"),
                ),
            )
            conn.commit()
            conn.close()
            solve_squad_outfits(code)
            return self._send_json(self._get_squad_detail(code), 201)

        m_join = re.match(r"^/api/squads/([A-Za-z0-9_-]+)/join$", path)
        if m_join:
            code = m_join.group(1).upper()
            conn = get_conn()
            room = conn.execute("SELECT * FROM squad_rooms WHERE room_code = ?", (code,)).fetchone()
            if not room:
                conn.close()
                return self._send_json({"error": "Squad room not found"}, 404)
            conn.execute(
                """
                INSERT INTO squad_members (room_code, member_name, is_host, top_size, bottom_size, color_pref, style_vibe, budget_max, pay_mode)
                VALUES (?, ?, 0, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(room_code, member_name) DO UPDATE SET
                  top_size=excluded.top_size, bottom_size=excluded.bottom_size,
                  color_pref=excluded.color_pref, style_vibe=excluded.style_vibe,
                  budget_max=excluded.budget_max, pay_mode=excluded.pay_mode
                """,
                (
                    code,
                    body.get("member_name", f"Friend-{uuid.uuid4().hex[:3]}"),
                    body.get("top_size", "L"),
                    body.get("bottom_size", "32"),
                    body.get("color_pref", "Ecru / Earth"),
                    body.get("style_vibe", "Relaxed"),
                    int(body.get("budget_max", 2600)),
                    body.get("pay_mode", "split_upi"),
                ),
            )
            conn.commit()
            conn.close()
            solve_squad_outfits(code)
            return self._send_json(self._get_squad_detail(code))

        m_solve = re.match(r"^/api/squads/([A-Za-z0-9_-]+)/solve$", path)
        if m_solve:
            code = m_solve.group(1).upper()
            try:
                solved = solve_squad_outfits(code)
                return self._send_json(solved)
            except ValueError as e:
                return self._send_json({"error": str(e)}, 404)

        m_scout = re.match(r"^/api/squads/([A-Za-z0-9_-]+)/checkout$", path)
        if m_scout:
            code = m_scout.group(1).upper()
            return self._checkout_squad(code)

        m_vote = re.match(r"^/api/squads/([A-Za-z0-9_-]+)/vote$", path)
        if m_vote:
            code = m_vote.group(1).upper()
            member = body.get("member_name", "")
            conn = get_conn()
            conn.execute("UPDATE squad_members SET votes = votes + 1 WHERE room_code = ? AND member_name = ?", (code, member))
            conn.commit()
            conn.close()
            return self._send_json(self._get_squad_detail(code))

        m_swap = re.match(r"^/api/squads/([A-Za-z0-9_-]+)/swap$", path)
        if m_swap:
            code = m_swap.group(1).upper()
            member_name = body.get("member_name", "")
            return self._swap_squad_member(code, member_name)

        m_member = re.match(r"^/api/squads/([A-Za-z0-9_-]+)/member$", path)
        if m_member:
            code = m_member.group(1).upper()
            member_name = body.get("member_name", "")
            conn = get_conn()
            if "pay_mode" in body:
                conn.execute("UPDATE squad_members SET pay_mode = ? WHERE room_code = ? AND member_name = ?", (body["pay_mode"], code, member_name))
            if "budget_max" in body:
                conn.execute("UPDATE squad_members SET budget_max = ? WHERE room_code = ? AND member_name = ?", (int(body["budget_max"]), code, member_name))
            conn.commit()
            conn.close()
            if "budget_max" in body:
                solve_squad_outfits(code)
            return self._send_json(self._get_squad_detail(code))

        m_render = re.match(r"^/api/squads/([A-Za-z0-9_-]+)/render-previews$", path)
        if m_render:
            code = m_render.group(1).upper()
            return self._render_squad_previews(code)

        if path == "/api/orders/checkout":
            return self._checkout_solo(body)

        m_settle = re.match(r"^/api/orders/([A-Za-z0-9_-]+)/settle$", path)
        if m_settle:
            return self._settle_try2fit(m_settle.group(1), body.get("outcome", "keep_primary"))

        if path == "/api/fit-vault":
            conn = get_conn()
            now = int(time.time())
            conn.execute(
                """
                UPDATE fit_vault_profiles
                SET relaxed_top_size = ?, slim_top_size = ?, bottom_waist = ?, updated_at = ?
                WHERE user_id = 'aarav'
                """,
                (
                    body.get("relaxed_top_size", "L"),
                    body.get("slim_top_size", "M"),
                    body.get("bottom_waist", "32"),
                    now,
                ),
            )
            conn.commit()
            prof = dict(conn.execute("SELECT * FROM fit_vault_profiles WHERE user_id = 'aarav'").fetchone())
            conn.close()
            prof["owned_skus"] = json.loads(prof["owned_skus_json"])
            return self._send_json({"profile": prof})

        m_adv = re.match(r"^/api/orders/([A-Za-z0-9_-]+)/advance$", path)
        if m_adv:
            return self._advance_order(m_adv.group(1))

        if path == "/api/qr-bridge/scan":
            conn = get_conn()
            now = int(time.time())
            conn.execute(
                "INSERT INTO telemetry_events (event_type, payload_json, created_at) VALUES (?, ?, ?)",
                ("QR_STYLE_PASS_SCAN", json.dumps({"source": body.get("partner", "Blinkit"), "city": body.get("city", "Bengaluru"), "cac_rs": 20}), now),
            )
            conn.commit()
            conn.close()
            return self._send_json({
                "status": "onboarded",
                "partner": body.get("partner", "Blinkit"),
                "cac_inr": 20,
                "unlocked": ["1P Fit-Vault DNA", "Thu 6 PM 14-Day Early Drop Club", "AI Stylist + Squad Rooms"],
                "discount_coupon_issued": False,
            })

        return self._send_json({"error": "Not found"}, 404)

    def do_DELETE(self) -> None:
        path = urlparse(self.path).path
        if path == "/api/vton/purge":
            return self._send_json(purge_vton_photos("aarav"))
        return self._send_json({"error": "Not found"}, 404)

    def _get_squad_detail(self, code: str) -> Dict[str, Any]:
        conn = get_conn()
        room = conn.execute("SELECT * FROM squad_rooms WHERE room_code = ?", (code,)).fetchone()
        if not room:
            conn.close()
            return {"error": "Not found"}
        room_d = dict(room)
        hub = dict(conn.execute("SELECT * FROM hubs WHERE hub_id = ?", (room_d["hub_id"],)).fetchone())
        members = [dict(r) for r in conn.execute("SELECT * FROM squad_members WHERE room_code = ? ORDER BY is_host DESC, id ASC", (code,)).fetchall()]
        prod_map = {r["sku_id"]: dict(r) for r in conn.execute("SELECT * FROM products").fetchall()}
        conn.close()

        total_val = 0
        for m in members:
            if m["assigned_outfit_json"]:
                ao = json.loads(m["assigned_outfit_json"])
                top_p = prod_map.get(ao["top"])
                bot_p = prod_map.get(ao["bottom"])
                m["assigned_outfit"] = {"top": top_p, "bottom": bot_p, "total": ao["total"]}
                total_val += ao["total"]
            else:
                m["assigned_outfit"] = None
        return {"room": room_d, "hub": hub, "members": members, "squad_total": total_val}

    def _swap_squad_member(self, code: str, member_name: str) -> None:
        conn = get_conn()
        room = conn.execute("SELECT * FROM squad_rooms WHERE room_code = ?", (code,)).fetchone()
        member = conn.execute("SELECT * FROM squad_members WHERE room_code = ? AND member_name = ?", (code, member_name)).fetchone()
        if not room or not member:
            conn.close()
            return self._send_json({"error": "Room or member not found"}, 404)
        room_d, m_d = dict(room), dict(member)
        current = json.loads(m_d["assigned_outfit_json"]) if m_d["assigned_outfit_json"] else {}
        cur_top = current.get("top")

        tops = [
            dict(r)
            for r in conn.execute(
                """
                SELECT p.* FROM products p
                JOIN hub_inventory i ON p.sku_id = i.sku_id
                WHERE i.hub_id = ? AND i.size = ? AND i.qty >= 2 AND p.category IN ('top', 'outerwear')
                """,
                (room_d["hub_id"], m_d["top_size"]),
            ).fetchall()
        ]
        bots = [
            dict(r)
            for r in conn.execute(
                """
                SELECT p.* FROM products p
                JOIN hub_inventory i ON p.sku_id = i.sku_id
                WHERE i.hub_id = ? AND i.size = ? AND i.qty >= 2 AND p.category = 'bottom'
                """,
                (room_d["hub_id"], m_d["bottom_size"]),
            ).fetchall()
        ]
        # Pick next top != cur_top that fits budget with cheapest/matching bottom
        valid_pairs = []
        for t in tops:
            for b in bots:
                if t["price"] + b["price"] <= m_d["budget_max"]:
                    valid_pairs.append((t, b))
        if not valid_pairs:
            valid_pairs = [(t, b) for t in tops for b in bots]
        if valid_pairs:
            alts = [pb for pb in valid_pairs if pb[0]["sku_id"] != cur_top]
            chosen_t, chosen_b = alts[0] if alts else valid_pairs[0]
            new_outfit = {"top": chosen_t["sku_id"], "bottom": chosen_b["sku_id"], "total": chosen_t["price"] + chosen_b["price"]}
            conn.execute(
                "UPDATE squad_members SET assigned_outfit_json = ?, vton_preview_ready = 1 WHERE id = ?",
                (json.dumps(new_outfit), m_d["id"]),
            )
            conn.commit()
        conn.close()
        self._send_json(self._get_squad_detail(code))

    def _render_squad_previews(self, code: str) -> None:
        detail = self._get_squad_detail(code)
        if "error" in detail:
            return self._send_json(detail, 404)
        previews = []
        for idx, m in enumerate(detail["members"]):
            ao = m.get("assigned_outfit")
            if not ao or not ao.get("top") or not ao.get("bottom"):
                continue
            model_lbl = "Studio Model — Athletic Fit (5'10\")" if idx % 2 == 0 else "Studio Model — Medium Build (5'9\")"
            v = run_vton_preview(
                user_id="aarav",
                dpdp_consent=True,
                top_sku=ao["top"]["sku_id"] if ao["top"]["category"] == "top" else None,
                bottom_sku=ao["bottom"]["sku_id"],
                outerwear_sku=ao["top"]["sku_id"] if ao["top"]["category"] == "outerwear" else None,
                sample_label=model_lbl,
                lighting_mood="evening" if detail["room"]["occasion"] in ("farewell", "party") else "resort",
            )
            previews.append({
                "member_name": m["member_name"],
                "total": ao["total"],
                "top_name": ao["top"]["name"],
                "bottom_name": ao["bottom"]["name"],
                "preview_data_url": v["preview_data_url"],
            })
        self._send_json({"room_code": code, "previews": previews})

    def _checkout_solo(self, body: Dict[str, Any]) -> None:
        hub_id = body.get("hub_id", "BLR-IND-04")
        items: List[Dict[str, Any]] = body.get("items", [])
        try2fit = bool(body.get("try2fit_enabled", True))
        backup = body.get("backup_sku")
        if not items:
            return self._send_json({"error": "No items in cart"}, 400)

        kept_total = sum(int(i["price"]) for i in items)
        hold_total = kept_total + (int(backup["price"]) if (try2fit and backup) else 0)
        cm2 = compute_snitch_now_cm2(kept_total)
        order_id = f"SN-NOW-{uuid.uuid4().hex[:5].upper()}"
        now = int(time.time())

        conn = get_conn()
        hub = dict(conn.execute("SELECT * FROM hubs WHERE hub_id = ?", (hub_id,)).fetchone())
        eta = hub["base_eta_mins"] + (12 if hub["monsoon_active"] else 0)
        status = "DOORSTEP_TRIAL" if (try2fit and backup) else "DISPATCHED"

        # Decrement inventory safely
        for it in items:
            conn.execute(
                "UPDATE hub_inventory SET qty = MAX(1, qty - 1) WHERE hub_id = ? AND sku_id = ? AND size = ?",
                (hub_id, it["sku_id"], it["size"]),
            )
        if try2fit and backup:
            conn.execute(
                "UPDATE hub_inventory SET qty = MAX(1, qty - 1) WHERE hub_id = ? AND sku_id = ? AND size = ?",
                (hub_id, backup["sku_id"], backup["size"]),
            )

        conn.execute(
            """
            INSERT INTO orders (order_id, channel, hub_id, customer_name, items_json, try2fit_enabled, backup_sku_json, upi_hold_amount, settled_amount, cm2_amount, status, eta_mins, created_at)
            VALUES (?, 'snitch_now', ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                order_id, hub_id, body.get("customer_name", "Aarav Sharma"),
                json.dumps(items), 1 if (try2fit and backup) else 0,
                json.dumps(backup) if (try2fit and backup) else None,
                hold_total, kept_total, cm2, status, eta, now,
            ),
        )
        conn.commit()
        order = dict(conn.execute("SELECT * FROM orders WHERE order_id = ?", (order_id,)).fetchone())
        conn.close()
        order["items"] = json.loads(order["items_json"])
        order["backup_sku"] = json.loads(order["backup_sku_json"]) if order["backup_sku_json"] else None
        self._send_json({"order": order, "qcomm_cm2_comparison": 241}, 201)

    def _settle_try2fit(self, order_id: str, outcome: str) -> None:
        conn = get_conn()
        order = conn.execute("SELECT * FROM orders WHERE order_id = ?", (order_id,)).fetchone()
        if not order:
            conn.close()
            return self._send_json({"error": "Order not found"}, 404)
        od = dict(order)
        items = json.loads(od["items_json"])
        backup = json.loads(od["backup_sku_json"]) if od["backup_sku_json"] else None
        kept_total = sum(int(i["price"]) for i in items)

        # Restock rejected size back into origin EBO (<120m loop) & update Fit Vault if swapped
        if backup:
            if outcome == "keep_backup":
                # Swap primary top size with backup size in Fit Vault
                for it in items:
                    if it["sku_id"] == backup["sku_id"]:
                        rejected_size = it["size"]
                        it["size"] = backup["size"]
                        conn.execute(
                            "UPDATE hub_inventory SET qty = qty + 1 WHERE hub_id = ? AND sku_id = ? AND size = ?",
                            (od["hub_id"], it["sku_id"], rejected_size),
                        )
                        conn.execute(
                            "UPDATE fit_vault_profiles SET relaxed_top_size = ?, updated_at = ? WHERE user_id = 'aarav'",
                            (backup["size"], int(time.time())),
                        )
            else:
                conn.execute(
                    "UPDATE hub_inventory SET qty = qty + 1 WHERE hub_id = ? AND sku_id = ? AND size = ?",
                    (od["hub_id"], backup["sku_id"], backup["size"]),
                )

        conn.execute(
            "UPDATE orders SET items_json = ?, settled_amount = ?, status = 'COMPLETED' WHERE order_id = ?",
            (json.dumps(items), kept_total, order_id),
        )
        conn.commit()
        updated = dict(conn.execute("SELECT * FROM orders WHERE order_id = ?", (order_id,)).fetchone())
        conn.close()
        updated["items"] = json.loads(updated["items_json"])
        updated["backup_sku"] = backup
        self._send_json({"order": updated, "outcome": outcome, "restocked_to_ebo": True})

    def _advance_order(self, order_id: str) -> None:
        flow = ["PICKING", "DISPATCHED", "DOORSTEP_TRIAL", "COMPLETED"]
        conn = get_conn()
        order = conn.execute("SELECT * FROM orders WHERE order_id = ?", (order_id,)).fetchone()
        if not order:
            conn.close()
            return self._send_json({"error": "Order not found"}, 404)
        cur_status = order["status"]
        nxt = flow[min(len(flow) - 1, flow.index(cur_status) + 1)] if cur_status in flow else "COMPLETED"
        conn.execute("UPDATE orders SET status = ? WHERE order_id = ?", (nxt, order_id))
        conn.commit()
        updated = dict(conn.execute("SELECT * FROM orders WHERE order_id = ?", (order_id,)).fetchone())
        conn.close()
        updated["items"] = json.loads(updated["items_json"])
        updated["backup_sku"] = json.loads(updated["backup_sku_json"]) if updated["backup_sku_json"] else None
        self._send_json({"order": updated})

    def _checkout_squad(self, code: str) -> None:
        detail = self._get_squad_detail(code)
        if "error" in detail:
            return self._send_json(detail, 404)
        members = detail["members"]
        hub = detail["hub"]
        all_items = []
        split_count = 0
        host_count = 0
        for m in members:
            ao = m.get("assigned_outfit")
            if not ao:
                continue
            if m["pay_mode"] == "split_upi":
                split_count += 1
            else:
                host_count += 1
            if ao.get("top"):
                all_items.append({"sku_id": ao["top"]["sku_id"], "name": f"{m['member_name']}: {ao['top']['name']}", "size": m["top_size"], "price": ao["top"]["price"]})
            if ao.get("bottom"):
                all_items.append({"sku_id": ao["bottom"]["sku_id"], "name": f"{m['member_name']}: {ao['bottom']['name']}", "size": m["bottom_size"], "price": ao["bottom"]["price"]})

        total = sum(i["price"] for i in all_items)
        # Squad shared rider lowers per-outfit 3PL cost -> higher CM2
        cm2 = round(0.58 * total - 110 - 0.02 * total - 40 - 0.025 * total)
        order_id = f"SQ-{code}"
        now = int(time.time())

        conn = get_conn()
        conn.execute("UPDATE squad_rooms SET status = 'CHECKED_OUT' WHERE room_code = ?", (code,))
        conn.execute(
            """
            INSERT OR REPLACE INTO orders (order_id, channel, hub_id, customer_name, items_json, try2fit_enabled, backup_sku_json, upi_hold_amount, settled_amount, cm2_amount, status, eta_mins, created_at)
            VALUES (?, 'squad_room', ?, ?, ?, 0, NULL, ?, ?, ?, 'DISPATCHED', ?, ?)
            """,
            (order_id, hub["hub_id"], f"Squad {code} ({len(members)} members)", json.dumps(all_items), total, total, cm2, hub["base_eta_mins"], now),
        )
        conn.commit()
        conn.close()
        self._send_json({
            "order_id": order_id,
            "room_code": code,
            "members_count": len(members),
            "split_upi_payers": split_count,
            "host_consolidated_items": host_count,
            "total_gmv": total,
            "cm2_amount": cm2,
            "eta_mins": hub["base_eta_mins"],
        }, 201)

    def _build_metrics_payload(self) -> Dict[str, Any]:
        conn = get_conn()
        orders = [dict(r) for r in conn.execute("SELECT * FROM orders").fetchall()]
        qr_scans = conn.execute("SELECT COUNT(*) FROM telemetry_events WHERE event_type = 'QR_STYLE_PASS_SCAN'").fetchone()[0]
        ai_queries = conn.execute("SELECT COUNT(*) FROM telemetry_events WHERE event_type = 'AI_STYLIST_QUERY'").fetchone()[0]
        vton_renders = conn.execute("SELECT COUNT(*) FROM vton_sessions WHERE purged = 0").fetchone()[0]
        squad_count = conn.execute("SELECT COUNT(*) FROM squad_rooms").fetchone()[0]
        conn.close()

        live_gmv = sum(o["settled_amount"] for o in orders)
        live_cm2 = sum(o["cm2_amount"] for o in orders)
        return {
            "north_star": {
                "baseline_share_pct": 15.0,
                "target_m12_share_pct": 42.5,
                "m0_snitch_orders_mo": 4500,
                "m12_snitch_orders_mo": 19950,
                "y1_total_orders": 146000,
                "y1_gmv_cr": 32.12,
                "m12_arr_cr": 52.67,
                "y1_cm2_cr": 15.04,
            },
            "guardrails": {
                "qcomm_m0_orders_mo": 25500,
                "qcomm_m12_orders_mo": 27000,
                "qcomm_growth_pct": 5.9,
                "total_fast_m0_mo": 30000,
                "total_fast_m12_mo": 46950,
                "total_fast_growth_pct": 56.5,
                "sla_target_pct": 92.0,
                "max_return_rate_pct": 3.5,
                "promo_discount_cap_pct": 5.0,
            },
            "unit_economics": {
                "qcomm_aov": 1500,
                "qcomm_cm2": 241,
                "qcomm_cm2_pct": 16.1,
                "snitch_now_aov": 2200,
                "snitch_now_cm2": 1030,
                "snitch_now_cm2_pct": 46.8,
                "cm2_multiple": 4.27,
            },
            "budget_cr": {
                "hubs_and_stock": 8.50,
                "ai_vton_pos_tech": 5.30,
                "pickers_3pl_retainers": 5.20,
                "non_discount_gtm": 8.50,
                "active_total": 27.50,
                "contingency_reserve": 2.50,
                "hard_cap": 30.00,
            },
            "live_session_counters": {
                "orders_recorded": len(orders),
                "live_gmv_inr": live_gmv,
                "live_cm2_inr": live_cm2,
                "qr_style_scans": qr_scans,
                "ai_stylist_queries": ai_queries,
                "active_vton_renders": vton_renders,
                "squad_rooms": squad_count,
            },
        }

    def _serve_static(self, path: str) -> None:
        if path in ("/", ""):
            rel = "index.html"
        else:
            rel = path.lstrip("/")
        target = os.path.normpath(os.path.join(STATIC_DIR, rel))
        if not target.startswith(STATIC_DIR) or not os.path.isfile(target):
            target = os.path.join(STATIC_DIR, "index.html")
        mime, _ = mimetypes.guess_type(target)
        with open(target, "rb") as f:
            data = f.read()
        self.send_response(200)
        self.send_header("Content-Type", mime or "application/octet-stream")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def main() -> None:
    init_db(reset=False)
    server = ThreadingHTTPServer(("127.0.0.1", PORT), SnitchHandler)
    print(f"Snitch Now 2.0 MVP running at http://127.0.0.1:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
