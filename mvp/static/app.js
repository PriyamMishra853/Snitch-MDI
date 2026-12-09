/* Snitch Now 2.0 — Consumer Fashion Editorial Storefront Controller */
import { renderGarmentSVG } from "/garments.js";

const state = {
  hubs: [],
  activeHubId: "BLR-IND-04",
  reserveOne: true,
  visualPreset: "",
  catalog: [],
  activeCat: "all",
  selectedSizes: {}, // sku_id -> size
  bag: [],           // [{sku_id, name, category, color_hex, color_name, size, price}]
  try2FitEnabled: true,
  backupSizeChoice: "",
  activeRoomCode: "TECHFEST-26",
  vtonPhotoB64: null,
  lastVtonA: null,
  fitProfile: null,
};

async function api(url, opts = {}) {
  const res = await fetch(url, {
    headers: { "Content-Type": "application/json" },
    ...opts,
  });
  const data = await res.json();
  if (!res.ok) throw new Error(data.error || "Something went wrong");
  return data;
}

function showToast(msg) {
  const el = document.getElementById("toast");
  el.textContent = msg;
  el.classList.add("show");
  setTimeout(() => el.classList.remove("show"), 3200);
}

function switchTab(tabId) {
  document.querySelectorAll(".nav-link").forEach((b) => b.classList.toggle("active", b.dataset.tab === tabId));
  document.querySelectorAll(".view").forEach((v) => v.classList.toggle("active", v.id === `tab-${tabId}`));
  if (tabId === "squad") loadSquadDetail(state.activeRoomCode);
  if (tabId === "drops") { loadCatalogAndDrops(); loadOrders(); }
  if (tabId === "strategy") loadMetrics();
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function openBag() {
  renderBagDrawer();
  document.getElementById("bagBackdrop").classList.remove("hidden");
  document.getElementById("bagDrawer").classList.remove("hidden");
}

function closeBag() {
  document.getElementById("bagBackdrop").classList.add("hidden");
  document.getElementById("bagDrawer").classList.add("hidden");
}

async function init() {
  const params = new URLSearchParams(window.location.search);
  const qSquad = params.get("squad");

  document.querySelectorAll(".nav-link").forEach((btn) => {
    btn.addEventListener("click", () => switchTab(btn.dataset.tab));
  });
  document.getElementById("brandHome").addEventListener("click", (e) => {
    e.preventDefault();
    switchTab("shop");
  });

  await loadHubs();
  await loadFitVault();
  await loadCatalogAndDrops();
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
    await loadCatalogAndDrops();
    await runStylistQuery();
  });

  document.getElementById("reserveOneToggle").addEventListener("change", async (e) => {
    state.reserveOne = e.target.checked;
    await loadCatalogAndDrops();
    await runStylistQuery();
    showToast(state.reserveOne ? "Reserve-1 Guard active (qty <= 1 hidden)" : "Reserve-1 Guard disabled");
  });

  // Shop & Style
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
      const same = state.visualPreset === b.dataset.vs;
      state.visualPreset = same ? "" : b.dataset.vs;
      document.querySelectorAll(".vs-btn").forEach((x) => x.classList.toggle("active-vs", x.dataset.vs === state.visualPreset));
      runStylistQuery();
    });
  });
  document.getElementById("inspoFileInput").addEventListener("change", (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    // Map uploaded photo filename or default to aesthetic search query
    const fn = file.name.toLowerCase();
    state.visualPreset = fn.includes("cargo") || fn.includes("street") ? "fest_streetwear" : (fn.includes("goa") || fn.includes("linen") ? "goa_cuban" : "ig_old_money");
    document.querySelectorAll(".vs-btn").forEach((x) => x.classList.toggle("active-vs", x.dataset.vs === state.visualPreset));
    showToast(`Matched style inspiration from "${file.name}" against live store stock!`);
    runStylistQuery();
  });
  document.querySelectorAll(".refine-q").forEach((b) => {
    b.addEventListener("click", () => {
      const inp = document.getElementById("stylistInput");
      inp.value = `${inp.value.trim()} ${b.dataset.add}`;
      runStylistQuery();
    });
  });
  document.getElementById("clearFiltersBtn").addEventListener("click", () => {
    state.visualPreset = "";
    document.querySelectorAll(".vs-btn").forEach((x) => x.classList.remove("active-vs"));
    document.getElementById("stylistInput").value = "I need a complete outfit for a college farewell under ₹2,500";
    runStylistQuery();
  });

  // Catalog Category Tabs
  document.querySelectorAll(".cat-tab").forEach((t) => {
    t.addEventListener("click", () => {
      state.activeCat = t.dataset.cat;
      document.querySelectorAll(".cat-tab").forEach((x) => x.classList.toggle("active", x === t));
      renderCatalogGrid();
    });
  });

  // Bag Drawer & Fit Vault Modal
  document.getElementById("bagOpenBtn").addEventListener("click", openBag);
  document.getElementById("bagCloseBtn").addEventListener("click", closeBag);
  document.getElementById("bagBackdrop").addEventListener("click", closeBag);
  document.getElementById("placeOrderBtn").addEventListener("click", placeBagOrder);

  document.getElementById("fitProfileBtn").addEventListener("click", () => {
    document.getElementById("fitModal").classList.remove("hidden");
  });
  document.getElementById("fitModalClose").addEventListener("click", () => {
    document.getElementById("fitModal").classList.add("hidden");
  });

  // Squad Shopping
  document.getElementById("squadRoomSelect").addEventListener("change", (e) => {
    state.activeRoomCode = e.target.value;
    loadSquadDetail(state.activeRoomCode);
  });
  const toggleSquadDrawer = () => document.getElementById("createSquadPanel").classList.toggle("hidden");
  document.getElementById("toggleCreateSquadBtn").addEventListener("click", toggleSquadDrawer);
  document.getElementById("addFriendToggleBtn").addEventListener("click", () => {
    document.getElementById("createSquadPanel").classList.remove("hidden");
  });
  document.getElementById("createRoomBtn").addEventListener("click", createSquadRoom);
  document.getElementById("joinRoomBtn").addEventListener("click", joinSquadRoom);
  document.getElementById("solveSquadBtn").addEventListener("click", () => solveSquad(state.activeRoomCode));
  document.getElementById("checkoutSquadBtn").addEventListener("click", () => checkoutSquad(state.activeRoomCode));
  document.getElementById("copyShareBtn").addEventListener("click", () => {
    const link = `${window.location.origin}/?squad=${state.activeRoomCode}`;
    navigator.clipboard?.writeText(link).catch(() => {});
    showToast(`Invite link copied! Open ${link} in another tab.`);
  });

  // VTON
  document.getElementById("vtonFileInput").addEventListener("change", (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      state.vtonPhotoB64 = reader.result;
      showToast("Full-length photo loaded for Snitch Mirror preview.");
    };
    reader.readAsDataURL(file);
  });
  document.getElementById("renderVtonBtn").addEventListener("click", renderVton);
  document.getElementById("saveLookBBtn").addEventListener("click", pinLookB);
  document.getElementById("dpdpPurgeBtn").addEventListener("click", purgeVton);
  document.getElementById("vtonAddToBagBtn").addEventListener("click", addVtonLookToBag);

  // Ops & Strategy
  document.querySelectorAll(".qr-scan-btn").forEach((b) => {
    b.addEventListener("click", () => scanQrBridge(b.dataset.partner));
  });
  document.getElementById("monsoonToggleBtn").addEventListener("click", toggleMonsoon);
}

