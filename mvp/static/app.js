/* Snitch Now 2.0 Localhost MVP Controller */

const state = {
  hubs: [],
  activeHubId: "BLR-IND-04",
  reserveOne: true,
  visualPreset: "",
  catalog: [],
  activeRoomCode: "TECHFEST-26",
  vtonPhotoB64: null,
  lastVtonA: null,
};

async function api(url, opts = {}) {
  const res = await fetch(url, {
    headers: { "Content-Type": "application/json" },
    ...opts,
  });
  const data = await res.json();
  if (!res.ok) throw new Error(data.error || "Request failed");
  return data;
}

function showToast(msg) {
  const el = document.getElementById("toast");
  el.textContent = msg;
  el.classList.add("show");
  setTimeout(() => el.classList.remove("show"), 3000);
}

function switchTab(tabId) {
  document.querySelectorAll(".tab").forEach((b) => b.classList.toggle("active", b.dataset.tab === tabId));
  document.querySelectorAll(".panel").forEach((p) => p.classList.toggle("active", p.id === `tab-${tabId}`));
  if (tabId === "metrics") loadMetrics();
  if (tabId === "ops") { loadCatalogAndOps(); loadOrders(); }
  if (tabId === "squad") loadSquadDetail(state.activeRoomCode);
}

async function init() {
  // Check URL query for ?squad=ROOM_CODE
  const params = new URLSearchParams(window.location.search);
  const qSquad = params.get("squad");

  document.querySelectorAll(".tab").forEach((btn) => {
    btn.addEventListener("click", () => switchTab(btn.dataset.tab));
  });

  await loadHubs();
  await loadCatalogAndOps();
  await loadSquadList();

  if (qSquad) {
    state.activeRoomCode = qSquad.toUpperCase();
    switchTab("squad");
  }

  bindEvents();
  await runStylistQuery();
  await loadOrders();
  await loadMetrics();
}

function bindEvents() {
  document.getElementById("hubSelect").addEventListener("change", async (e) => {
    state.activeHubId = e.target.value;
    updateHubBar();
    await loadCatalogAndOps();
    await runStylistQuery();
  });

  document.getElementById("reserveOneToggle").addEventListener("change", async (e) => {
    state.reserveOne = e.target.checked;
    document.getElementById("reserveNotice").textContent = state.reserveOne ? "Reserve-1 Active (qty>=2)" : "Reserve-1 OFF (Risk!)";
    await loadCatalogAndOps();
    await runStylistQuery();
  });

  document.getElementById("stylistRunBtn").addEventListener("click", runStylistQuery);
  document.getElementById("stylistInput").addEventListener("keydown", (e) => {
    if (e.key === "Enter") runStylistQuery();
  });

  document.querySelectorAll(".preset-q").forEach((b) => {
    b.addEventListener("click", () => {
      document.getElementById("stylistInput").value = b.dataset.q;
      runStylistQuery();
    });
  });

  document.querySelectorAll(".vs-btn").forEach((b) => {
    b.addEventListener("click", () => {
      state.visualPreset = b.dataset.vs;
      document.querySelectorAll(".vs-btn").forEach((x) => x.classList.remove("active-chip"));
      if (state.visualPreset) b.classList.add("active-chip");
      runStylistQuery();
    });
  });

  document.querySelectorAll(".refine-q").forEach((b) => {
    b.addEventListener("click", () => {
      const inp = document.getElementById("stylistInput");
      inp.value = `${inp.value.trim()} ${b.dataset.add}`;
      runStylistQuery();
    });
  });

  // Squad events
  document.getElementById("squadRoomSelect").addEventListener("change", (e) => {
    state.activeRoomCode = e.target.value;
    loadSquadDetail(state.activeRoomCode);
  });
  document.getElementById("createRoomBtn").addEventListener("click", createSquadRoom);
  document.getElementById("joinRoomBtn").addEventListener("click", joinSquadRoom);
  document.getElementById("solveSquadBtn").addEventListener("click", () => solveSquad(state.activeRoomCode));
  document.getElementById("checkoutSquadBtn").addEventListener("click", () => checkoutSquad(state.activeRoomCode));
  document.getElementById("copyShareBtn").addEventListener("click", () => {
    const link = `${window.location.origin}/?squad=${state.activeRoomCode}`;
    navigator.clipboard?.writeText(link).catch(() => {});
    showToast(`Copied invite link: ${link}`);
  });

  // VTON events
  document.getElementById("vtonFileInput").addEventListener("change", (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      state.vtonPhotoB64 = reader.result;
      showToast("Photo loaded locally (DPDP ephemeral processing)");
    };
    reader.readAsDataURL(file);
  });
  document.getElementById("renderVtonBtn").addEventListener("click", renderVton);
  document.getElementById("saveLookBBtn").addEventListener("click", pinLookB);
  document.getElementById("dpdpPurgeBtn").addEventListener("click", purgeVton);

  // Ops events
  document.querySelectorAll(".qr-scan-btn").forEach((b) => {
    b.addEventListener("click", () => scanQrBridge(b.dataset.partner));
  });
  document.getElementById("monsoonToggleBtn").addEventListener("click", toggleMonsoon);
}

