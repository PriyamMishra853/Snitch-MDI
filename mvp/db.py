"""SQLite database schema and deterministic seed data for Snitch Now 2.0 MVP."""

import json
import os
import sqlite3
import time

DB_PATH = os.path.join(os.path.dirname(__file__), "snitch_mvp.db")


def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    return conn


def init_db(reset: bool = False) -> None:
    if reset and os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    conn = get_conn()
    cur = conn.cursor()

    cur.executescript(
        """
        CREATE TABLE IF NOT EXISTS hubs (
            hub_id TEXT PRIMARY KEY,
            city TEXT NOT NULL,
            name TEXT NOT NULL,
            hub_type TEXT NOT NULL, -- 'EBO' | 'Micro-Pod'
            distance_km REAL NOT NULL,
            base_eta_mins INTEGER NOT NULL,
            radius_km REAL NOT NULL DEFAULT 4.0,
            monsoon_active INTEGER NOT NULL DEFAULT 0,
            active_skus INTEGER NOT NULL
        );

        CREATE TABLE IF NOT EXISTS products (
            sku_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL, -- 'top' | 'bottom' | 'outerwear' | 'footwear' | 'accessory' | 'basic'
            price INTEGER NOT NULL,
            color_name TEXT NOT NULL,
            color_hex TEXT NOT NULL,
            palette_group TEXT NOT NULL, -- 'earth' | 'monochrome' | 'smart_navy' | 'street'
            fabric TEXT NOT NULL,
            gsm INTEGER NOT NULL,
            fit_type TEXT NOT NULL, -- 'Relaxed' | 'Boxy' | 'Slim' | 'Tailored'
            occasions_json TEXT NOT NULL,
            tags_json TEXT NOT NULL,
            is_drop_exclusive INTEGER NOT NULL DEFAULT 0,
            drop_label TEXT,
            style_note TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS hub_inventory (
            hub_id TEXT NOT NULL,
            sku_id TEXT NOT NULL,
            size TEXT NOT NULL,
            qty INTEGER NOT NULL,
            PRIMARY KEY (hub_id, sku_id, size)
        );

        CREATE TABLE IF NOT EXISTS fit_vault_profiles (
            user_id TEXT PRIMARY KEY,
            display_name TEXT NOT NULL,
            relaxed_top_size TEXT NOT NULL,
            slim_top_size TEXT NOT NULL,
            bottom_waist TEXT NOT NULL,
            owned_skus_json TEXT NOT NULL,
            dpdp_photo_consent INTEGER NOT NULL DEFAULT 0,
            photo_ttl_hours INTEGER NOT NULL DEFAULT 24,
            updated_at INTEGER NOT NULL
        );

        CREATE TABLE IF NOT EXISTS squad_rooms (
            room_code TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            occasion TEXT NOT NULL,
            theme TEXT NOT NULL,
            palette_group TEXT NOT NULL,
            hub_id TEXT NOT NULL,
            host_name TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'OPEN', -- 'OPEN' | 'SOLVED' | 'CHECKED_OUT'
            created_at INTEGER NOT NULL
        );

        CREATE TABLE IF NOT EXISTS squad_members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            room_code TEXT NOT NULL,
            member_name TEXT NOT NULL,
            is_host INTEGER NOT NULL DEFAULT 0,
            top_size TEXT NOT NULL,
            bottom_size TEXT NOT NULL,
            color_pref TEXT NOT NULL,
            style_vibe TEXT NOT NULL,
            budget_max INTEGER NOT NULL,
            pay_mode TEXT NOT NULL DEFAULT 'split_upi', -- 'split_upi' | 'host_consolidated'
            assigned_outfit_json TEXT,
            vton_preview_ready INTEGER NOT NULL DEFAULT 0,
            votes INTEGER NOT NULL DEFAULT 1,
            UNIQUE(room_code, member_name)
        );

        CREATE TABLE IF NOT EXISTS orders (
            order_id TEXT PRIMARY KEY,
            channel TEXT NOT NULL, -- 'snitch_now' | 'squad_room' | 'qr_bridge'
            hub_id TEXT NOT NULL,
            customer_name TEXT NOT NULL,
            items_json TEXT NOT NULL,
            try2fit_enabled INTEGER NOT NULL DEFAULT 0,
            backup_sku_json TEXT,
            upi_hold_amount INTEGER NOT NULL,
            settled_amount INTEGER NOT NULL,
            cm2_amount INTEGER NOT NULL,
            status TEXT NOT NULL, -- 'PICKING' | 'DISPATCHED' | 'DOORSTEP_TRIAL' | 'COMPLETED'
            eta_mins INTEGER NOT NULL,
            created_at INTEGER NOT NULL
        );

        CREATE TABLE IF NOT EXISTS vton_sessions (
            session_id TEXT PRIMARY KEY,
            user_id TEXT NOT NULL,
            source_label TEXT NOT NULL,
            top_sku TEXT,
            bottom_sku TEXT,
            outerwear_sku TEXT,
            preview_data_url TEXT,
            ttl_expires_at INTEGER NOT NULL,
            purged INTEGER NOT NULL DEFAULT 0,
            created_at INTEGER NOT NULL
        );

        CREATE TABLE IF NOT EXISTS telemetry_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_type TEXT NOT NULL,
            payload_json TEXT NOT NULL,
            created_at INTEGER NOT NULL
        );

        CREATE TABLE IF NOT EXISTS stylist_sessions (
            session_id TEXT PRIMARY KEY,
            turns_json TEXT NOT NULL,
            merged_intent_json TEXT NOT NULL,
            updated_at INTEGER NOT NULL
        );
        """
    )

    # Check if already seeded
    if cur.execute("SELECT COUNT(*) FROM hubs").fetchone()[0] == 0:
        _seed_data(cur)

    conn.commit()
    conn.close()


