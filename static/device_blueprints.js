/* =====================================================================
   Celeronova v8.0 — Model-Accurate External + Internal Device Blueprints
   True relative mm proportions, brand-exact camera/chassis silhouettes,
   realistic PCB/battery/ribbon-cable teardown views with red pointer
   callout arrows, and dual Normal User (Layman) / Technician label sets.
   ===================================================================== */
(function () {
  "use strict";

  const esc = (s) =>
    String(s ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");

  // -------------------------------------------------------------------
  // 21 EXACT PHONE PROFILES (real mm dimensions & authentic signatures)
  // -------------------------------------------------------------------
  const PHONE_MODELS = [
    {
      id: "samsung_s24_ultra",
      brand: "Samsung",
      name: "Galaxy S24 Ultra",
      sku: "SM-S928",
      match: /s24\s*ultra|s928/i,
      h: 162.3, w: 79.0, t: 8.6, wt: 232, batt: "5000 mAh · EB-BS928ABY",
      r: 3, finish: "#8c877f", finishDark: "#6a655e", frame: "#a8a298",
      cam: "s_ultra", spen: true, hasGlyph: false,
      chip: "Snapdragon 8 Gen 3",
      internalStyle: "samsung_dual_ctc",
      techLabels: [
        { side: "top", text: "Front Camera", ax: 0, ay: -0.44 },
        { side: "left", text: "Volume Key", ay: -0.18 },
        { side: "left", text: "Power Key", ay: -0.02 },
        { side: "left", text: "IF SUB CtC FPCB", ay: 0.24 },
        { side: "right", text: "Digitizer FPCB", ay: -0.32 },
        { side: "right", text: "Main PBA", ay: -0.19 },
        { side: "right", text: "Spen DET FPCB", ay: -0.08 },
        { side: "right", text: "Batt FPCB", ay: 0.03 },
        { side: "right", text: "Display CtC FPCB", ay: 0.24 },
        { side: "bottom", text: "SUB PBA (B/U SKU!)", ax: 0, ay: 0.44 },
      ],
      laymanLabels: [
        { side: "top", text: "Selfie Camera", ax: 0, ay: -0.44 },
        { side: "left", text: "Volume Buttons", ay: -0.18 },
        { side: "left", text: "Power Button", ay: -0.02 },
        { side: "left", text: "Charging Cable", ay: 0.24 },
        { side: "right", text: "Touch Sensor Cable", ay: -0.32 },
        { side: "right", text: "Main Chip Board", ay: -0.19 },
        { side: "right", text: "S Pen Sensor", ay: -0.08 },
        { side: "right", text: "Battery Plug", ay: 0.03 },
        { side: "right", text: "Screen Cable", ay: 0.24 },
        { side: "bottom", text: "USB-C Charge Board", ax: 0, ay: 0.44 },
      ],
    },
    {
      id: "samsung_s24_plus",
      brand: "Samsung",
      name: "Galaxy S24+",
      sku: "SM-S926",
      match: /s24\s*\+|s24\s*plus|s926/i,
      h: 158.5, w: 75.9, t: 7.7, wt: 196, batt: "4900 mAh · EB-BS926ABY",
      r: 16, finish: "#3b4252", finishDark: "#242933", frame: "#64748b",
      cam: "s_triple", spen: false, chip: "Exynos 2400 / SD8G3",
      internalStyle: "samsung_dual_ctc",
    },
    {
      id: "samsung_s24",
      brand: "Samsung",
      name: "Galaxy S24",
      sku: "SM-S921",
      match: /\bs24\b|s921/i,
      h: 147.0, w: 70.6, t: 7.6, wt: 167, batt: "4000 mAh · EB-BS921ABY",
      r: 16, finish: "#525866", finishDark: "#313642", frame: "#7b8496",
      cam: "s_triple", spen: false, chip: "Exynos 2400 / SD8G3",
      internalStyle: "samsung_compact",
    },
    {
      id: "samsung_a55",
      brand: "Samsung",
      name: "Galaxy A55 5G",
      sku: "SM-A556",
      match: /\ba55\b|a556|\ba54\b|\ba35\b|\ba34\b|\ba25\b|\ba\s*series|galaxy\s*a/i,
      h: 161.1, w: 77.4, t: 8.2, wt: 213, batt: "5000 mAh · EB-BA546ABY",
      r: 17, finish: "#7c93b2", finishDark: "#536988", frame: "#a2b5ce",
      cam: "s_a_triple", keyIsland: true, chip: "Exynos 1480",
      internalStyle: "android_standard",
    },
    {
      id: "samsung_m35",
      brand: "Samsung",
      name: "Galaxy M35 5G",
      sku: "SM-M356",
      match: /\bm35\b|\bm34\b|sm-m[13][45]|sm-e15|galaxy\s*(m15|m34|m35|f15)|\bm\s*series|galaxy\s*m/i,
      h: 162.3, w: 78.6, t: 9.1, wt: 222, batt: "6000 mAh · EB-BM156ABY",
      r: 15, finish: "#2f4160", finishDark: "#1c283d", frame: "#4c6288",
      cam: "s_m_triple", thickBatt: true, sideFp: true, chip: "Exynos 1380",
      internalStyle: "android_bigbatt",
    },
    {
      id: "iphone_16_pro_max",
      brand: "Apple",
      name: "iPhone 16 Pro Max",
      sku: "A3084 / A3296",
      match: /iphone\s*16\s*pro\s*max|iphone\s*1[56]\s*pro/i,
      h: 163.0, w: 77.6, t: 8.25, wt: 227, batt: "4685 mAh",
      r: 20, finish: "#6b5f56", finishDark: "#4a4038", frame: "#8f8278",
      cam: "iphone_pro", actionBtn: true, chip: "Apple A18 Pro",
      internalStyle: "iphone_l_batt",
    },
    {
      id: "iphone_16",
      brand: "Apple",
      name: "iPhone 16",
      sku: "A3287",
      match: /iphone\s*1[4567]|\biphone\b/i,
      h: 147.6, w: 71.6, t: 7.8, wt: 170, batt: "3561 mAh",
      r: 20, finish: "#5a7c8c", finishDark: "#3a5664", frame: "#7aa0b2",
      cam: "iphone_pill", actionBtn: true, chip: "Apple A18",
      internalStyle: "iphone_std",
    },
    {
      id: "xiaomi_14_ultra",
      brand: "Xiaomi",
      name: "Xiaomi 14 Ultra",
      sku: "24030PN60G",
      match: /xiaomi\s*1[345]\s*ultra|14\s*ultra|13\s*ultra/i,
      h: 161.4, w: 75.3, t: 9.2, wt: 219, batt: "5000 mAh",
      r: 17, finish: "#27272a", finishDark: "#141417", frame: "#71717a",
      cam: "circle_center_leica", chip: "Snapdragon 8 Gen 3",
      internalStyle: "android_dualcell",
    },
    {
      id: "xiaomi_14",
      brand: "Xiaomi",
      name: "Xiaomi 14",
      sku: "23127PN0CG",
      match: /xiaomi\s*1[345]|\bxiaomi\b/i,
      h: 152.8, w: 71.5, t: 8.2, wt: 193, batt: "4610 mAh",
      r: 15, finish: "#e2e8f0", finishDark: "#cbd5e1", frame: "#94a3b8",
      cam: "square_tl", chip: "Snapdragon 8 Gen 3",
      internalStyle: "android_standard",
    },
    {
      id: "redmi_note_13_pro",
      brand: "Redmi",
      name: "Redmi Note 13 Pro+",
      sku: "23090RA98G/I",
      match: /redmi/i,
      h: 161.4, w: 74.2, t: 8.9, wt: 204, batt: "5000 mAh · BM5U",
      r: 17, finish: "#64748b", finishDark: "#475569", frame: "#94a3b8",
      cam: "redmi_grid", chip: "Dimensity 7200 Ultra",
      internalStyle: "android_standard",
    },
    {
      id: "poco_x6_pro",
      brand: "POCO",
      name: "POCO X6 Pro 5G",
      sku: "2311DRK48G/I",
      match: /poco/i,
      h: 160.5, w: 74.3, t: 8.3, wt: 186, batt: "5000 mAh",
      r: 15, finish: "#eab308", finishDark: "#ca8a04", frame: "#1e293b",
      cam: "poco_visor", chip: "Dimensity 8300 Ultra",
      internalStyle: "android_standard",
    },
    {
      id: "oppo_find_x10_pro_max",
      brand: "OPPO",
      name: "OPPO Find X10 Pro Max",
      sku: "CPH2913",
      match: /find\s*x10\s*pro\s*max|cph2913/i,
      h: 161.3, w: 76.6, t: 8.5, wt: 222, batt: "8000 mAh · 80W SUPERVOOC",
      r: 18, finish: "#e7e5e4", finishDark: "#a8a29e", frame: "#78716c",
      cam: "oppo_hasselblad_ring", chip: "Dimensity 9600 Pro",
      internalStyle: "android_bigbatt",
    },
    {
      id: "oppo_find_x10",
      brand: "OPPO",
      name: "OPPO Find X10",
      sku: "CPH2911",
      match: /find\s*x10|cph2911|\boppo\b|find\s*x8/i,
      h: 156.5, w: 74.3, t: 8.4, wt: 210, batt: "8000 mAh · 30 Wh (typ)",
      r: 18, finish: "#94a3b8", finishDark: "#475569", frame: "#cbd5e1",
      cam: "oppo_hasselblad_ring", chip: "Dimensity 9600M",
      internalStyle: "android_bigbatt",
    },
    {
      id: "huawei_pura_70",
      brand: "Huawei",
      name: "Huawei Pura 70 Pro",
      sku: "HBN-LX9 / AL00",
      match: /pura|p60|p70/i,
      h: 162.6, w: 75.1, t: 8.4, wt: 220, batt: "5050 mAh · 100W",
      r: 18, finish: "#d6d3d1", finishDark: "#a8a29e", frame: "#78716c",
      cam: "huawei_triangle", chip: "Kirin 9010",
      internalStyle: "android_dualcell",
    },
    {
      id: "huawei_mate_60",
      brand: "Huawei",
      name: "Huawei Mate 60 Pro",
      sku: "ALN-AL00",
      match: /huawei|mate\s*60|mate\s*50/i,
      h: 163.7, w: 79.0, t: 8.1, wt: 225, batt: "5000 mAh",
      r: 19, finish: "#6b8f7b", finishDark: "#4a6b59", frame: "#9eb3a7",
      cam: "huawei_space_ring", chip: "Kirin 9000S",
      internalStyle: "android_dualcell",
    },
    {
      id: "honor_magic_6",
      brand: "Honor",
      name: "Honor Magic 6 Pro",
      sku: "BVL-N49 / AN16",
      match: /honor/i,
      h: 162.5, w: 75.8, t: 8.9, wt: 225, batt: "5600 mAh · 80W",
      r: 19, finish: "#52786a", finishDark: "#365247", frame: "#89a89c",
      cam: "honor_squircle", chip: "Snapdragon 8 Gen 3",
      internalStyle: "android_bigbatt",
    },
    {
      id: "vivo_x200_pro",
      brand: "Vivo",
      name: "Vivo X200 Pro",
      sku: "Verify SKU",
      match: /vivo|iqoo|x200|x100/i,
      h: 162.4, w: 76.0, t: 8.5, wt: 228, batt: "6000 mAh · 3.84 V",
      r: 18, finish: "#1e3a5f", finishDark: "#12243b", frame: "#64748b",
      cam: "vivo_zeiss_ring", chip: "Dimensity 9400",
      internalStyle: "android_bigbatt",
    },
    {
      id: "oneplus_12",
      brand: "OnePlus",
      name: "OnePlus 12",
      sku: "CPH2581 / PJD110",
      match: /oneplus\s*12|oneplus|one\s*plus/i,
      h: 164.3, w: 75.8, t: 9.2, wt: 220, batt: "5400 mAh · BLPA25",
      r: 19, finish: "#1e4b3a", finishDark: "#122e24", frame: "#6b8f7e",
      cam: "oneplus_dial", chip: "Snapdragon 8 Gen 3",
      internalStyle: "android_dualcell",
    },
    {
      id: "pixel_9_pro",
      brand: "Google",
      name: "Pixel 9 Pro",
      sku: "GR83Y / GEC77",
      match: /pixel/i,
      h: 152.8, w: 72.0, t: 8.5, wt: 199, batt: "4700 mAh (typ)",
      r: 20, finish: "#64748b", finishDark: "#475569", frame: "#cbd5e1",
      cam: "pixel_bar", chip: "Google Tensor G4",
      internalStyle: "android_standard",
    },
    {
      id: "nothing_phone_2",
      brand: "Nothing",
      name: "Nothing Phone (2)",
      sku: "A065",
      match: /nothing/i,
      h: 162.1, w: 76.4, t: 8.6, wt: 201, batt: "4700 mAh · 45W PPS",
      r: 18, finish: "#1e293b", finishDark: "#0f172a", frame: "#94a3b8",
      cam: "nothing_glyph", hasGlyph: true, chip: "Snapdragon 8+ Gen 1",
      internalStyle: "nothing_internal",
    },
    {
      id: "redmagic_9_pro",
      brand: "RedMagic",
      name: "RedMagic 9 Pro",
      sku: "NX769J",
      match: /red\s*magic|redmagic|nubia/i,
      h: 164.0, w: 76.4, t: 8.9, wt: 229, batt: "6500 mAh · Li3932T89P8h613487",
      r: 4, finish: "#1f242d", finishDark: "#0d1016", frame: "#525866",
      cam: "redmagic_fan", hasFan: true, thickBatt: true, chip: "SD8 Gen 3 + Active Fan",
      internalStyle: "redmagic_internal",
    },
    {
      id: "fairphone_5",
      brand: "Fairphone",
      name: "Fairphone 5",
      sku: "FP5",
      match: /fairphone/i,
      h: 161.6, w: 75.8, t: 9.6, wt: 212, batt: "4200 mAh · F5BATT-1ZW-WW1",
      r: 16, finish: "#475569", finishDark: "#334155", frame: "#94a3b8",
      cam: "fairphone_tri", chip: "QCM6490 Modular",
      internalStyle: "fairphone_modular",
    },
    {
      id: "blackberry_key2",
      brand: "BlackBerry",
      name: "BlackBerry KEY2",
      sku: "BBF100",
      match: /blackberry|blueberry/i,
      h: 151.4, w: 71.8, t: 8.5, wt: 168, batt: "3500 mAh · TLP035B1",
      r: 10, finish: "#1e293b", finishDark: "#0f172a", frame: "#64748b",
      cam: "bb_qwerty", chip: "Snapdragon 660",
      internalStyle: "android_compact",
    },
    {
      id: "generic_android",
      brand: "Smartphone",
      name: "Representative Android Layout",
      sku: "VERIFY SKU",
      match: /$^/,
      h: 160.0, w: 75.0, t: 8.4, wt: 200, batt: "Verify OEM code",
      r: 16, finish: "#475569", finishDark: "#1e293b", frame: "#94a3b8",
      cam: "square_tl", chip: "Verify SoC",
      internalStyle: "android_standard",
      isRepresentative: true,
    },
  ];

  // Quick lookup for non-phone realistic dual-view blueprints (Laptops, Tablets, Washers)
  const DEVICE_MODELS = [
    { id: "galaxy_tab_s9", kind: "tablet", brand: "Samsung", name: "Galaxy Tab S9 11\"", sku: "SM-X710 / X716B", dim: "254.3 × 165.8 × 5.9 mm · 498 g", batt: "8400 mAh (typ)", chip: "SD8 Gen 2", match: /tab\s*s9|galaxy\s*tab|sm-x[789]1/i, accent: "#38bdf8", badge: "TAB S9" },
    { id: "ipad_air_m3", kind: "tablet", brand: "Apple", name: "iPad Air 11\" (M3, 2025)", sku: "A3266 / A3267 / A3270", dim: "247.6 × 178.5 × 6.1 mm · 460 g", batt: "7606 mAh / 28.93 Wh", chip: "Apple M3", match: /ipad\s*air|ipad\s*pro|ipad\s*mini|\bipad\b|tablet/i, accent: "#a78bfa", badge: "IPAD AIR" },
    { id: "asus_tuf", kind: "laptop", brand: "ASUS", name: "ASUS TUF / ROG Gaming", dim: "Verify FA/FX/G SKU on bottom", match: /asus|tuf|rog/i, accent: "#38bdf8", badge: "TUF / ROG", fanCount: 2, wifiUnderSsd: true },
    { id: "acer_aspire", kind: "laptop", brand: "Acer", name: "Acer Aspire / Nitro / Predator", dim: "Verify AN/A/PH SKU on bottom", match: /acer|nitro|aspire|predator/i, accent: "#22c55e", badge: "ACER", fanCount: 2, hasPinhole: true },
    { id: "dell_alienware", kind: "laptop", brand: "Dell / Alienware", name: "Dell XPS / Alienware (69KF2*)", dim: "Verify Service Tag / P-number", match: /dell|alienware|xps|inspiron|precision/i, accent: "#60a5fa", badge: "DELL / AW", fanCount: 2 },
    { id: "lenovo_legion", kind: "laptop", brand: "Lenovo", name: "Lenovo Legion / IdeaPad / ThinkPad", dim: "Verify 10-char MTM (L20/L21*)", match: /lenovo|legion|loq|thinkpad|ideapad|yoga/i, accent: "#f43f5e", badge: "LENOVO", fanCount: 2 },
    { id: "msi_gaming", kind: "laptop", brand: "MSI", name: "MSI Katana / Pulse / Stealth", dim: "Verify MS-xxxx code (BTY-*)", match: /\bmsi\b|\bmxi\b|katana|raider|stealth|cyborg/i, accent: "#fb7185", badge: "MSI", fanCount: 2 },
    { id: "hp_laptop", kind: "laptop", brand: "HP", name: "HP Pavilion / OMEN / Victus", dim: "Verify SPS Lxxxxx-xxx (HT03XL*)", match: /\bhp\b|hewlett|omen|victus|pavilion|envy|spectre|elitebook/i, accent: "#38bdf8", badge: "HP", fanCount: 2 },
    { id: "macbook_pro", kind: "laptop", brand: "Apple", name: "MacBook Pro 14\" (M1–M4)", dim: "312.6 × 221.2 × 15.5 mm · A2519/A2977", match: /macbook|mac\b|apple\s*mac/i, accent: "#cbd5e1", badge: "MACBOOK", fanCount: 2, isMac: true },
    { id: "lg_washer", kind: "washer", brand: "LG", name: "LG Direct Drive Front-Load", dim: "600 × 850 × 565 mm", match: /lg.*wash|wash.*lg|direct\s*drive/i, filterSide: "left", disp: "OE" },
    { id: "samsung_washer", kind: "washer", brand: "Samsung", name: "Samsung EcoBubble Front-Load", dim: "600 × 850 × 550 mm", match: /samsung.*wash|ecobubble|wash.*samsung/i, filterSide: "right", disp: "5E" },
    { id: "bosch_washer", kind: "washer", brand: "Bosch / Siemens", name: "Bosch/Siemens AquaStop Washer", dim: "600 × 848 × 590 mm", match: /bosch|siemens/i, filterSide: "right", disp: "E18" },
  ];

  // Camera module SVG renderer for true brand-distinct silhouettes
  function renderPhoneCamera(m, x, y, w, h) {
    const lx = x + w * 0.24;
    const ly = y + h * 0.14;
    const lens = (cx, cy, r, ring = "#cbd5e1") => `
      <circle cx="${cx}" cy="${cy}" r="${r}" fill="#18181b" stroke="${ring}" stroke-width="1.6" />
      <circle cx="${cx}" cy="${cy}" r="${r * 0.62}" fill="#090d16" />
      <circle cx="${cx}" cy="${cy}" r="${r * 0.3}" fill="#1e3a8a" opacity="0.85" />
      <circle cx="${cx - r * 0.2}" cy="${cy - r * 0.2}" r="${r * 0.12}" fill="#ffffff" opacity="0.65" />`;
    const flash = (cx, cy, r = 2.6) => `<circle cx="${cx}" cy="${cy}" r="${r}" fill="#fef08a" stroke="#ca8a04" stroke-width="0.6" />`;

    switch (m.cam) {
      case "s_ultra":
        return `
          ${lens(x + 22, y + 23, 9.5, "#d6d3d1")}
          ${lens(x + 22, y + 46, 9.5, "#d6d3d1")}
          ${lens(x + 22, y + 69, 9.5, "#d6d3d1")}
          ${lens(x + 41, y + 25, 5.2, "#a8a29e")}
          ${flash(x + 41, y + 39, 2.3)}
          ${lens(x + 41, y + 52, 5.2, "#a8a29e")}
          <text x="${x + w / 2}" y="${y + h - 18}" text-anchor="middle" fill="#44403c" font-size="6.5" font-weight="800" letter-spacing="0.14em" opacity="0.55">SAMSUNG</text>
          ${m.spen ? `<rect x="${x + w - 18}" y="${y + h - 1}" width="11" height="3" rx="1" fill="#57534e" />` : ""}`;
      case "s_triple":
      case "s_a_triple":
      case "s_m_triple":
        return `
          ${lens(x + 20, y + 21, m.cam === "s_a_triple" ? 8.2 : 7.5)}
          ${lens(x + 20, y + 40, m.cam === "s_a_triple" ? 8.2 : 7.5)}
          ${lens(x + 20, y + 59, m.cam === "s_a_triple" ? 8.2 : 7.5)}
          ${flash(x + 35, y + 30, 2.4)}
          ${m.keyIsland ? `<rect x="${x + w - 1}" y="${y + 44}" width="4" height="58" rx="2" fill="${m.frame}" />` : ""}
          <text x="${x + w / 2}" y="${y + h - 16}" text-anchor="middle" fill="#e2e8f0" font-size="6" font-weight="700" letter-spacing="0.12em" opacity="0.45">SAMSUNG</text>`;
      case "iphone_pro":
        return `
          <rect x="${x + 9}" y="${y + 10}" width="48" height="50" rx="13" fill="rgba(255,255,255,0.08)" stroke="${m.frame}" stroke-width="1.3" />
          ${lens(x + 23, y + 23, 8.8)}
          ${lens(x + 23, y + 46, 8.8)}
          ${lens(x + 43, y + 34.5, 8.8)}
          ${flash(x + 44, y + 19, 2.6)}
          <circle cx="${x + 44}" cy="${y + 50}" r="3.4" fill="#0f172a" stroke="#475569" stroke-width="0.9" />`;
      case "iphone_pill":
        return `
          <rect x="${x + 11}" y="${y + 12}" width="24" height="46" rx="12" fill="rgba(0,0,0,0.22)" stroke="${m.frame}" stroke-width="1.2" />
          ${lens(x + 23, y + 25, 7.6)}
          ${lens(x + 23, y + 45, 7.6)}
          ${flash(x + 43, y + 35, 2.5)}`;
      case "circle_center_leica":
        return `
          <circle cx="${x + w / 2}" cy="${y + 52}" r="31" fill="#18181b" stroke="#a1a1aa" stroke-width="2.4" />
          <circle cx="${x + w / 2}" cy="${y + 52}" r="26" fill="#09090b" stroke="#3f3f46" stroke-width="1" />
          ${lens(x + w / 2 - 11, y + 41, 7.5)}
          ${lens(x + w / 2 + 11, y + 41, 7.5)}
          ${lens(x + w / 2 - 11, y + 63, 7.5)}
          ${lens(x + w / 2 + 11, y + 63, 7.5)}
          <text x="${x + w / 2}" y="${y + 54}" text-anchor="middle" fill="#a1a1aa" font-size="4.6" font-weight="800">LEICA</text>`;
      case "square_tl":
        return `
          <rect x="${x + 10}" y="${y + 10}" width="44" height="44" rx="11" fill="#18181b" stroke="#94a3b8" stroke-width="1.4" />
          ${lens(x + 23, y + 23, 7.2)}
          ${lens(x + 41, y + 23, 7.2)}
          ${lens(x + 23, y + 41, 7.2)}
          ${flash(x + 41, y + 41, 2.8)}`;
      case "redmi_grid":
        return `
          <rect x="${x + 8}" y="${y + 8}" width="${w - 16}" height="58" rx="12" fill="rgba(15,23,42,0.45)" stroke="#94a3b8" stroke-width="0.9" />
          <line x1="${x + 8}" y1="${y + 38}" x2="${x + w - 8}" y2="${y + 38}" stroke="#94a3b8" stroke-width="0.8" opacity="0.5" />
          ${lens(x + 24, y + 23, 9.2)}
          ${lens(x + 24, y + 51, 7.8)}
          ${lens(x + 50, y + 26, 6.2)}
          ${flash(x + 50, y + 48, 2.7)}`;
      case "poco_visor":
        return `
          <rect x="${x + 5}" y="${y + 8}" width="${w - 10}" height="50" rx="10" fill="#111827" stroke="#374151" stroke-width="1.2" />
          ${lens(x + 23, y + 25, 8.6)}
          ${lens(x + 23, y + 44, 6.2)}
          ${lens(x + 49, y + 25, 8.6)}
          ${flash(x + 49, y + 44, 2.6)}
          <text x="${x + w - 20}" y="${y + 42}" text-anchor="middle" fill="#eab308" font-size="6.5" font-weight="900">POCO</text>`;
      case "huawei_triangle":
        return `
          <path d="M${x + 14} ${y + 12} Q${x + 10} ${y + 12} ${x + 10} ${y + 18} L${x + 10} ${y + 62} Q${x + 10} ${y + 70} ${x + 19} ${y + 66} L${x + 60} ${y + 44} Q${x + 68} ${y + 39} ${x + 60} ${y + 34} L${x + 19} ${y + 13} Z" fill="#18181b" stroke="#a8a29e" stroke-width="1.6" />
          ${lens(x + 25, y + 26, 8.2)}
          ${lens(x + 25, y + 52, 8.2)}
          ${lens(x + 47, y + 39, 9.6)}`;
      case "huawei_space_ring":
        return `
          <circle cx="${x + w / 2}" cy="${y + 52}" r="28" fill="none" stroke="#1f2937" stroke-width="9" />
          <circle cx="${x + w / 2}" cy="${y + 52}" r="21" fill="${m.finish}" stroke="#94a3b8" stroke-width="0.9" />
          ${lens(x + w / 2 - 9, y + 30, 5.2)}
          ${lens(x + w / 2 + 9, y + 30, 5.2)}
          ${lens(x + w / 2, y + 73, 5.5)}
          ${flash(x + w / 2, y + 26, 2)}`;
      case "honor_squircle":
        return `
          <rect x="${x + w / 2 - 26}" y="${y + 20}" width="52" height="52" rx="20" fill="#18181b" stroke="#cbd5e1" stroke-width="2" />
          ${lens(x + w / 2, y + 35, 8.2)}
          ${lens(x + w / 2 - 12, y + 55, 7.6)}
          ${lens(x + w / 2 + 12, y + 55, 7.6)}`;
      case "oppo_hasselblad_ring":
        return `
          <circle cx="${x + w / 2}" cy="${y + 52}" r="29" fill="#18181b" stroke="#cbd5e1" stroke-width="2.2" />
          <circle cx="${x + w / 2}" cy="${y + 52}" r="24" fill="#09090b" stroke="#475569" stroke-width="1" />
          ${lens(x + w / 2 - 10, y + 41, 7.2)}
          ${lens(x + w / 2 + 10, y + 41, 7.2)}
          ${lens(x + w / 2 - 10, y + 62, 6.8)}
          ${flash(x + w / 2 + 10, y + 62, 2.5)}
          <text x="${x + w / 2}" y="${y + 54}" text-anchor="middle" fill="#cbd5e1" font-size="4.8" font-weight="800">H</text>`;
      case "vivo_zeiss_ring":
        return `
          <circle cx="${x + w / 2}" cy="${y + 56}" r="33" fill="#0f172a" stroke="#94a3b8" stroke-width="2.6" />
          <circle cx="${x + w / 2}" cy="${y + 56}" r="27" fill="#1e293b" stroke="#38bdf8" stroke-width="0.8" />
          ${lens(x + w / 2 - 11, y + 45, 7.6)}
          ${lens(x + w / 2 + 11, y + 45, 7.6)}
          ${lens(x + w / 2, y + 68, 9.2)}
          <text x="${x + w / 2}" y="${y + 58}" text-anchor="middle" fill="#60a5fa" font-size="5" font-weight="800">ZEISS</text>`;
      case "oneplus_dial":
        return `
          <path d="M${x} ${y + 18} L${x + 48} ${y + 18} A27 27 0 1 1 ${x + 48} ${y + 72} L${x} ${y + 72} Z" fill="#18181b" stroke="#94a3b8" stroke-width="1.6" />
          ${lens(x + 36, y + 34, 7.2)}
          ${lens(x + 56, y + 34, 7.2)}
          ${lens(x + 36, y + 56, 7.2)}
          ${lens(x + 56, y + 56, 7.2)}`;
      case "pixel_bar":
        return `
          <rect x="${x + 7}" y="${y + 24}" width="${w - 14}" height="28" rx="14" fill="#1e293b" stroke="#e2e8f0" stroke-width="1.8" />
          ${lens(x + 26, y + 38, 7.4)}
          ${lens(x + 46, y + 38, 7.4)}
          ${lens(x + 64, y + 38, 5.2)}
          ${flash(x + w - 16, y + 34, 2.2)}`;
      case "nothing_glyph":
        return `
          <rect x="${x + 12}" y="${y + 12}" width="22" height="44" rx="11" fill="#0f172a" stroke="#64748b" stroke-width="1.1" />
          ${lens(x + 23, y + 24, 6.8)}
          ${lens(x + 23, y + 43, 6.8)}
          <!-- Signature Glowing Glyph LED Strips -->
          <path d="M${x + 44} ${y + 16} L${x + 58} ${y + 32} L${x + 58} ${y + 44}" fill="none" stroke="#f8fafc" stroke-width="3.2" stroke-linecap="round" />
          <circle cx="${x + w / 2}" cy="${y + h * 0.56}" r="22" fill="none" stroke="#f8fafc" stroke-width="3" stroke-dasharray="52 14 26 14" />
          <line x1="${x + w / 2}" y1="${y + h - 38}" x2="${x + w / 2}" y2="${y + h - 18}" stroke="#f8fafc" stroke-width="3" stroke-linecap="round" />
          <circle cx="${x + w / 2}" cy="${y + h - 12}" r="2.2" fill="#dc2626" />`;
      case "redmagic_fan":
        return `
          ${lens(x + 22, y + 21, 8.2, "#ef4444")}
          ${lens(x + 22, y + 42, 8.2, "#64748b")}
          <!-- Active Internal Turbo Fan Ring -->
          <circle cx="${x + 22}" cy="${y + 68}" r="11" fill="#090d16" stroke="#38bdf8" stroke-width="1.8" />
          <path d="M${x + 22} ${y + 68} l0 -8 M${x + 22} ${y + 68} l7 4 M${x + 22} ${y + 68} l-7 4" stroke="#38bdf8" stroke-width="2" stroke-linecap="round" />
          <text x="${x + w - 18}" y="${y + 52}" text-anchor="middle" fill="#ef4444" font-size="5" font-weight="800" transform="rotate(90 ${x + w - 18} ${y + 52})">REDMAGIC</text>`;
      case "fairphone_tri":
        return `
          <path d="M${x + 12} ${y + 12} Q${x + 42} ${y + 12} ${x + 42} ${y + 38} Q${x + 42} ${y + 64} ${x + 12} ${y + 64} Z" fill="#1e293b" stroke="#94a3b8" stroke-width="1" />
          ${lens(x + 23, y + 24, 7.2)}
          ${lens(x + 23, y + 50, 7.2)}
          ${flash(x + 35, y + 37, 2.3)}`;
      case "bb_qwerty":
        return `
          <rect x="${x + 10}" y="${y + 10}" width="${w - 20}" height="${h * 0.56}" rx="6" fill="#0f172a" stroke="#475569" stroke-width="1.2" />
          <text x="${x + w / 2}" y="${y + 56}" text-anchor="middle" fill="#64748b" font-size="6.5" font-weight="700">FRONT SCREEN</text>
          <rect x="${x + 7}" y="${y + h * 0.68}" width="${w - 14}" height="${h * 0.28}" rx="4" fill="#18181b" stroke="#52525b" stroke-width="1" />
          ${[0, 1, 2, 3].map((row) =>
            [0, 1, 2, 3, 4, 5, 6, 7].map((col) =>
              `<rect x="${x + 11 + col * 10.6}" y="${y + h * 0.70 + row * 12.5}" width="8.6" height="9" rx="1.5" fill="#27272a" stroke="#52525b" stroke-width="0.6" />`
            ).join("")
          ).join("")}`;
      default:
        return `${lens(lx, ly, 8)}`;
    }
  }

  // Render realistic internal PCB + Battery + wide CtC Ribbon Cables (matching user's S24 Ultra reference!)
  function renderPhoneInternal(m, x, y, w, h, audience) {
    const isTech = audience === "technician";
    const isUltra = m.id === "samsung_s24_ultra";
    const isL = m.internalStyle === "iphone_l_batt";
    const isFan = m.hasFan;
    const isMod = m.internalStyle === "fairphone_modular";

    const battTop = y + h * 0.34;
    const battH = h * 0.48;
    const battX = x + 10;
    const battW = w - (isUltra ? 26 : 20);

    return `
      <!-- Metallic Internal Mid-Frame -->
      <rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${m.r}" fill="#26292e" stroke="${m.frame}" stroke-width="2.6" />
      <rect x="${x + 4}" y="${y + 4}" width="${w - 8}" height="${h - 8}" rx="${Math.max(2, m.r - 3)}" fill="#1b2028" />

      <!-- TOP: Main PBA (Blue/Teal PCB + EMI Shields + Camera Module) -->
      <path d="M${x + 6} ${y + 6} L${x + w - 6} ${y + 6} L${x + w - 6} ${battTop - 4} L${x + 6} ${battTop - 4} Z" fill="${isMod ? "#2d4b3a" : "#0f3a52"}" stroke="#38bdf8" stroke-width="0.6" />
      <!-- Rear Camera Housings inside frame -->
      <rect x="${x + 11}" y="${y + 12}" width="${w * 0.34}" height="${h * 0.16}" rx="4" fill="#334155" stroke="#94a3b8" stroke-width="1" />
      <circle cx="${x + 25}" cy="${y + 24}" r="6" fill="#0f172a" stroke="#cbd5e1" stroke-width="1" />
      <circle cx="${x + 25}" cy="${y + 40}" r="5.5" fill="#0f172a" stroke="#cbd5e1" stroke-width="1" />
      <!-- Front Camera cutout top-center -->
      <rect x="${x + w / 2 - 6}" y="${y + 6}" width="12" height="12" rx="2" fill="#090d16" stroke="#f59e0b" stroke-width="0.9" />
      <!-- Metal EMI Shielding Cans (SoC / RAM / PMIC) -->
      <rect x="${x + w * 0.44}" y="${y + 20}" width="${w * 0.42}" height="${h * 0.10}" rx="2" fill="#cbd5e1" stroke="#64748b" stroke-width="0.8" />
      <rect x="${x + w * 0.47}" y="${y + 25}" width="${w * 0.24}" height="${h * 0.05}" rx="1" fill="#e2e8f0" />
      ${isFan ? `<circle cx="${x + 22}" cy="${y + 52}" r="11" fill="#090d16" stroke="#38bdf8" stroke-width="1.5" /><path d="M${x + 22} ${y + 52} l0 -7 M${x + 22} ${y + 52} l6 4 M${x + 22} ${y + 52} l-6 4" stroke="#38bdf8" stroke-width="1.8" />` : ""}
      <!-- S Pen copper bay for S24 Ultra -->
      ${isUltra ? `<rect x="${x + w - 14}" y="${battTop - 2}" width="9" height="${h * 0.62}" rx="2" fill="#111827" stroke="#64748b" stroke-width="0.8" /><text x="${x + w - 9.5}" y="${y + h * 0.66}" text-anchor="middle" fill="#94a3b8" font-size="4.6" font-weight="700" transform="rotate(90 ${x + w - 9.5} ${y + h * 0.66})">S PEN SILO</text>` : ""}

      <!-- CENTER: Silver/Black Li-Ion Battery Pack -->
      ${isL
        ? `<path d="M${battX} ${battTop} L${battX + battW * 0.65} ${battTop} L${battX + battW * 0.65} ${battTop + 18} L${battX + battW} ${battTop + 18} L${battX + battW} ${battTop + battH} L${battX} ${battTop + battH} Z" fill="#1f2937" stroke="#64748b" stroke-width="1" />`
        : `<rect x="${battX}" y="${battTop}" width="${battW}" height="${battH}" rx="4" fill="#d4d8de" stroke="#64748b" stroke-width="1" />`
      }
      <text x="${x + w * 0.44}" y="${battTop + battH * 0.44}" text-anchor="middle" fill="${isL ? "#f8fafc" : "#1e293b"}" font-size="6.1" font-weight="800">${esc(String(m.batt).split(" · ")[0])}</text>
      <text x="${x + w * 0.44}" y="${battTop + battH * 0.55}" text-anchor="middle" fill="${isL ? "#94a3b8" : "#475569"}" font-size="4.4" font-weight="700">${isL ? "L-CELL" : "3.88V Li-Ion"}</text>
      ${m.hasGlyph || m.internalStyle === "iphone_l_batt"
        ? `<circle cx="${battX + battW / 2}" cy="${battTop + battH * 0.48}" r="22" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 3" opacity="0.55" />`
        : ""
      }

      <!-- WIDE BLACK DUAL CtC RIBBON CABLES (Signature S24 Ultra Look!) -->
      <path d="M${x + w * 0.24} ${battTop - 4} C${x + w * 0.16} ${battTop + 26}, ${x + w * 0.20} ${battTop + battH - 22}, ${x + w * 0.22} ${battTop + battH + 8}" fill="none" stroke="#090d16" stroke-width="${isUltra ? 13 : 9}" />
      <path d="M${x + w * 0.24} ${battTop - 4} C${x + w * 0.16} ${battTop + 26}, ${x + w * 0.20} ${battTop + battH - 22}, ${x + w * 0.22} ${battTop + battH + 8}" fill="none" stroke="#334155" stroke-width="0.9" stroke-dasharray="3 2" />
      <text x="${x + w * 0.21}" y="${battTop + 28}" text-anchor="middle" fill="#e2e8f0" font-size="4.2" font-weight="800">${isTech ? "MAIN" : "▲"}</text>
      <text x="${x + w * 0.21}" y="${battTop + battH - 8}" text-anchor="middle" fill="#e2e8f0" font-size="4.2" font-weight="800">${isTech ? "SUB" : "▼"}</text>

      <path d="M${x + w * 0.66} ${battTop - 4} L${x + w * 0.66} ${battTop + battH + 8}" fill="none" stroke="#090d16" stroke-width="${isUltra ? 12 : 8}" />
      <text x="${x + w * 0.66}" y="${battTop + 28}" text-anchor="middle" fill="#e2e8f0" font-size="4.2" font-weight="800">${isTech ? "MAIN" : "▲"}</text>
      <text x="${x + w * 0.66}" y="${battTop + battH - 8}" text-anchor="middle" fill="#e2e8f0" font-size="4.2" font-weight="800">${isTech ? "UB" : "LCD"}</text>

      <!-- Small Gold Battery B2B Flex -->
      <rect x="${x + w * 0.56}" y="${battTop - 6}" width="7" height="10" rx="1" fill="#f59e0b" stroke="#b45309" stroke-width="0.7" />

      <!-- White/Blue Coaxial RF Antenna Line on Left -->
      <line x1="${x + 11}" y1="${battTop}" x2="${x + 11}" y2="${battTop + battH + 10}" stroke="#93c5fd" stroke-width="1.8" />

      <!-- BOTTOM: Blue/Teal SUB PBA Charging Board + USB-C Port -->
      <rect x="${x + 8}" y="${battTop + battH + 5}" width="${w - (isUltra ? 26 : 16)}" height="${y + h - (battTop + battH + 11)}" rx="3" fill="${isMod ? "#2d4b3a" : "#0e4d6b"}" stroke="#38bdf8" stroke-width="0.7" />
      <rect x="${x + w / 2 - 10}" y="${y + h - 8}" width="20" height="7" rx="2" fill="#e2e8f0" stroke="#475569" stroke-width="0.8" />
    `;
  }

  // Red-arrow callout box renderer (mirrors user's reference photo #2!)
  function drawCallout(bx, by, bw, text, tx, ty, align = "center") {
    const bh = 18;
    const midY = by + bh / 2;
    const sx = tx < bx ? bx : tx > bx + bw ? bx + bw : bx + bw / 2;
    const sy = ty < by ? by : ty > by + bh ? by + bh : midY;
    return `
      <line x1="${sx}" y1="${sy}" x2="${tx}" y2="${ty}" stroke="#ef4444" stroke-width="1.5" />
      <polygon points="${tx},${ty} ${tx + (sx > tx ? 5 : sx < tx ? -5 : -3)},${ty + (sy > ty ? 4 : sy < ty ? -4 : -3)} ${tx + (sx > tx ? 5 : sx < tx ? -5 : 3)},${ty + (sy > ty ? -4 : sy < ty ? 4 : -3)}" fill="#ef4444" />
      <rect x="${bx}" y="${by}" width="${bw}" height="${bh}" rx="3" class="bp-callout-box" />
      <text x="${bx + bw / 2}" y="${by + 11.8}" text-anchor="middle" class="bp-callout-txt">${esc(text)}</text>`;
  }

  function resolvePhone(deviceText) {
    const t = String(deviceText || "");
    for (const m of PHONE_MODELS) {
      if (m.match.test(t)) return m;
    }
    const generic = PHONE_MODELS.find((x) => x.id === "generic_android") || PHONE_MODELS[PHONE_MODELS.length - 1];
    return { ...generic, isRepresentative: true, queriedText: t };
  }

  function resolveDevice(deviceText) {
    const t = String(deviceText || "");
    for (const d of DEVICE_MODELS) {
      if (d.match.test(t)) return d;
    }
    return null;
  }

  // Render full Dual External + Internal Phone Blueprint SVG (viewBox 640x320)
  function renderPhoneBlueprintSvg(model, opts = {}) {
    const mode = opts.view || "both"; // "both" | "external" | "internal"
    const audience = opts.audience || "user"; // "user" | "technician"
    const isTech = audience === "technician";
    const scale = 1.42; // 162.3mm -> 230px tall! True visual height difference vs S24 (208px)
    const pw = Math.round(model.w * scale);
    const ph = Math.round(model.h * scale);
    const pyBase = 282 - ph; // Bottom-aligned so height differences pop instantly!

    const extSvg = (ex) => `
      <defs>
        <linearGradient id="fin_${model.id}" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="${model.finish}" />
          <stop offset="100%" stop-color="${model.finishDark}" />
        </linearGradient>
      </defs>
      <text x="${ex + pw / 2}" y="${pyBase - 10}" text-anchor="middle" class="bp-view-lbl">EXTERNAL · ${esc(model.name.toUpperCase())}</text>
      <!-- Side buttons -->
      <rect x="${ex - 2.5}" y="${pyBase + ph * 0.22}" width="3" height="28" rx="1" fill="${model.frame}" />
      <rect x="${ex - 2.5}" y="${pyBase + ph * 0.38}" width="3" height="16" rx="1" fill="${model.frame}" />
      <!-- Phone Body -->
      <rect x="${ex}" y="${pyBase}" width="${pw}" height="${ph}" rx="${model.r}" fill="url(#fin_${model.id})" stroke="${model.frame}" stroke-width="2.4" />
      ${renderPhoneCamera(model, ex, pyBase, pw, ph)}
      <!-- Dimension Scale Line -->
      <line x1="${ex - 14}" y1="${pyBase}" x2="${ex - 14}" y2="${pyBase + ph}" stroke="var(--bp-subtext)" stroke-width="1" />
      <line x1="${ex - 18}" y1="${pyBase}" x2="${ex - 10}" y2="${pyBase}" stroke="var(--bp-subtext)" stroke-width="1" />
      <line x1="${ex - 18}" y1="${pyBase + ph}" x2="${ex - 10}" y2="${pyBase + ph}" stroke="var(--bp-subtext)" stroke-width="1" />
      <text x="${ex - 20}" y="${pyBase + ph / 2}" text-anchor="middle" class="bp-micro" transform="rotate(-90 ${ex - 20} ${pyBase + ph / 2})">${model.h} mm</text>
      <text x="${ex + pw / 2}" y="298" text-anchor="middle" class="bp-micro">${model.w} × ${model.t} mm · ${model.wt}g</text>`;

    const intSvg = (ix) => {
      const lbls = isTech
        ? (model.techLabels || [
            { side: "top", text: "Front Cam / Earpiece" },
            { side: "left", text: "Volume / Power Key", ay: -0.14 },
            { side: "left", text: "IF SUB CtC FPCB", ay: 0.19 },
            { side: "right", text: "Main PBA (" + model.chip.split(" ")[0] + ")", ay: -0.22 },
            { side: "right", text: "Batt FPCB", ay: 0.01 },
            { side: "right", text: "Display CtC FPCB", ay: 0.22 },
            { side: "bottom", text: "SUB PBA (USB-C)" },
          ])
        : (model.laymanLabels || [
            { side: "top", text: "Selfie Camera" },
            { side: "left", text: "Side Buttons", ay: -0.14 },
            { side: "left", text: "Charging Cable", ay: 0.19 },
            { side: "right", text: "Main Chip Board", ay: -0.22 },
            { side: "right", text: "Battery Plug", ay: 0.01 },
            { side: "right", text: "Screen Cable", ay: 0.22 },
            { side: "bottom", text: "USB-C Charge Board" },
          ]);
      const cy = pyBase + ph / 2;
      const callouts = lbls.map((l) => {
        if (l.side === "top") return drawCallout(ix + pw / 2 - 56, pyBase - 28, 112, l.text, ix + pw / 2, pyBase + 10);
        if (l.side === "bottom") return drawCallout(ix + pw / 2 - 64, 290, 128, l.text, ix + pw / 2, pyBase + ph - 8);
        if (l.side === "left") {
          const ly = cy + l.ay * ph - 9;
          return drawCallout(ix - 108, ly, 96, l.text, ix + (l.text.includes("FPCB") || l.text.includes("Cable") ? 20 : 2), ly + 9);
        }
        const ly = cy + l.ay * ph - 9;
        return drawCallout(ix + pw + 12, ly, 106, l.text, ix + pw - (l.text.includes("FPCB") || l.text.includes("Cable") ? 22 : 12), ly + 9);
      }).join("");

      return `
        <text x="${ix + pw / 2}" y="${pyBase - 36}" text-anchor="middle" class="bp-view-lbl">${isTech ? "INTERNAL TEARDOWN (TECH)" : "INTERNAL REFERENCE (DO NOT OPEN)"}</text>
        ${renderPhoneInternal(model, ix, pyBase, pw, ph, audience)}
        ${callouts}`;
    };

    if (mode === "external") {
      const ex = 320 - pw / 2;
      return `<svg class="bp-svg" viewBox="0 0 640 320" xmlns="http://www.w3.org/2000/svg">${extSvg(ex)}</svg>`;
    }
    if (mode === "internal") {
      const ix = 320 - pw / 2;
      return `<svg class="bp-svg" viewBox="0 0 640 320" xmlns="http://www.w3.org/2000/svg">${intSvg(ix)}</svg>`;
    }
    // Side-by-Side (External on left, Internal with red-arrow callouts on right!)
    return `<svg class="bp-svg" viewBox="0 0 640 320" xmlns="http://www.w3.org/2000/svg">
      ${extSvg(50)}
      <line x1="216" y1="24" x2="216" y2="300" stroke="var(--bp-grid)" stroke-width="1.2" stroke-dasharray="4 4" />
      ${intSvg(366)}
    </svg>`;
  }

  // Render realistic Dual External + Internal Laptop / Washer Teardown SVG
  function renderLaptopDualSvg(dev, opts = {}) {
    const mode = opts.view || "both";
    const isTech = (opts.audience || "user") === "technician";
    const ext = (ox, ow) => `
      <text x="${ox + ow / 2}" y="30" text-anchor="middle" class="bp-view-lbl">EXTERNAL · ${esc(dev.badge)}</text>
      <rect x="${ox + 16}" y="58" width="${ow - 32}" height="122" rx="7" fill="#1e293b" stroke="#94a3b8" stroke-width="2" />
      <rect x="${ox + 26}" y="68" width="${ow - 52}" height="102" rx="3" fill="#0b1120" stroke="#334155" stroke-width="1" />
      <text x="${ox + ow / 2}" y="122" text-anchor="middle" fill="${dev.accent}" font-size="11" font-weight="800">${esc(dev.name)}</text>
      <polygon points="${ox + 8},184 ${ox + ow - 8},184 ${ox + ow},228 ${ox},228" fill="#334155" stroke="#94a3b8" stroke-width="1.8" />
      <rect x="${ox + 28}" y="191" width="${ow - 56}" height="18" rx="2" fill="#0f172a" />
      <rect x="${ox + ow / 2 - 22}" y="213" width="44" height="10" rx="2" fill="#1e293b" stroke="#64748b" stroke-width="0.8" />
      ${dev.hasPinhole ? `<circle cx="${ox + ow - 44}" cy="248" r="4.5" fill="#0f172a" stroke="#22c55e" stroke-width="1.5" /><text x="${ox + ow / 2}" y="264" text-anchor="middle" class="bp-micro">Bottom Pinhole Reset (4s)</text>` : `<text x="${ox + ow / 2}" y="260" text-anchor="middle" class="bp-micro">${esc(dev.dim)}</text>`}`;

    const intl = (ox, ow) => `
      <text x="${ox + ow / 2}" y="22" text-anchor="middle" class="bp-view-lbl">${isTech ? "INTERNAL PCB / COOLING (TECH)" : "INTERNAL LAYOUT (DO NOT OPEN)"}</text>
      <rect x="${ox}" y="58" width="${ow}" height="184" rx="10" fill="#1b2430" stroke="#94a3b8" stroke-width="2" />
      <!-- Dual Cooling Fans + Copper Heatpipes -->
      <circle cx="${ox + 58}" cy="104" r="24" fill="#0f172a" stroke="#64748b" stroke-width="1.6" />
      <circle cx="${ox + ow - 58}" cy="104" r="24" fill="#0f172a" stroke="#64748b" stroke-width="1.6" />
      <path d="M${ox + 58} 82 L${ox + ow - 58} 82 M${ox + 58} 104 L${ox + ow - 58} 104" stroke="#b45309" stroke-width="6" stroke-linecap="round" />
      <rect x="${ox + ow / 2 - 24}" y="90" width="48" height="28" rx="3" fill="#0f766e" stroke="#2dd4bf" stroke-width="1" />
      <!-- Motherboard, RAM, NVMe, Wi-Fi -->
      <rect x="${ox + 26}" y="132" width="54" height="32" rx="2" fill="#0f3a52" stroke="#38bdf8" stroke-width="0.9" />
      <rect x="${ox + ow - 80}" y="132" width="54" height="32" rx="2" fill="#065f46" stroke="#34d399" stroke-width="0.9" />
      <!-- Battery Pack -->
      <rect x="${ox + 30}" y="176" width="${ow - 60}" height="52" rx="5" fill="#111827" stroke="#f59e0b" stroke-width="1.4" />
      <text x="${ox + ow / 2}" y="205" text-anchor="middle" fill="#fbbf24" font-size="8" font-weight="800">${isTech ? "Li-Po BMS · BATT_DET · 15.4V" : "SEALED BATTERY PACK"}</text>
      ${drawCallout(ox + ow / 2 - 58, 254, 116, isTech ? (dev.wifiUnderSsd ? "M.2 Key-E (Under NVMe!)" : "NVMe / SO-DIMM / EC") : "Wi-Fi & Storage Area", ox + ow - 52, 148)}
      ${drawCallout(ox + ow / 2 - 64, 34, 128, isTech ? "Dual Heatpipes + VRM" : "Cooling Fans & Heatsink", ox + ow / 2, 82)}`;

    if (mode === "external") return `<svg class="bp-svg" viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg">${ext(170, 300)}</svg>`;
    if (mode === "internal") return `<svg class="bp-svg" viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg">${intl(160, 320)}</svg>`;
    return `<svg class="bp-svg" viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg">${ext(26, 260)}${intl(322, 292)}</svg>`;
  }

  // Render realistic Dual External + Internal Tablet SVG (Galaxy Tab S9 / iPad Air M3)
  function renderTabletDualSvg(dev, opts = {}) {
    const mode = opts.view || "both";
    const isTech = (opts.audience || "user") === "technician";
    const isTabS = dev.id === "galaxy_tab_s9";
    const ext = (ox, ow) => `
      <text x="${ox + ow / 2}" y="26" text-anchor="middle" class="bp-view-lbl">EXTERNAL · ${esc(dev.badge)}</text>
      <rect x="${ox + 18}" y="48" width="${ow - 36}" height="196" rx="14" fill="#1e293b" stroke="#94a3b8" stroke-width="2.2" />
      <rect x="${ox + 30}" y="60" width="${ow - 60}" height="172" rx="8" fill="#0b1120" stroke="#334155" stroke-width="1" />
      <circle cx="${ox + ow / 2}" cy="54" r="2.2" fill="#475569" />
      ${isTabS ? `<rect x="${ox + ow - 14}" y="96" width="5" height="72" rx="2" fill="#475569" /><text x="${ox + ow / 2}" y="136" text-anchor="middle" fill="${dev.accent}" font-size="11" font-weight="800">${esc(dev.name)}</text><text x="${ox + ow / 2}" y="152" text-anchor="middle" fill="#94a3b8" font-size="7.5">11" 120 Hz · S Pen · IP68</text>` : `<text x="${ox + ow / 2}" y="136" text-anchor="middle" fill="${dev.accent}" font-size="11" font-weight="800">${esc(dev.name)}</text><text x="${ox + ow / 2}" y="152" text-anchor="middle" fill="#94a3b8" font-size="7.5">11" Liquid Retina · Touch ID</text>`}
      <text x="${ox + ow / 2}" y="266" text-anchor="middle" class="bp-micro">${esc(dev.dim)}</text>`;

    const intl = (ox, ow) => `
      <text x="${ox + ow / 2}" y="24" text-anchor="middle" class="bp-view-lbl">${isTech ? "INTERNAL TEARDOWN (TECH)" : "INTERNAL LAYOUT (DO NOT OPEN)"}</text>
      <rect x="${ox + 16}" y="48" width="${ow - 32}" height="196" rx="14" fill="#1b2430" stroke="#94a3b8" stroke-width="2" />
      <!-- Dual-Cell Large Tablet Li-Po Battery -->
      <rect x="${ox + 28}" y="64" width="${Math.round((ow - 96) * 0.56)}" height="162" rx="6" fill="#d4d8de" stroke="#64748b" stroke-width="1" />
      <rect x="${ox + 34 + Math.round((ow - 96) * 0.56)}" y="64" width="${Math.round((ow - 96) * 0.44)}" height="162" rx="6" fill="#d4d8de" stroke="#64748b" stroke-width="1" />
      <text x="${ox + 28 + Math.round((ow - 96) * 0.5)}" y="142" text-anchor="middle" fill="#1e293b" font-size="9" font-weight="800">${esc(dev.batt || "Li-Po Pack")}</text>
      <text x="${ox + 28 + Math.round((ow - 96) * 0.5)}" y="156" text-anchor="middle" fill="#475569" font-size="7" font-weight="700">${isTech ? "DUAL-CELL Li-Po · BMS" : "LARGE SEALED BATTERY"}</text>
      <!-- Side Logic Board -->
      <rect x="${ox + ow - 60}" y="62" width="32" height="166" rx="4" fill="#0f3a52" stroke="#38bdf8" stroke-width="1" />
      <rect x="${ox + ow - 55}" y="86" width="22" height="34" rx="2" fill="#cbd5e1" stroke="#64748b" stroke-width="0.7" />
      <text x="${ox + ow - 44}" y="160" text-anchor="middle" fill="#e2e8f0" font-size="5.5" font-weight="700" transform="rotate(90 ${ox + ow - 44} 160)">${isTech ? esc(dev.chip || "MAINBOARD") : "CHIP"}</text>
      <!-- USB-C port bottom -->
      <rect x="${ox + ow / 2 - 14}" y="236" width="28" height="8" rx="2" fill="#e2e8f0" stroke="#475569" stroke-width="0.9" />
      ${drawCallout(ox + ow / 2 - 60, 256, 120, isTech ? "USB-C PD / Charge Flex" : "Charging Port", ox + ow / 2, 238)}
      ${drawCallout(ox + ow - 118, 28, 108, isTech ? "Mainboard + EMI Shield" : "Main Chip Board", ox + ow - 44, 72)}`;

    if (mode === "external") return `<svg class="bp-svg" viewBox="0 0 640 296" xmlns="http://www.w3.org/2000/svg">${ext(170, 300)}</svg>`;
    if (mode === "internal") return `<svg class="bp-svg" viewBox="0 0 640 296" xmlns="http://www.w3.org/2000/svg">${intl(160, 320)}</svg>`;
    return `<svg class="bp-svg" viewBox="0 0 640 296" xmlns="http://www.w3.org/2000/svg">${ext(22, 272)}${intl(316, 300)}</svg>`;
  }

  // Render true-scale multi-phone height comparison strip!
  const COMPARE_SET = [
    "samsung_s24_ultra", "samsung_s24", "samsung_a55", "samsung_m35",
    "iphone_16_pro_max", "iphone_16", "oppo_find_x10", "xiaomi_14_ultra",
    "huawei_pura_70", "honor_magic_6", "vivo_x200_pro", "oneplus_12",
    "pixel_9_pro", "nothing_phone_2", "redmagic_9_pro",
  ];

  function renderGalleryHtml(opts = {}) {
    const audience = opts.audience || "user";
    const view = opts.view || "both";
    const selectedId = opts.selectedId || "samsung_s24_ultra";
    const model = PHONE_MODELS.find((m) => m.id === selectedId) || PHONE_MODELS[0];

    const lineup = COMPARE_SET.map((id) => PHONE_MODELS.find((m) => m.id === id)).filter(Boolean);
    const scale = 0.72; // Compact true-scale lineup comparison!
    const lineupHtml = lineup.map((m) => {
      const w = Math.round(m.w * scale);
      const h = Math.round(m.h * scale);
      const activeCls = m.id === model.id ? " active" : "";
      return `
        <button type="button" class="bp-lineup-item${activeCls}" data-model-id="${m.id}" title="${esc(m.brand)} ${esc(m.name)} (${m.h}×${m.w}×${m.t} mm)">
          <svg width="${w + 6}" height="${Math.round(166 * scale) + 6}" viewBox="0 0 ${w + 6} ${Math.round(166 * scale) + 6}">
            <rect x="3" y="${Math.round(166 * scale) + 3 - h}" width="${w}" height="${h}" rx="${Math.max(2, Math.round(m.r * 0.5))}" fill="${m.finish}" stroke="${m.id === model.id ? "#3b82f6" : m.frame}" stroke-width="${m.id === model.id ? 2.4 : 1.2}" />
            <g transform="translate(3, ${Math.round(166 * scale) + 3 - h}) scale(${scale / 1.42})">${renderPhoneCamera(m, 0, 0, Math.round(m.w * 1.42), Math.round(m.h * 1.42))}</g>
          </svg>
          <span class="bp-lineup-name">${esc(m.name)}</span>
          <span class="bp-lineup-dim">${m.h} mm</span>
        </button>`;
    }).join("");

    return `
      <div class="bp-gallery-wrap">
        <div class="bp-gallery-head">
          <div>
            <strong>True-Scale Device Blueprint Gallery</strong>
            <span class="bp-gallery-sub">Click any phone to compare exact height, camera design &amp; internal teardown (${audience === "technician" ? "Technician Labels" : "Layman Labels"})</span>
          </div>
          <div class="bp-view-tabs" data-gallery-view="1">
            <button type="button" class="bp-vt${view === "both" ? " active" : ""}" data-view="both">Side-by-Side</button>
            <button type="button" class="bp-vt${view === "external" ? " active" : ""}" data-view="external">External</button>
            <button type="button" class="bp-vt${view === "internal" ? " active" : ""}" data-view="internal">Internal</button>
          </div>
        </div>
        <div class="bp-lineup-strip">${lineupHtml}</div>
        <div class="bp-card bp-gallery-detail">
          <div class="bp-head">
            <div class="bp-head-left">
              <span class="bp-fig">${esc(model.sku)}</span>
              <span class="bp-title">${esc(model.name.toLowerCase().startsWith(model.brand.toLowerCase()) ? model.name : model.brand + " " + model.name)} &middot; ${model.h}×${model.w}×${model.t} mm (${model.batt})</span>
            </div>
            <span class="bp-sev ${audience === "technician" ? "caution" : "ok"}">${audience === "technician" ? "TECH SCHEMATIC" : "LAYMAN VIEW"}</span>
          </div>
          <div class="bp-canvas">${renderPhoneBlueprintSvg(model, { view, audience })}</div>
          <div class="bp-disclaimer">&#9432; Illustrative functional schematic based on published specs — not a manufacturer CAD drawing. Always verify exact regional SKU &amp; OEM part label (<code>Settings &rarr; About</code> / service manual) before ordering spare parts.</div>
        </div>
      </div>`;
  }

  // Main helper: if user types a specific phone/tablet/laptop model in Chat, render its Dual External/Internal blueprint card!
  function renderModelBlueprintCard(deviceText, opts = {}) {
    const dev = resolveDevice(deviceText);
    const audience = opts.audience || "user";
    const view = opts.view || (audience === "technician" ? "internal" : "both");
    const txt = String(deviceText || "");
    const isPhone = !dev && /iphone|samsung|galaxy|s24|s23|s25|a55|a35|m35|m15|oppo|find\s*x|reno|xiaomi|redmi|poco|huawei|pura|mate|honor|vivo|iqoo|oneplus|pixel|nothing|redmagic|fairphone|blackberry|blueberry|realme|motorola|\bmoto\b|sony|xperia|nokia|tecno|infinix|phone|smartphone|mobile/i.test(txt);
    if (!isPhone && (!dev || (dev.kind !== "laptop" && dev.kind !== "tablet"))) return "";

    if (isPhone) {
      const m = resolvePhone(txt);
      const dispName = m.isRepresentative
        ? `Illustrative Smartphone Layout (verify exact model)`
        : `${m.name.toLowerCase().startsWith(m.brand.toLowerCase()) ? m.name : m.brand + " " + m.name} (${m.h}×${m.w}×${m.t} mm)`;
      const discText = m.isRepresentative
        ? `&#9432; Representative silhouette — your exact model isn't in our measured silhouette catalog yet. Always verify exact model/SKU &amp; printed battery code in <code>Settings &rarr; About</code> before ordering parts.`
        : `&#9432; Representative ${esc(m.name)} layout — verify exact regional SKU &amp; OEM part label before ordering replacements.`;
      return `
        <figure class="bp-card bp-model-card" data-bp-kind="phone" data-model-id="${esc(m.id)}" data-bp-view="${esc(view)}">
          <div class="bp-head">
            <div class="bp-head-left">
              <span class="bp-fig">${esc(m.sku)}</span>
              <span class="bp-title">${esc(dispName)}</span>
            </div>
            <div class="bp-view-tabs">
              <button type="button" class="bp-vt${view === "both" ? " active" : ""}" data-view="both">Both</button>
              <button type="button" class="bp-vt${view === "external" ? " active" : ""}" data-view="external">External</button>
              <button type="button" class="bp-vt${view === "internal" ? " active" : ""}" data-view="internal">Internal</button>
            </div>
          </div>
          <div class="bp-canvas">${renderPhoneBlueprintSvg(m, { view, audience })}</div>
          <div class="bp-disclaimer">${discText}</div>
        </figure>`;
    }

    if (dev.kind === "tablet") {
      return `
        <figure class="bp-card bp-model-card" data-bp-kind="tablet" data-model-id="${esc(dev.id)}" data-bp-view="${esc(view)}">
          <div class="bp-head">
            <div class="bp-head-left">
              <span class="bp-fig">${esc(dev.sku || dev.badge)}</span>
              <span class="bp-title">${esc(dev.name)} (${esc(dev.dim)})</span>
            </div>
            <div class="bp-view-tabs">
              <button type="button" class="bp-vt${view === "both" ? " active" : ""}" data-view="both">Both</button>
              <button type="button" class="bp-vt${view === "external" ? " active" : ""}" data-view="external">External</button>
              <button type="button" class="bp-vt${view === "internal" ? " active" : ""}" data-view="internal">Internal</button>
            </div>
          </div>
          <div class="bp-canvas">${renderTabletDualSvg(dev, { view, audience })}</div>
          <div class="bp-disclaimer">&#9432; Representative ${esc(dev.name)} tablet layout — verify exact Wi-Fi/5G SKU &amp; printed battery code before ordering replacements.</div>
        </figure>`;
    }

    return `
      <figure class="bp-card bp-model-card" data-bp-kind="laptop" data-model-id="${esc(dev.id)}" data-bp-view="${esc(view)}">
        <div class="bp-head">
          <div class="bp-head-left">
            <span class="bp-fig">${esc(dev.badge)}</span>
            <span class="bp-title">${esc(dev.name)} (${esc(dev.dim)})</span>
          </div>
          <div class="bp-view-tabs">
            <button type="button" class="bp-vt${view === "both" ? " active" : ""}" data-view="both">Both</button>
            <button type="button" class="bp-vt${view === "external" ? " active" : ""}" data-view="external">External</button>
            <button type="button" class="bp-vt${view === "internal" ? " active" : ""}" data-view="internal">Internal</button>
          </div>
        </div>
        <div class="bp-canvas">${renderLaptopDualSvg(dev, { view, audience })}</div>
        <div class="bp-disclaimer">&#9432; Representative ${esc(dev.name)} layout — exact battery/board/pinout varies by year &amp; sub-model. Check bottom sticker SKU before ordering parts.</div>
      </figure>`;
  }

  function wireModelCardTabs(rootEl, getAudience) {
    if (!rootEl) return;
    rootEl.querySelectorAll(".bp-model-card .bp-vt").forEach((btn) => {
      btn.addEventListener("click", () => {
        const card = btn.closest(".bp-model-card");
        if (!card) return;
        const view = btn.dataset.view;
        card.dataset.bpView = view;
        card.querySelectorAll(".bp-vt").forEach((b) => b.classList.toggle("active", b.dataset.view === view));
        const aud = typeof getAudience === "function" ? getAudience() : "user";
        const kind = card.dataset.bpKind;
        const id = card.dataset.modelId;
        const canvas = card.querySelector(".bp-canvas");
        if (!canvas) return;
        if (kind === "phone") {
          const m = PHONE_MODELS.find((x) => x.id === id) || PHONE_MODELS[PHONE_MODELS.length - 1];
          canvas.innerHTML = renderPhoneBlueprintSvg(m, { view, audience: aud });
        } else if (kind === "tablet") {
          const d = DEVICE_MODELS.find((x) => x.id === id) || DEVICE_MODELS[0];
          canvas.innerHTML = renderTabletDualSvg(d, { view, audience: aud });
        } else {
          const d = DEVICE_MODELS.find((x) => x.id === id) || DEVICE_MODELS[0];
          canvas.innerHTML = renderLaptopDualSvg(d, { view, audience: aud });
        }
      });
    });
  }

  window.CeleronovaBlueprints = {
    PHONE_MODELS,
    DEVICE_MODELS,
    resolvePhone,
    resolveDevice,
    renderPhoneBlueprintSvg,
    renderLaptopDualSvg,
    renderTabletDualSvg,
    renderGalleryHtml,
    renderModelBlueprintCard,
    wireModelCardTabs,
  };
})();