/* HUBS & FIT VAULT */
async function loadHubs() {
  const data = await api("/api/hubs");
  state.hubs = data.hubs;
  document.getElementById("hubSelect").innerHTML = state.hubs
    .map((h) => `<option value="${h.hub_id}" ${h.hub_id === state.activeHubId ? "selected" : ""}>${h.city} — ${h.name}</option>`)
    .join("");
  updateHubBar();
}

function updateHubBar() {
  const hub = state.hubs.find((h) => h.hub_id === state.activeHubId) || state.hubs[0];
  if (!hub) return;
  const eta = hub.base_eta_mins + (hub.monsoon_active ? 12 : 0);
  const badge = document.getElementById("hubEtaBadge");
  badge.textContent = hub.monsoon_active ? `${eta} min (Rain)` : `${eta} min`;
  badge.className = hub.monsoon_active ? "eta-tag rain" : "eta-tag";
  document.getElementById("rackHeading").textContent = `Browse Live Store Rack — ${hub.name}`;
  const mInfo = document.getElementById("monsoonInfo");
  if (mInfo) {
    mInfo.innerHTML = `<strong>Active Hub:</strong> ${hub.name} (${hub.city}) &bull; <strong>Delivery Radius:</strong> ${hub.radius_km} km &bull; <strong>Live ETA:</strong> ${eta} mins &bull; <strong>Rain-Shield:</strong> ${hub.monsoon_active ? "ACTIVE (2.5 km)" : "Normal (4.0 km)"}`;
  }
}

async function loadFitVault() {
  const data = await api("/api/fit-vault");
  state.fitProfile = data.profile;
  if (data.profile) {
    document.getElementById("fitVaultChip").textContent = `Fit Vault: ${data.profile.slim_top_size}/${data.profile.relaxed_top_size} • ${data.profile.bottom_waist}`;
    document.getElementById("fitModalBody").innerHTML = `
      <p class="muted-copy" style="margin-bottom:10px;">Your saved 1P sizing learned from past kept orders and Try-2-Fit selections:</p>
      <div class="soft-banner">
        <div><strong>Relaxed / Linen Shirts:</strong> Size ${data.profile.relaxed_top_size}</div>
        <div><strong>Slim / Tailored Shirts:</strong> Size ${data.profile.slim_top_size}</div>
        <div><strong>Korean &amp; Cargo Trousers:</strong> Waist ${data.profile.bottom_waist}</div>
        <div><strong>Owned Closet Match:</strong> Olive Parachute Cargo (32)</div>
      </div>
      <p class="muted-copy" style="margin-top:10px;">Photo Privacy Consent: <strong>${data.profile.dpdp_photo_consent ? "Opted In (24h Auto-Purge)" : "Not Stored"}</strong></p>
    `;
  }
}