async function loadHubs() {
  const data = await api("/api/hubs");
  state.hubs = data.hubs;
  const sel = document.getElementById("hubSelect");
  sel.innerHTML = state.hubs
    .map((h) => `<option value="${h.hub_id}" ${h.hub_id === state.activeHubId ? "selected" : ""}>${h.city} — ${h.name} (${h.distance_km} km)</option>`)
    .join("");
  updateHubBar();
}

function updateHubBar() {
  const hub = state.hubs.find((h) => h.hub_id === state.activeHubId) || state.hubs[0];
  if (!hub) return;
  const eta = hub.base_eta_mins + (hub.monsoon_active ? 12 : 0);
  const pill = document.getElementById("hubEtaPill");
  pill.textContent = hub.monsoon_active ? `${eta}m SLA (Rain ${hub.radius_km}km)` : `${eta} mins SLA (${hub.radius_km}km)`;
  pill.className = hub.monsoon_active ? "pill amber" : "pill emerald";
  const mInfo = document.getElementById("monsoonInfo");
  if (mInfo) {
    mInfo.innerHTML = `<strong>${hub.name}</strong>: Radius <strong>${hub.radius_km} km</strong> • Live ETA <strong>${eta} mins</strong> • Rain-Shield: <strong>${hub.monsoon_active ? "ACTIVE (Throttled to 2.5 km)" : "Normal (4.0 km)"}</strong>`;
  }
}

async function loadCatalogAndOps() {
  const data = await api(`/api/catalog?hub_id=${state.activeHubId}&reserve_one=${state.reserveOne ? 1 : 0}`);
  state.catalog = data.products;
  populateVtonSelects();

  const drops = data.products.filter((p) => p.is_drop_exclusive || p.category !== "basic");
  const hiddenCount = data.hidden_by_reserve_one.length;
  const listEl = document.getElementById("dropClubList");
  listEl.innerHTML =
    `<div class="telemetry-strip light"><strong>Reserve-1 Guard:</strong> ${state.reserveOne ? `Hiding ${hiddenCount} low-stock size SKU(s) (qty &le; 1) to prevent walk-in clashes.` : "Disabled — all qty=1 sizes exposed."}</div>` +
    drops
      .slice(0, 8)
      .map(
        (p) => `
      <div class="drop-item">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <strong>${p.name}</strong>
          <span class="pill ${p.is_drop_exclusive ? "indigo" : ""}">${p.is_drop_exclusive ? p.drop_label : p.category}</span>
        </div>
        <div style="color:#475569; margin-top:3px;">
          <span class="swatch" style="background:${p.color_hex};"></span>${p.color_name} • ₹${p.price} • ${p.fabric} (${p.gsm} GSM)
        </div>
        <div style="color:#065F46; font-size:11px; margin-top:2px;">Live sizes: ${Object.entries(p.sizes).map(([s, q]) => `${s}(${q})`).join(", ")}</div>
      </div>`
      )
      .join("");
}

