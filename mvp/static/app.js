/* Snitch Now 2.0 — Full-Stack Interactive Fashion Storefront Controller */

const state = {
  hubs: [],
  activeHubId: "BLR-IND-04",
  reserveOne: true,
  visualPreset: "",
  uploadedInspoB64: null,
  stylistOutfits: [],
  stylistBudgetMax: 2500,
  catalog: [],
  activeCat: "all",
  rackQuery: "",
  maxPrice: 2500,
  fitFilter: "all",
  sortBy: "featured",
  wishlist: JSON.parse(localStorage.getItem("snitch_wishlist") || "[]"),
  bag: JSON.parse(localStorage.getItem("snitch_bag") || "[]"),
  try2FitEnabled: true,
  backupSizeChoice: "",
  activeRoomCode: "TECHFEST-26",
  squadSyncTimer: null,
  vtonPhotoB64: null,
  vtonSampleModel: "Studio Model — Athletic Fit (5'10\")",
  lastVtonA: null,
  fitProfile: null,
  vtonHistory: [],
};

async function api(url, opts = {}) {
  const res = await fetch(url, { headers: { "Content-Type": "application/json" }, ...opts });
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

function saveBag() {
  localStorage.setItem("snitch_bag", JSON.stringify(state.bag));
  updateBagBadge();
}

function switchTab(tabId) {
  document.querySelectorAll(".nav-item").forEach((b) => b.classList.toggle("active", b.dataset.tab === tabId));
  document.querySelectorAll(".tab-view").forEach((v) => v.classList.toggle("active", v.id === `tab-${tabId}`));
  if (tabId === "squad") {
    loadSquadDetail(state.activeRoomCode);
    startSquadPolling();
  } else {
    stopSquadPolling();
  }
  if (tabId === "drops") { loadCatalogAndDrops(); loadOrders(); }
  if (tabId === "vton") loadVtonHistory();
  if (tabId === "strategy") loadMetrics();
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function startSquadPolling() {
  stopSquadPolling();
  if (!document.getElementById("squadLiveSyncChk")?.checked) return;
  state.squadSyncTimer = setInterval(() => {
    if (document.getElementById("tab-squad").classList.contains("active")) {
      loadSquadDetail(state.activeRoomCode, true);
    }
  }, 3500);
}

function stopSquadPolling() {
  if (state.squadSyncTimer) {
    clearInterval(state.squadSyncTimer);
    state.squadSyncTimer = null;
  }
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

function openWishlist() {
  renderWishlistDrawer();
  document.getElementById("wishBackdrop").classList.remove("hidden");
  document.getElementById("wishDrawer").classList.remove("hidden");
}

function closeWishlist() {
  document.getElementById("wishBackdrop").classList.add("hidden");
  document.getElementById("wishDrawer").classList.add("hidden");
}

async function init() {
  const qSquad = new URLSearchParams(window.location.search).get("squad");

  document.querySelectorAll(".nav-item").forEach((btn) => btn.addEventListener("click", () => switchTab(btn.dataset.tab)));
  document.getElementById("brandHome").addEventListener("click", (e) => { e.preventDefault(); switchTab("shop"); });

  await loadHubs();
  await loadFitVault();
  await loadCatalogAndDrops();
  await loadSquadList();

  if (qSquad) {
    state.activeRoomCode = qSquad.toUpperCase();
    switchTab("squad");
  }

  bindEvents();
  updateBagBadge();
  updateWishlistBadge();
  await runStylistQuery(true);
  await loadOrders();
  await loadMetrics();
}

function bindEvents() {
  // Quick "/" keyboard focus on stylist search
  window.addEventListener("keydown", (e) => {
    if (e.key === "/" && !["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement.tagName)) {
      e.preventDefault();
      switchTab("shop");
      document.getElementById("stylistInput").focus();
    }
  });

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

  const vibeTrack = document.getElementById("vibeCarousel");
  document.getElementById("vibePrev").addEventListener("click", () => vibeTrack.scrollBy({ left: -320, behavior: "smooth" }));
  document.getElementById("vibeNext").addEventListener("click", () => vibeTrack.scrollBy({ left: 320, behavior: "smooth" }));
  document.getElementById("openDropsQuickBtn").addEventListener("click", () => switchTab("drops"));

  const scrollBtn = document.getElementById("scrollTopBtn");
  window.addEventListener("scroll", () => scrollBtn.classList.toggle("hidden", window.scrollY < 320));
  scrollBtn.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));

  // Stylist & Real Visual Upload
  document.getElementById("stylistRunBtn").addEventListener("click", () => runStylistQuery(false));
  document.getElementById("stylistInput").addEventListener("keydown", (e) => { if (e.key === "Enter") runStylistQuery(false); });
  document.querySelectorAll(".preset-q").forEach((b) => {
    b.addEventListener("click", () => {
      state.uploadedInspoB64 = null;
      document.getElementById("stylistInput").value = b.dataset.q;
      runStylistQuery(true);
    });
  });
  document.querySelectorAll(".vs-btn").forEach((b) => {
    b.addEventListener("click", () => {
      state.uploadedInspoB64 = null;
      state.visualPreset = state.visualPreset === b.dataset.vs ? "" : b.dataset.vs;
      document.querySelectorAll(".vs-btn").forEach((x) => x.classList.toggle("active-vs", x.dataset.vs === state.visualPreset));
      runStylistQuery(true);
    });
  });
  document.getElementById("inspoFileInput").addEventListener("change", (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      state.uploadedInspoB64 = reader.result;
      state.visualPreset = "";
      document.querySelectorAll(".vs-btn").forEach((x) => x.classList.remove("active-vs"));
      document.getElementById("stylistInput").value = "Match an outfit to my uploaded photo";
      runStylistQuery(false);
    };
    reader.readAsDataURL(file);
  });
  document.querySelectorAll(".refine-q").forEach((b) => {
    b.addEventListener("click", () => {
      document.getElementById("stylistInput").value = b.dataset.add;
      runStylistQuery(false);
    });
  });
  document.getElementById("clearFiltersBtn").addEventListener("click", async () => {
    state.visualPreset = "";
    state.uploadedInspoB64 = null;
    document.querySelectorAll(".vs-btn").forEach((x) => x.classList.remove("active-vs"));
    document.getElementById("stylistInput").value = "I need a complete outfit for a college farewell under ₹2,500";
    await api("/api/stylist/reset", { method: "POST", body: JSON.stringify({ session_id: "default" }) });
    await runStylistQuery(true);
    showToast("Started fresh styling thread");
  });

  // Store Rack Filters
  document.querySelectorAll(".cat-pill").forEach((t) => {
    t.addEventListener("click", () => {
      state.activeCat = t.dataset.cat;
      document.querySelectorAll(".cat-pill").forEach((x) => x.classList.toggle("active", x === t));
      renderCatalogGrid();
    });
  });
  document.getElementById("rackSearchInput").addEventListener("input", (e) => { state.rackQuery = e.target.value.toLowerCase(); renderCatalogGrid(); });
  document.getElementById("priceSlider").addEventListener("input", (e) => {
    state.maxPrice = Number(e.target.value);
    document.getElementById("priceSliderVal").textContent = `₹${state.maxPrice.toLocaleString()}`;
    renderCatalogGrid();
  });
  document.getElementById("fitFilter").addEventListener("change", (e) => { state.fitFilter = e.target.value; renderCatalogGrid(); });
  document.getElementById("sortSelect").addEventListener("change", (e) => { state.sortBy = e.target.value; renderCatalogGrid(); });

  // Modals & Drawers
  document.getElementById("bagOpenBtn").addEventListener("click", openBag);
  document.getElementById("bagCloseBtn").addEventListener("click", closeBag);
  document.getElementById("bagBackdrop").addEventListener("click", closeBag);
  document.getElementById("placeOrderBtn").addEventListener("click", placeBagOrder);

  document.getElementById("wishlistOpenBtn").addEventListener("click", openWishlist);
  document.getElementById("wishCloseBtn").addEventListener("click", closeWishlist);
  document.getElementById("wishBackdrop").addEventListener("click", closeWishlist);

  document.getElementById("qvCloseBtn").addEventListener("click", () => document.getElementById("quickViewModal").classList.add("hidden"));
  document.getElementById("fitProfileBtn").addEventListener("click", () => document.getElementById("fitModal").classList.remove("hidden"));
  document.getElementById("fitModalClose").addEventListener("click", () => document.getElementById("fitModal").classList.add("hidden"));

  // Squad Shopping
  document.getElementById("squadRoomSelect").addEventListener("change", (e) => { state.activeRoomCode = e.target.value; loadSquadDetail(state.activeRoomCode); });
  document.getElementById("squadLiveSyncChk").addEventListener("change", (e) => { e.target.checked ? startSquadPolling() : stopSquadPolling(); });
  document.getElementById("toggleCreateSquadBtn").addEventListener("click", () => document.getElementById("createSquadPanel").classList.toggle("hidden"));
  document.getElementById("addFriendToggleBtn").addEventListener("click", () => document.getElementById("createSquadPanel").classList.remove("hidden"));
  document.getElementById("createRoomBtn").addEventListener("click", createSquadRoom);
  document.getElementById("joinRoomBtn").addEventListener("click", joinSquadRoom);
  document.getElementById("solveSquadBtn").addEventListener("click", () => solveSquad(state.activeRoomCode));
  document.getElementById("renderSquadVtonBtn").addEventListener("click", () => renderSquadPreviews(state.activeRoomCode));
  document.getElementById("checkoutSquadBtn").addEventListener("click", () => checkoutSquad(state.activeRoomCode));
  document.getElementById("copyShareBtn").addEventListener("click", () => {
    const link = `${window.location.origin}/?squad=${state.activeRoomCode}`;
    navigator.clipboard?.writeText(link).catch(() => {});
    showToast(`Copied share link: ${link}`);
  });

  // VTON Controls
  document.querySelectorAll(".model-pick[data-model]").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.vtonSampleModel = btn.dataset.model;
      state.vtonPhotoB64 = null;
      document.querySelectorAll(".model-pick").forEach((x) => x.classList.remove("active"));
      btn.classList.add("active");
      renderVton();
    });
  });
  document.getElementById("vtonFileInput").addEventListener("change", (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    const r = new FileReader();
    r.onload = () => { state.vtonPhotoB64 = r.result; renderVton(); };
    r.readAsDataURL(file);
  });
  document.getElementById("vtonScaleSlider").addEventListener("input", (e) => {
    document.getElementById("vtonScaleVal").textContent = `${e.target.value}%`;
  });
  document.getElementById("vtonScaleSlider").addEventListener("change", renderVton);
  document.getElementById("vtonFitStyle").addEventListener("change", renderVton);
  document.getElementById("vtonLighting").addEventListener("change", renderVton);
  document.getElementById("renderVtonBtn").addEventListener("click", renderVton);
  document.getElementById("saveLookBBtn").addEventListener("click", pinLookB);
  document.getElementById("dpdpPurgeBtn").addEventListener("click", purgeVton);
  document.getElementById("vtonAddToBagBtn").addEventListener("click", addVtonLookToBag);

  // Ops
  document.querySelectorAll(".qr-scan-btn").forEach((b) => b.addEventListener("click", () => scanQrBridge(b.dataset.partner)));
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
  const b = document.getElementById("hubEtaBadge");
  b.textContent = hub.monsoon_active ? `${eta}m (Rain)` : `${eta}m`;
  b.className = hub.monsoon_active ? "eta-chip rain" : "eta-chip";
  document.getElementById("rackHeading").textContent = `In-Stock at ${hub.name}`;
  const mInfo = document.getElementById("monsoonInfo");
  if (mInfo) mInfo.innerHTML = `<strong>Hub:</strong> ${hub.name} (${hub.city}) &middot; <strong>Radius:</strong> ${hub.radius_km} km &middot; <strong>Live ETA:</strong> ${eta} mins &middot; <strong>Rain-Shield:</strong> ${hub.monsoon_active ? "ACTIVE (2.5 km)" : "Normal (4.0 km)"}`;
}