def _seed_data(cur: sqlite3.Cursor) -> None:
    hubs = [
        ("BLR-IND-04", "Bengaluru", "Indiranagar 100ft Rd EBO", "EBO", 1.8, 44, 4.0, 0, 1420),
        ("BLR-HSR-100", "Bengaluru", "HSR Layout 100th Store EBO", "EBO", 2.5, 48, 4.0, 0, 1380),
        ("BLR-POD-01", "Bengaluru", "Whitefield Lean Micro-Pod", "Micro-Pod", 3.1, 52, 4.0, 0, 420),
        ("MUM-BND-01", "Mumbai MMR", "Bandra Linking Rd EBO", "EBO", 1.9, 46, 4.0, 0, 1460),
        ("MUM-POW-01", "Mumbai MMR", "Powai Lake Micro-Pod", "Micro-Pod", 2.8, 51, 4.0, 0, 410),
        ("DEL-CP-01", "Delhi-NCR", "Connaught Place Flagship EBO", "EBO", 2.2, 48, 4.0, 0, 1490),
        ("DEL-GGM-01", "Delhi-NCR", "Gurugram CyberHub EBO", "EBO", 2.9, 53, 4.0, 0, 1340),
    ]
    cur.executemany(
        "INSERT INTO hubs (hub_id, city, name, hub_type, distance_km, base_eta_mins, radius_km, monsoon_active, active_skus) VALUES (?,?,?,?,?,?,?,?,?)",
        hubs,
    )

    products = [
        # TOPS & SHIRTS
        ("SN-LN-402", "Midnight Black Structured Linen Shirt", "top", 1299, "Jet Black", "#18181B", "monochrome",
         "100% Breathable Linen", 165, "Relaxed", ["farewell", "party", "date", "rooftop", "club"],
         ["black", "linen", "breathable", "rooftop", "farewell", "evening", "relaxed"], 0, None,
         "Airy 165 GSM linen weave keeps you sharp in warm venues with clean matte drape."),
        ("SN-LN-405", "Olive Earth Boxy Linen Overshirt", "outerwear", 1399, "Olive Moss", "#4D5D3B", "earth",
         "Washed Linen-Cotton", 210, "Boxy", ["farewell", "fest", "trip", "party", "casual"],
         ["olive", "overshirt", "boxy", "linen", "earth", "layered", "drop"], 1, "Thu 6 PM Drop #44",
         "14-day Drop Club exclusive; layers cleanly over solid tees for instant dimension."),
        ("SN-SH-211", "Ecru Cuban Collar Textured Shirt", "top", 1249, "Ecru Ivory", "#E7E2D8", "earth",
         "Slub Cotton Jacquard", 185, "Relaxed", ["trip", "brunch", "farewell", "birthday", "date"],
         ["ecru", "ivory", "cuban", "textured", "resort", "goa", "farewell"], 1, "Thu 6 PM Drop #44",
         "Textured Cuban collar gives resort-to-rooftop polish without feeling over-dressed."),
        ("SN-SH-219", "Rust Terracotta Resort Camp Shirt", "top", 1199, "Rust Clay", "#9A3412", "earth",
         "Viscose-Cotton Blend", 155, "Relaxed", ["fest", "trip", "birthday", "party"],
         ["rust", "terracotta", "camp", "fest", "trip", "warm"], 0, None,
         "Warm terracotta tone pops in group photos while balancing dark or sand bottoms."),
        ("SN-SH-304", "Charcoal Satin Evening Drop Shirt", "top", 1499, "Charcoal Slate", "#334155", "monochrome",
         "Matte Cotton Satin", 190, "Tailored", ["farewell", "club", "date", "party"],
         ["charcoal", "satin", "evening", "club", "farewell", "sharp"], 1, "Thu 6 PM Drop #44",
         "Subtle matte sheen elevates evening farewell & club lighting without flashy prints."),
        ("SN-PL-108", "Ivory Knit Waffle Polo", "top", 1099, "Ivory Cream", "#F5F5F4", "smart_navy",
         "Combed Cotton Knit", 230, "Slim", ["date", "brunch", "farewell", "birthday", "office"],
         ["ivory", "knit", "polo", "old money", "waffle", "smart"], 0, None,
         "230 GSM textured knit holds collar structure for an effortless 'old-money' silhouette."),
        ("SN-SH-315", "Midnight Navy Oxford Mandarin Shirt", "top", 1199, "Midnight Navy", "#1E3A5F", "smart_navy",
         "Heavy Oxford Cotton", 200, "Tailored", ["farewell", "interview", "date", "birthday"],
         ["navy", "oxford", "mandarin", "farewell", "semi-formal", "clean"], 0, None,
         "Crisp 200 GSM Oxford weave resists creasing during 60-min transit and long events."),
        ("SN-TS-091", "240GSM Heavyweight Oversized Graphic Tee", "top", 899, "Washed Charcoal", "#27272A", "street",
         "240GSM French Terry", 240, "Boxy", ["fest", "street", "trip", "casual"],
         ["240gsm", "oversized", "streetwear", "fest", "heavyweight", "tee"], 0, None,
         "Drop-shoulder 240 GSM drape pairs natively with wide cargos for campus fests."),
        ("SN-JK-501", "Espresso Suede-Touch Bomber Jacket", "outerwear", 2199, "Espresso Brown", "#451A03", "earth",
         "Micro-Suede Twill", 280, "Boxy", ["party", "club", "winter", "date", "trip"],
         ["jacket", "bomber", "suede", "brown", "layer", "outerwear"], 1, "Thu 6 PM Drop #44",
         "Structured micro-suede shell adds instant evening presence over a plain tee."),

        # BOTTOMS
        ("SN-KR-118", "Charcoal Korean Pleated Trouser", "bottom", 1199, "Charcoal Black", "#1F2937", "monochrome",
         "Poly-Viscose Stretch", 220, "Relaxed", ["farewell", "date", "party", "club", "office"],
         ["korean", "pleated", "trouser", "charcoal", "farewell", "tailored"], 0, None,
         "Double-pleat tapered drape lengthens leg proportion and clears ₹2,500 full-outfit caps."),
        ("SN-CG-204", "Olive Parachute Multi-Pocket Cargo", "bottom", 1399, "Olive Green", "#3F6212", "earth",
         "Ripstop Cotton Twill", 245, "Relaxed", ["fest", "trip", "street", "casual", "birthday"],
         ["olive", "cargo", "ripstop", "fest", "streetwear", "wide"], 0, None,
         "245 GSM ripstop cotton gives structured wide-leg street drape for college fests & trips."),
        ("SN-CH-150", "Sandstone Relaxed Tapered Chinos", "bottom", 1149, "Sandstone Beige", "#D6CFC2", "earth",
         "Twill Stretch Cotton", 230, "Tailored", ["farewell", "brunch", "trip", "date", "birthday"],
         ["beige", "sand", "chinos", "relaxed", "smart", "earth"], 0, None,
         "Neutral sandstone base anchors Olive, Rust, Navy, or Black tops effortlessly."),
        ("SN-KR-122", "Midnight Navy Korean Straight Trouser", "bottom", 1249, "Deep Navy", "#172554", "smart_navy",
         "Twill Viscose Blend", 225, "Tailored", ["farewell", "date", "birthday", "office"],
         ["navy", "korean", "trouser", "straight", "old money", "farewell"], 1, "Thu 6 PM Drop #44",
         "Clean crease-resistant navy trouser built for evening formals & farewell photos."),
        ("SN-DN-310", "Vintage Ice-Wash Baggy Denim", "bottom", 1499, "Ice Blue", "#60A5FA", "street",
         "12oz Rigid Denim", 340, "Boxy", ["fest", "trip", "casual", "street", "party"],
         ["denim", "baggy", "jeans", "ice wash", "streetwear", "fest"], 0, None,
         "12oz washed denim balances boxy overshirts and heavyweight tees."),

        # FOOTWEAR & ACCESSORIES (Complete-Outfit Finishers)
        ("SN-FW-601", "Monochrome Minimalist Court Sneakers", "footwear", 1599, "Triple White", "#F8FAFC", "monochrome",
         "Matte Vegan Leather", 320, "Tailored", ["farewell", "fest", "trip", "date", "casual"],
         ["sneakers", "white", "shoes", "footwear", "minimal", "clean"], 0, None,
         "Clean white court profile matches 90% of Snitch Korean trousers and cargos."),
        ("SN-FW-604", "Espresso Suede Penny Loafers", "footwear", 1799, "Espresso", "#422006", "smart_navy",
         "Faux Suede", 310, "Tailored", ["farewell", "date", "party", "club"],
         ["loafers", "shoes", "footwear", "farewell", "formal", "old money"], 1, "Thu 6 PM Drop #44",
         "Slip-on suede loafers instantly upgrade linen or Korean trousers for farewell nights."),
        ("SN-AC-701", "Matte Gunmetal Buckle Leatherette Belt", "accessory", 499, "Matte Black", "#09090B", "monochrome",
         "Pebbled Vegan Hide", 120, "Tailored", ["farewell", "date", "office", "party"],
         ["belt", "accessory", "black", "farewell", "formal"], 0, None,
         "Low-cost outfit finisher that ties tucked or cropped shirts together."),
        ("SN-AC-704", "Amber-Tint Retro Acetate Sunglasses", "accessory", 699, "Tortoise Amber", "#B45309", "earth",
         "UV400 Acetate", 45, "Boxy", ["trip", "fest", "brunch", "birthday"],
         ["sunglasses", "shades", "accessory", "trip", "goa", "fest"], 0, None,
         "Daytime fest & Goa trip essential under ₹700."),

        # Q-COMMERCE BASICS (Kept on Blinkit / Zepto / Instamart for Co-opetition)
        ("SN-BS-001", "Core Crew-Neck Solid Tee (Q-Comm Basic)", "basic", 599, "Jet Black", "#18181B", "monochrome",
         "180GSM Combed Cotton", 180, "Slim", ["daily", "basic"],
         ["basic", "plain tee", "everyday", "qcomm"], 0, None,
         "High-velocity basic kept stocked across Blinkit/Zepto dark stores (<6% return risk)."),
        ("SN-BS-002", "Core Crew-Neck Solid Tee — White (Q-Comm Basic)", "basic", 599, "Pure White", "#F1F5F9", "monochrome",
         "180GSM Combed Cotton", 180, "Slim", ["daily", "basic"],
         ["basic", "white tee", "everyday", "qcomm"], 0, None,
         "Daily staple fueling Q-Commerce QR Style Pass acquisition."),
    ]
    cur.executemany(
        """
        INSERT INTO products (sku_id, name, category, price, color_name, color_hex, palette_group,
                              fabric, gsm, fit_type, occasions_json, tags_json, is_drop_exclusive, drop_label, style_note)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """,
        [
            (
                p[0], p[1], p[2], p[3], p[4], p[5], p[6], p[7], p[8], p[9],
                json.dumps(p[10]), json.dumps(p[11]), p[12], p[13], p[14]
            )
            for p in products
        ],
    )

    # Seed hub inventory across all 7 hubs & sizes (S, M, L, XL, XXL / 30, 32, 34, 36)
    # Intentionally set a few size rows to qty=1 to demonstrate Reserve-1 Safety Rule!
    inv_rows = []
    for hub_id, _, _, hub_type, _, _, _, _, _ in hubs:
        for p in products:
            sku_id, cat = p[0], p[2]
            sizes = ["30", "32", "34", "36"] if cat == "bottom" else (["UK8", "UK9", "UK10"] if cat == "footwear" else (["FREE"] if cat == "accessory" else ["S", "M", "L", "XL", "XXL"]))
            for idx, sz in enumerate(sizes):
                if hub_type == "Micro-Pod" and cat in ("outerwear", "footwear") and idx == 0:
                    qty = 1  # triggers Reserve-1 guard
                elif sku_id == "SN-SH-304" and sz == "XL" and hub_id == "BLR-IND-04":
                    qty = 1  # intentional Reserve-1 demo item
                elif hub_type == "Micro-Pod":
                    qty = 4 + (idx % 3)
                else:
                    qty = 6 + ((idx + len(sku_id)) % 9)
                inv_rows.append((hub_id, sku_id, sz, qty))

    cur.executemany("INSERT INTO hub_inventory (hub_id, sku_id, size, qty) VALUES (?,?,?,?)", inv_rows)

    now = int(time.time())
    cur.execute(
        """
        INSERT INTO fit_vault_profiles (user_id, display_name, relaxed_top_size, slim_top_size, bottom_waist, owned_skus_json, dpdp_photo_consent, photo_ttl_hours, updated_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        ("aarav", "Aarav Sharma (BLR)", "L", "M", "32", json.dumps(["SN-CG-204"]), 1, 24, now),
    )

    # Seed a realistic demo Squad Room so judges immediately see live multi-player group shopping
    cur.execute(
        """
        INSERT INTO squad_rooms (room_code, title, occasion, theme, palette_group, hub_id, host_name, status, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        ("TECHFEST-26", "TechFest Farewell Afterparty", "farewell", "Earth-Tone & Charcoal Smart Casual", "earth", "MUM-BND-01", "Rohan", "SOLVED", now),
    )

    demo_members = [
        ("TECHFEST-26", "Rohan", 1, "M", "32", "Olive / Earth", "Relaxed", 2600, "split_upi",
         json.dumps({"top": "SN-LN-405", "bottom": "SN-KR-118", "total": 2598}), 1, 3),
        ("TECHFEST-26", "Kabir", 0, "L", "34", "Ecru / Cream", "Relaxed", 2600, "split_upi",
         json.dumps({"top": "SN-SH-211", "bottom": "SN-CG-204", "total": 2648 if False else 2648}), 1, 2),
        ("TECHFEST-26", "Arjun", 0, "XL", "36", "Rust / Warm", "Tailored", 2400, "split_upi",
         json.dumps({"top": "SN-SH-219", "bottom": "SN-CH-150", "total": 2348}), 1, 2),
        ("TECHFEST-26", "Dev", 0, "S", "30", "Black / Slate", "Tailored", 2700, "host_consolidated",
         json.dumps({"top": "SN-LN-402", "bottom": "SN-CH-150", "total": 2448}), 0, 1),
    ]
    # Fix Kabir total accurately: SN-SH-211 (1249) + SN-CH-150 (1149) = 2398 (under 2600!)
    demo_members[1] = (
        "TECHFEST-26", "Kabir", 0, "L", "34", "Ecru / Cream", "Relaxed", 2600, "split_upi",
        json.dumps({"top": "SN-SH-211", "bottom": "SN-CH-150", "total": 2398}), 1, 2,
    )
    cur.executemany(
        """
        INSERT INTO squad_members (room_code, member_name, is_host, top_size, bottom_size, color_pref, style_vibe, budget_max, pay_mode, assigned_outfit_json, vton_preview_ready, votes)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?)
        """,
        demo_members,
    )

    # Seed 2 baseline completed orders for live telemetry
    cur.execute(
        """
        INSERT INTO orders (order_id, channel, hub_id, customer_name, items_json, try2fit_enabled, backup_sku_json, upi_hold_amount, settled_amount, cm2_amount, status, eta_mins, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            "SN-NOW-1041", "snitch_now", "BLR-IND-04", "Aarav Sharma",
            json.dumps([{"sku_id": "SN-LN-402", "name": "Midnight Black Structured Linen Shirt", "size": "L", "price": 1299},
                        {"sku_id": "SN-KR-118", "name": "Charcoal Korean Pleated Trouser", "size": "32", "price": 1199}]),
            1, json.dumps({"sku_id": "SN-LN-402", "name": "Midnight Black Structured Linen Shirt", "size": "M", "price": 1299}),
            3797, 2498, 1213, "COMPLETED", 44, now - 3600,
        ),
    )
    cur.execute(
        "INSERT INTO telemetry_events (event_type, payload_json, created_at) VALUES (?, ?, ?)",
        ("QR_STYLE_PASS_SCAN", json.dumps({"source": "blinkit_bag", "city": "Bengaluru", "cac_rs": 20}), now - 7200),
    )


if __name__ == "__main__":
    init_db(reset=True)
    print("Seeded SQLite DB at", DB_PATH)