async function runStylistQuery() {
  const query = document.getElementById("stylistInput").value.trim() || "I need a complete outfit for a college farewell under 2500";
  const res = await api("/api/stylist/query", {
    method: "POST",
    body: JSON.stringify({
      query,
      hub_id: state.activeHubId,
      visual_preset: state.visualPreset || null,
      reserve_one: state.reserveOne,
    }),
  });

  document.getElementById("latencyBadge").textContent = `p95: ${res.latency_breakdown.simulated_prod_p95_ms} ms (local ${res.latency_breakdown.local_exec_ms} ms)`;
  const it = res.intent;
  document.getElementById("intentTelemetry").innerHTML = `
    <strong>Extracted Intent JSON:</strong> occasion=<code>${it.occasion}</code> | budget_max=<code>₹${it.budget_max}</code> |
    hub=<code>${res.hub.hub_id}</code> (${res.hub.distance_km}km) |
    ${it.visual_label ? `visual=<code>${it.visual_label}</code> | ` : ""}
    hidden_by_reserve1=<code>${res.reserve_one_hidden_skus}</code>
  `;

  const container = document.getElementById("stylistResults");
  if (!res.outfits.length) {
    container.innerHTML = `<div class="outfit-card">No complete outfit matched under that constraint. Try raising budget slightly.</div>`;
    return;
  }

  container.innerHTML = res.outfits
    .map((lk) => {
      const pieces = [lk.top, lk.bottom, lk.addon].filter(Boolean);
      return `
      <div class="outfit-card">
        <div class="outfit-head">
          <div class="outfit-title">${lk.title}</div>
          <span class="pill emerald">Total ₹${lk.total_price} • ${lk.eta_mins}m ETA</span>
        </div>
        <div class="rationale-box"><strong>Why this works:</strong> ${lk.rationale}</div>
        <div class="pieces-row">
          ${pieces
            .map(
              (pc) => `
            <div class="piece">
              <div style="font-size:10px; font-weight:800; color:#4F46E5; text-transform:uppercase;">${pc.category} ${pc.is_drop_exclusive ? "• DROP CLUB" : ""}</div>
              <div style="font-weight:700; margin:2px 0;">${pc.name}</div>
              <div><span class="swatch" style="background:${pc.color_hex};"></span>${pc.color_name} • Size <strong>${pc.recommended_size}</strong> (${pc.available_qty} in stock)</div>
              <div style="font-weight:800; margin-top:3px;">₹${pc.price} <span style="font-weight:400; color:#64748B;">(${pc.sku_id})</span></div>
            </div>`
            )
            .join("")}
        </div>
        <div class="outfit-actions">
          <span style="font-size:11px; color:#065F46; font-weight:700;">
            ${lk.try2fit_eligible && lk.backup_top_size ? `✓ Try-2-Fit FREE: includes ₹0 backup Size ${lk.backup_top_size} (UPI Pre-Auth)` : "✓ In stock at local EBO (0% deep discount)"}
          </span>
          <div style="display:flex; gap:8px;">
            <button class="btn ghost-dark try-vton-look" data-top="${lk.top.sku_id}" data-bot="${lk.bottom.sku_id}">Try On My Photo</button>
            <button class="btn primary order-look-btn" data-look='${JSON.stringify(lk).replace(/'/g, "&apos;")}'>Try-2-Fit Checkout (₹${lk.total_price})</button>
          </div>
        </div>
      </div>`;
    })
    .join("");

  container.querySelectorAll(".try-vton-look").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.getElementById("vtonTopSelect").value = btn.dataset.top;
      document.getElementById("vtonBotSelect").value = btn.dataset.bot;
      document.getElementById("vtonOutSelect").value = "";
      switchTab("vton");
      renderVton();
    });
  });

  container.querySelectorAll(".order-look-btn").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const lk = JSON.parse(btn.dataset.look);
      const items = [lk.top, lk.bottom, lk.addon].filter(Boolean).map((p) => ({
        sku_id: p.sku_id,
        name: p.name,
        size: p.recommended_size,
        price: p.price,
      }));
      const backup = lk.try2fit_eligible && lk.backup_top_size
        ? { sku_id: lk.top.sku_id, name: lk.top.name, size: lk.backup_top_size, price: lk.top.price }
        : null;
      const out = await api("/api/orders/checkout", {
        method: "POST",
        body: JSON.stringify({ hub_id: state.activeHubId, items, try2fit_enabled: Boolean(backup), backup_sku: backup }),
      });
      showToast(`Order ${out.order.order_id} dispatched! UPI Hold ₹${out.order.upi_hold_amount} | CM2 ₹${out.order.cm2_amount}`);
      await loadOrders();
      await loadCatalogAndOps();
    });
  });
}