async function loadFitVault() {
  const data = await api("/api/fit-vault");
  state.fitProfile = data.profile;
  state.vtonHistory = data.vton_history || [];
  renderVtonHistory();
  if (!data.profile) return;
  const p = data.profile;
  document.getElementById("fitVaultChip").textContent = `Fit: ${p.slim_top_size}/${p.relaxed_top_size} · ${p.bottom_waist}`;
  document.getElementById("fitModalBody").innerHTML = `
    <p class="muted-p">Update your 1P Fit Vault sizes — our AI Stylist adapts recommendations immediately:</p>
    <div class="form-2col">
      <div><label>Relaxed / Linen Top</label><select id="fvRelaxed">${["S","M","L","XL","XXL"].map(s=>`<option ${s===p.relaxed_top_size?"selected":""}>${s}</option>`).join("")}</select></div>
      <div><label>Slim / Tailored Top</label><select id="fvSlim">${["S","M","L","XL","XXL"].map(s=>`<option ${s===p.slim_top_size?"selected":""}>${s}</option>`).join("")}</select></div>
      <div><label>Trouser Waist</label><select id="fvWaist">${["30","32","34","36"].map(s=>`<option ${s===p.bottom_waist?"selected":""}>${s}</option>`).join("")}</select></div>
    </div>
    <button id="saveFitVaultBtn" class="btn-solid" style="width:100%; margin-top:14px;">Save Fit Profile</button>
  `;
  document.getElementById("saveFitVaultBtn").addEventListener("click", async () => {
    await api("/api/fit-vault", {
      method: "POST",
      body: JSON.stringify({
        relaxed_top_size: document.getElementById("fvRelaxed").value,
        slim_top_size: document.getElementById("fvSlim").value,
        bottom_waist: document.getElementById("fvWaist").value,
      }),
    });
    document.getElementById("fitModal").classList.add("hidden");
    await loadFitVault();
    await runStylistQuery(true);
    showToast("Fit Vault updated & outfits refreshed!");
  });
}