/* CATALOG & DROP CLUB */
async function loadCatalogAndDrops() {
  const data = await api(`/api/catalog?hub_id=${state.activeHubId}&reserve_one=${state.reserveOne ? 1 : 0}`);
  state.catalog = data.products;
  populateVtonSelects();
  renderCatalogGrid();

  const drops = state.catalog.filter((p) => p.is_drop_exclusive);
  document.getElementById("dropClubList").innerHTML = drops
    .map(
      (p) => `
    <div class="drop-row">
      <div style="display:flex; align-items:center; gap:10px;">
        <div style="width:54px; flex-shrink:0;">${renderGarmentSVG(p, 52)}</div>
        <div style="flex:1;">
          <div style="display:flex; justify-content:space-between;">
            <strong>${p.name}</strong>
            <strong>&#8377;${p.price}</strong>
          </div>
          <div style="color:#66635E; font-size:11px;">${p.color_name} &bull; ${p.fabric} &bull; ${p.drop_label}</div>
          <div style="margin-top:5px; display:flex; gap:6px;">
            <button class="btn-outline add-drop-bag" style="padding:4px 9px; font-size:11px;" data-sku="${p.sku_id}">Add to Bag</button>
            <button class="btn-outline try-drop-vton" style="padding:4px 9px; font-size:11px;" data-sku="${p.sku_id}" data-cat="${p.category}">Try On</button>
          </div>
        </div>
      </div>
    </div>`
    )
    .join("");

  document.querySelectorAll(".add-drop-bag").forEach((b) => {
    b.addEventListener("click", () => addSkuToBag(b.dataset.sku));
  });
  document.querySelectorAll(".try-drop-vton").forEach((b) => {
    b.addEventListener("click", () => sendSkuToVton(b.dataset.sku, b.dataset.cat));
  });
}

function renderCatalogGrid() {
  const filtered = state.catalog.filter((p) => {
    if (p.category === "basic") return false;
    if (state.activeCat === "all") return true;
    if (state.activeCat === "drops") return p.is_drop_exclusive;
    if (state.activeCat === "footwear_acc") return p.category === "footwear" || p.category === "accessory";
    return p.category === state.activeCat;
  });

  const grid = document.getElementById("catalogGrid");
  grid.innerHTML = filtered
    .map((p) => {
      const sizes = Object.keys(p.sizes);
      const chosenSize = state.selectedSizes[p.sku_id] && sizes.includes(state.selectedSizes[p.sku_id]) ? state.selectedSizes[p.sku_id] : sizes[0];
      state.selectedSizes[p.sku_id] = chosenSize;
      return `
      <div class="prod-card">
        <div>
          <div class="prod-img-box">
            ${p.is_drop_exclusive ? `<span class="drop-badge">EARLY DROP</span>` : ""}
            ${renderGarmentSVG(p, 128)}
          </div>
          <div style="margin-top:8px;">
            <div class="prod-title">${p.name}</div>
            <div class="prod-meta">${p.color_name} &bull; ${p.fit_type} Fit &bull; ${p.fabric}</div>
            <div class="prod-price">&#8377;${p.price.toLocaleString()}</div>
          </div>
          <div class="size-chips">
            ${sizes.map((sz) => `<button class="sz-chip ${sz === chosenSize ? "sel" : ""}" data-sku="${p.sku_id}" data-sz="${sz}">${sz}</button>`).join("")}
          </div>
        </div>
        <div class="prod-actions">
          <button class="btn-outline cat-vton-btn" style="flex:1; padding:7px 8px; font-size:11.5px;" data-sku="${p.sku_id}" data-cat="${p.category}">Try On</button>
          <button class="btn-black cat-bag-btn" style="flex:1.2; padding:7px 8px; font-size:11.5px;" data-sku="${p.sku_id}">Add to Bag</button>
        </div>
      </div>`;
    })
    .join("");

  grid.querySelectorAll(".sz-chip").forEach((c) => {
    c.addEventListener("click", () => {
      state.selectedSizes[c.dataset.sku] = c.dataset.sz;
      renderCatalogGrid();
    });
  });
  grid.querySelectorAll(".cat-bag-btn").forEach((b) => {
    b.addEventListener("click", () => addSkuToBag(b.dataset.sku, state.selectedSizes[b.dataset.sku]));
  });
  grid.querySelectorAll(".cat-vton-btn").forEach((b) => {
    b.addEventListener("click", () => sendSkuToVton(b.dataset.sku, b.dataset.cat));
  });
}