/* SQUAD ROOMS */
async function loadSquadList() {
  const data = await api("/api/squads");
  const sel = document.getElementById("squadRoomSelect");
  sel.innerHTML = data.rooms.map((r) => `<option value="${r.room_code}">${r.room_code} — ${r.title}</option>`).join("");
  if (data.rooms.length && !data.rooms.some((r) => r.room_code === state.activeRoomCode)) {
    state.activeRoomCode = data.rooms[0].room_code;
  }
  sel.value = state.activeRoomCode;
  await loadSquadDetail(state.activeRoomCode);
}

async function loadSquadDetail(code) {
  const data = await api(`/api/squads/${code}`);
  if (data.error) return;
  const { room, hub, members, squad_total } = data;
  document.getElementById("squadHeaderTitle").textContent = `${room.title} (${room.room_code})`;
  const inviteUrl = `${window.location.origin}/?squad=${room.room_code}`;
  document.getElementById("shareUrlBanner").innerHTML = `<strong>Shareable Squad Link:</strong> <a href="${inviteUrl}" style="color:#6EE7B7;">${inviteUrl}</a> (Open in a 2nd browser tab to simulate a friend joining!)`;

  document.getElementById("squadSummaryBar").innerHTML = `
    <strong>Hub:</strong> ${hub.name} (${hub.base_eta_mins}m SLA) &nbsp;|&nbsp;
    <strong>Palette:</strong> ${room.theme} &nbsp;|&nbsp;
    <strong>Members:</strong> ${members.length} &nbsp;|&nbsp;
    <strong>Squad GMV:</strong> ₹${squad_total.toLocaleString()} &nbsp;|&nbsp;
    <strong>Status:</strong> ${room.status}
  `;

  const grid = document.getElementById("squadGrid");
  grid.innerHTML = members
    .map((m) => {
      const ao = m.assigned_outfit;
      const top = ao?.top;
      const bot = ao?.bottom;
      return `
      <div class="member-card">
        <div class="member-head">
          <span>${m.member_name} ${m.is_host ? '<span class="pill emerald">HOST</span>' : ""}</span>
          <span class="pill ${m.pay_mode === "split_upi" ? "indigo" : ""}">${m.pay_mode === "split_upi" ? "Split UPI" : "Host Pay"}</span>
        </div>
        <div style="font-size:11px; color:#64748B; margin-bottom:6px;">
          Size: <strong>${m.top_size} / ${m.bottom_size}</strong> • Pref: ${m.color_pref} • Cap: ₹${m.budget_max}
        </div>
        ${
          top && bot
            ? `<div class="outfit-mini">
                <div><span class="swatch" style="background:${top.color_hex};"></span><strong>Top:</strong> ${top.name} (₹${top.price})</div>
                <div style="margin-top:3px;"><span class="swatch" style="background:${bot.color_hex};"></span><strong>Bottom:</strong> ${bot.name} (₹${bot.price})</div>
                <div style="margin-top:5px; display:flex; justify-content:space-between; align-items:center;">
                  <strong style="color:#059669;">Total: ₹${ao.total}</strong>
                  <button class="btn ghost-dark squad-vton-btn" style="padding:3px 8px; font-size:10.5px;" data-top="${top.sku_id}" data-bot="${bot.sku_id}">Preview VTON</button>
                </div>
              </div>`
            : `<div class="outfit-mini">Pending AI assignment...</div>`
        }
      </div>`;
    })
    .join("");

  grid.querySelectorAll(".squad-vton-btn").forEach((b) => {
    b.addEventListener("click", () => {
      document.getElementById("vtonTopSelect").value = b.dataset.top;
      document.getElementById("vtonBotSelect").value = b.dataset.bot;
      switchTab("vton");
      renderVton();
    });
  });
}

async function createSquadRoom() {
  const data = await api("/api/squads", {
    method: "POST",
    body: JSON.stringify({
      title: document.getElementById("newRoomTitle").value,
      occasion: document.getElementById("newRoomOccasion").value,
      palette_group: document.getElementById("newRoomPalette").value,
      host_name: document.getElementById("newRoomHost").value,
      hub_id: state.activeHubId,
    }),
  });
  state.activeRoomCode = data.room.room_code;
  await loadSquadList();
  showToast(`Created Squad Room ${state.activeRoomCode}!`);
}