/* CATALOG & WISHLIST */
async function loadCatalogAndDrops() {
  const data = await api(`/api/catalog?hub_id=${state.activeHubId}&reserve_one=${state.reserveOne ? 1 : 0}`);
  state.catalog = data.products;
  populateVtonSelects();
  renderCatalogGrid();

  const drops = state.catalog.filter((p) => p.is_drop_exclusive);
  document.getElementById("dropClubList").innerHTML = drops.map((p) => `
    <div class="bag-item">
      <img src="${p.image_url}" alt="${p.name}" />
      <div style="flex:1;">
        <div style="font-size:12.5px; font-weight:700;">${p.name}</div>
        <div style="font-size:11px; color:#6A6660;">${p.drop_label} &middot; &#8377;${p.price}</div>
        <div style="display:flex; gap:6px; margin-top:5px;">
          <button class="btn-outline add-drop-btn" style="padding:3px 8px; font-size:11px;" data-sku="${p.sku_id}">Add</button>
          <button class="btn-outline try-drop-btn" style="padding:3px 8px; font-size:11px;" data-sku="${p.sku_id}" data-cat="${p.category}">Try On</button>
        </div>
      </div>
    </div>
  `).join("");
  document.querySelectorAll(".add-drop-btn").forEach((b) => b.addEventListener("click", () => addSkuToBag(b.dataset.sku)));
  document.querySelectorAll(".try-drop-btn").forEach((b) => b.addEventListener("click", () => sendSkuToVton(b.dataset.sku, b.dataset.cat)));
}

function renderCatalogGrid() {
  let list = state.catalog.filter((p) => p.category !== "basic");
  if (state.activeCat === "drops") list = list.filter((p) => p.is_drop_exclusive);
  else if (state.activeCat === "footwear_acc") list = list.filter((p) => p.category === "footwear" || p.category === "accessory");
  else if (state.activeCat !== "all") list = list.filter((p) => p.category === state.activeCat);

  if (state.rackQuery) list = list.filter((p) => `${p.name} ${p.fabric} ${p.color_name}`.toLowerCase().includes(state.rackQuery));
  list = list.filter((p) => p.price <= state.maxPrice);
  if (state.fitFilter !== "all") list = list.filter((p) => p.fit_type === state.fitFilter);

  if (state.sortBy === "price_asc") list.sort((a, b) => a.price - b.price);
  else if (state.sortBy === "price_desc") list.sort((a, b) => b.price - a.price);
  else if (state.sortBy === "drops") list.sort((a, b) => Number(b.is_drop_exclusive) - Number(a.is_drop_exclusive));

  const grid = document.getElementById("catalogGrid");
  if (!list.length) {
    grid.innerHTML = `<div class="notice-strip">No pieces match these filters. Try increasing Max Price or clearing search.</div>`;
    return;
  }

  grid.innerHTML = list.map((p) => {
    const sizes = Object.keys(p.sizes);
    const saved = state.wishlist.includes(p.sku_id);
    return `
    <div class="prod-card">
      <div class="prod-media qv-trigger" data-sku="${p.sku_id}">
        <img src="${p.image_url}" alt="${p.name}" loading="lazy" />
        ${p.is_drop_exclusive ? `<span class="badge-drop">EARLY DROP</span>` : ""}
        <button class="wish-icon ${saved ? "saved" : ""}" data-wish="${p.sku_id}" title="Save to Wishlist">${saved ? "&#9829;" : "&#9825;"}</button>
        <div class="quick-add-bar" onclick="event.stopPropagation()">
          ${sizes.map((sz) => `<button class="q-sz" data-sku="${p.sku_id}" data-sz="${sz}" title="Quick add size ${sz}">+${sz}</button>`).join("")}
        </div>
      </div>
      <div class="prod-info">
        <div>
          <div class="prod-title qv-trigger" data-sku="${p.sku_id}">${p.name}</div>
          <div class="prod-sub">${p.color_name} &middot; ${p.fit_type} &middot; ${p.fabric}</div>
        </div>
        <div class="prod-foot">
          <span class="prod-price">&#8377;${p.price.toLocaleString()}</span>
          <button class="btn-outline try-card-btn" style="padding:4px 9px; font-size:11px;" data-sku="${p.sku_id}" data-cat="${p.category}">Try On</button>
        </div>
      </div>
    </div>`;
  }).join("");

  grid.querySelectorAll(".qv-trigger").forEach((el) => el.addEventListener("click", () => openQuickView(el.dataset.sku)));
  grid.querySelectorAll(".wish-icon").forEach((b) => b.addEventListener("click", (e) => { e.stopPropagation(); toggleWishlist(b.dataset.wish); }));
  grid.querySelectorAll(".q-sz").forEach((b) => b.addEventListener("click", () => { addSkuToBag(b.dataset.sku, b.dataset.sz); openBag(); }));
  grid.querySelectorAll(".try-card-btn").forEach((b) => b.addEventListener("click", () => sendSkuToVton(b.dataset.sku, b.dataset.cat)));
}

