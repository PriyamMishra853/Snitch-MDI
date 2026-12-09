"""End-to-end verification tests for Snitch Now 2.0 localhost MVP."""

import json
import os
import sys
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

sys.path.insert(0, os.path.dirname(__file__))
from db import init_db
from server import SnitchHandler


def _req(base: str, path: str, method: str = "GET", body=None):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(f"{base}{path}", data=data, method=method)
    if body is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode("utf-8"))


def run_tests():
    init_db(reset=True)
    srv = ThreadingHTTPServer(("127.0.0.1", 0), SnitchHandler)
    port = srv.server_address[1]
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    base = f"http://127.0.0.1:{port}"

    try:
        # 1. Health & Hubs
        st, h = _req(base, "/api/health")
        assert st == 200 and h["status"] == "ok", h
        st, hubs = _req(base, "/api/hubs")
        assert st == 200 and len(hubs["hubs"]) == 7
        cities = {x["city"] for x in hubs["hubs"]}
        assert cities == {"Bengaluru", "Mumbai MMR", "Delhi-NCR"}, cities

        # 2. Reserve-1 Safety Rule check on BLR-IND-04
        st, cat_on = _req(base, "/api/catalog?hub_id=BLR-IND-04&reserve_one=1")
        assert st == 200 and len(cat_on["hidden_by_reserve_one"]) >= 1

        # 3. AI Fashion Stylist complete outfit under ₹2,500
        st, sty = _req(base, "/api/stylist/query", "POST", {
            "query": "I need a complete outfit for a college farewell under ₹2,500",
            "hub_id": "BLR-IND-04",
        })
        assert st == 200 and len(sty["outfits"]) >= 1
        assert sty["outfits"][0]["total_price"] <= 2500

        # 4. Squad Rooms create + join + solve + checkout
        st, sq = _req(base, "/api/squads", "POST", {
            "title": "Test Farewell Squad",
            "occasion": "farewell",
            "palette_group": "earth",
            "host_name": "Rohan",
            "hub_id": "BLR-IND-04",
        })
        assert st == 201
        code = sq["room"]["room_code"]
        st, sq2 = _req(base, f"/api/squads/{code}/join", "POST", {
            "member_name": "Kabir",
            "top_size": "L",
            "bottom_size": "34",
            "color_pref": "Ecru / Earth",
            "budget_max": 2600,
            "pay_mode": "split_upi",
        })
        assert st == 200 and len(sq2["members"]) == 2
        tops = [m["assigned_outfit"]["top"]["sku_id"] for m in sq2["members"]]
        assert len(set(tops)) == 2, f"Expected non-identical tops, got {tops}"
        st, sq_v = _req(base, f"/api/squads/{code}/vote", "POST", {"member_name": "Kabir"})
        assert st == 200 and any(m["member_name"] == "Kabir" and m["votes"] == 2 for m in sq_v["members"])
        st, sq_sw = _req(base, f"/api/squads/{code}/swap", "POST", {"member_name": "Kabir"})
        assert st == 200
        st, sq_out = _req(base, f"/api/squads/{code}/checkout", "POST", {})
        assert st == 201 and sq_out["members_count"] == 2

        # 5. VTON DPDP Consent check + Render + 1-Tap Purge
        st, err = _req(base, "/api/vton/preview", "POST", {"dpdp_consent": False, "top_sku": "SN-LN-402", "bottom_sku": "SN-KR-118"})
        assert st == 403
        st, vt = _req(base, "/api/vton/preview", "POST", {"dpdp_consent": True, "top_sku": "SN-LN-402", "bottom_sku": "SN-KR-118"})
        assert st == 200 and vt["privacy"]["dpdp_compliant"] is True
        st, pg = _req(base, "/api/vton/purge", "DELETE")
        assert st == 200 and pg["purged"] is True

        # 6. Solo Try-2-Fit Checkout & Settlement
        st, co = _req(base, "/api/orders/checkout", "POST", {
            "hub_id": "BLR-IND-04",
            "items": [{"sku_id": "SN-LN-402", "name": "Midnight Black Linen", "size": "M", "price": 1299},
                      {"sku_id": "SN-KR-118", "name": "Charcoal Pleated", "size": "32", "price": 1199}],
            "try2fit_enabled": True,
            "backup_sku": {"sku_id": "SN-LN-402", "name": "Midnight Black Linen", "size": "L", "price": 1299},
        })
        assert st == 201 and co["order"]["upi_hold_amount"] == 3797
        oid = co["order"]["order_id"]
        st, stl = _req(base, f"/api/orders/{oid}/settle", "POST", {"outcome": "keep_backup"})
        assert st == 200 and stl["order"]["status"] == "COMPLETED" and stl["order"]["settled_amount"] == 2498

        # 7. QR Bridge & Monsoon Toggle & Fit Vault & Order Advance & Metrics
        st, fv = _req(base, "/api/fit-vault", "POST", {"relaxed_top_size": "L", "slim_top_size": "M", "bottom_waist": "32"})
        assert st == 200 and fv["profile"]["relaxed_top_size"] == "L"
        st, qr = _req(base, "/api/qr-bridge/scan", "POST", {"partner": "Blinkit", "city": "Bengaluru"})
        assert st == 200 and qr["cac_inr"] == 20 and qr["discount_coupon_issued"] is False
        st, mn = _req(base, "/api/hubs/toggle-monsoon", "POST", {"hub_id": "BLR-IND-04"})
        assert st == 200 and mn["hub"]["radius_km"] == 2.5
        st, met = _req(base, "/api/metrics")
        assert st == 200 and met["budget_cr"]["hard_cap"] == 30.0

        print("ALL 7 INTEGRATION TEST SUITES PASSED! (Resetting DB cleanly after tests)")
        init_db(reset=True)
    finally:
        srv.shutdown()
        srv.server_close()


if __name__ == "__main__":
    run_tests()