async function joinSquadRoom() {
  const data = await api(`/api/squads/${state.activeRoomCode}/join`, {
    method: "POST",
    body: JSON.stringify({
      member_name: document.getElementById("joinName").value,
      top_size: document.getElementById("joinTopSize").value,
      bottom_size: document.getElementById("joinBotSize").value,
      color_pref: document.getElementById("joinColor").value,
      budget_max: Number(document.getElementById("joinBudget").value),
      pay_mode: document.getElementById("joinPayMode").value,
    }),
  });
  await loadSquadDetail(state.activeRoomCode);
  showToast(`Joined ${data.room.room_code} & re-solved non-identical coordinated outfits!`);
}

async function solveSquad(code) {
  await api(`/api/squads/${code}/solve`, { method: "POST", body: "{}" });
  await loadSquadDetail(code);
  showToast(`AI Group Solver refreshed coordinated outfits for ${code}`);
}

async function checkoutSquad(code) {
  const res = await api(`/api/squads/${code}/checkout`, { method: "POST", body: "{}" });
  document.getElementById("squadCheckoutResult").innerHTML = `
    <div class="rationale-box" style="margin-top:10px;">
      <strong>Squad Dispatched (${res.order_id})!</strong> ${res.members_count} coordinated outfits (${res.split_upi_payers} Split UPI, ${res.host_consolidated_items} Host Pay) •
      Total GMV <strong>₹${res.total_gmv.toLocaleString()}</strong> • Net CM2 <strong>₹${res.cm2_amount.toLocaleString()}</strong> • ETA <strong>${res.eta_mins} mins</strong>.
    </div>
  `;
  await loadSquadDetail(code);
  await loadOrders();
  showToast(`Squad ${code} dispatched in ${res.eta_mins} mins!`);
}

/* VIRTUAL TRY-ON */
function populateVtonSelects() {
  const tops = state.catalog.filter((p) => p.category === "top");
  const bots = state.catalog.filter((p) => p.category === "bottom");
  const outs = state.catalog.filter((p) => p.category === "outerwear");

  document.getElementById("vtonTopSelect").innerHTML = tops.map((p) => `<option value="${p.sku_id}">${p.name} (₹${p.price})</option>`).join("");
  document.getElementById("vtonBotSelect").innerHTML = bots.map((p) => `<option value="${p.sku_id}">${p.name} (₹${p.price})</option>`).join("");
  document.getElementById("vtonOutSelect").innerHTML = `<option value="">None (Shirt Only)</option>` + outs.map((p) => `<option value="${p.sku_id}">${p.name} (₹${p.price})</option>`).join("");
}

async function renderVton() {
  const consent = document.getElementById("dpdpConsent").checked;
  try {
    const res = await api("/api/vton/preview", {
      method: "POST",
      body: JSON.stringify({
        user_id: "aarav",
        dpdp_consent: consent,
        top_sku: document.getElementById("vtonTopSelect").value,
        bottom_sku: document.getElementById("vtonBotSelect").value,
        outerwear_sku: document.getElementById("vtonOutSelect").value || null,
        user_photo_b64: state.vtonPhotoB64,
        sample_label: document.getElementById("vtonSampleSelect").value,
      }),
    });
    state.lastVtonA = res;
    const frameA = document.getElementById("vtonPreviewA");
    if (res.preview_data_url) {
      frameA.innerHTML = `<img src="${res.preview_data_url}" alt="Snitch Mirror Virtual Try-On Preview" />`;
    } else {
      frameA.innerHTML = `<div><strong>${res.top?.name || ""}</strong><br/>+ ${res.bottom?.name || ""}</div>`;
    }
    const itemsList = [res.top?.name, res.outerwear?.name, res.bottom?.name].filter(Boolean).join(" + ");
    document.getElementById("vtonMetaA").innerHTML = `<strong>${itemsList}</strong><br/>Session ${res.session_id} • Cost ₹${res.economics.estimated_cost_inr} • C2PA Tagged`;
    document.getElementById("vtonStatusStrip").innerHTML = `
      <strong>Privacy &amp; Compliance:</strong> ${res.visual_disclaimer} | 24h Auto-Purge Enabled | Zero Model Training.
    `;
    showToast(`Rendered Virtual Try-On (${res.session_id})`);
  } catch (err) {
    showToast(err.message);
  }
}

function pinLookB() {
  if (!state.lastVtonA) return showToast("Generate Look A first!");
  document.getElementById("vtonPreviewB").innerHTML = document.getElementById("vtonPreviewA").innerHTML;
  document.getElementById("vtonMetaB").innerHTML = document.getElementById("vtonMetaA").innerHTML;
  showToast("Pinned Look A to Look B for side-by-side comparison!");
}