/* AI STYLIST LOOKBOOKS */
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

  const it = res.intent;
  document.getElementById("stylistMetaLine").textContent =
    `Showing ${res.outfits.length} complete ${it.occasion} outfits <= ₹${it.budget_max.toLocaleString()} in stock at ${res.hub.name} (${res.hub.base_eta_mins} mins)`;

  const wrap = document.getElementById("stylistResults");
  if (!res.outfits.length) {
    wrap.innerHTML = `<div class="look-card">No complete look found under ₹${it.budget_max}. Try increasing budget or resetting filters.</div>`;
    return;
  }

  wrap.innerHTML = res.outfits
    .map((lk) => {
      const pieces = [lk.top, lk.bottom, lk.addon].filter(Boolean);
      return `
      <div class="look-card">
        <div>
          <div class="look-top">
            <div>
              <span class="kicker">${it.occasion.toUpperCase()} EDIT &bull; ${lk.eta_mins} MIN DELIVERY</span>
              <h3>${lk.title}</h3>
            </div>
            <span class="look-price-badge">&#8377;${lk.total_price.toLocaleString()}</span>
          </div>

          <div class="look-visual-strip" style="margin-top:10px;">
            ${pieces
              .map(
                (pc) => `
              <div class="look-piece-mini">
                ${renderGarmentSVG(pc, 84)}
                <div class="p-name">${pc.name}</div>
                <div class="p-sub">Size ${pc.recommended_size} &bull; &#8377;${pc.price}</div>
              </div>`
              )
              .join("")}
          </div>

          <div class="look-rationale" style="margin-top:10px;">
            <strong>Stylist Note:</strong> ${lk.rationale}
          </div>
        </div>

        <div class="look-footer">
          <div class="try2fit-tag">
            ${lk.try2fit_eligible && lk.backup_top_size ? `✓ Eligible for FREE Try-2-Fit (add ₹0 Size ${lk.backup_top_size} backup at door)` : "✓ In stock at nearest Snitch store"}
          </div>
          <div class="look-btns">
            <button class="btn-outline look-vton-btn" data-top="${lk.top.sku_id}" data-bot="${lk.bottom.sku_id}">Try On My Photo</button>
            <button class="btn-black look-bag-btn" style="flex:1;" data-look='${JSON.stringify(lk).replace(/'/g, "&apos;")}'>Add Outfit to Bag (&#8377;${lk.total_price.toLocaleString()})</button>
          </div>
        </div>
      </div>`;
    })
    .join("");

  wrap.querySelectorAll(".look-vton-btn").forEach((b) => {
    b.addEventListener("click", () => {
      document.getElementById("vtonTopSelect").value = b.dataset.top;
      document.getElementById("vtonBotSelect").value = b.dataset.bot;
      document.getElementById("vtonOutSelect").value = "";
      switchTab("vton");
      renderVton();
    });
  });

  wrap.querySelectorAll(".look-bag-btn").forEach((b) => {
    b.addEventListener("click", () => {
      const lk = JSON.parse(b.dataset.look);
      [lk.top, lk.bottom, lk.addon].filter(Boolean).forEach((pc) => {
        state.bag.push({
          sku_id: pc.sku_id,
          name: pc.name,
          category: pc.category,
          color_hex: pc.color_hex,
          color_name: pc.color_name,
          size: pc.recommended_size,
          price: pc.price,
        });
      });
      if (lk.backup_top_size) state.backupSizeChoice = lk.backup_top_size;
      updateBagBadge();
      openBag();
    });
  });
}

/* SHOPPING BAG & TRY-2-FIT CHECKOUT */
function addSkuToBag(skuId, chosenSize = null) {
  const p = state.catalog.find((x) => x.sku_id === skuId);
  if (!p) return;
  const sz = chosenSize || Object.keys(p.sizes)[0] || "M";
  state.bag.push({
    sku_id: p.sku_id,
    name: p.name,
    category: p.category,
    color_hex: p.color_hex,
    color_name: p.color_name,
    size: sz,
    price: p.price,
  });
  updateBagBadge();
  showToast(`Added ${p.name} (${sz}) to Bag`);
}

function updateBagBadge() {
  document.getElementById("bagCountBadge").textContent = String(state.bag.length);
}