function openQuickView(skuId) {
  const p = state.catalog.find((x) => x.sku_id === skuId);
  if (!p) return;
  const sizes = Object.keys(p.sizes);
  let chosen = sizes[0];
  const body = document.getElementById("qvBody");
  body.innerHTML = `
    <div class="qv-grid">
      <img src="${p.image_url}" alt="${p.name}" class="qv-img" />
      <div>
        <span class="sub-kicker">${p.is_drop_exclusive ? p.drop_label : "IN STOCK AT STORE HUB"}</span>
        <h2>${p.name}</h2>
        <div style="font-size:18px; font-weight:800; margin:6px 0;">&#8377;${p.price.toLocaleString()}</div>
        <p class="muted-p">${p.style_note}</p>
        <div class="notice-strip" style="margin:12px 0;">
          <strong>Fabric:</strong> ${p.fabric} (${p.gsm} GSM) &middot; <strong>Fit:</strong> ${p.fit_type} &middot; <strong>Color:</strong> ${p.color_name}
        </div>
        <label class="ctrl-lbl">Select Live Store Size</label>
        <div style="display:flex; gap:6px; flex-wrap:wrap; margin-bottom:14px;">
          ${sizes.map((s, i) => `<button class="soft-pill qv-sz" data-sz="${s}" style="${i === 0 ? "background:#121212;color:#fff;" : ""}">${s} (${p.sizes[s]} left)</button>`).join("")}
        </div>
        <div style="display:flex; gap:8px;">
          <button id="qvAddBtn" class="btn-solid" style="flex:1;">Add to Bag (60m)</button>
          <button id="qvTryBtn" class="btn-outline">Try On Me</button>
        </div>
      </div>
    </div>
  `;
  body.querySelectorAll(".qv-sz").forEach((b) => {
    b.addEventListener("click", () => {
      chosen = b.dataset.sz;
      body.querySelectorAll(".qv-sz").forEach((x) => { x.style.background = ""; x.style.color = ""; });
      b.style.background = "#121212";
      b.style.color = "#FFFFFF";
    });
  });
  document.getElementById("qvAddBtn").addEventListener("click", () => { addSkuToBag(p.sku_id, chosen); document.getElementById("quickViewModal").classList.add("hidden"); openBag(); });
  document.getElementById("qvTryBtn").addEventListener("click", () => { document.getElementById("quickViewModal").classList.add("hidden"); sendSkuToVton(p.sku_id, p.category); });
  document.getElementById("quickViewModal").classList.remove("hidden");
}

function toggleWishlist(skuId) {
  const idx = state.wishlist.indexOf(skuId);
  if (idx >= 0) state.wishlist.splice(idx, 1);
  else state.wishlist.push(skuId);
  localStorage.setItem("snitch_wishlist", JSON.stringify(state.wishlist));
  updateWishlistBadge();
  renderCatalogGrid();
  showToast(idx >= 0 ? "Removed from Wishlist" : "Saved to Wishlist");
}

function updateWishlistBadge() {
  document.getElementById("wishCount").textContent = String(state.wishlist.length);
}

function renderWishlistDrawer() {
  const wrap = document.getElementById("wishItemsWrap");
  const items = state.catalog.filter((p) => state.wishlist.includes(p.sku_id));
  if (!items.length) {
    wrap.innerHTML = `<div class="notice-strip">Your wishlist is empty. Tap &hearts; on any piece to save it for tonight!</div>`;
    return;
  }
  wrap.innerHTML = items.map((p) => `
    <div class="bag-item">
      <img src="${p.image_url}" alt="${p.name}" />
      <div style="flex:1;">
        <div style="font-size:12.5px; font-weight:700;">${p.name}</div>
        <div style="font-size:11.5px; color:#6A6660;">&#8377;${p.price}</div>
        <div style="display:flex; gap:6px; margin-top:5px;">
          <button class="btn-solid w-add" style="padding:4px 9px; font-size:11px;" data-sku="${p.sku_id}">Move to Bag</button>
          <button class="btn-outline w-rm" style="padding:4px 9px; font-size:11px;" data-sku="${p.sku_id}">Remove</button>
        </div>
      </div>
    </div>
  `).join("");
  wrap.querySelectorAll(".w-add").forEach((b) => b.addEventListener("click", () => { addSkuToBag(b.dataset.sku); closeWishlist(); openBag(); }));
  wrap.querySelectorAll(".w-rm").forEach((b) => b.addEventListener("click", () => { toggleWishlist(b.dataset.sku); renderWishlistDrawer(); }));
}

/* CONVERSATIONAL AI STYLIST + PIECE SWAPPING */
async function runStylistQuery(resetSession = false) {
  const query = document.getElementById("stylistInput").value.trim() || "I need a complete outfit for a college farewell under 2500";
  const res = await api("/api/stylist/query", {
    method: "POST",
    body: JSON.stringify({
      query,
      hub_id: state.activeHubId,
      visual_preset: state.visualPreset || null,
      image_b64: state.uploadedInspoB64 || null,
      reserve_one: state.reserveOne,
      session_id: "default",
      reset_session: Boolean(resetSession),
    }),
  });

  state.stylistOutfits = res.outfits;
  state.stylistBudgetMax = res.intent.budget_max;
  document.getElementById("stylistMetaLine").textContent = `${res.outfits.length} COMPLETE ${res.intent.occasion.toUpperCase()} LOOKS <= ₹${res.intent.budget_max.toLocaleString()} AT ${res.hub.name.toUpperCase()}`;

  // Render multi-turn thread with extracted visual swatches
  const threadEl = document.getElementById("stylistThread");
  threadEl.innerHTML = (res.turns || []).map((t) => {
    const sw = (t.visual_swatches || []).map((hex) => `<span class="swatch-dot" style="background:${hex};"></span>`).join(" ");
    return `<div class="thread-msg ${t.role}">
      <span>${t.role === "user" ? "You:" : "Snitch Stylist:"}</span>
      <span>${t.text}</span>
      ${sw ? `<span>${sw}</span>` : ""}
    </div>`;
  }).join("");
  threadEl.scrollTop = threadEl.scrollHeight;

  renderStylistOutfits(res.intent.occasion);
}

function renderStylistOutfits(occasionLabel = "OCCASION") {
  const wrap = document.getElementById("stylistResults");
  if (!state.stylistOutfits.length) {
    wrap.innerHTML = `<div class="look-card">No complete outfit matched under ₹${state.stylistBudgetMax}. Try raising budget or clicking New Thread.</div>`;
    return;
  }

  wrap.innerHTML = state.stylistOutfits.map((lk, idx) => {
    const pieces = [
      { slot: "top", item: lk.top },
      { slot: "bottom", item: lk.bottom },
      ...(lk.addon ? [{ slot: "addon", item: lk.addon }] : []),
    ];
    return `
    <div class="look-card">
      <div>
        <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:8px;">
          <div>
            <span class="sub-kicker">${occasionLabel.toUpperCase()} &middot; ${lk.eta_mins} MIN DELIVERY</span>
            <h3>${lk.title}</h3>
          </div>
          <strong style="font-size:15px; white-space:nowrap;">&#8377;${lk.total_price.toLocaleString()}</strong>
        </div>

        <div class="look-photos" style="margin-top:10px;">
          ${pieces.map(({ slot, item }) => `
            <div class="look-thumb">
              <img src="${item.image_url}" alt="${item.name}" class="qv-look" data-sku="${item.sku_id}" />
              <div class="t-name qv-look" data-sku="${item.sku_id}">${item.name}</div>
              <div class="t-sub">Size ${item.recommended_size} &middot; &#8377;${item.price}</div>
              ${slot !== "addon" ? `<button class="swap-mini-btn piece-swap-btn" data-idx="${idx}" data-slot="${slot}">&#8635; Swap ${slot}</button>` : ""}
            </div>`).join("")}
        </div>

        <div class="look-note" style="margin-top:10px;">
          <strong>Stylist Note:</strong> ${lk.rationale}
        </div>
      </div>

      <div>
        <div style="font-size:11px; font-weight:700; color:#166534; margin-bottom:8px;">
          ${lk.try2fit_eligible && lk.backup_top_size ? `&#10003; Includes FREE Try-2-Fit backup Size ${lk.backup_top_size} at doorstep` : "&#10003; Live stock verified"}
        </div>
        <div style="display:flex; gap:8px;">
          <button class="btn-outline look-vton-btn" data-top="${lk.top.sku_id}" data-bot="${lk.bottom.sku_id}">Try On Me</button>
          <button class="btn-solid look-bag-btn" style="flex:1;" data-idx="${idx}">Add Full Look (&#8377;${lk.total_price.toLocaleString()})</button>
        </div>
      </div>
    </div>`;
  }).join("");

  wrap.querySelectorAll(".qv-look").forEach((el) => el.addEventListener("click", () => openQuickView(el.dataset.sku)));
  wrap.querySelectorAll(".piece-swap-btn").forEach((b) => {
    b.addEventListener("click", async () => {
      const idx = Number(b.dataset.idx);
      const lk = state.stylistOutfits[idx];
      const sw = await api("/api/stylist/swap-piece", {
        method: "POST",
        body: JSON.stringify({
          hub_id: state.activeHubId,
          slot: b.dataset.slot,
          top_sku: lk.top.sku_id,
          bottom_sku: lk.bottom.sku_id,
          budget_max: state.stylistBudgetMax,
          reserve_one: state.reserveOne,
        }),
      });
      if (!sw.error) {
        lk.top = sw.top;
        lk.bottom = sw.bottom;
        lk.addon = null;
        lk.total_price = sw.total_price;
        lk.rationale = sw.rationale;
        lk.title = `${sw.top.color_name} & ${sw.bottom.color_name} Edit`;
        renderStylistOutfits(occasionLabel);
        showToast(sw.rationale);
      }
    });
  });
  wrap.querySelectorAll(".look-vton-btn").forEach((b) => b.addEventListener("click", () => {
    document.getElementById("vtonTopSelect").value = b.dataset.top;
    document.getElementById("vtonBotSelect").value = b.dataset.bot;
    document.getElementById("vtonOutSelect").value = "";
    switchTab("vton");
    renderVton();
  }));
  wrap.querySelectorAll(".look-bag-btn").forEach((b) => b.addEventListener("click", () => {
    const lk = state.stylistOutfits[Number(b.dataset.idx)];
    [lk.top, lk.bottom, lk.addon].filter(Boolean).forEach((pc) => {
      state.bag.push({ sku_id: pc.sku_id, name: pc.name, category: pc.category, image_url: pc.image_url, size: pc.recommended_size, price: pc.price });
    });
    if (lk.backup_top_size) state.backupSizeChoice = lk.backup_top_size;
    saveBag();
    openBag();
  }));
}

/* BAG & CHECKOUT */
function addSkuToBag(skuId, chosenSize = null) {
  const p = state.catalog.find((x) => x.sku_id === skuId);
  if (!p) return;
  const sz = chosenSize || Object.keys(p.sizes)[0] || "M";
  state.bag.push({ sku_id: p.sku_id, name: p.name, category: p.category, image_url: p.image_url, size: sz, price: p.price });
  saveBag();
  showToast(`Added ${p.name} (${sz}) to Bag`);
}

function updateBagBadge() {
  document.getElementById("bagCountBadge").textContent = String(state.bag.length);
}

function renderBagDrawer() {
  const wrap = document.getElementById("bagItemsWrap");
  if (!state.bag.length) {
    wrap.innerHTML = `<div class="notice-strip">Your bag is empty. Hover any item on the Store Rack to quick-add a size!</div>`;
    document.getElementById("try2FitBox").innerHTML = "";
    document.getElementById("bagSummary").innerHTML = "";
    document.getElementById("placeOrderBtn").disabled = true;
    return;
  }
  document.getElementById("placeOrderBtn").disabled = false;

  wrap.innerHTML = state.bag.map((it, idx) => `
    <div class="bag-item">
      <img src="${it.image_url || `/assets/${it.sku_id}.jpg`}" alt="${it.name}" />
      <div style="flex:1;">
        <div style="font-size:12.5px; font-weight:700;">${it.name}</div>
        <div style="font-size:11px; color:#6A6660;">Size ${it.size} &middot; &#8377;${it.price}</div>
      </div>
      <button class="x-close rm-bag" data-idx="${idx}" style="font-size:18px;">&times;</button>
    </div>
  `).join("");
  wrap.querySelectorAll(".rm-bag").forEach((b) => b.addEventListener("click", () => { state.bag.splice(Number(b.dataset.idx), 1); saveBag(); renderBagDrawer(); }));

  const subtotal = state.bag.reduce((s, x) => s + x.price, 0);
  const topItem = state.bag.find((x) => x.category === "top" || x.category === "outerwear");
  const sizeSeq = ["S", "M", "L", "XL", "XXL"];
  if (!state.backupSizeChoice && topItem && sizeSeq.includes(topItem.size)) {
    const idx = sizeSeq.indexOf(topItem.size);
    state.backupSizeChoice = idx + 1 < sizeSeq.length ? sizeSeq[idx + 1] : sizeSeq[idx - 1];
  }

  const isFree = subtotal >= 1499;
  const tryBox = document.getElementById("try2FitBox");
  if (topItem) {
    tryBox.innerHTML = `
      <label style="display:flex; gap:8px; align-items:flex-start; cursor:pointer;">
        <input type="checkbox" id="bagTry2FitChk" ${state.try2FitEnabled ? "checked" : ""} />
        <span>
          <strong>Try-2-Fit Backup (${isFree ? "FREE on ₹1,499+" : "₹49 fee"})</strong><br/>
          Bring <strong>${topItem.name}</strong> in Size
          <select id="bagBackupSizeSel">${sizeSeq.filter((s) => s !== topItem.size).map((s) => `<option value="${s}" ${s === state.backupSizeChoice ? "selected" : ""}>${s}</option>`).join("")}</select>
          at &#8377;0 upfront. Pay only for what you keep!
        </span>
      </label>
    `;
    document.getElementById("bagTry2FitChk").addEventListener("change", (e) => { state.try2FitEnabled = e.target.checked; renderBagDrawer(); });
    document.getElementById("bagBackupSizeSel").addEventListener("change", (e) => { state.backupSizeChoice = e.target.value; });
  } else {
    tryBox.innerHTML = `Add any shirt or overshirt to include a <strong>Try-2-Fit</strong> backup size.`;
  }

  const backupPrice = topItem && state.try2FitEnabled ? topItem.price : 0;
  const holdAmt = subtotal + backupPrice + (!isFree && topItem && state.try2FitEnabled ? 49 : 0);
  document.getElementById("bagSummary").innerHTML = `
    <div style="display:flex; justify-content:space-between;"><span>Items Subtotal</span><strong>&#8377;${subtotal.toLocaleString()}</strong></div>
    <div style="display:flex; justify-content:space-between;"><span>60-Min Store Express</span><strong style="color:#166534;">FREE</strong></div>
    <div style="display:flex; justify-content:space-between;"><span>UPI Pre-Auth Hold (kept items settled)</span><strong>&#8377;${holdAmt.toLocaleString()}</strong></div>
  `;
}

async function placeBagOrder() {
  if (!state.bag.length) return;
  const topItem = state.bag.find((x) => x.category === "top" || x.category === "outerwear");
  const backup = topItem && state.try2FitEnabled ? { sku_id: topItem.sku_id, name: topItem.name, size: state.backupSizeChoice || "L", price: topItem.price } : null;
  const res = await api("/api/orders/checkout", {
    method: "POST",
    body: JSON.stringify({ hub_id: state.activeHubId, items: state.bag, try2fit_enabled: Boolean(backup), backup_sku: backup }),
  });
  state.bag = [];
  state.backupSizeChoice = "";
  saveBag();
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
  if (data.rooms.length && !data.rooms.some((r) => r.room_code === state.activeRoomCode)) state.activeRoomCode = data.rooms[0].room_code;
  sel.value = state.activeRoomCode;
  await loadSquadDetail(state.activeRoomCode);
}

async function loadSquadDetail(code, silent = false) {
  const data = await api(`/api/squads/${code}`);
  if (data.error) return;
  const { room, hub, members, squad_total } = data;
  document.getElementById("squadHeaderTitle").textContent = `${room.title} (${room.room_code})`;
  document.getElementById("squadSummaryBar").textContent = `${hub.name} (${hub.base_eta_mins}m delivery) • ${room.theme} • ${members.length} Friends • Total ₹${squad_total.toLocaleString()}`;
  const link = `${window.location.origin}/?squad=${room.room_code}`;
  document.getElementById("shareUrlBanner").innerHTML = `<strong>Shareable Invite Link:</strong> <a href="${link}" style="color:#9A3412; font-weight:700;">${link}</a> (Live Sync updates across tabs every 3.5s)`;

  const grid = document.getElementById("squadGrid");
  grid.innerHTML = members.map((m) => {
    const ao = m.assigned_outfit;
    const top = ao?.top;
    const bot = ao?.bottom;
    return `
    <div class="member-card">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <div><strong>${m.member_name}</strong> <span class="tag-badge ${m.is_host ? "green" : ""}">${m.is_host ? "HOST" : "FRIEND"}</span></div>
        <button class="soft-pill pay-toggle-btn" style="padding:2px 8px; font-size:10.5px;" data-name="${m.member_name}" data-mode="${m.pay_mode}" title="Click to toggle payment mode">
          ${m.pay_mode === "split_upi" ? "Split UPI" : "Host Pays"} &#8644;
        </button>
      </div>
      <div style="font-size:11.5px; color:#6A6660;">Size ${m.top_size}/${m.bottom_size} &middot; ${m.color_pref} &middot; Budget &le; &#8377;${m.budget_max}</div>
      ${top && bot ? `
        <div class="look-photos">
          <div class="look-thumb"><img src="/assets/${top.sku_id}.jpg" alt="${top.name}" /><div class="t-name">${top.name}</div><div class="t-sub">&#8377;${top.price}</div></div>
          <div class="look-thumb"><img src="/assets/${bot.sku_id}.jpg" alt="${bot.name}" /><div class="t-name">${bot.name}</div><div class="t-sub">&#8377;${bot.price}</div></div>
        </div>
        <div style="display:flex; justify-content:space-between; align-items:center; gap:6px; flex-wrap:wrap;">
          <strong>&#8377;${ao.total.toLocaleString()}</strong>
          <div style="display:flex; gap:5px;">
            <button class="soft-pill vote-btn" data-name="${m.member_name}">&hearts; ${m.votes}</button>
            <button class="soft-pill swap-btn" data-name="${m.member_name}">Swap Look</button>
            <button class="soft-pill squad-vton-btn" data-top="${top.sku_id}" data-bot="${bot.sku_id}">Try On</button>
          </div>
        </div>
      ` : `<div class="notice-strip">Pending styling...</div>`}
    </div>`;
  }).join("");

  grid.querySelectorAll(".pay-toggle-btn").forEach((b) => b.addEventListener("click", async () => {
    const nextMode = b.dataset.mode === "split_upi" ? "host_consolidated" : "split_upi";
    await api(`/api/squads/${code}/member`, { method: "POST", body: JSON.stringify({ member_name: b.dataset.name, pay_mode: nextMode }) });
    await loadSquadDetail(code);
  }));
  grid.querySelectorAll(".vote-btn").forEach((b) => b.addEventListener("click", async () => { await api(`/api/squads/${code}/vote`, { method: "POST", body: JSON.stringify({ member_name: b.dataset.name }) }); await loadSquadDetail(code); }));
  grid.querySelectorAll(".swap-btn").forEach((b) => b.addEventListener("click", async () => { await api(`/api/squads/${code}/swap`, { method: "POST", body: JSON.stringify({ member_name: b.dataset.name }) }); await loadSquadDetail(code); showToast(`Swapped ${b.dataset.name}'s look!`); }));
  grid.querySelectorAll(".squad-vton-btn").forEach((b) => b.addEventListener("click", () => { document.getElementById("vtonTopSelect").value = b.dataset.top; document.getElementById("vtonBotSelect").value = b.dataset.bot; switchTab("vton"); renderVton(); }));
  if (!silent) document.getElementById("squadPreviewStrip").classList.add("hidden");
}

async function renderSquadPreviews(code) {
  showToast("Rendering coordinated Virtual Try-On previews for the whole Squad...");
  const res = await api(`/api/squads/${code}/render-previews`, { method: "POST", body: "{}" });
  const strip = document.getElementById("squadPreviewStrip");
  strip.classList.remove("hidden");
  strip.innerHTML = res.previews.map((p) => `
    <div class="sq-prev-card">
      <img src="${p.preview_data_url}" alt="${p.member_name} Squad Preview" />
      <strong style="display:block; margin-top:5px;">${p.member_name} &middot; &#8377;${p.total}</strong>
      <span style="color:#6A6660;">${p.top_name}</span>
    </div>
  `).join("");
  showToast(`Rendered ${res.previews.length} coordinated Squad VTON looks!`);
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
  showToast(`Created Squad Room ${state.activeRoomCode}`);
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
  showToast("Friend added & coordinated look assigned!");
}

async function solveSquad(code) { await api(`/api/squads/${code}/solve`, { method: "POST", body: "{}" }); await loadSquadDetail(code); showToast("Squad looks re-coordinated!"); }

async function checkoutSquad(code) {
  const res = await api(`/api/squads/${code}/checkout`, { method: "POST", body: "{}" });
  document.getElementById("squadCheckoutResult").innerHTML = `<div class="notice-strip" style="background:#ECFDF5;border-color:#BBF7D0;color:#064E3B;margin-top:14px;"><strong>Squad Order Dispatched (${res.order_id})!</strong> ${res.members_count} outfits (${res.split_upi_payers} Split UPI, ${res.host_consolidated_items} Host Pay) &middot; Total <strong>&#8377;${res.total_gmv.toLocaleString()}</strong> &middot; ETA <strong>${res.eta_mins} mins</strong>.</div>`;
  await loadOrders();
  showToast(`Squad order ${res.order_id} dispatched!`);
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
        sample_label: state.vtonSampleModel,
        fit_style: document.getElementById("vtonFitStyle").value,
        scale_pct: Number(document.getElementById("vtonScaleSlider").value),
        lighting_mood: document.getElementById("vtonLighting").value,
      }),
    });
    state.lastVtonA = res;
    document.getElementById("vtonPreviewA").innerHTML = res.preview_data_url ? `<img src="${res.preview_data_url}" alt="Virtual Try-On Look A" />` : `<div>Preview ready</div>`;
    document.getElementById("vtonMetaA").innerHTML = `<strong>${[res.top?.name, res.outerwear?.name, res.bottom?.name].filter(Boolean).join(" + ")}</strong>`;
    document.getElementById("vtonStatusStrip").textContent = `${res.visual_disclaimer} (Session ${res.session_id} · ${res.fit_style}, ${res.lighting_mood})`;
    await loadVtonHistory();
  } catch (err) {
    showToast(err.message);
  }
}