async function purgeVton() {
  await api("/api/vton/purge", { method: "DELETE" });
  state.vtonPhotoB64 = null;
  document.getElementById("vtonFileInput").value = "";
  document.getElementById("vtonPreviewA").textContent = "All photos purged under DPDP Act (Nov 2025).";
  document.getElementById("vtonPreviewB").textContent = "Purged.";
  showToast("DPDP 1-Tap Purge Complete: all photos deleted.");
}

/* OPS, QR BRIDGE & TRY-2-FIT */
async function scanQrBridge(partner) {
  const res = await api("/api/qr-bridge/scan", {
    method: "POST",
    body: JSON.stringify({ partner, city: state.hubs.find((h) => h.hub_id === state.activeHubId)?.city || "Bengaluru" }),
  });
  document.getElementById("qrScanResult").innerHTML = `
    <strong>${res.partner} QR Style Pass Scanned!</strong> CAC: ₹${res.cac_inr} (0% coupon) • Unlocked: ${res.unlocked.join(", ")}.
  `;
  showToast(`${partner} QR Style Pass onboarded customer for ₹20 CAC!`);
}

async function toggleMonsoon() {
  const res = await api("/api/hubs/toggle-monsoon", {
    method: "POST",
    body: JSON.stringify({ hub_id: state.activeHubId }),
  });
  const idx = state.hubs.findIndex((h) => h.hub_id === state.activeHubId);
  if (idx >= 0) state.hubs[idx] = res.hub;
  updateHubBar();
  showToast(`Monsoon Rain-Shield ${res.hub.monsoon_active ? "ACTIVATED (2.5 km)" : "CLEARED (4.0 km)"}`);
}

async function loadOrders() {
  const data = await api("/api/orders");
  const el = document.getElementById("ordersList");
  el.innerHTML = data.orders
    .map(
      (o) => `
    <div class="order-card">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:4px;">
        <strong>${o.order_id} (${o.channel})</strong>
        <span class="pill ${o.status === "COMPLETED" ? "emerald" : "amber"}">${o.status}</span>
      </div>
      <div style="color:#CBD5E1; margin-bottom:4px;">
        ${o.items.map((i) => `${i.name} (${i.size})`).join(" + ")}
        ${o.backup_sku ? `<br/><span style="color:#FCD34D;">+ Try-2-Fit Backup: ${o.backup_sku.name || o.backup_sku.sku_id} (${o.backup_sku.size})</span>` : ""}
      </div>
      <div style="display:flex; justify-content:space-between; align-items:center; color:#94A3B8;">
        <span>Hold: ₹${o.upi_hold_amount} | Settled: <strong style="color:#34D399;">₹${o.settled_amount}</strong> | CM2: <strong>₹${o.cm2_amount}</strong></span>
        ${
          o.status === "DOORSTEP_TRIAL"
            ? `<div style="display:flex; gap:6px;">
                <button class="btn primary settle-btn" style="padding:4px 8px; font-size:10.5px;" data-id="${o.order_id}" data-out="keep_primary">Keep Primary</button>
                <button class="btn amber-btn settle-btn" style="padding:4px 8px; font-size:10.5px;" data-id="${o.order_id}" data-out="keep_backup">Swap Backup</button>
              </div>`
            : ""
        }
      </div>
    </div>`
    )
    .join("");

  el.querySelectorAll(".settle-btn").forEach((b) => {
    b.addEventListener("click", async () => {
      const res = await api(`/api/orders/${b.dataset.id}/settle`, {
        method: "POST",
        body: JSON.stringify({ outcome: b.dataset.out }),
      });
      showToast(`Settled ₹${res.order.settled_amount} via UPI & restocked rejected size to EBO!`);
      await loadOrders();
      await loadCatalogAndOps();
    });
  });
}