function renderBagDrawer() {
  const wrap = document.getElementById("bagItemsWrap");
  if (!state.bag.length) {
    wrap.innerHTML = `<div class="soft-banner">Your bag is empty. Add a complete look or any piece from the store rack!</div>`;
    document.getElementById("try2FitBox").innerHTML = "";
    document.getElementById("bagSummary").innerHTML = "";
    document.getElementById("placeOrderBtn").disabled = true;
    return;
  }
  document.getElementById("placeOrderBtn").disabled = false;

  wrap.innerHTML = state.bag
    .map(
      (it, idx) => `
    <div class="bag-row">
      <div style="width:46px; flex-shrink:0;">${renderGarmentSVG(it, 44)}</div>
      <div style="flex:1;">
        <div style="font-size:12.5px; font-weight:700;">${it.name}</div>
        <div style="font-size:11px; color:#66635E;">Size ${it.size} &bull; &#8377;${it.price}</div>
      </div>
      <button class="close-x remove-bag-item" data-idx="${idx}" style="font-size:18px;">&times;</button>
    </div>`
    )
    .join("");

  wrap.querySelectorAll(".remove-bag-item").forEach((b) => {
    b.addEventListener("click", () => {
      state.bag.splice(Number(b.dataset.idx), 1);
      updateBagBadge();
      renderBagDrawer();
    });
  });

  const subtotal = state.bag.reduce((s, x) => s + x.price, 0);
  const topItem = state.bag.find((x) => x.category === "top" || x.category === "outerwear");
  const sizeSeq = ["S", "M", "L", "XL", "XXL"];
  let adjSize = "L";
  if (topItem && sizeSeq.includes(topItem.size)) {
    const idx = sizeSeq.indexOf(topItem.size);
    adjSize = idx + 1 < sizeSeq.length ? sizeSeq[idx + 1] : sizeSeq[idx - 1];
  }
  if (!state.backupSizeChoice) state.backupSizeChoice = adjSize;

  const isFree = subtotal >= 1499;
  const tryBox = document.getElementById("try2FitBox");
  if (topItem) {
    tryBox.innerHTML = `
      <label style="display:flex; gap:8px; align-items:flex-start; cursor:pointer;">
        <input type="checkbox" id="bagTry2FitChk" ${state.try2FitEnabled ? "checked" : ""} />
        <span>
          <strong>Try-2-Fit Doorstep Backup (${isFree ? "FREE on ₹1,499+" : "₹49 fee"})</strong><br/>
          Bring <strong>${topItem.name}</strong> in backup Size
          <select id="bagBackupSizeSel" style="padding:1px 4px; border-radius:4px;">
            ${sizeSeq.filter((s) => s !== topItem.size).map((s) => `<option value="${s}" ${s === state.backupSizeChoice ? "selected" : ""}>${s}</option>`).join("")}
          </select>
          at ₹0 upfront. Rider waits 7 mins; pay only for kept items!
        </span>
      </label>
    `;
    document.getElementById("bagTry2FitChk").addEventListener("change", (e) => {
      state.try2FitEnabled = e.target.checked;
      renderBagDrawer();
    });
    document.getElementById("bagBackupSizeSel").addEventListener("change", (e) => {
      state.backupSizeChoice = e.target.value;
    });
  } else {
    tryBox.innerHTML = `Add any shirt or overshirt to unlock <strong>Try-2-Fit</strong> backup sizing at your door.`;
  }

  const backupPrice = topItem && state.try2FitEnabled ? topItem.price : 0;
  const convFee = !isFree && topItem && state.try2FitEnabled ? 49 : 0;
  const holdAmt = subtotal + backupPrice + convFee;
  document.getElementById("bagSummary").innerHTML = `
    <div style="display:flex; justify-content:space-between;"><span>Items Subtotal:</span><strong>&#8377;${subtotal.toLocaleString()}</strong></div>
    <div style="display:flex; justify-content:space-between;"><span>60-Min Delivery:</span><strong style="color:#166534;">FREE</strong></div>
    <div style="display:flex; justify-content:space-between;"><span>UPI Pre-Auth Hold (settles kept only):</span><strong>&#8377;${holdAmt.toLocaleString()}</strong></div>
  `;
}

async function placeBagOrder() {
  if (!state.bag.length) return;
  const topItem = state.bag.find((x) => x.category === "top" || x.category === "outerwear");
  const backup = topItem && state.try2FitEnabled
    ? { sku_id: topItem.sku_id, name: topItem.name, size: state.backupSizeChoice || "L", price: topItem.price }
    : null;

  const res = await api("/api/orders/checkout", {
    method: "POST",
    body: JSON.stringify({
      hub_id: state.activeHubId,
      items: state.bag,
      try2fit_enabled: Boolean(backup),
      backup_sku: backup,
    }),
  });

  state.bag = [];
  state.backupSizeChoice = "";
  updateBagBadge();
  closeBag();
  await loadOrders();
  await loadCatalogAndDrops();
  switchTab("drops");
  showToast(`Order ${res.order.order_id} dispatched! ETA ${res.order.eta_mins} mins.`);
}