async function loadVtonHistory() {
  const data = await api("/api/fit-vault");
  state.vtonHistory = data.vton_history || [];
  renderVtonHistory();
}

function renderVtonHistory() {
  const row = document.getElementById("vtonHistoryRow");
  if (!row) return;
  const items = (state.vtonHistory || []).filter((h) => h.preview_data_url);
  row.innerHTML = items.map((h, i) => `
    <div class="vton-hist-thumb" data-idx="${i}" title="Reload ${h.session_id} into Look B">
      <img src="${h.preview_data_url}" alt="${h.session_id}" />
    </div>
  `).join("");
  row.querySelectorAll(".vton-hist-thumb").forEach((el) => {
    el.addEventListener("click", () => {
      const h = items[Number(el.dataset.idx)];
      document.getElementById("vtonPreviewB").innerHTML = `<img src="${h.preview_data_url}" alt="${h.session_id}" />`;
      document.getElementById("vtonMetaB").textContent = `Loaded ${h.session_id} for comparison`;
      showToast(`Loaded ${h.session_id} into Look B`);
    });
  });
}

function pinLookB() {
  if (!state.lastVtonA) return showToast("Generate Look A first!");
  document.getElementById("vtonPreviewB").innerHTML = document.getElementById("vtonPreviewA").innerHTML;
  document.getElementById("vtonMetaB").innerHTML = document.getElementById("vtonMetaA").innerHTML;
  showToast("Pinned Look A to Look B — swap pieces and render again to compare!");
}