/* EXECUTIVE CONSOLE */
async function loadMetrics() {
  const m = await api("/api/metrics");
  const lc = m.live_session_counters;
  document.getElementById("execKpiRow").innerHTML = `
    <div class="kpi-card">
      <div class="kpi-lbl">North Star Share (12M Target)</div>
      <div class="kpi-val" style="color:#059669;">${m.north_star.baseline_share_pct}% &rarr; ${m.north_star.target_m12_share_pct}%</div>
      <div class="kpi-sub">${m.north_star.y1_total_orders.toLocaleString()} Y1 orders | ₹${m.north_star.y1_gmv_cr} Cr GMV</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-lbl">Q-Comm Guardrail &amp; Total Pie</div>
      <div class="kpi-val" style="color:#4F46E5;">+${m.guardrails.qcomm_growth_pct}% / +${m.guardrails.total_fast_growth_pct}%</div>
      <div class="kpi-sub">Q-Comm: 25.5k &rarr; 27.0k/mo | Total: 30k &rarr; 46.95k</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-lbl">Per-Order CM2 Multiple</div>
      <div class="kpi-val">${m.unit_economics.cm2_multiple}x</div>
      <div class="kpi-sub">₹${m.unit_economics.snitch_now_cm2} (${m.unit_economics.snitch_now_cm2_pct}%) vs ₹${m.unit_economics.qcomm_cm2} Q-Comm</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-lbl">Live Localhost DB Activity</div>
      <div class="kpi-val">${lc.orders_recorded} Orders</div>
      <div class="kpi-sub">GMV ₹${lc.live_gmv_inr.toLocaleString()} | CM2 ₹${lc.live_cm2_inr.toLocaleString()} | ${lc.ai_stylist_queries} AI queries</div>
    </div>
  `;

  const milestones = [
    { lbl: "M0 Baseline", sn: 4.5, qc: 25.5, sh: 15.0 },
    { lbl: "M3 (BLR Live)", sn: 7.3, qc: 25.8, sh: 22.1 },
    { lbl: "M6 (+MUM + QR)", sn: 11.2, qc: 26.2, sh: 29.9 },
    { lbl: "M9 (+DEL + Squad)", sn: 15.4, qc: 26.6, sh: 36.7 },
    { lbl: "M12 (Full Scale)", sn: 19.95, qc: 27.0, sh: 42.5 },
  ];
  document.getElementById("execRampChart").innerHTML = milestones
    .map(
      (r) => `
    <div class="bar-row">
      <strong>${r.lbl} (${r.sh}%)</strong>
      <div class="bar-track" style="display:flex;">
        <div class="bar-fill" style="width:${(r.sn / 50) * 100}%; background:#059669;" title="Snitch Now ${r.sn}k"></div>
        <div class="bar-fill" style="width:${(r.qc / 50) * 100}%; background:#F59E0B;" title="Q-Comm ${r.qc}k"></div>
      </div>
      <span>${(r.sn + r.qc).toFixed(1)}k/mo</span>
    </div>`
    )
    .join("") + `<p class="muted-p" style="margin-top:10px;">Green = Snitch Now 2.0 (4.5k &rarr; 19.95k/mo) • Amber = Q-Commerce Partners (25.5k &rarr; 27.0k/mo, zero cannibalization).</p>`;

  const b = m.budget_cr;
  const rows = [
    ["Hubs, Pods & Buffer Stock", b.hubs_and_stock, "#0F172A"],
    ["QR Bridge & Non-Discount GTM", b.non_discount_gtm, "#059669"],
    ["AI, VTON, Squad & POS Tech", b.ai_vton_pos_tech, "#4F46E5"],
    ["Pickers, 3PL & Peak Retainers", b.pickers_3pl_retainers, "#0284C7"],
    ["Contingency SLA Reserve", b.contingency_reserve, "#D97706"],
  ];
  document.getElementById("execBudgetAndCm2").innerHTML =
    rows
      .map(
        ([lbl, amt, col]) => `
      <div class="bar-row">
        <span>${lbl}</span>
        <div class="bar-track"><div class="bar-fill" style="width:${(amt / 10) * 100}%; background:${col};"></div></div>
        <strong>₹${amt.toFixed(2)} Cr</strong>
      </div>`
      )
      .join("") +
    `<div class="telemetry-strip light" style="margin-top:10px;">
      <strong>Budget Cap Audit:</strong> ₹${b.active_total.toFixed(2)} Cr Active + ₹${b.contingency_reserve.toFixed(2)} Cr Reserve = <strong>₹${b.hard_cap.toFixed(2)} Cr</strong> (0% discount burn • ~18.1-mo payback).
    </div>`;
}

window.addEventListener("DOMContentLoaded", init);