/* SQUAD SHOPPING */
async function loadSquadList() {
  const data = await api("/api/squads");
  const sel = document.getElementById("squadRoomSelect");
  sel.innerHTML = data.rooms.map((r) => `<option value="${r.room_code}">${r.title} (${r.room_code})</option>`).join("");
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
  document.getElementById("squadSummaryBar").textContent = `${hub.name} (${hub.base_eta_mins}m delivery) • ${room.theme} • ${members.length} Friends • Total ₹${squad_total.toLocaleString()}`;
  const link = `${window.location.origin}/?squad=${room.room_code}`;
  document.getElementById("shareUrlBanner").innerHTML = `<strong>Shareable WhatsApp / Invite Link:</strong> <a href="${link}" style="color:#9A3412; font-weight:700;">${link}</a> — open in a second tab to see real-time sync.`;

  const grid = document.getElementById("squadGrid");
  grid.innerHTML = members
    .map((m) => {
      const ao = m.assigned_outfit;
      const top = ao?.top;
      const bot = ao?.bottom;
      return `
      <div class="member-look-card">
        <div class="member-top">
          <div>
            <strong>${m.member_name}</strong>
            <span class="tag-pill ${m.is_host ? "green" : ""}">${m.is_host ? "HOST" : "FRIEND"}</span>
          </div>
          <span class="tag-pill">${m.pay_mode === "split_upi" ? "Split UPI" : "Host Pays"}</span>
        </div>
        <div style="font-size:11.5px; color:#66635E;">
          Size ${m.top_size} / ${m.bottom_size} &bull; ${m.color_pref} &bull; Budget &le; &#8377;${m.budget_max}
        </div>
        ${
          top && bot
            ? `<div class="look-visual-strip">
                <div class="look-piece-mini">${renderGarmentSVG(top, 74)}<div class="p-name">${top.name}</div><div class="p-sub">&#8377;${top.price}</div></div>
                <div class="look-piece-mini">${renderGarmentSVG(bot, 74)}<div class="p-name">${bot.name}</div><div class="p-sub">&#8377;${bot.price}</div></div>
              </div>
              <div style="display:flex; justify-content:space-between; align-items:center; gap:6px; flex-wrap:wrap;">
                <strong>&#8377;${ao.total.toLocaleString()}</strong>
                <div style="display:flex; gap:6px;">
                  <button class="pill-btn light vote-member-btn" data-name="${m.member_name}">&hearts; ${m.votes}</button>
                  <button class="pill-btn light swap-member-btn" data-name="${m.member_name}">Swap Look</button>
                  <button class="pill-btn light squad-vton-btn" data-top="${top.sku_id}" data-bot="${bot.sku_id}">Try On</button>
                </div>
              </div>`
            : `<div class="soft-banner">Waiting for outfit coordination...</div>`
        }
      </div>`;
    })
    .join("");

  grid.querySelectorAll(".vote-member-btn").forEach((b) => {
    b.addEventListener("click", async () => {
      await api(`/api/squads/${code}/vote`, { method: "POST", body: JSON.stringify({ member_name: b.dataset.name }) });
      await loadSquadDetail(code);
    });
  });
  grid.querySelectorAll(".swap-member-btn").forEach((b) => {
    b.addEventListener("click", async () => {
      await api(`/api/squads/${code}/swap`, { method: "POST", body: JSON.stringify({ member_name: b.dataset.name }) });
      await loadSquadDetail(code);
      showToast(`Swapped ${b.dataset.name}'s look while keeping the squad palette!`);
    });
  });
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
  document.getElementById("createSquadPanel").classList.add("hidden");
  await loadSquadList();
  showToast(`Squad Room ${state.activeRoomCode} created!`);
}