async function purgeVton() {
  await api("/api/vton/purge", { method: "DELETE" });
  state.vtonPhotoB64 = null;
  document.getElementById("vtonFileInput").value = "";
  document.getElementById("vtonPreviewA").textContent = "All uploaded photos deleted (DPDP compliant).";
  document.getElementById("vtonPreviewB").textContent = "Cleared.";
  document.getElementById("vtonHistoryRow").innerHTML = "";
  showToast("Uploaded photos deleted.");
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

/* ORDERS, QR BRIDGE & STRATEGY CONSOLE */
async function scanQrBridge(partner) {
  const res = await api("/api/qr-bridge/scan", {
    method: "POST",
    body: JSON.stringify({ partner, city: state.hubs.find((h) => h.hub_id === state.activeHubId)?.city || "Bengaluru" }),
  });
  document.getElementById("qrScanResult").innerHTML = `<strong>${res.partner} QR Style Pass Scanned:</strong> Onboarded at ₹${res.cac_inr} CAC (0% coupon). Unlocked ${res.unlocked.join(", ")}.`;
  showToast(`${partner} QR Style Pass unlocked 1P Fit Vault!`);
}

async function toggleMonsoon() {
  const res = await api("/api/hubs/toggle-monsoon", { method: "POST", body: JSON.stringify({ hub_id: state.activeHubId }) });
  const idx = state.hubs.findIndex((h) => h.hub_id === state.activeHubId);
  if (idx >= 0) state.hubs[idx] = res.hub;
  updateHubBar();
  showToast(`Monsoon Rain-Shield ${res.hub.monsoon_active ? "ACTIVE (2.5 km)" : "Normal (4.0 km)"}`);
}

async function loadOrders() {
  const data = await api("/api/orders");
  const stages = ["PICKING", "DISPATCHED", "DOORSTEP_TRIAL", "COMPLETED"];
  document.getElementById("ordersList").innerHTML = data.orders.map((o) => {
    const idx = Math.max(0, stages.indexOf(o.status));
    return `
    <div class="order-row">
      <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
        <strong>${o.order_id}</strong>
        <span class="tag-badge ${o.status === "COMPLETED" ? "green" : ""}">${o.status}</span>
      </div>
      <div class="stepper">
        ${["1. EBO Pick", "2. 3PL Run", "3. 7m Trial", "4. Settled"].map((lbl, i) => `<div class="step-seg ${i <= idx ? "done" : ""}">${lbl}</div>`).join("")}
      </div>
      <div>${o.items.map((i) => `${i.name} (${i.size})`).join(" + ")}</div>
      ${o.backup_sku ? `<div style="color:#9A3412; font-size:11px; margin-top:2px;">+ Try-2-Fit Backup: ${o.backup_sku.name || o.backup_sku.sku_id} (${o.backup_sku.size})</div>` : ""}
      <div style="margin-top:8px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:6px;">
        <span style="color:#6A6660;">Hold &#8377;${o.upi_hold_amount} &middot; Settled <strong>&#8377;${o.settled_amount}</strong></span>
        <div style="display:flex; gap:5px;">
          ${o.status === "PICKING" || o.status === "DISPATCHED" ? `<button class="btn-outline adv-btn" style="padding:4px 9px; font-size:11px;" data-id="${o.order_id}">Next Stage &rarr;</button>` : ""}
          ${o.status === "DOORSTEP_TRIAL" ? `
            <button class="btn-solid settle-btn" style="padding:4px 9px; font-size:11px;" data-id="${o.order_id}" data-out="keep_primary">Keep Primary</button>
            <button class="btn-outline settle-btn" style="padding:4px 9px; font-size:11px;" data-id="${o.order_id}" data-out="keep_backup">Swap Backup</button>
          ` : ""}
        </div>
      </div>
    </div>`;
  }).join("");

  document.querySelectorAll(".adv-btn").forEach((b) => b.addEventListener("click", async () => {
    await api(`/api/orders/${b.dataset.id}/advance`, { method: "POST", body: "{}" });
    await loadOrders();
    showToast(`Order ${b.dataset.id} advanced!`);
  }));
  document.querySelectorAll(".settle-btn").forEach((b) => b.addEventListener("click", async () => {
    const res = await api(`/api/orders/${b.dataset.id}/settle`, { method: "POST", body: JSON.stringify({ outcome: b.dataset.out }) });
    await loadOrders();
    await loadCatalogAndDrops();
    await loadFitVault();
    showToast(`Settled ₹${res.order.settled_amount} via UPI & restocked return to EBO!`);
  }));
}

async function loadMetrics() {
  const m = await api("/api/metrics");
  const lc = m.live_session_counters;
  document.getElementById("execKpiRow").innerHTML = `
    <div class="kpi-box"><div class="lbl">North Star Share (12M)</div><div class="val" style="color:#166534;">${m.north_star.baseline_share_pct}% &rarr; ${m.north_star.target_m12_share_pct}%</div><div class="sub">${m.north_star.y1_total_orders.toLocaleString()} Y1 orders &middot; ₹${m.north_star.y1_gmv_cr} Cr GMV</div></div>
    <div class="kpi-box"><div class="lbl">Q-Comm Guardrail</div><div class="val">+${m.guardrails.qcomm_growth_pct}%</div><div class="sub">25.5k &rarr; 27.0k/mo | Total +${m.guardrails.total_fast_growth_pct}%</div></div>
    <div class="kpi-box"><div class="lbl">CM2 Uplift</div><div class="val">${m.unit_economics.cm2_multiple}x</div><div class="sub">₹${m.unit_economics.snitch_now_cm2} (${m.unit_economics.snitch_now_cm2_pct}%) vs ₹${m.unit_economics.qcomm_cm2}</div></div>
    <div class="kpi-box"><div class="lbl">Live Store DB</div><div class="val">${lc.orders_recorded} Orders</div><div class="sub">GMV ₹${lc.live_gmv_inr.toLocaleString()} &middot; CM2 ₹${lc.live_cm2_inr.toLocaleString()}</div></div>
  `;

  const ms = [
    { lbl: "M0 Baseline", sn: 4.5, qc: 25.5, sh: 15.0 },
    { lbl: "M3 (BLR)", sn: 7.3, qc: 25.8, sh: 22.1 },
    { lbl: "M6 (+MUM + QR)", sn: 11.2, qc: 26.2, sh: 29.9 },
    { lbl: "M9 (+DEL + Squad)", sn: 15.4, qc: 26.6, sh: 36.7 },
    { lbl: "M12 (Full Scale)", sn: 19.95, qc: 27.0, sh: 42.5 },
  ];
  document.getElementById("execRampChart").innerHTML = ms.map((r) => `
    <div class="bar-line"><strong>${r.lbl} (${r.sh}%)</strong><div class="bar-bg"><div style="width:${(r.sn/50)*100}%;background:#166534;"></div><div style="width:${(r.qc/50)*100}%;background:#D97706;"></div></div><span>${(r.sn+r.qc).toFixed(1)}k/mo</span></div>
  `).join("");

  const b = m.budget_cr;
  document.getElementById("execBudgetAndCm2").innerHTML = [
    ["Hubs, Pods & Stock", b.hubs_and_stock, "#121212"],
    ["QR Bridge & Non-Disc GTM", b.non_discount_gtm, "#166534"],
    ["AI, VTON & POS Tech", b.ai_vton_pos_tech, "#9A3412"],
    ["Pickers, 3PL & Retainers", b.pickers_3pl_retainers, "#57534E"],
    ["Monsoon/Festive Reserve", b.contingency_reserve, "#D97706"],
  ].map(([lbl, amt, col]) => `
    <div class="bar-line"><span>${lbl}</span><div class="bar-bg"><div style="width:${(amt/10)*100}%;background:${col};"></div></div><strong>&#8377;${amt.toFixed(2)} Cr</strong></div>
  `).join("") + `<div class="notice-strip" style="margin-top:8px;">Active: <strong>₹${b.active_total.toFixed(2)} Cr</strong> + Reserve: <strong>₹${b.contingency_reserve.toFixed(2)} Cr</strong> = <strong>₹${b.hard_cap.toFixed(2)} Cr</strong></div>`;
}

window.addEventListener("DOMContentLoaded", init);