async function joinSquadRoom() {
  await api(`/api/squads/${state.activeRoomCode}/join`, {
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
  document.getElementById("createSquadPanel").classList.add("hidden");
  await loadSquadDetail(state.activeRoomCode);
  showToast("Friend added & coordinated non-identical look assigned!");
}

async function solveSquad(code) {
  await api(`/api/squads/${code}/solve`, { method: "POST", body: "{}" });
  await loadSquadDetail(code);
  showToast("Squad outfits re-coordinated!");
}

async function checkoutSquad(code) {
  const res = await api(`/api/squads/${code}/checkout`, { method: "POST", body: "{}" });
  document.getElementById("squadCheckoutResult").innerHTML = `
    <div class="soft-banner" style="background:#ECFDF5; border-color:#BBF7D0; color:#064E3B; margin-top:14px;">
      <strong>Squad Order Dispatched (${res.order_id})!</strong> ${res.members_count} coordinated outfits (${res.split_upi_payers} Split UPI, ${res.host_consolidated_items} Host Pay) &bull;
      Total <strong>&#8377;${res.total_gmv.toLocaleString()}</strong> &bull; Arriving in <strong>${res.eta_mins} mins</strong>.
    </div>
  `;
  await loadOrders();
  showToast(`Squad order ${res.order_id} on the way!`);
}

/* SNITCH MIRROR (VTON) */
function populateVtonSelects() {
  const tops = state.catalog.filter((p) => p.category === "top");
  const bots = state.catalog.filter((p) => p.category === "bottom");
  const outs = state.catalog.filter((p) => p.category === "outerwear");
  document.getElementById("vtonTopSelect").innerHTML = tops.map((p) => `<option value="${p.sku_id}">${p.name} (₹${p.price})</option>`).join("");
  document.getElementById("vtonBotSelect").innerHTML = bots.map((p) => `<option value="${p.sku_id}">${p.name} (₹${p.price})</option>`).join("");
  document.getElementById("vtonOutSelect").innerHTML = `<option value="">None (Shirt Only)</option>` + outs.map((p) => `<option value="${p.sku_id}">${p.name} (₹${p.price})</option>`).join("");
}

function sendSkuToVton(skuId, cat) {
  switchTab("vton");
  if (cat === "bottom") document.getElementById("vtonBotSelect").value = skuId;
  else if (cat === "outerwear") document.getElementById("vtonOutSelect").value = skuId;
  else if (cat === "top") document.getElementById("vtonTopSelect").value = skuId;
  renderVton();
}

async function renderVton() {
  try {
    const res = await api("/api/vton/preview", {
      method: "POST",
      body: JSON.stringify({
        user_id: "aarav",
        dpdp_consent: document.getElementById("dpdpConsent").checked,
        top_sku: document.getElementById("vtonTopSelect").value,
        bottom_sku: document.getElementById("vtonBotSelect").value,
        outerwear_sku: document.getElementById("vtonOutSelect").value || null,
        user_photo_b64: state.vtonPhotoB64,
        sample_label: document.getElementById("vtonSampleSelect").value,
      }),
    });
    state.lastVtonA = res;
    document.getElementById("vtonPreviewA").innerHTML = res.preview_data_url
      ? `<img src="${res.preview_data_url}" alt="Virtual Try-On Look A" />`
      : `<div>${res.top?.name || ""} + ${res.bottom?.name || ""}</div>`;
    const names = [res.top?.name, res.outerwear?.name, res.bottom?.name].filter(Boolean).join(" + ");
    document.getElementById("vtonMetaA").innerHTML = `<strong>${names}</strong>`;
    document.getElementById("vtonStatusStrip").textContent = `${res.visual_disclaimer} (Session ${res.session_id} • 24h auto-purge active)`;
  } catch (err) {
    showToast(err.message);
  }
}

function pinLookB() {
  if (!state.lastVtonA) return showToast("Generate Look A first!");
  document.getElementById("vtonPreviewB").innerHTML = document.getElementById("vtonPreviewA").innerHTML;
  document.getElementById("vtonMetaB").innerHTML = document.getElementById("vtonMetaA").innerHTML;
  showToast("Pinned as Look B — swap pieces and render Look A to compare!");
}

async function purgeVton() {
  await api("/api/vton/purge", { method: "DELETE" });
  state.vtonPhotoB64 = null;
  document.getElementById("vtonFileInput").value = "";
  document.getElementById("vtonPreviewA").textContent = "All uploaded photos deleted (DPDP compliant).";
  document.getElementById("vtonPreviewB").textContent = "Cleared.";
  showToast("Your uploaded photos were deleted.");
}

function addVtonLookToBag() {
  const topSku = document.getElementById("vtonTopSelect").value;
  const botSku = document.getElementById("vtonBotSelect").value;
  const outSku = document.getElementById("vtonOutSelect").value;
  if (topSku) addSkuToBag(topSku, state.fitProfile?.relaxed_top_size || "M");
  if (botSku) addSkuToBag(botSku, state.fitProfile?.bottom_waist || "32");
  if (outSku) addSkuToBag(outSku, state.fitProfile?.relaxed_top_size || "L");
  openBag();
}

/* OPS, QR BRIDGE, ORDERS & STRATEGY CONSOLE */
async function scanQrBridge(partner) {
  const res = await api("/api/qr-bridge/scan", {
    method: "POST",
    body: JSON.stringify({ partner, city: state.hubs.find((h) => h.hub_id === state.activeHubId)?.city || "Bengaluru" }),
  });
  document.getElementById("qrScanResult").innerHTML = `<strong>${res.partner} QR Style Pass Scanned:</strong> Customer onboarded at ₹${res.cac_inr} CAC (0% coupon). Unlocked ${res.unlocked.join(", ")}.`;
  showToast(`${partner} QR Style Pass unlocked 1P Fit Vault!`);
}

async function toggleMonsoon() {
  const res = await api("/api/hubs/toggle-monsoon", {
    method: "POST",
    body: JSON.stringify({ hub_id: state.activeHubId }),
  });
  const idx = state.hubs.findIndex((h) => h.hub_id === state.activeHubId);
  if (idx >= 0) state.hubs[idx] = res.hub;
  updateHubBar();
  showToast(`Monsoon Rain-Shield ${res.hub.monsoon_active ? "enabled (2.5 km)" : "cleared (4.0 km)"}`);
}

async function loadOrders() {
  const data = await api("/api/orders");
  document.getElementById("ordersList").innerHTML = data.orders
    .map(
      (o) => `
    <div class="order-row">
      <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
        <strong>${o.order_id}</strong>
        <span class="tag-pill ${o.status === "COMPLETED" ? "green" : ""}">${o.status}</span>
      </div>
      <div>${o.items.map((i) => `${i.name} (${i.size})`).join(" + ")}</div>
      ${o.backup_sku ? `<div style="color:#9A3412; font-size:11px; margin-top:2px;">+ Try-2-Fit Backup: ${o.backup_sku.name || o.backup_sku.sku_id} (${o.backup_sku.size})</div>` : ""}
      <div style="margin-top:6px; display:flex; justify-content:space-between; align-items:center;">
        <span style="color:#66635E;">Hold ₹${o.upi_hold_amount} &bull; Settled <strong>₹${o.settled_amount}</strong></span>
        ${
          o.status === "DOORSTEP_TRIAL"
            ? `<div style="display:flex; gap:6px;">
                <button class="btn-black settle-btn" style="padding:4px 9px; font-size:11px;" data-id="${o.order_id}" data-out="keep_primary">Keep Primary</button>
                <button class="btn-outline settle-btn" style="padding:4px 9px; font-size:11px;" data-id="${o.order_id}" data-out="keep_backup">Swap Backup</button>
              </div>`
            : ""
        }
      </div>
    </div>`
    )
    .join("");

  document.querySelectorAll(".settle-btn").forEach((b) => {
    b.addEventListener("click", async () => {
      const res = await api(`/api/orders/${b.dataset.id}/settle`, {
        method: "POST",
        body: JSON.stringify({ outcome: b.dataset.out }),
      });
      await loadOrders();
      await loadCatalogAndDrops();
      await loadFitVault();
      showToast(`Settled ₹${res.order.settled_amount} via UPI & restocked return to store!`);
    });
  });
}

async function loadMetrics() {
  const m = await api("/api/metrics");
  const lc = m.live_session_counters;
  document.getElementById("execKpiRow").innerHTML = `
    <div class="kpi-box">
      <div class="lbl">North Star Share (12M)</div>
      <div class="val" style="color:#166534;">${m.north_star.baseline_share_pct}% &rarr; ${m.north_star.target_m12_share_pct}%</div>
      <div class="sub">${m.north_star.y1_total_orders.toLocaleString()} Y1 orders &bull; ₹${m.north_star.y1_gmv_cr} Cr GMV</div>
    </div>
    <div class="kpi-box">
      <div class="lbl">Q-Comm Guardrail</div>
      <div class="val">+${m.guardrails.qcomm_growth_pct}%</div>
      <div class="sub">25.5k &rarr; 27.0k/mo | Total +${m.guardrails.total_fast_growth_pct}%</div>
    </div>
    <div class="kpi-box">
      <div class="lbl">CM2 Uplift</div>
      <div class="val">${m.unit_economics.cm2_multiple}x</div>
      <div class="sub">₹${m.unit_economics.snitch_now_cm2} (${m.unit_economics.snitch_now_cm2_pct}%) vs ₹${m.unit_economics.qcomm_cm2}</div>
    </div>
    <div class="kpi-box">
      <div class="lbl">Live Store DB Activity</div>
      <div class="val">${lc.orders_recorded} Orders</div>
      <div class="sub">GMV ₹${lc.live_gmv_inr.toLocaleString()} &bull; CM2 ₹${lc.live_cm2_inr.toLocaleString()}</div>
    </div>
  `;

  const ms = [
    { lbl: "M0 Baseline", sn: 4.5, qc: 25.5, sh: 15.0 },
    { lbl: "M3 (BLR)", sn: 7.3, qc: 25.8, sh: 22.1 },
    { lbl: "M6 (+MUM + QR)", sn: 11.2, qc: 26.2, sh: 29.9 },
    { lbl: "M9 (+DEL + Squad)", sn: 15.4, qc: 26.6, sh: 36.7 },
    { lbl: "M12 (Full Scale)", sn: 19.95, qc: 27.0, sh: 42.5 },
  ];
  document.getElementById("execRampChart").innerHTML = ms
    .map(
      (r) => `
    <div class="bar-line">
      <strong>${r.lbl} (${r.sh}%)</strong>
      <div class="bar-bg">
        <div style="width:${(r.sn / 50) * 100}%; background:#166534;"></div>
        <div style="width:${(r.qc / 50) * 100}%; background:#D97706;"></div>
      </div>
      <span>${(r.sn + r.qc).toFixed(1)}k/mo</span>
    </div>`
    )
    .join("");

  const b = m.budget_cr;
  document.getElementById("execBudgetAndCm2").innerHTML = [
    ["Hubs, Pods & Stock", b.hubs_and_stock, "#111111"],
    ["QR Bridge & Non-Disc GTM", b.non_discount_gtm, "#166534"],
    ["AI, VTON & POS Tech", b.ai_vton_pos_tech, "#9A3412"],
    ["Pickers, 3PL & Retainers", b.pickers_3pl_retainers, "#57534E"],
    ["Monsoon/Festive Reserve", b.contingency_reserve, "#D97706"],
  ]
    .map(
      ([lbl, amt, col]) => `
    <div class="bar-line">
      <span>${lbl}</span>
      <div class="bar-bg"><div style="width:${(amt / 10) * 100}%; background:${col};"></div></div>
      <strong>&#8377;${amt.toFixed(2)} Cr</strong>
    </div>`
    )
    .join("") + `<div class="soft-banner">Active Spend: <strong>₹${b.active_total.toFixed(2)} Cr</strong> + Reserve: <strong>₹${b.contingency_reserve.toFixed(2)} Cr</strong> = <strong>₹${b.hard_cap.toFixed(2)} Cr</strong></div>`;
}

window.addEventListener("DOMContentLoaded", init);
