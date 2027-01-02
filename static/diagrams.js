/*
 * Celeronova Technical Diagram Engine (v7.7)
 * Clean, accurate, CAD / service-manual style orthographic SVG schematics
 * for ALL 80 error tutorials (incl. Gaming & Software) and every supported machine family.
 * Zero AI-generated art, zero external dependencies, instant Light/Dark theme support.
 */
(() => {
  // Base coordinate box for all schematics: 640 x 300
  const VB = "0 0 640 300";

  function esc(s) {
    return String(s ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function pinColor(sev) {
    if (sev === "escalate") return "bp-pin-danger";
    if (sev === "caution") return "bp-pin-warn";
    return "bp-pin-ok";
  }

  function hlClass(activeIds, id, sev) {
    if (!activeIds || !activeIds.includes(id)) return "";
    if (sev === "escalate") return "bp-hl-danger";
    if (sev === "caution") return "bp-hl-warn";
    return "bp-hl-ok";
  }

  function drawPins(pins, sev) {
    const cls = pinColor(sev);
    return (pins || [])
      .map((p, i) => {
        const num = i + 1;
        const tx = p.lx ?? p.x;
        const ty = p.ly ?? p.y;
        const leader =
          tx !== p.x || ty !== p.y
            ? `<line x1="${p.x}" y1="${p.y}" x2="${tx}" y2="${ty}" class="bp-leader ${cls}" />
               <circle cx="${p.x}" cy="${p.y}" r="3.2" class="bp-anchor ${cls}" />`
            : "";
        return `
          <g class="bp-pin-group" data-pin="${num}" tabindex="0" role="button" aria-label="Callout ${num}: ${esc(p.label)}">
            ${leader}
            <circle cx="${tx}" cy="${ty}" r="11" class="bp-pin ${cls}" />
            <text x="${tx}" y="${ty + 4}" text-anchor="middle" class="bp-pin-txt">${num}</text>
          </g>`;
      })
      .join("");
  }

  // ------------------------------------------------------------------
  // 24+ REAL-WORLD DEVICE & ERROR-SCREEN ORTHOGRAPHIC SCHEMATICS (v7.7)
  // ------------------------------------------------------------------
  const TEMPLATES = {
    washer_front: (hl, sev, spec = {}) => {
      const side = spec.filterSide === "right" ? "right" : "left";
      const fx = side === "right" ? 190 : 76; // Bottom drain flap x
      const cxFilter = fx + 18;
      const lineX = side === "right" ? fx + 32 : fx + 32;
      const disp = spec.disp || (hl.includes("child") ? "CL" : "OE");
      const brandLbl = spec.brandLbl || (side === "right" ? "SAMSUNG / BOSCH" : "LG FRONT-LOAD");
      const dialX = side === "right" ? 155 : 155;
      const drawerFill = hlClass(hl, "drawer", sev);
      return `
      <!-- Brand-Accurate Front-Load Washing Machine Cutaway -->
      <text x="155" y="21" text-anchor="middle" class="bp-view-lbl">${esc(brandLbl)} (FRONT)</text>
      <text x="470" y="21" text-anchor="middle" class="bp-view-lbl">SIDE / REAR PLUMBING</text>
      <!-- Cabinet Front -->
      <rect x="65" y="34" width="180" height="228" rx="8" class="bp-body" />
      <line x1="65" y1="74" x2="245" y2="74" class="bp-line" />
      <!-- Control Panel & Detergent Drawer -->
      <rect x="74" y="44" width="46" height="21" rx="3" class="bp-part ${drawerFill}" />
      <line x1="80" y1="54" x2="114" y2="54" class="bp-line-thin" />
      <circle cx="${dialX}" cy="54" r="10" class="bp-part ${hlClass(hl, "panel", sev)}" />
      <circle cx="${dialX}" cy="54" r="3" class="bp-anchor" />
      <!-- Real Digital LED Error Display Window -->
      <rect x="174" y="44" width="62" height="21" rx="3" class="bp-led-bg ${hlClass(hl, "panel", sev)}" />
      <text x="205" y="59" text-anchor="middle" class="bp-led-txt ${sev === "ok" ? "ok" : (sev === "caution" ? "amber" : "")}">${esc(disp)}</text>
      <!-- Drum & Rubber Door Gasket -->
      <circle cx="155" cy="148" r="61" class="bp-part ${hlClass(hl, "gasket", sev)}" />
      <circle cx="155" cy="148" r="49" class="bp-inset ${hlClass(hl, "drum", sev)}" />
      <circle cx="155" cy="148" r="34" class="bp-drum-inner" />
      <!-- Paddles & Water/Foam zone -->
      <path d="M111 160 Q155 182 199 160 A49 49 0 0 1 111 160 Z" class="bp-water ${hlClass(hl, "foam", sev)}" />
      <rect x="204" y="139" width="14" height="18" rx="2" class="bp-part ${hlClass(hl, "latch", sev)}" />
      <!-- Real-side Drain Filter Flap (LG = bottom-LEFT, Samsung/Bosch = bottom-RIGHT!) -->
      <rect x="${fx}" y="218" width="44" height="32" rx="3" class="bp-part ${hlClass(hl, "filter", sev)}" />
      <circle cx="${cxFilter}" cy="234" r="8" class="bp-inset" />
      <line x1="${lineX}" y1="224" x2="${lineX}" y2="244" class="bp-line-thin" />
      <text x="${fx + 22}" y="213" text-anchor="middle" class="bp-brand-tag">${side === "right" ? "FILTER (R)" : "FILTER (L)"}</text>
      <!-- Leveling Feet -->
      <rect x="78" y="262" width="22" height="10" rx="2" class="bp-part ${hlClass(hl, "feet", sev)}" />
      <rect x="210" y="262" width="22" height="10" rx="2" class="bp-part ${hlClass(hl, "feet", sev)}" />
      <!-- Side/Rear Cutaway Cabinet -->
      <rect x="380" y="34" width="160" height="228" rx="6" class="bp-body" />
      <rect x="405" y="88" width="96" height="96" rx="14" class="bp-inset ${hlClass(hl, "drum", sev)}" />
      <rect x="415" y="166" width="56" height="8" rx="3" class="bp-part ${hlClass(hl, "heater", sev)}" />
      <path d="M405 116 L392 116 L392 64 L412 64" class="bp-pipe ${hlClass(hl, "sensor", sev)}" />
      <rect x="412" y="56" width="20" height="16" rx="2" class="bp-part ${hlClass(hl, "sensor", sev)}" />
      <rect x="478" y="118" width="28" height="36" rx="4" class="bp-part ${hlClass(hl, "motor", sev)}" />
      <rect x="520" y="60" width="20" height="24" rx="2" class="bp-part ${hlClass(hl, "inlet", sev)}" />
      <path d="M540 72 L588 72 L588 50" class="bp-pipe ${hlClass(hl, "inlet", sev)}" />
      <rect x="578" y="38" width="20" height="12" rx="2" class="bp-part ${hlClass(hl, "inlet", sev)}" />
      <text x="588" y="32" text-anchor="middle" class="bp-micro">TAP</text>
      <circle cx="428" cy="230" r="14" class="bp-part ${hlClass(hl, "pump", sev)}" />
      <path d="M442 230 L572 230 L572 138 L595 138" class="bp-pipe ${hlClass(hl, "drainhose", sev)}" />
      <text x="586" y="130" text-anchor="middle" class="bp-micro">STANDPIPE</text>
      <rect x="386" y="250" width="148" height="8" rx="1" class="bp-part ${hlClass(hl, "leak", sev)}" />
      <path d="M540 202 L582 202" class="bp-wire ${hlClass(hl, "power", sev)}" />
      <rect x="582" y="190" width="24" height="24" rx="3" class="bp-part ${hlClass(hl, "power", sev)}" />
      <circle cx="590" cy="202" r="2" class="bp-anchor" />
      <circle cx="598" cy="202" r="2" class="bp-anchor" />
      <text x="594" y="226" text-anchor="middle" class="bp-micro">OUTLET</text>
    `;
    },

    dishwasher: (hl, sev) => `
      <text x="320" y="24" text-anchor="middle" class="bp-view-lbl">DISHWASHER CUTAWAY &amp; AQUASTOP BASE</text>
      <!-- Outer Shell -->
      <rect x="175" y="38" width="230" height="222" rx="8" class="bp-body" />
      <!-- Control Strip -->
      <rect x="183" y="45" width="214" height="18" rx="3" class="bp-part ${hlClass(hl, 'latch', sev)}" />
      <text x="290" y="58" text-anchor="middle" class="bp-micro">DOOR LATCH / CONTROLS</text>
      <!-- Upper & Lower Racks -->
      <rect x="195" y="88" width="190" height="40" rx="3" class="bp-inset" />
      <line x1="210" y1="138" x2="370" y2="138" class="bp-pipe" />
      <rect x="195" y="150" width="190" height="46" rx="3" class="bp-inset" />
      <line x1="210" y1="205" x2="370" y2="205" class="bp-pipe" />
      <!-- Bottom Sump & Mesh Filter -->
      <path d="M250 206 L330 206 L320 232 L260 232 Z" class="bp-part ${hlClass(hl, 'sump', sev)}" />
      <text x="290" y="223" text-anchor="middle" class="bp-micro">FILTER</text>
      <!-- AquaStop Base Tray & Float Switch -->
      <rect x="183" y="238" width="214" height="14" rx="2" class="bp-part ${hlClass(hl, 'base', sev)}" />
      <rect x="336" y="224" width="26" height="20" rx="3" class="bp-part ${hlClass(hl, 'float', sev)}" />
      <text x="290" y="274" text-anchor="middle" class="bp-micro">BASE DRIP PAN &amp; AQUASTOP SENSOR</text>
      <!-- Drain Hose High Loop -->
      <path d="M320 220 L452 220 L452 88 L508 88 L508 118" class="bp-pipe ${hlClass(hl, 'drainhose', sev)}" />
      <text x="480" y="79" text-anchor="middle" class="bp-micro">HIGH LOOP → SINK</text>
      <!-- Power / Inlet -->
      <path d="M175 210 L110 210" class="bp-pipe ${hlClass(hl, 'inlet', sev)}" />
      <rect x="82" y="198" width="28" height="24" rx="3" class="bp-part ${hlClass(hl, 'inlet', sev)}" />
      <text x="96" y="190" text-anchor="middle" class="bp-micro">VALVE</text>
      <path d="M175 245 L110 245" class="bp-wire ${hlClass(hl, 'power', sev)}" />
      <rect x="82" y="233" width="28" height="24" rx="3" class="bp-part ${hlClass(hl, 'power', sev)}" />
      <text x="96" y="271" text-anchor="middle" class="bp-micro">BREAKER</text>
    `,

    ac_split: (hl, sev, spec = {}) => `
      <text x="155" y="24" text-anchor="middle" class="bp-view-lbl">INDOOR SPLIT UNIT (LED + COIL)</text>
      <text x="495" y="24" text-anchor="middle" class="bp-view-lbl">OUTDOOR UNIT (CONDENSER)</text>
      <!-- Indoor Split Unit -->
      <rect x="42" y="54" width="230" height="84" rx="12" class="bp-body" />
      <rect x="54" y="64" width="144" height="30" rx="3" class="bp-inset ${hlClass(hl, 'filter', sev)}" />
      <line x1="60" y1="74" x2="192" y2="74" class="bp-line-thin" />
      <line x1="60" y1="84" x2="192" y2="84" class="bp-line-thin" />
      <text x="126" y="109" text-anchor="middle" class="bp-micro">DUST FILTER &amp; COIL</text>
      <!-- Real Hidden LED Display Window (CH05 / E5 / U4) -->
      <rect x="206" y="66" width="56" height="26" rx="4" class="bp-led-bg ${hlClass(hl, 'in_pcb', sev)}" />
      <text x="234" y="83" text-anchor="middle" class="bp-led-txt cyan">${esc(spec.disp || "CH05")}</text>
      <circle cx="252" cy="112" r="3.5" fill="#22c55e" />
      <text x="228" y="115" text-anchor="middle" class="bp-brand-tag">BLINK</text>
      <!-- Air Swing Louver -->
      <line x1="56" y1="128" x2="258" y2="128" class="bp-line" />
      <!-- Wall Divider -->
      <line x1="322" y1="36" x2="322" y2="262" stroke-dasharray="6 4" class="bp-wall" />
      <text x="322" y="276" text-anchor="middle" class="bp-micro">WALL</text>
      <!-- Copper Refrigerant + Communication Cable -->
      <path d="M272 86 L390 86 L390 120 L404 120" class="bp-pipe" />
      <path d="M272 104 L374 104 L374 148 L404 148" class="bp-wire ${hlClass(hl, 'comm', sev)}" />
      <text x="322" y="170" text-anchor="middle" class="bp-micro">3-CORE COMM WIRE</text>
      <!-- Outdoor Unit -->
      <rect x="404" y="88" width="188" height="148" rx="8" class="bp-body" />
      <circle cx="468" cy="162" r="50" class="bp-inset" />
      <circle cx="468" cy="162" r="12" class="bp-part" />
      <path d="M468 150 L452 118 A48 48 0 0 1 486 118 Z M480 162 L512 146 A48 48 0 0 1 512 178 Z M468 174 L484 206 A48 48 0 0 1 450 206 Z" class="bp-fan-blade" />
      <rect x="530" y="102" width="50" height="58" rx="4" class="bp-part ${hlClass(hl, 'out_pcb', sev)}" />
      <text x="555" y="135" text-anchor="middle" class="bp-micro">OUT PCB</text>
      <rect x="530" y="172" width="50" height="50" rx="6" class="bp-part ${hlClass(hl, 'comp', sev)}" />
      <text x="555" y="201" text-anchor="middle" class="bp-micro">COMP</text>
      <!-- Isolator / Breaker -->
      <rect x="86" y="188" width="84" height="50" rx="6" class="bp-part ${hlClass(hl, 'breaker', sev)}" />
      <rect x="112" y="200" width="32" height="16" rx="2" class="bp-inset" />
      <text x="128" y="230" text-anchor="middle" class="bp-micro">MCB / ISOLATOR</text>
      <path d="M128 188 L128 138" class="bp-wire ${hlClass(hl, 'breaker', sev)}" />
    `,

    fridge: (hl, sev, spec = {}) => `
      <text x="320" y="24" text-anchor="middle" class="bp-view-lbl">REFRIGERATOR DISPLAY &amp; EVAPORATOR CUTAWAY</text>
      <!-- Front Door LED Display Badge -->
      <rect x="88" y="64" width="76" height="44" rx="6" class="bp-led-bg" />
      <text x="126" y="84" text-anchor="middle" class="bp-led-txt">${esc(spec.disp || "Er FF")}</text>
      <text x="126" y="99" text-anchor="middle" class="bp-ui-dim">DOOR LED</text>
      <line x1="164" y1="86" x2="195" y2="86" class="bp-line-thin" stroke-dasharray="3 2" />
      <!-- Cabinet -->
      <rect x="195" y="38" width="190" height="226" rx="10" class="bp-body" />
      <!-- Freezer Compartment -->
      <rect x="205" y="48" width="170" height="82" rx="4" class="bp-inset" />
      <line x1="195" y1="138" x2="385" y2="138" class="bp-line" />
      <!-- Evaporator Coils & Frost Blockage -->
      <path d="M225 62 L355 62 M225 74 L355 74 M225 86 L355 86 M225 98 L355 98" class="bp-pipe ${hlClass(hl, 'frost', sev)}" />
      <text x="290" y="118" text-anchor="middle" class="bp-micro">EVAPORATOR COILS / FROST</text>
      <!-- Evaporator Fan -->
      <circle cx="348" cy="78" r="18" class="bp-part ${hlClass(hl, 'fan', sev)}" />
      <text x="348" y="82" text-anchor="middle" class="bp-micro">FAN</text>
      <!-- Air Damper Duct -->
      <rect x="282" y="128" width="22" height="34" rx="2" class="bp-part ${hlClass(hl, 'damper', sev)}" />
      <text x="242" y="158" text-anchor="middle" class="bp-micro">AIR VENT</text>
      <!-- Fridge Shelves -->
      <rect x="205" y="148" width="170" height="104" rx="4" class="bp-inset" />
      <line x1="215" y1="184" x2="365" y2="184" class="bp-line-thin" />
      <line x1="215" y1="218" x2="365" y2="218" class="bp-line-thin" />
      <!-- Rear Compressor & Drain -->
      <rect x="415" y="206" width="60" height="46" rx="8" class="bp-part ${hlClass(hl, 'comp', sev)}" />
      <text x="445" y="233" text-anchor="middle" class="bp-micro">COMP</text>
      <path d="M385 228 L415 228" class="bp-pipe" />
      <!-- Door Gasket Note -->
      <rect x="187" y="48" width="8" height="206" rx="2" class="bp-part ${hlClass(hl, 'seal', sev)}" />
      <text x="140" y="152" text-anchor="middle" class="bp-micro">DOOR SEAL</text>
      <line x1="168" y1="149" x2="186" y2="149" class="bp-line-thin" />
    `,

    laptop_internal: (hl, sev) => `
      <text x="320" y="24" text-anchor="middle" class="bp-view-lbl">LAPTOP HARDWARE &amp; CHASSIS SCHEMATIC (INTERNAL / PORTS)</text>
      <!-- Display Lid + Hinges -->
      <rect x="170" y="36" width="300" height="90" rx="6" class="bp-body ${hlClass(hl, 'lid', sev)}" />
      <rect x="182" y="46" width="276" height="70" rx="3" class="bp-inset ${hlClass(hl, 'screen', sev)}" />
      <text x="320" y="84" text-anchor="middle" class="bp-micro">LCD / OLED PANEL + eDP RIBBON</text>
      <!-- Left & Right Hinge Brackets -->
      <rect x="192" y="122" width="34" height="14" rx="2" class="bp-part ${hlClass(hl, 'hinge', sev)}" />
      <rect x="414" y="122" width="34" height="14" rx="2" class="bp-part ${hlClass(hl, 'hinge', sev)}" />
      <!-- Lower Chassis Cutaway -->
      <rect x="150" y="136" width="340" height="128" rx="8" class="bp-body" />
      <!-- Cooling Fans & Heatsink -->
      <circle cx="206" cy="170" r="22" class="bp-part ${hlClass(hl, 'fan', sev)}" />
      <circle cx="434" cy="170" r="22" class="bp-part ${hlClass(hl, 'fan', sev)}" />
      <text x="206" y="174" text-anchor="middle" class="bp-micro">FAN</text>
      <text x="434" y="174" text-anchor="middle" class="bp-micro">FAN</text>
      <!-- CPU + dGPU + Heatpipe + MUX -->
      <rect x="260" y="156" width="44" height="32" rx="3" class="bp-part ${hlClass(hl, 'cpu', sev)}" />
      <text x="282" y="176" text-anchor="middle" class="bp-micro">CPU</text>
      <rect x="336" y="156" width="44" height="32" rx="3" class="bp-part ${hlClass(hl, 'gpu', sev)}" />
      <text x="358" y="176" text-anchor="middle" class="bp-micro">dGPU</text>
      <line x1="228" y1="168" x2="260" y2="168" class="bp-pipe" />
      <line x1="304" y1="168" x2="336" y2="168" class="bp-pipe ${hlClass(hl, 'mux', sev)}" />
      <line x1="380" y1="168" x2="412" y2="168" class="bp-pipe" />
      <!-- M.2 Wi-Fi Card -->
      <rect x="180" y="200" width="44" height="24" rx="2" class="bp-part ${hlClass(hl, 'wifi', sev)}" />
      <text x="202" y="216" text-anchor="middle" class="bp-micro">Wi-Fi</text>
      <!-- M.2 NVMe SSD -->
      <rect x="414" y="200" width="52" height="24" rx="2" class="bp-part ${hlClass(hl, 'ssd', sev)}" />
      <text x="440" y="216" text-anchor="middle" class="bp-micro">NVMe</text>
      <!-- Battery Pack -->
      <rect x="238" y="210" width="164" height="44" rx="4" class="bp-part ${hlClass(hl, 'battery', sev)}" />
      <text x="320" y="236" text-anchor="middle" class="bp-micro">LITHIUM-ION BATTERY PACK (DO NOT PRY)</text>
      <!-- Left Side Ports: USB-C PD + AC Jack -->
      <rect x="136" y="156" width="14" height="22" rx="2" class="bp-part ${hlClass(hl, 'usbc', sev)}" />
      <rect x="136" y="190" width="14" height="22" rx="2" class="bp-part ${hlClass(hl, 'charger', sev)}" />
      <path d="M136 201 L76 201" class="bp-wire ${hlClass(hl, 'charger', sev)}" />
      <rect x="34" y="186" width="44" height="30" rx="4" class="bp-part ${hlClass(hl, 'charger', sev)}" />
      <text x="56" y="205" text-anchor="middle" class="bp-micro">AC BRICK</text>
      <!-- Right Side Power Button / EC -->
      <rect x="490" y="158" width="16" height="24" rx="2" class="bp-part ${hlClass(hl, 'powerbtn', sev)}" />
      <text x="556" y="174" text-anchor="middle" class="bp-micro">POWER / EC RESET</text>
      <line x1="506" y1="170" x2="516" y2="170" class="bp-line-thin" />
      <!-- External HDMI Out -->
      <rect x="490" y="196" width="16" height="20" rx="2" class="bp-part ${hlClass(hl, 'hdmi', sev)}" />
      <text x="556" y="210" text-anchor="middle" class="bp-micro">HDMI OUT (TEST)</text>
      <line x1="506" y1="206" x2="516" y2="206" class="bp-line-thin" />
    `,

    laptop_software_gpu: (hl, sev) => `
      <text x="320" y="24" text-anchor="middle" class="bp-view-lbl">PC / OS SIGNAL &amp; DRIVER ARCHITECTURE</text>
      <!-- Row 1: User App -> OS Kernel -> Driver -> Hardware -> Display -->
      <rect x="28" y="88" width="102" height="72" rx="8" class="bp-part ${hlClass(hl, 'app', sev)}" />
      <text x="79" y="119" text-anchor="middle" class="bp-block-t">APPS / GAMES</text>
      <text x="79" y="137" text-anchor="middle" class="bp-micro">DirectX / Browser</text>

      <line x1="130" y1="124" x2="152" y2="124" class="bp-arrow" />
      <polygon points="152,119 160,124 152,129" class="bp-arrow-head" />

      <rect x="160" y="88" width="106" height="72" rx="8" class="bp-part ${hlClass(hl, 'os', sev)}" />
      <text x="213" y="119" text-anchor="middle" class="bp-block-t">OS KERNEL</text>
      <text x="213" y="137" text-anchor="middle" class="bp-micro">Windows / macOS</text>

      <line x1="266" y1="124" x2="288" y2="124" class="bp-arrow" />
      <polygon points="288,119 296,124 288,129" class="bp-arrow-head" />

      <rect x="296" y="88" width="110" height="72" rx="8" class="bp-part ${hlClass(hl, 'driver', sev)}" />
      <text x="351" y="119" text-anchor="middle" class="bp-block-t">DRIVER LAYER</text>
      <text x="351" y="137" text-anchor="middle" class="bp-micro">GPU / Audio / Net</text>

      <line x1="406" y1="124" x2="428" y2="124" class="bp-arrow" />
      <polygon points="428,119 436,124 428,129" class="bp-arrow-head" />

      <rect x="436" y="88" width="102" height="72" rx="8" class="bp-part ${hlClass(hl, 'hw', sev)}" />
      <text x="487" y="119" text-anchor="middle" class="bp-block-t">HARDWARE</text>
      <text x="487" y="137" text-anchor="middle" class="bp-micro">GPU / RAM / SSD</text>

      <line x1="538" y1="124" x2="554" y2="124" class="bp-arrow" />
      <polygon points="554,119 562,124 554,129" class="bp-arrow-head" />

      <rect x="562" y="88" width="54" height="72" rx="8" class="bp-part ${hlClass(hl, 'out', sev)}" />
      <text x="589" y="120" text-anchor="middle" class="bp-block-t">IO</text>
      <text x="589" y="137" text-anchor="middle" class="bp-micro">Out</text>

      <!-- Bottom Safe Recovery Strip -->
      <rect x="54" y="198" width="160" height="50" rx="7" class="bp-inset ${hlClass(hl, 'update', sev)}" />
      <text x="134" y="219" text-anchor="middle" class="bp-block-t">SAFE MODE / SFC</text>
      <text x="134" y="236" text-anchor="middle" class="bp-micro">sfc /scannow · Roll back</text>

      <rect x="240" y="198" width="160" height="50" rx="7" class="bp-inset ${hlClass(hl, 'reset', sev)}" />
      <text x="320" y="219" text-anchor="middle" class="bp-block-t">GPU / NET RESET</text>
      <text x="320" y="236" text-anchor="middle" class="bp-micro">Win+Ctrl+Shift+B · DNS</text>

      <rect x="426" y="198" width="160" height="50" rx="7" class="bp-inset ${hlClass(hl, 'temp', sev)}" />
      <text x="506" y="219" text-anchor="middle" class="bp-block-t">THERMAL / POWER</text>
      <text x="506" y="236" text-anchor="middle" class="bp-micro">Check temps &amp; vents</text>

      <line x1="213" y1="160" x2="134" y2="198" class="bp-line-thin" stroke-dasharray="4 3" />
      <line x1="351" y1="160" x2="320" y2="198" class="bp-line-thin" stroke-dasharray="4 3" />
      <line x1="487" y1="160" x2="506" y2="198" class="bp-line-thin" stroke-dasharray="4 3" />
    `,

    smartphone_external: (hl, sev) => `
      <text x="155" y="24" text-anchor="middle" class="bp-view-lbl">FRONT VIEW (DISPLAY)</text>
      <text x="325" y="24" text-anchor="middle" class="bp-view-lbl">SIDE PROFILE</text>
      <text x="495" y="24" text-anchor="middle" class="bp-view-lbl">BOTTOM EDGE &amp; POWER</text>
      <!-- Front Phone -->
      <rect x="98" y="40" width="114" height="214" rx="18" class="bp-body" />
      <rect x="107" y="54" width="96" height="186" rx="10" class="bp-inset ${hlClass(hl, 'screen', sev)}" />
      <rect x="139" y="45" width="32" height="4" rx="2" class="bp-line" />
      <!-- Vertical OLED Line indicator when highlighted -->
      ${hl.includes('oledline') ? `<line x1="168" y1="54" x2="168" y2="240" class="bp-oled-line" />` : ""}
      <!-- Display Flex Bond at bottom of glass -->
      <rect x="122" y="224" width="66" height="12" rx="2" class="bp-part ${hlClass(hl, 'oledline', sev)}" />
      <!-- Touch Digitizer / Ghost Touch -->
      ${hl.includes('touch') ? `<circle cx="136" cy="112" r="10" class="bp-ghost-tap" /><circle cx="174" cy="156" r="12" class="bp-ghost-tap" />` : ""}
      <!-- Storage blocks if highlighted -->
      ${hl.includes('storage') ? `<rect x="120" y="96" width="70" height="22" rx="3" class="bp-part ${hlClass(hl, 'storage', sev)}" /><text x="155" y="111" text-anchor="middle" class="bp-micro">SYSTEM / OTHER</text><rect x="120" y="126" width="70" height="22" rx="3" class="bp-part ${hlClass(hl, 'storage', sev)}" /><text x="155" y="141" text-anchor="middle" class="bp-micro">APP CACHE</text>` : ""}
      <!-- Side Profile (Buttons + Battery swell check) -->
      <rect x="308" y="40" width="34" height="214" rx="10" class="bp-body ${hlClass(hl, 'battery', sev)}" />
      <rect x="342" y="88" width="5" height="32" rx="2" class="bp-part ${hlClass(hl, 'keys', sev)}" />
      <rect x="342" y="132" width="5" height="20" rx="2" class="bp-part ${hlClass(hl, 'keys', sev)}" />
      <text x="364" y="106" class="bp-micro">VOL</text>
      <text x="364" y="146" class="bp-micro">PWR</text>
      <!-- SIM Tray on Side -->
      <rect x="303" y="168" width="6" height="26" rx="1" class="bp-part ${hlClass(hl, 'sim', sev)}" />
      <text x="274" y="185" text-anchor="middle" class="bp-micro">SIM</text>
      <!-- Bottom Edge Cross Section -->
      <rect x="422" y="64" width="146" height="44" rx="16" class="bp-body" />
      <rect x="476" y="79" width="38" height="14" rx="5" class="bp-part ${hlClass(hl, 'usbc', sev)}" />
      <text x="495" y="126" text-anchor="middle" class="bp-micro">USB-C PORT (LINT / MOISTURE)</text>
      <!-- Certified Charger Brick -->
      <rect x="462" y="178" width="66" height="44" rx="6" class="bp-part ${hlClass(hl, 'charger', sev)}" />
      <text x="495" y="204" text-anchor="middle" class="bp-micro">CHARGER</text>
      <path d="M495 178 L495 93" class="bp-wire ${hlClass(hl, 'charger', sev)}" />
      <text x="495" y="242" text-anchor="middle" class="bp-micro">ORIGINAL / CERTIFIED ADAPTER</text>
    `,

    tv_hdmi: (hl, sev) => `
      <text x="320" y="24" text-anchor="middle" class="bp-view-lbl">HDMI / HDCP HANDSHAKE &amp; NO-SIGNAL PATH</text>
      <!-- Source Box -->
      <rect x="48" y="96" width="128" height="86" rx="8" class="bp-part ${hlClass(hl, 'source', sev)}" />
      <text x="112" y="132" text-anchor="middle" class="bp-block-t">SOURCE DEVICE</text>
      <text x="112" y="150" text-anchor="middle" class="bp-micro">Console / PC / Box</text>
      <!-- Certified HDMI Cable -->
      <path d="M176 139 L302 139" class="bp-pipe ${hlClass(hl, 'cable', sev)}" />
      <rect x="206" y="114" width="68" height="16" rx="3" class="bp-inset" />
      <text x="240" y="126" text-anchor="middle" class="bp-micro">HDMI 2.0/2.1</text>
      <!-- TV Panel & Input Port -->
      <rect x="302" y="54" width="286" height="166" rx="10" class="bp-body" />
      <rect x="316" y="68" width="258" height="138" rx="4" class="bp-inset ${hlClass(hl, 'input', sev)}" />
      <text x="445" y="126" text-anchor="middle" class="bp-block-t">SMART TV / MONITOR</text>
      <text x="445" y="146" text-anchor="middle" class="bp-micro">Match Input Source (HDMI 1 / 2 / 3)</text>
      <rect x="294" y="124" width="18" height="30" rx="2" class="bp-part ${hlClass(hl, 'hdcp', sev)}" />
      <!-- Power Reset Line -->
      <rect x="395" y="220" width="100" height="10" rx="2" class="bp-body" />
      <path d="M350 220 L350 250 L240 250" class="bp-wire ${hlClass(hl, 'power', sev)}" />
      <rect x="190" y="236" width="52" height="28" rx="4" class="bp-part ${hlClass(hl, 'power', sev)}" />
      <text x="216" y="254" text-anchor="middle" class="bp-micro">UNPLUG</text>
    `,

    bluetooth_audio: (hl, sev) => `
      <text x="320" y="24" text-anchor="middle" class="bp-view-lbl">WINDOWS BLUETOOTH AUDIO PROFILE SPLIT (A2DP VS HFP)</text>
      <!-- PC Box -->
      <rect x="44" y="88" width="142" height="124" rx="10" class="bp-part ${hlClass(hl, 'pc', sev)}" />
      <text x="115" y="138" text-anchor="middle" class="bp-block-t">WINDOWS PC</text>
      <text x="115" y="156" text-anchor="middle" class="bp-micro">Sound &amp; App Mic</text>
      <rect x="64" y="170" width="102" height="28" rx="4" class="bp-inset ${hlClass(hl, 'mic', sev)}" />
      <text x="115" y="188" text-anchor="middle" class="bp-micro">BUILT-IN MIC</text>
      <!-- Top Path: A2DP Stereo (GOOD) -->
      <path d="M186 116 L450 116" class="bp-pipe bp-hl-ok-stroke" />
      <rect x="242" y="88" width="152" height="22" rx="4" class="bp-part bp-hl-ok" />
      <text x="318" y="103" text-anchor="middle" class="bp-micro">A2DP STEREO (48 kHz CRISP)</text>
      <!-- Bottom Path: HFP Hands-Free (MUFFLED) -->
      <path d="M186 178 L450 178" stroke-dasharray="6 4" class="bp-pipe ${hlClass(hl, 'hfp', sev)}" />
      <rect x="242" y="186" width="152" height="24" rx="4" class="bp-part ${hlClass(hl, 'hfp', sev)}" />
      <text x="318" y="202" text-anchor="middle" class="bp-micro">HFP MONO (16 kHz MUFFLED)</text>
      <!-- Headphones -->
      <path d="M482 146 A38 38 0 0 1 558 146" fill="none" stroke-width="6" class="bp-arc" />
      <rect x="466" y="140" width="24" height="46" rx="10" class="bp-part ${hlClass(hl, 'buds', sev)}" />
      <rect x="550" y="140" width="24" height="46" rx="10" class="bp-part ${hlClass(hl, 'buds', sev)}" />
      <text x="520" y="216" text-anchor="middle" class="bp-micro">BT HEADPHONES / BUDS</text>
    `,

    gaming_pipeline: (hl, sev) => `
      <text x="320" y="24" text-anchor="middle" class="bp-view-lbl">PC GAMING EXECUTION &amp; GRAPHICS PIPELINE</text>
      <!-- Top Row: Launcher -> Anti-Cheat/DLL -> DX/Shaders -> GPU/VRAM -> Display -->
      <rect x="22" y="76" width="102" height="72" rx="8" class="bp-part ${hlClass(hl, 'launcher', sev)}" />
      <text x="73" y="106" text-anchor="middle" class="bp-block-t">LAUNCHER</text>
      <text x="73" y="124" text-anchor="middle" class="bp-micro">Steam / Epic / Riot</text>

      <line x1="124" y1="112" x2="142" y2="112" class="bp-arrow" />
      <polygon points="142,107 150,112 142,117" class="bp-arrow-head" />

      <rect x="150" y="76" width="108" height="72" rx="8" class="bp-part ${hlClass(hl, 'anticheat', sev)}" />
      <text x="204" y="106" text-anchor="middle" class="bp-block-t">ANTI-CHEAT / DLL</text>
      <text x="204" y="124" text-anchor="middle" class="bp-micro">Vanguard · EAC</text>

      <line x1="258" y1="112" x2="276" y2="112" class="bp-arrow" />
      <polygon points="276,107 284,112 276,117" class="bp-arrow-head" />

      <rect x="284" y="76" width="110" height="72" rx="8" class="bp-part ${hlClass(hl, 'dx', sev)}" />
      <text x="339" y="106" text-anchor="middle" class="bp-block-t">DX11 / DX12</text>
      <text x="339" y="124" text-anchor="middle" class="bp-micro">Shaders / Engine</text>

      <line x1="394" y1="112" x2="412" y2="112" class="bp-arrow" />
      <polygon points="412,107 420,112 412,117" class="bp-arrow-head" />

      <rect x="420" y="76" width="104" height="72" rx="8" class="bp-part ${hlClass(hl, 'gpu', sev)}" />
      <text x="472" y="106" text-anchor="middle" class="bp-block-t">GPU / VRAM</text>
      <text x="472" y="124" text-anchor="middle" class="bp-micro">dGPU High-Perf</text>

      <line x1="524" y1="112" x2="540" y2="112" class="bp-arrow" />
      <polygon points="540,107 548,112 540,117" class="bp-arrow-head" />

      <rect x="548" y="76" width="70" height="72" rx="8" class="bp-part ${hlClass(hl, 'display', sev)}" />
      <text x="583" y="106" text-anchor="middle" class="bp-block-t">FPS</text>
      <text x="583" y="124" text-anchor="middle" class="bp-micro">Monitor</text>

      <!-- Bottom Support Subsystems -->
      <rect x="22" y="192" width="138" height="54" rx="7" class="bp-inset ${hlClass(hl, 'storage', sev)}" />
      <text x="91" y="214" text-anchor="middle" class="bp-block-t">SSD / CONFIG</text>
      <text x="91" y="232" text-anchor="middle" class="bp-micro">Free space · Pagefile</text>

      <rect x="174" y="192" width="138" height="54" rx="7" class="bp-inset ${hlClass(hl, 'network', sev)}" />
      <text x="243" y="214" text-anchor="middle" class="bp-block-t">NETWORK / PING</text>
      <text x="243" y="232" text-anchor="middle" class="bp-micro">LAN · DNS · 5 GHz</text>

      <rect x="326" y="192" width="142" height="54" rx="7" class="bp-inset ${hlClass(hl, 'input', sev)}" />
      <text x="397" y="214" text-anchor="middle" class="bp-block-t">CONTROLLER / INPUT</text>
      <text x="397" y="232" text-anchor="middle" class="bp-micro">USB Data · Steam Input</text>

      <rect x="482" y="192" width="136" height="54" rx="7" class="bp-inset ${hlClass(hl, 'thermal', sev)}" />
      <text x="550" y="214" text-anchor="middle" class="bp-block-t">POWER / THERMAL</text>
      <text x="550" y="232" text-anchor="middle" class="bp-micro">AC Brick · BIOS · Fans</text>

      <line x1="73" y1="148" x2="91" y2="192" class="bp-line-thin" stroke-dasharray="4 3" />
      <line x1="204" y1="148" x2="243" y2="192" class="bp-line-thin" stroke-dasharray="4 3" />
      <line x1="339" y1="148" x2="397" y2="192" class="bp-line-thin" stroke-dasharray="4 3" />
      <line x1="472" y1="148" x2="550" y2="192" class="bp-line-thin" stroke-dasharray="4 3" />
    `,

    software_stack: (hl, sev) => `
      <text x="320" y="24" text-anchor="middle" class="bp-view-lbl">DESKTOP SOFTWARE, OS SERVICES &amp; I/O STACK</text>
      <!-- Top Row -->
      <rect x="28" y="78" width="128" height="72" rx="8" class="bp-part ${hlClass(hl, 'app', sev)}" />
      <text x="92" y="108" text-anchor="middle" class="bp-block-t">USER APP / WEB</text>
      <text x="92" y="126" text-anchor="middle" class="bp-micro">Chrome · Office · Zoom</text>

      <line x1="156" y1="114" x2="176" y2="114" class="bp-arrow" />
      <polygon points="176,109 184,114 176,119" class="bp-arrow-head" />

      <rect x="184" y="78" width="136" height="72" rx="8" class="bp-part ${hlClass(hl, 'service', sev)}" />
      <text x="252" y="108" text-anchor="middle" class="bp-block-t">OS SERVICES</text>
      <text x="252" y="126" text-anchor="middle" class="bp-micro">Audio · Update · Privacy</text>

      <line x1="320" y1="114" x2="340" y2="114" class="bp-arrow" />
      <polygon points="340,109 348,114 340,119" class="bp-arrow-head" />

      <rect x="348" y="78" width="124" height="72" rx="8" class="bp-part ${hlClass(hl, 'runtime', sev)}" />
      <text x="410" y="108" text-anchor="middle" class="bp-block-t">RUNTIME / PORTS</text>
      <text x="410" y="126" text-anchor="middle" class="bp-micro">PIDs · TLS · Tokens</text>

      <line x1="472" y1="114" x2="492" y2="114" class="bp-arrow" />
      <polygon points="492,109 500,114 492,119" class="bp-arrow-head" />

      <rect x="500" y="78" width="112" height="72" rx="8" class="bp-part ${hlClass(hl, 'io', sev)}" />
      <text x="556" y="108" text-anchor="middle" class="bp-block-t">SYSTEM I/O</text>
      <text x="556" y="126" text-anchor="middle" class="bp-micro">Disk · USB · Cam</text>

      <!-- Bottom Recovery Strip -->
      <rect x="38" y="194" width="170" height="52" rx="7" class="bp-inset ${hlClass(hl, 'safemode', sev)}" />
      <text x="123" y="216" text-anchor="middle" class="bp-block-t">SAFE MODE / REPAIR</text>
      <text x="123" y="234" text-anchor="middle" class="bp-micro">/safe · Online Repair</text>

      <rect x="235" y="194" width="170" height="52" rx="7" class="bp-inset ${hlClass(hl, 'repair', sev)}" />
      <text x="320" y="216" text-anchor="middle" class="bp-block-t">DISM / SFC / CACHE</text>
      <text x="320" y="234" text-anchor="middle" class="bp-micro">RestoreHealth · Clock</text>

      <rect x="432" y="194" width="170" height="52" rx="7" class="bp-inset ${hlClass(hl, 'monitor', sev)}" />
      <text x="517" y="216" text-anchor="middle" class="bp-block-t">TASK MGR / PORTS</text>
      <text x="517" y="234" text-anchor="middle" class="bp-micro">netstat · lsof · SMART</text>

      <line x1="92" y1="150" x2="123" y2="194" class="bp-line-thin" stroke-dasharray="4 3" />
      <line x1="252" y1="150" x2="320" y2="194" class="bp-line-thin" stroke-dasharray="4 3" />
      <line x1="410" y1="150" x2="517" y2="194" class="bp-line-thin" stroke-dasharray="4 3" />
    `,

    bsod_screen: (hl, sev, spec = {}) => {
      const stopCode = spec.stopCode || "CRITICAL_PROCESS_DIED";
      return `
      <text x="320" y="21" text-anchor="middle" class="bp-view-lbl">REAL WINDOWS BLUE SCREEN (BSOD) &amp; RECOVERY FLOW</text>
      <!-- Authentic Windows 11/10 Blue Screen Mockup -->
      <rect x="28" y="38" width="380" height="222" rx="10" class="bp-bsod-bg" />
      <text x="58" y="96" fill="#ffffff" font-size="44" font-family="Segoe UI, Arial, sans-serif" font-weight="300">:(</text>
      <text x="58" y="128" fill="#ffffff" font-size="11.5" font-family="Segoe UI, Arial, sans-serif" font-weight="400">Your device ran into a problem and needs</text>
      <text x="58" y="144" fill="#ffffff" font-size="11.5" font-family="Segoe UI, Arial, sans-serif" font-weight="400">to restart. We're collecting error info.</text>
      <text x="58" y="168" fill="#ffffff" font-size="10.5" font-family="Segoe UI, Arial, sans-serif" font-weight="600">20% complete</text>
      <!-- QR Code Mockup -->
      <rect x="58" y="186" width="46" height="46" rx="2" fill="#ffffff" />
      <rect x="63" y="191" width="12" height="12" fill="#0078d4" /><rect x="66" y="194" width="6" height="6" fill="#ffffff" />
      <rect x="87" y="191" width="12" height="12" fill="#0078d4" /><rect x="90" y="194" width="6" height="6" fill="#ffffff" />
      <rect x="63" y="215" width="12" height="12" fill="#0078d4" /><rect x="66" y="218" width="6" height="6" fill="#ffffff" />
      <rect x="82" y="210" width="5" height="5" fill="#0078d4" /><rect x="92" y="218" width="6" height="6" fill="#0078d4" />
      <text x="114" y="202" fill="#e0f2fe" font-size="8.5" font-family="Segoe UI, Arial, sans-serif">Stop code (note this exact line):</text>
      <text x="114" y="219" fill="#ffffff" font-size="9.5" font-family="Courier New, monospace" font-weight="700">${esc(stopCode)}</text>
      <text x="114" y="233" fill="#bae6fd" font-size="7.8" font-family="Segoe UI, Arial, sans-serif">windows.com/stopcode</text>
      <!-- Right-side Safe Recovery Checklist -->
      <rect x="428" y="38" width="184" height="62" rx="7" class="bp-inset ${hlClass(hl, 'os', sev)}" />
      <text x="520" y="63" text-anchor="middle" class="bp-block-t">1. SAFE MODE</text>
      <text x="520" y="80" text-anchor="middle" class="bp-micro">Shift + Restart → Startup</text>
      <rect x="428" y="114" width="184" height="62" rx="7" class="bp-inset ${hlClass(hl, 'driver', sev)}" />
      <text x="520" y="139" text-anchor="middle" class="bp-block-t">2. ROLLBACK DRIVER</text>
      <text x="520" y="156" text-anchor="middle" class="bp-micro">GPU / Chipset / Recent Patch</text>
      <rect x="428" y="190" width="184" height="70" rx="7" class="bp-inset ${hlClass(hl, 'update', sev)}" />
      <text x="520" y="217" text-anchor="middle" class="bp-block-t">3. SFC / MEMORY TEST</text>
      <text x="520" y="235" text-anchor="middle" class="bp-micro">sfc /scannow · mdsched.exe</text>
      <line x1="408" y1="214" x2="428" y2="145" class="bp-line-thin" stroke-dasharray="4 3" />
      `;
    },

    xiaomi_fastboot: (hl, sev) => `
      <text x="320" y="21" text-anchor="middle" class="bp-view-lbl">XIAOMI / REDMI / POCO FASTBOOT SCREEN &amp; EXIT KEYS</text>
      <!-- Real Black Fastboot Phone Screen -->
      <rect x="108" y="34" width="126" height="236" rx="18" class="bp-body" />
      <rect x="117" y="47" width="108" height="210" rx="11" fill="#0b0d12" stroke="#334155" stroke-width="1.2" />
      <!-- Mi Bunny Ushanka Hat Vector Icon (Simple Authentic Silhouette) -->
      <rect x="139" y="96" width="26" height="14" rx="4" fill="#cbd5e1" />
      <rect x="140" y="83" width="6" height="15" rx="3" fill="#e2e8f0" />
      <rect x="158" y="83" width="6" height="15" rx="3" fill="#e2e8f0" />
      <rect x="139" y="98" width="26" height="6" fill="#475569" />
      <circle cx="152" cy="101" r="2.2" fill="#dc2626" />
      <circle cx="147" cy="117" r="1.5" fill="#f8fafc" /><circle cx="157" cy="117" r="1.5" fill="#f8fafc" />
      <rect x="143" y="110" width="18" height="16" rx="5" fill="#f8fafc" />
      <rect x="143" y="126" width="18" height="18" rx="3" fill="#dc2626" />
      <!-- Tiny Green Android Robot -->
      <path d="M179 124 A12 12 0 0 1 203 124 Z" fill="#22c55e" />
      <rect x="179" y="126" width="24" height="20" rx="3" fill="#22c55e" />
      <line x1="183" y1="112" x2="180" y2="107" stroke="#22c55e" stroke-width="1.8" />
      <line x1="199" y1="112" x2="202" y2="107" stroke="#22c55e" stroke-width="1.8" />
      <!-- Iconic Orange FASTBOOT Text -->
      <text x="171" y="182" text-anchor="middle" fill="#f97316" font-size="14" font-family="Courier New, monospace" font-weight="800" letter-spacing="0.06em">FASTBOOT</text>
      <text x="171" y="198" text-anchor="middle" fill="#94a3b8" font-size="7.5" font-family="Segoe UI, sans-serif">Not broken! Safe to exit</text>
      <!-- Side Hardware Keys Guide -->
      <rect x="294" y="56" width="32" height="196" rx="9" class="bp-body" />
      <rect x="326" y="102" width="6" height="40" rx="2" class="bp-part ${hlClass(hl, 'vol', sev)}" />
      <rect x="326" y="156" width="6" height="24" rx="2" class="bp-part ${hlClass(hl, 'keys', sev)}" />
      <text x="348" y="120" class="bp-micro">VOL DOWN</text>
      <text x="348" y="132" class="bp-brand-tag">(check not stuck)</text>
      <text x="348" y="169" class="bp-block-t">POWER</text>
      <text x="348" y="182" class="bp-brand-tag">HOLD 12–15 SEC</text>
      <!-- Data Safe Callout Box -->
      <rect x="448" y="88" width="160" height="114" rx="9" class="bp-inset bp-hl-ok" />
      <text x="528" y="118" text-anchor="middle" class="bp-block-t">DATA IS SAFE</text>
      <text x="528" y="138" text-anchor="middle" class="bp-micro">Remove tight phone case</text>
      <text x="528" y="153" text-anchor="middle" class="bp-micro">Hold Power 12–15 sec</text>
      <text x="528" y="168" text-anchor="middle" class="bp-micro">Wait for vibration &amp; logo</text>
      <text x="528" y="186" text-anchor="middle" class="bp-brand-tag">NO WIPE NEEDED</text>
    `,

    mac_folder_q: (hl, sev) => `
      <text x="320" y="21" text-anchor="middle" class="bp-view-lbl">MACBOOK FLASHING FOLDER (?) BOOT SCREEN &amp; RECOVERY</text>
      <!-- Real MacBook Silhouette -->
      <rect x="110" y="42" width="290" height="184" rx="12" class="bp-body" />
      <rect x="122" y="54" width="266" height="158" rx="4" fill="#111318" stroke="#475569" stroke-width="1" />
      <!-- Camera Notch -->
      <rect x="234" y="54" width="42" height="9" rx="2" fill="#000000" />
      <!-- Classic Flashing Folder with Question Mark -->
      <path d="M214 106 L242 106 L250 116 L296 116 A6 6 0 0 1 302 122 L302 166 A6 6 0 0 1 296 172 L214 172 A6 6 0 0 1 208 166 L208 112 A6 6 0 0 1 214 106 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.5" />
      <text x="255" y="156" text-anchor="middle" fill="#111318" font-size="38" font-family="SF Pro Display, Segoe UI, Arial, sans-serif" font-weight="700">?</text>
      <text x="255" y="192" text-anchor="middle" fill="#94a3b8" font-size="8.5" font-family="Courier New, monospace">support.apple.com/mac/startup</text>
      <!-- MacBook Base Deck -->
      <path d="M84 226 L426 226 L414 240 L96 240 Z" class="bp-body" />
      <rect x="225" y="226" width="60" height="4" rx="1" class="bp-inset" />
      <!-- Right-side Recovery Key Cards -->
      <rect x="440" y="50" width="174" height="84" rx="8" class="bp-inset ${hlClass(hl, 'update', sev)}" />
      <text x="527" y="76" text-anchor="middle" class="bp-block-t">APPLE SILICON (M1–M4)</text>
      <text x="527" y="96" text-anchor="middle" class="bp-micro">Hold POWER button</text>
      <text x="527" y="112" text-anchor="middle" class="bp-micro">until Options appears</text>
      <rect x="440" y="148" width="174" height="84" rx="8" class="bp-inset ${hlClass(hl, 'hw', sev)}" />
      <text x="527" y="174" text-anchor="middle" class="bp-block-t">INTEL MACBOOK</text>
      <text x="527" y="194" text-anchor="middle" class="bp-micro">Hold Cmd + R at boot</text>
      <text x="527" y="210" text-anchor="middle" class="bp-micro">→ Disk Utility First Aid</text>
    `,

    samsung_moisture: (hl, sev) => `
      <text x="320" y="21" text-anchor="middle" class="bp-view-lbl">REAL GALAXY MOISTURE WARNING &amp; SAFE DRY-OUT</text>
      <!-- Phone showing Water Drop + USB-C + Yellow Triangle -->
      <rect x="116" y="36" width="128" height="232" rx="18" class="bp-body" />
      <rect x="125" y="49" width="110" height="206" rx="11" fill="#0f172a" stroke="#334155" stroke-width="1" />
      <!-- Yellow Warning Triangle -->
      <polygon points="180,82 204,124 156,124" class="bp-alert-amber" />
      <text x="180" y="119" text-anchor="middle" fill="#0f172a" font-size="18" font-weight="900">!</text>
      <!-- Blue Water Droplet Icon -->
      <path d="M180 138 C166 156 164 168 180 178 C196 168 194 156 180 138 Z" fill="#38bdf8" stroke="#e0f2fe" stroke-width="1.2" />
      <!-- USB-C Plug Icon -->
      <rect x="171" y="192" width="18" height="20" rx="3" fill="#e2e8f0" />
      <rect x="176" y="185" width="8" height="7" fill="#94a3b8" />
      <line x1="180" y1="212" x2="180" y2="232" stroke="#e2e8f0" stroke-width="3" />
      <text x="180" y="246" text-anchor="middle" fill="#bae6fd" font-size="7.2" font-family="Segoe UI, sans-serif">Unplug charger</text>
      <!-- Safe Air-Dry Port Section -->
      <rect x="308" y="46" width="292" height="92" rx="10" class="bp-inset ${hlClass(hl, 'usbc', sev)}" />
      <text x="454" y="69" text-anchor="middle" class="bp-block-t">BOTTOM USB-C PORT (HOLD UPRIGHT)</text>
      <rect x="380" y="84" width="148" height="34" rx="12" class="bp-body" />
      <rect x="434" y="95" width="40" height="12" rx="4" class="bp-part ${hlClass(hl, 'usbc', sev)}" />
      <text x="454" y="131" text-anchor="middle" class="bp-micro">Tap gently port-down · Cool fan air 2–4 hrs</text>
      <!-- NO Heat / Rice Red Box vs Wireless Green Box -->
      <rect x="308" y="156" width="138" height="96" rx="8" class="bp-badge-red" />
      <text x="377" y="184" text-anchor="middle" fill="#ef4444" font-size="11" font-weight="800">NEVER DO</text>
      <text x="377" y="205" text-anchor="middle" class="bp-micro">✗ No hair dryer</text>
      <text x="377" y="220" text-anchor="middle" class="bp-micro">✗ No rice bag</text>
      <text x="377" y="235" text-anchor="middle" class="bp-micro">✗ No cotton swab</text>
      <rect x="462" y="156" width="138" height="96" rx="8" class="bp-badge-green" />
      <text x="531" y="184" text-anchor="middle" fill="#10b981" font-size="11" font-weight="800">SAFE NOW</text>
      <text x="531" y="205" text-anchor="middle" class="bp-micro">✓ Wireless charge</text>
      <text x="531" y="220" text-anchor="middle" class="bp-micro">✓ Cool room airflow</text>
      <text x="531" y="235" text-anchor="middle" class="bp-micro">✓ Clear USB cache</text>
    `,

    oled_green_line: (hl, sev) => `
      <text x="320" y="21" text-anchor="middle" class="bp-view-lbl">REAL OLED GREEN LINE TEST (HARDWARE VS SOFTWARE)</text>
      <!-- Left: Real Physical Phone Screen -->
      <text x="172" y="42" text-anchor="middle" class="bp-micro">WHAT YOUR EYES SEE</text>
      <rect x="116" y="50" width="112" height="206" rx="16" class="bp-body" />
      <rect x="125" y="62" width="94" height="182" rx="10" fill="#0b1120" stroke="#475569" stroke-width="1" />
      <line x1="184" y1="62" x2="184" y2="244" stroke="#22c55e" stroke-width="3" />
      <line x1="184" y1="62" x2="184" y2="244" stroke="#bbf7d0" stroke-width="1" />
      <rect x="138" y="226" width="68" height="12" rx="2" class="bp-part bp-hl-danger" />
      <text x="172" y="272" text-anchor="middle" fill="#ef4444" font-size="8.5" font-weight="800">LINE VISIBLE = FLEX FAULT</text>
      <!-- VS Divider -->
      <circle cx="320" cy="152" r="20" class="bp-inset" />
      <text x="320" y="156" text-anchor="middle" class="bp-block-t">VS</text>
      <!-- Right: Saved Screenshot -->
      <text x="468" y="42" text-anchor="middle" class="bp-micro">SAVED SCREENSHOT (ON PC)</text>
      <rect x="412" y="50" width="112" height="206" rx="16" class="bp-body" />
      <rect x="421" y="62" width="94" height="182" rx="10" fill="#0b1120" stroke="#10b981" stroke-width="1.5" />
      <text x="468" y="148" text-anchor="middle" fill="#10b981" font-size="10" font-weight="800">NO LINE HERE</text>
      <text x="468" y="164" text-anchor="middle" fill="#94a3b8" font-size="8">Software GPU is OK</text>
      <text x="468" y="272" text-anchor="middle" fill="#ef4444" font-size="8.5" font-weight="800">100% HARDWARE SCREEN</text>
    `,

    acer_pinhole: (hl, sev) => `
      <text x="320" y="21" text-anchor="middle" class="bp-view-lbl">ACER LAPTOP UNDERSIDE — BATTERY RESET PINHOLE</text>
      <!-- Underside Chassis -->
      <rect x="92" y="44" width="456" height="204" rx="18" class="bp-body" />
      <!-- Cooling Intake Vent Grille -->
      <rect x="130" y="66" width="210" height="44" rx="4" class="bp-inset" />
      <line x1="142" y1="78" x2="328" y2="78" class="bp-line-thin" />
      <line x1="142" y1="88" x2="328" y2="88" class="bp-line-thin" />
      <line x1="142" y1="98" x2="328" y2="98" class="bp-line-thin" />
      <text x="235" y="124" text-anchor="middle" class="bp-micro">COOLING INTAKE VENTS</text>
      <!-- Rubber Feet -->
      <rect x="116" y="56" width="38" height="8" rx="3" class="bp-line" />
      <rect x="486" y="56" width="38" height="8" rx="3" class="bp-line" />
      <rect x="116" y="226" width="38" height="8" rx="3" class="bp-line" />
      <rect x="486" y="226" width="38" height="8" rx="3" class="bp-line" />
      <!-- Sealed Internal Battery Outline -->
      <rect x="180" y="142" width="280" height="68" rx="6" class="bp-inset ${hlClass(hl, 'battery', sev)}" stroke-dasharray="5 3" />
      <text x="320" y="176" text-anchor="middle" class="bp-block-t">SEALED INTERNAL BATTERY</text>
      <text x="320" y="192" text-anchor="middle" class="bp-micro">Run powercfg /batteryreport (&lt;30% = dead)</text>
      <!-- Signature Acer Battery Reset Pinhole -->
      <circle cx="436" cy="106" r="14" class="bp-part ${hlClass(hl, 'powerbtn', sev)}" />
      <circle cx="436" cy="106" r="4" fill="#0f172a" />
      <!-- Small Battery Symbol beside pinhole -->
      <rect x="458" y="100" width="20" height="11" rx="2" fill="none" stroke="var(--bp-fg)" stroke-width="1.3" />
      <rect x="478" y="103" width="3" height="5" fill="var(--bp-fg)" />
      <text x="436" y="84" text-anchor="middle" class="bp-brand-tag">PINHOLE (HOLD 4s)</text>
      <!-- AC Adapter Note -->
      <rect x="34" y="148" width="44" height="32" rx="4" class="bp-part ${hlClass(hl, 'charger', sev)}" />
      <text x="56" y="168" text-anchor="middle" class="bp-micro">AC</text>
      <line x1="78" y1="164" x2="92" y2="164" class="bp-wire ${hlClass(hl, 'charger', sev)}" />
    `,

    chrome_aw_snap: (hl, sev, spec = {}) => `
      <text x="320" y="21" text-anchor="middle" class="bp-view-lbl">CHROME / EDGE CRASH PAGE &amp; QUICK FIX ZONES</text>
      <!-- Authentic Browser Window Mockup -->
      <rect x="36" y="38" width="390" height="222" rx="10" class="bp-win-bg" />
      <path d="M36 48 Q36 38 46 38 L416 38 Q426 38 426 48 L426 68 L36 68 Z" class="bp-win-bar" />
      <!-- Tab -->
      <rect x="50" y="44" width="136" height="24" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1" />
      <text x="64" y="60" class="bp-ui-m">⚠ Crashed tab</text>
      <!-- Address bar -->
      <rect x="48" y="75" width="366" height="22" rx="11" fill="#e2e8f0" />
      <text x="66" y="89" class="bp-mono-dark">https://example.com  (or chrome://extensions)</text>
      <!-- Classic Sad Document Icon -->
      <path d="M196 118 L224 118 L234 128 L234 162 L196 162 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.6" />
      <text x="215" y="149" text-anchor="middle" fill="#475569" font-size="14" font-weight="800">× ×</text>
      <path d="M206 156 Q215 150 224 156" fill="none" stroke="#475569" stroke-width="1.5" />
      <text x="231" y="190" text-anchor="middle" class="bp-ui-t">Aw, Snap!</text>
      <text x="231" y="207" text-anchor="middle" class="bp-ui-m">Something went wrong displaying this webpage.</text>
      <rect x="148" y="218" width="166" height="20" rx="4" fill="#fee2e2" stroke="#dc2626" stroke-width="1" />
      <text x="231" y="232" text-anchor="middle" fill="#991b1b" font-size="8.5" font-family="Courier New, monospace" font-weight="700">${esc(spec.errCode || "OUT_OF_MEMORY")}</text>
      <!-- Right Fix Cards -->
      <rect x="444" y="46" width="166" height="60" rx="7" class="bp-inset ${hlClass(hl, 'repair', sev)}" />
      <text x="527" y="72" text-anchor="middle" class="bp-block-t">AUTO DATE &amp; TIME</text>
      <text x="527" y="88" text-anchor="middle" class="bp-micro">Fixes SSL errors fast</text>
      <rect x="444" y="119" width="166" height="60" rx="7" class="bp-inset ${hlClass(hl, 'app', sev)}" />
      <text x="527" y="145" text-anchor="middle" class="bp-block-t">TEST INCOGNITO</text>
      <text x="527" y="161" text-anchor="middle" class="bp-micro">Disable bad extensions</text>
      <rect x="444" y="192" width="166" height="60" rx="7" class="bp-inset ${hlClass(hl, 'runtime', sev)}" />
      <text x="527" y="218" text-anchor="middle" class="bp-block-t">MEMORY SAVER</text>
      <text x="527" y="234" text-anchor="middle" class="bp-micro">Clear Cache (keep PW)</text>
    `,

    valorant_van: (hl, sev) => `
      <text x="320" y="21" text-anchor="middle" class="bp-view-lbl">REAL RIOT VANGUARD ERROR &amp; TPM/SECURE BOOT CHECK</text>
      <!-- Dark Riot Client Dialog -->
      <rect x="34" y="46" width="352" height="202" rx="10" class="bp-win-dark" />
      <rect x="34" y="46" width="352" height="34" rx="10" class="bp-win-dark-bar" />
      <rect x="34" y="76" width="352" height="4" class="bp-alert-red" />
      <text x="54" y="68" fill="#ef4444" font-size="11" font-weight="800" font-family="Segoe UI, sans-serif">RIOT VANGUARD  ·  VAN 9001</text>
      <text x="54" y="114" class="bp-ui-light">This build of Vanguard requires</text>
      <text x="54" y="132" class="bp-ui-light">TPM 2.0 &amp; Secure Boot to be enabled</text>
      <text x="54" y="150" class="bp-ui-light">in order to play.</text>
      <rect x="54" y="166" width="232" height="26" rx="4" fill="#272d3a" stroke="#ef4444" stroke-width="1" />
      <text x="170" y="183" text-anchor="middle" fill="#fca5a5" font-size="9.5" font-family="Courier New, monospace" font-weight="700">ERROR CODE: VAN 9001 / 9003 / 1067</text>
      <rect x="54" y="206" width="90" height="26" rx="4" fill="#dc2626" />
      <text x="99" y="223" text-anchor="middle" fill="#ffffff" font-size="10" font-weight="700">QUIT</text>
      <!-- Right Checklist -->
      <rect x="406" y="46" width="204" height="60" rx="7" class="bp-inset ${hlClass(hl, 'anticheat', sev)}" />
      <text x="508" y="72" text-anchor="middle" class="bp-block-t">1. SERVICES.MSC → VGC</text>
      <text x="508" y="88" text-anchor="middle" class="bp-micro">Automatic → Start → Reboot</text>
      <rect x="406" y="118" width="204" height="60" rx="7" class="bp-inset ${hlClass(hl, 'thermal', sev)}" />
      <text x="508" y="144" text-anchor="middle" class="bp-block-t">2. MSINFO32 &amp; BIOS</text>
      <text x="508" y="160" text-anchor="middle" class="bp-micro">Enable TPM 2.0 + Secure Boot</text>
      <rect x="406" y="190" width="204" height="58" rx="7" class="bp-inset ${hlClass(hl, 'launcher', sev)}" />
      <text x="508" y="216" text-anchor="middle" class="bp-block-t">3. BITLOCKER KEY</text>
      <text x="508" y="232" text-anchor="middle" class="bp-micro">Back up before BIOS change!</text>
    `,

    steam_disk_err: (hl, sev) => `
      <text x="320" y="21" text-anchor="middle" class="bp-view-lbl">REAL STEAM DOWNLOADS BAR — DISK WRITE ERROR</text>
      <!-- Steam Dark Download Card -->
      <rect x="34" y="48" width="356" height="196" rx="10" class="bp-win-dark" />
      <rect x="34" y="48" width="356" height="32" rx="10" class="bp-win-dark-bar" />
      <text x="54" y="69" fill="#60a5fa" font-size="10.5" font-weight="800" font-family="Segoe UI, sans-serif">STEAM  ·  DOWNLOADS</text>
      <text x="54" y="108" class="bp-ui-light">Game Update  —  4.2 / 12.8 GB</text>
      <!-- Red Paused Progress Bar -->
      <rect x="54" y="122" width="316" height="16" rx="3" fill="#272d3a" />
      <rect x="54" y="122" width="128" height="16" rx="3" fill="#dc2626" />
      <text x="54" y="158" fill="#f87171" font-size="11" font-weight="800" font-family="Courier New, monospace">DISK WRITE ERROR</text>
      <text x="54" y="176" class="bp-ui-dim">An error occurred while updating (Disk write error)</text>
      <rect x="54" y="196" width="134" height="28" rx="4" fill="#1e293b" stroke="#60a5fa" stroke-width="1" />
      <text x="121" y="214" text-anchor="middle" fill="#93c5fd" font-size="9.5" font-weight="700">RETRY / ADMIN</text>
      <!-- Right Fix Steps -->
      <rect x="410" y="48" width="198" height="58" rx="7" class="bp-inset ${hlClass(hl, 'launcher', sev)}" />
      <text x="509" y="73" text-anchor="middle" class="bp-block-t">RUN AS ADMIN</text>
      <text x="509" y="89" text-anchor="middle" class="bp-micro">Close stuck launcher PIDs</text>
      <rect x="410" y="118" width="198" height="58" rx="7" class="bp-inset ${hlClass(hl, 'storage', sev)}" />
      <text x="509" y="143" text-anchor="middle" class="bp-block-t">REPAIR LIBRARY</text>
      <text x="509" y="159" text-anchor="middle" class="bp-micro">Settings → Storage → Repair</text>
      <rect x="410" y="188" width="198" height="56" rx="7" class="bp-inset ${hlClass(hl, 'storage', sev)}" />
      <text x="509" y="212" text-anchor="middle" class="bp-block-t">CLEAR CACHE + 20 GB</text>
      <text x="509" y="228" text-anchor="middle" class="bp-micro">Keeps installed games safe</text>
    `,

    taskmgr_disk_100: (hl, sev) => `
      <text x="320" y="21" text-anchor="middle" class="bp-view-lbl">WINDOWS TASK MANAGER — SORT BY DISK</text>
      <!-- Task Manager Processes Tab Mockup -->
      <rect x="34" y="38" width="380" height="222" rx="8" class="bp-win-bg" />
      <rect x="34" y="38" width="380" height="28" rx="8" class="bp-win-bar" />
      <text x="50" y="56" class="bp-ui-m">Task Manager  —  Processes (Ctrl + Shift + Esc)</text>
      <!-- Column Headers -->
      <rect x="34" y="66" width="380" height="36" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="0.8" />
      <text x="50" y="89" class="bp-ui-m">Name</text>
      <text x="200" y="82" text-anchor="middle" class="bp-ui-m">14%</text><text x="200" y="95" text-anchor="middle" class="bp-ui-m">CPU</text>
      <text x="260" y="82" text-anchor="middle" class="bp-ui-m">58%</text><text x="260" y="95" text-anchor="middle" class="bp-ui-m">Mem</text>
      <!-- Red 100% Disk Header -->
      <rect x="296" y="66" width="118" height="36" fill="#dc2626" />
      <text x="355" y="82" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="800">100%  ▼</text>
      <text x="355" y="96" text-anchor="middle" fill="#fee2e2" font-size="8.5" font-weight="700">Disk (Click to sort)</text>
      <!-- Top Culprit Rows -->
      <rect x="36" y="108" width="376" height="34" fill="#fee2e2" />
      <text x="50" y="129" class="bp-ui-t" font-size="10">Service Host: SysMain</text>
      <text x="355" y="129" text-anchor="middle" fill="#991b1b" font-size="10" font-weight="800">42.6 MB/s</text>
      <line x1="36" y1="142" x2="412" y2="142" stroke="#cbd5e1" stroke-width="0.8" />
      <rect x="36" y="143" width="376" height="34" fill="#fef3c7" />
      <text x="50" y="164" class="bp-ui-t" font-size="10">Antimalware Service</text>
      <text x="355" y="164" text-anchor="middle" fill="#92400e" font-size="10" font-weight="700">18.4 MB/s</text>
      <line x1="36" y1="177" x2="412" y2="177" stroke="#cbd5e1" stroke-width="0.8" />
      <text x="50" y="199" class="bp-ui-m">Windows Update (TiWorker)</text>
      <text x="355" y="199" text-anchor="middle" class="bp-ui-m">9.1 MB/s</text>
      <line x1="36" y1="212" x2="412" y2="212" stroke="#cbd5e1" stroke-width="0.8" />
      <text x="50" y="236" class="bp-mono-dark">cmd: wmic diskdrive get status  →  OK</text>
      <!-- Right Fix Cards -->
      <rect x="434" y="46" width="176" height="94" rx="8" class="bp-inset ${hlClass(hl, 'service', sev)}" />
      <text x="522" y="76" text-anchor="middle" class="bp-block-t">STOP SYSMAIN</text>
      <text x="522" y="96" text-anchor="middle" class="bp-micro">services.msc → SysMain</text>
      <text x="522" y="112" text-anchor="middle" class="bp-micro">Safe on HDDs &amp; SSDs</text>
      <rect x="434" y="156" width="176" height="94" rx="8" class="bp-inset ${hlClass(hl, 'io', sev)}" />
      <text x="522" y="186" text-anchor="middle" class="bp-block-t">HEALTH &amp; SPACE</text>
      <text x="522" y="206" text-anchor="middle" class="bp-micro">Keep ≥15% free on C:</text>
      <text x="522" y="222" text-anchor="middle" class="bp-micro">SMART Caution → Backup!</text>
    `,

    controller_gamepad: (hl, sev) => `
      <text x="320" y="21" text-anchor="middle" class="bp-view-lbl">GAMEPAD TOP VIEW — USB DATA PORT &amp; STICK DRIFT CHECK</text>
      <!-- Top-center USB-C Data Cable -->
      <path d="M250 32 L250 66" class="bp-wire ${hlClass(hl, 'input', sev)}" stroke-width="3.5" />
      <rect x="234" y="64" width="32" height="14" rx="3" class="bp-part ${hlClass(hl, 'input', sev)}" />
      <text x="342" y="50" class="bp-micro">USB-C DATA CABLE (NOT CHARGE-ONLY!)</text>
      <!-- Controller Shell (DualSense / Xbox hybrid orthographic silhouette) -->
      <path d="M126 112 Q126 78 178 78 L322 78 Q374 78 374 112 L396 208 Q402 246 368 248 Q340 250 322 214 L304 196 L196 196 L178 214 Q160 250 132 248 Q98 246 104 208 Z" class="bp-body" />
      <!-- D-Pad -->
      <path d="M162 122 L176 122 L176 110 L190 110 L190 122 L204 122 L204 136 L190 136 L190 148 L176 148 L176 136 L162 136 Z" class="bp-inset" />
      <!-- Center Touchpad / Xbox Logo -->
      <rect x="218" y="88" width="64" height="36" rx="5" class="bp-inset" />
      <!-- Face Buttons -->
      <circle cx="322" cy="112" r="7" class="bp-inset" /><circle cx="338" cy="128" r="7" class="bp-inset" />
      <circle cx="306" cy="128" r="7" class="bp-inset" /><circle cx="322" cy="144" r="7" class="bp-inset" />
      <!-- Dual Analog Sticks (Right showing slight drift warning) -->
      <circle cx="212" cy="172" r="21" class="bp-part ${hlClass(hl, 'input', sev)}" />
      <circle cx="212" cy="172" r="10" class="bp-inset" />
      <circle cx="288" cy="172" r="21" class="bp-part bp-hl-warn" />
      <circle cx="294" cy="167" r="10" class="bp-inset" />
      <!-- Right-side joy.cpl Drift Crosshair Box -->
      <rect x="440" y="76" width="170" height="170" rx="10" class="bp-inset" />
      <text x="525" y="98" text-anchor="middle" class="bp-block-t">JOY.CPL TEST</text>
      <rect x="470" y="110" width="110" height="90" fill="#0f172a" stroke="#475569" stroke-width="1" />
      <line x1="525" y1="110" x2="525" y2="200" stroke="#334155" stroke-width="1" stroke-dasharray="3 2" />
      <line x1="470" y1="155" x2="580" y2="155" stroke="#334155" stroke-width="1" stroke-dasharray="3 2" />
      <circle cx="525" cy="155" r="4" fill="#22c55e" />
      <circle cx="548" cy="138" r="5" fill="#f59e0b" />
      <text x="525" y="218" text-anchor="middle" class="bp-micro">Amber off-center = drift</text>
      <text x="525" y="233" text-anchor="middle" class="bp-brand-tag">USE STEAM OR DS4WIN (NOT BOTH)</text>
    `,

    office_err_win: (hl, sev) => `
      <text x="320" y="21" text-anchor="middle" class="bp-view-lbl">REAL MICROSOFT OFFICE WARNING BAR &amp; SAFE MODE REPAIR</text>
      <!-- Word / Excel Window -->
      <rect x="34" y="42" width="376" height="214" rx="8" class="bp-win-bg" />
      <rect x="34" y="42" width="376" height="32" rx="8" fill="#1d4ed8" />
      <text x="52" y="62" fill="#ffffff" font-size="11" font-weight="700" font-family="Segoe UI, sans-serif">Word / Excel  —  Document1  (Unlicensed Product)</text>
      <!-- Signature Yellow Unlicensed Banner -->
      <rect x="34" y="74" width="376" height="34" fill="#fef08a" stroke="#ca8a04" stroke-width="1" />
      <text x="50" y="95" fill="#713f12" font-size="9.5" font-weight="800" font-family="Segoe UI, sans-serif">⚠ UNLICENSED PRODUCT — Most features are turned off</text>
      <!-- Blank Page Lines -->
      <rect x="74" y="124" width="296" height="114" fill="#ffffff" stroke="#cbd5e1" stroke-width="1" />
      <line x1="94" y1="146" x2="290" y2="146" stroke="#cbd5e1" stroke-width="4" />
      <line x1="94" y1="162" x2="340" y2="162" stroke="#e2e8f0" stroke-width="4" />
      <line x1="94" y1="178" x2="320" y2="178" stroke="#e2e8f0" stroke-width="4" />
      <text x="94" y="214" class="bp-mono-dark">Win+R → winword /safe  (or excel /safe)</text>
      <!-- Right Fix Steps -->
      <rect x="430" y="42" width="180" height="62" rx="7" class="bp-inset ${hlClass(hl, 'safemode', sev)}" />
      <text x="520" y="69" text-anchor="middle" class="bp-block-t">1. SAFE MODE</text>
      <text x="520" y="85" text-anchor="middle" class="bp-micro">Disable buggy add-ins</text>
      <rect x="430" y="118" width="180" height="62" rx="7" class="bp-inset ${hlClass(hl, 'runtime', sev)}" />
      <text x="520" y="145" text-anchor="middle" class="bp-block-t">2. FILE → ACCOUNT</text>
      <text x="520" y="161" text-anchor="middle" class="bp-micro">Sign out &amp; back in</text>
      <rect x="430" y="194" width="180" height="62" rx="7" class="bp-inset ${hlClass(hl, 'app', sev)}" />
      <text x="520" y="221" text-anchor="middle" class="bp-block-t">3. ONLINE REPAIR</text>
      <text x="520" y="237" text-anchor="middle" class="bp-micro">Docs stay 100% safe</text>
    `,

    zoom_meet_cam: (hl, sev) => `
      <text x="320" y="21" text-anchor="middle" class="bp-view-lbl">WEBCAM PRIVACY SHUTTER &amp; ZOOM / TEAMS SELF-VIEW</text>
      <!-- Top Bezel Webcam Shutter Close-Up -->
      <rect x="52" y="42" width="256" height="90" rx="10" class="bp-body" />
      <rect x="134" y="62" width="92" height="32" rx="16" class="bp-part ${hlClass(hl, 'io', sev)}" />
      <circle cx="162" cy="78" r="10" fill="#0f172a" stroke="#64748b" stroke-width="1.5" />
      <circle cx="162" cy="78" r="4" fill="#38bdf8" />
      <rect x="176" y="65" width="44" height="26" rx="12" fill="#dc2626" opacity="0.85" />
      <text x="180" y="116" text-anchor="middle" class="bp-micro">SLIDE PHYSICAL SHUTTER OPEN</text>
      <!-- Fn Camera Mute Key -->
      <rect x="52" y="152" width="256" height="96" rx="10" class="bp-inset ${hlClass(hl, 'service', sev)}" />
      <rect x="92" y="176" width="54" height="44" rx="6" class="bp-body" />
      <text x="119" y="203" text-anchor="middle" class="bp-block-t">Fn</text>
      <text x="168" y="203" text-anchor="middle" class="bp-block-t">+</text>
      <rect x="188" y="176" width="80" height="44" rx="6" class="bp-body" />
      <text x="228" y="197" text-anchor="middle" class="bp-block-t">F6 / F8</text>
      <text x="228" y="211" text-anchor="middle" class="bp-brand-tag">CAM KEY</text>
      <text x="180" y="238" text-anchor="middle" class="bp-micro">Check side kill-switch too (HP/Lenovo)</text>
      <!-- Right: Zoom / Teams Black Self-View Window -->
      <rect x="336" y="42" width="268" height="206" rx="10" class="bp-win-dark" />
      <text x="470" y="66" text-anchor="middle" class="bp-ui-dim">ZOOM / TEAMS / MEET SELF-VIEW</text>
      <rect x="362" y="80" width="216" height="122" rx="6" fill="#090c12" stroke="#334155" stroke-width="1" />
      <text x="470" y="138" text-anchor="middle" fill="#94a3b8" font-size="11" font-weight="700">CAMERA BLACK / OFF</text>
      <text x="470" y="156" text-anchor="middle" fill="#64748b" font-size="8.5">Close OBS, Discord &amp; browser tabs</text>
      <rect x="372" y="212" width="86" height="24" rx="4" fill="#1e293b" stroke="#22c55e" stroke-width="1" />
      <text x="415" y="228" text-anchor="middle" fill="#86efac" font-size="8.5" font-weight="700">PRIVACY → ON</text>
      <rect x="478" y="212" width="86" height="24" rx="4" fill="#1e293b" stroke="#38bdf8" stroke-width="1" />
      <text x="521" y="228" text-anchor="middle" fill="#7dd3fc" font-size="8.5" font-weight="700">PICK MIC</text>
    `,

    generic_device: (hl, sev) => `
      <text x="320" y="24" text-anchor="middle" class="bp-view-lbl">UNIVERSAL SAFE EXTERNAL INSPECTION FLOW</text>
      <rect x="48" y="96" width="110" height="84" rx="8" class="bp-part ${hlClass(hl, 'power', sev)}" />
      <text x="103" y="134" text-anchor="middle" class="bp-block-t">WALL / POWER</text>
      <text x="103" y="152" text-anchor="middle" class="bp-micro">Unplug 60 sec</text>
      <line x1="158" y1="138" x2="188" y2="138" class="bp-arrow" />
      <polygon points="188,133 196,138 188,143" class="bp-arrow-head" />
      <rect x="196" y="96" width="120" height="84" rx="8" class="bp-part ${hlClass(hl, 'cable', sev)}" />
      <text x="256" y="134" text-anchor="middle" class="bp-block-t">PORTS &amp; CABLES</text>
      <text x="256" y="152" text-anchor="middle" class="bp-micro">External checks</text>
      <line x1="316" y1="138" x2="346" y2="138" class="bp-arrow" />
      <polygon points="346,133 354,138 346,143" class="bp-arrow-head" />
      <rect x="354" y="96" width="118" height="84" rx="8" class="bp-part ${hlClass(hl, 'soft', sev)}" />
      <text x="413" y="134" text-anchor="middle" class="bp-block-t">DISPLAY / OS</text>
      <text x="413" y="152" text-anchor="middle" class="bp-micro">Note LED / code</text>
      <line x1="472" y1="138" x2="502" y2="138" class="bp-arrow" />
      <polygon points="502,133 510,138 502,143" class="bp-arrow-head" />
      <rect x="510" y="96" width="84" height="84" rx="8" class="bp-part bp-hl-danger" />
      <text x="552" y="134" text-anchor="middle" class="bp-block-t">SERVICE</text>
      <text x="552" y="152" text-anchor="middle" class="bp-micro">Do not open</text>
    `,
  };

  // ------------------------------------------------------------------
  // COMPLETE 80-TUTORIAL SCHEMATIC SPECS (every tutorial mapped!)
  // ------------------------------------------------------------------
  const SPECS = {
    // --- WASHERS (21) ---
    "OE": { tpl: "washer_front", fig: "FIG-WM-OE", brandLbl: "LG FRONT-LOAD", filterSide: "left", disp: "OE", title: "LG Drain Pump & Filter (Bottom-Left)", hl: ["filter", "pump", "drainhose", "power"], pins: [
      { x: 594, y: 202, lx: 612, ly: 170, label: "Unplug from wall outlet first" },
      { x: 98, y: 234, lx: 42, ly: 218, label: "LG bottom-LEFT flap & drain tube" },
      { x: 428, y: 230, lx: 348, ly: 246, label: "Check pump impeller spins freely" },
      { x: 520, y: 230, lx: 500, ly: 274, label: "Straighten kinked rear drain hose" },
    ]},
    "5E / 5C": { tpl: "washer_front", fig: "FIG-WM-5E", brandLbl: "SAMSUNG FRONT-LOAD", filterSide: "right", disp: "5E", title: "Samsung Debris Filter (Bottom-Right)", hl: ["filter", "pump", "drainhose"], pins: [
      { x: 594, y: 202, lx: 612, ly: 170, label: "Power off & unplug washer" },
      { x: 212, y: 234, lx: 294, ly: 234, label: "Samsung bottom-RIGHT filter door" },
      { x: 428, y: 230, lx: 348, ly: 246, label: "Rinse lint/coins out of pump chamber" },
      { x: 572, y: 170, lx: 534, ly: 162, label: "Verify drain hose height & kinks" },
    ]},
    "5C / 5E": { tpl: "washer_front", fig: "FIG-WM-5C", brandLbl: "SAMSUNG FRONT-LOAD", filterSide: "right", disp: "5C", title: "Samsung Drain Filter (Bottom-Right)", hl: ["filter", "pump", "drainhose"], pins: [
      { x: 212, y: 234, lx: 294, ly: 234, label: "Clean bottom-RIGHT debris filter" },
      { x: 428, y: 230, lx: 348, ly: 246, label: "Clear impeller jam safely" },
      { x: 572, y: 170, lx: 534, ly: 162, label: "Check standpipe & hose loop" },
    ]},
    "E18 / F21 / F02": { tpl: "washer_front", fig: "FIG-WM-E18", brandLbl: "BOSCH / SIEMENS", filterSide: "right", disp: "E18", title: "Bosch/Siemens Pump Cap (Bottom-Right)", hl: ["filter", "pump", "drainhose"], pins: [
      { x: 212, y: 234, lx: 294, ly: 234, label: "Lower-RIGHT flap & emergency hose" },
      { x: 428, y: 230, lx: 348, ly: 246, label: "Clear coins/lint at pump wheel" },
      { x: 572, y: 170, lx: 534, ly: 162, label: "Check rear drain hose for kinks" },
    ]},
    "IE": { tpl: "washer_front", fig: "FIG-WM-IE", brandLbl: "LG FRONT-LOAD", filterSide: "left", disp: "IE", title: "LG Water Inlet & Mesh Screen", hl: ["inlet"], pins: [
      { x: 588, y: 44, lx: 550, ly: 40, label: "Fully open cold/hot wall faucet" },
      { x: 588, y: 72, lx: 616, ly: 96, label: "Check supply hose is not kinked" },
      { x: 530, y: 72, lx: 465, ly: 48, label: "Rinse fine inlet mesh screen" },
    ]},
    "4E / 4C": { tpl: "washer_front", fig: "FIG-WM-4E", brandLbl: "SAMSUNG FRONT-LOAD", filterSide: "right", disp: "4E", title: "Samsung Water Inlet Valve", hl: ["inlet"], pins: [
      { x: 588, y: 44, lx: 550, ly: 40, label: "Verify tap is turned fully ON" },
      { x: 588, y: 72, lx: 616, ly: 96, label: "Inspect hose for bends/pinches" },
      { x: 530, y: 72, lx: 465, ly: 48, label: "Clean sand from rear inlet filter" },
    ]},
    "4C / 4E": { tpl: "washer_front", fig: "FIG-WM-4C", brandLbl: "SAMSUNG FRONT-LOAD", filterSide: "right", disp: "4C", title: "Samsung Water Supply Pressure Path", hl: ["inlet"], pins: [
      { x: 588, y: 44, lx: 550, ly: 40, label: "Open water valve & test flow" },
      { x: 530, y: 72, lx: 465, ly: 48, label: "Clean inlet screen gently" },
    ]},
    "E17 / FH / F01": { tpl: "washer_front", fig: "FIG-WM-E17", brandLbl: "BOSCH / SIEMENS", filterSide: "right", disp: "E17", title: "Bosch Inlet Timeout & Hose Screen", hl: ["inlet"], pins: [
      { x: 588, y: 44, lx: 550, ly: 40, label: "Check mains water pressure & tap" },
      { x: 530, y: 72, lx: 465, ly: 48, label: "Clear blocked AquaStop mesh" },
    ]},
    "UE / UB": { tpl: "washer_front", fig: "FIG-WM-UE", brandLbl: "LG / SAMSUNG", filterSide: "left", disp: "UE", title: "Drum Load Balance & Leveling Feet", hl: ["drum", "feet"], pins: [
      { x: 155, y: 148, lx: 38, ly: 146, label: "Redistribute single heavy items" },
      { x: 89, y: 267, lx: 42, ly: 274, label: "Adjust front leveling foot" },
      { x: 221, y: 267, lx: 272, ly: 274, label: "Check rear/right foot sits flat" },
    ]},
    "LE": { tpl: "washer_front", fig: "FIG-WM-LE", brandLbl: "LG FRONT-LOAD", filterSide: "left", disp: "LE", title: "LG Direct-Drive Motor Overload", hl: ["motor", "drum", "power"], pins: [
      { x: 594, y: 202, lx: 612, ly: 168, label: "Unplug 10–15 min to reset motor" },
      { x: 155, y: 148, lx: 38, ly: 146, label: "Remove half of heavy wet load" },
      { x: 492, y: 136, lx: 492, ly: 54, label: "Motor sensor cools — call tech if repeats" },
    ]},
    "3E / 3C": { tpl: "washer_front", fig: "FIG-WM-3E", brandLbl: "SAMSUNG FRONT-LOAD", filterSide: "right", disp: "3E", title: "Samsung Motor Overload & Reset", hl: ["motor", "drum", "power"], pins: [
      { x: 594, y: 202, lx: 612, ly: 168, label: "Unplug 10 min before retrying" },
      { x: 155, y: 148, lx: 38, ly: 146, label: "Reduce laundry load weight" },
      { x: 492, y: 136, lx: 492, ly: 54, label: "Technician check if drum stalls" },
    ]},
    "dE / dE1 / dE2": { tpl: "washer_front", fig: "FIG-WM-dE", brandLbl: "LG FRONT-LOAD", filterSide: "left", disp: "dE", title: "LG Door Hook, Gasket & Latch", hl: ["latch", "gasket"], pins: [
      { x: 211, y: 148, lx: 294, ly: 144, label: "Push door firmly until latch clicks" },
      { x: 155, y: 88, lx: 42, ly: 96, label: "Clear cloth caught in rubber seal" },
      { x: 205, y: 54, lx: 280, ly: 54, label: "Power-cycle once if switch sticks" },
    ]},
    "dC / dE": { tpl: "washer_front", fig: "FIG-WM-dC", brandLbl: "SAMSUNG FRONT-LOAD", filterSide: "right", disp: "dC", title: "Samsung Door Interlock Check", hl: ["latch", "gasket"], pins: [
      { x: 211, y: 148, lx: 294, ly: 144, label: "Close door firmly till click" },
      { x: 155, y: 88, lx: 42, ly: 96, label: "Check rim for pinched fabric" },
    ]},
    "CL": { tpl: "washer_front", fig: "FIG-WM-CL", title: "Control Panel Child Lock (Not a Fault)", hl: ["panel", "child"], pins: [
      { x: 204, y: 56, lx: 296, ly: 56, label: "Hold the 2 Lock buttons 3–5 sec" },
      { x: 155, y: 56, lx: 44, ly: 42, label: "CL clears once unlocked" },
    ]},
    "SUD / 5UD / SD": { tpl: "washer_front", fig: "FIG-WM-SUD", brandLbl: "SAMSUNG / LG", filterSide: "right", disp: "SUD", title: "Excess Detergent Foam Recovery", hl: ["foam", "drawer", "filter"], pins: [
      { x: 155, y: 170, lx: 38, ly: 174, label: "Wait for foam to settle naturally" },
      { x: 96, y: 54, lx: 40, ly: 54, label: "Use less HE detergent next load" },
      { x: 212, y: 234, lx: 294, ly: 234, label: "Run Rinse+Spin & check pump filter" },
    ]},
    "FE": { tpl: "washer_front", fig: "FIG-WM-FE", brandLbl: "LG FRONT-LOAD", filterSide: "left", disp: "FE", title: "LG Overfill Safety Stop", hl: ["inlet", "power", "drum"], pins: [
      { x: 588, y: 44, lx: 544, ly: 40, label: "SHUT OFF water faucet immediately" },
      { x: 594, y: 202, lx: 612, ly: 170, label: "Unplug power (dry hands)" },
      { x: 530, y: 72, lx: 458, ly: 56, label: "Technician must inspect stuck valve" },
    ]},
    "AE": { tpl: "washer_front", fig: "FIG-WM-AE", brandLbl: "LG FRONT-LOAD", filterSide: "left", disp: "AE", title: "LG Base Leak Pan (Safety Stop)", hl: ["leak", "inlet", "power"], pins: [
      { x: 594, y: 202, lx: 612, ly: 170, label: "Unplug safely (dry hands)" },
      { x: 588, y: 44, lx: 544, ly: 40, label: "Close wall water tap" },
      { x: 460, y: 254, lx: 356, ly: 266, label: "Base leak sensor tripped — call tech" },
    ]},
    "LC / LC1": { tpl: "washer_front", fig: "FIG-WM-LC", brandLbl: "SAMSUNG FRONT-LOAD", filterSide: "right", disp: "LC", title: "Samsung Leak Sensor & Base Pan", hl: ["leak", "inlet", "power"], pins: [
      { x: 594, y: 202, lx: 612, ly: 170, label: "Unplug from wall outlet" },
      { x: 588, y: 44, lx: 544, ly: 40, label: "Shut off water supply valve" },
      { x: 460, y: 254, lx: 356, ly: 266, label: "Inspect hoses externally & call tech" },
    ]},
    "PE / 1E / 1C": { tpl: "washer_front", fig: "FIG-WM-PE", brandLbl: "LG / SAMSUNG", filterSide: "left", disp: "PE", title: "Water Level Pressure Sensor", hl: ["sensor", "power"], pins: [
      { x: 594, y: 202, lx: 612, ly: 170, label: "Unplug 5 min to reset sensor" },
      { x: 422, y: 64, lx: 422, ly: 40, label: "Internal air tube/sensor — tech if persists" },
    ]},
    "tE / tC / HE / HC": { tpl: "washer_front", fig: "FIG-WM-tE", brandLbl: "LG / SAMSUNG", filterSide: "left", disp: "tE", title: "Heater Element & Thermistor Sensor", hl: ["heater", "power"], pins: [
      { x: 594, y: 202, lx: 612, ly: 170, label: "Stop & unplug immediately" },
      { x: 443, y: 170, lx: 352, ly: 170, label: "Internal heater fault — call technician" },
    ]},
    "PF": { tpl: "washer_front", fig: "FIG-WM-PF", brandLbl: "LG FRONT-LOAD", filterSide: "left", disp: "PF", title: "Power Failure Recovery", hl: ["power", "panel"], pins: [
      { x: 594, y: 202, lx: 612, ly: 170, label: "Check wall outlet & surge protector" },
      { x: 155, y: 54, lx: 155, ly: 32, label: "Press Start/Pause to resume cycle" },
    ]},
    "WASHER-ODOR-MOLD": { tpl: "washer_front", fig: "FIG-WM-MOLD", brandLbl: "FRONT-LOAD WASHER", filterSide: "left", disp: "TUB", title: "Gasket Biofilm, Drawer & Filter Clean", hl: ["gasket", "drawer", "filter"], pins: [
      { x: 155, y: 88, lx: 40, ly: 96, label: "Wipe rubber gasket folds dry" },
      { x: 96, y: 54, lx: 40, ly: 52, label: "Scrub detergent drawer (no bleach+vinegar!)" },
      { x: 98, y: 234, lx: 40, ly: 232, label: "Clean pump filter & leave door ajar" },
    ]},

    // --- DISHWASHER / AC / FRIDGE (4) ---
    "E15 / E23": { tpl: "dishwasher", fig: "FIG-DW-E15", title: "AquaStop Base Leak & Float Switch", hl: ["base", "float", "power"], pins: [
      { x: 96, y: 245, lx: 44, ly: 245, label: "Turn off breaker / unplug" },
      { x: 96, y: 210, lx: 44, ly: 196, label: "Close under-sink water valve" },
      { x: 349, y: 234, lx: 468, ly: 256, label: "Water in base pan — call technician" },
    ]},
    "E24": { tpl: "dishwasher", fig: "FIG-DW-E24", title: "Dishwasher Sump Filter & High Loop", hl: ["sump", "drainhose"], pins: [
      { x: 290, y: 220, lx: 140, ly: 162, label: "Lift & rinse bottom sump mesh filter" },
      { x: 452, y: 120, lx: 526, ly: 144, label: "Check drain hose loop & sink spigot" },
    ]},
    "CH05 / E5 / U4": { tpl: "ac_split", fig: "FIG-AC-CH05", title: "Indoor–Outdoor Communication Line", hl: ["breaker", "comm", "out_pcb"], pins: [
      { x: 128, y: 213, lx: 48, ly: 213, label: "Turn isolator/MCB OFF for 5 min" },
      { x: 322, y: 148, lx: 322, ly: 224, label: "3-core signal wire (no DIY opening!)" },
      { x: 555, y: 106, lx: 555, ly: 58, label: "Outdoor PCB check by AC technician" },
    ]},
    "Er FF / Er rF / 22E": { tpl: "fridge", fig: "FIG-FR-FF", title: "Freezer Evaporator Fan & Frost Path", hl: ["frost", "fan", "damper", "seal"], pins: [
      { x: 290, y: 80, lx: 168, ly: 34, label: "Ice buildup blocks cold airflow" },
      { x: 348, y: 58, lx: 472, ly: 58, label: "Evaporator fan behind rear panel" },
      { x: 293, y: 145, lx: 472, ly: 146, label: "Keep food away from air vent" },
      { x: 191, y: 170, lx: 98, ly: 198, label: "Check door seal closes tightly" },
    ]},

    // --- LAPTOP HARDWARE (8) ---
    "ASUS-WIFI-DROP": { tpl: "laptop_internal", fig: "FIG-LP-WIFI", title: "M.2 Wi-Fi Card & 40s EC Drain", hl: ["wifi", "powerbtn"], pins: [
      { x: 202, y: 212, lx: 80, ly: 244, label: "M.2 Wi-Fi card (MediaTek / Realtek)" },
      { x: 498, y: 170, lx: 560, ly: 130, label: "Hold Power 40s unplugged (EC reset)" },
      { x: 320, y: 84, lx: 320, ly: 60, label: "Disable sleep power-saving in Device Mgr" },
    ]},
    "ACER-BATT-PLUG": { tpl: "acer_pinhole", fig: "FIG-LP-BATT", title: "Acer Underside Reset Pinhole & Battery", hl: ["battery", "charger", "powerbtn"], pins: [
      { x: 452, y: 106, lx: 536, ly: 106, label: "Paperclip pinhole reset (4 sec, unplugged)" },
      { x: 320, y: 218, lx: 320, ly: 274, label: "Run powercfg /batteryreport (<30% = dead)" },
      { x: 56, y: 150, lx: 56, ly: 108, label: "Test original high-watt Acer AC adapter" },
    ]},
    "BATT-STUCK-0": { tpl: "laptop_internal", fig: "FIG-LP-0PCT", title: "0% Plugged-In Charging Path", hl: ["battery", "charger", "powerbtn"], pins: [
      { x: 56, y: 201, lx: 56, ly: 150, label: "Plug original brick straight into wall" },
      { x: 498, y: 170, lx: 560, ly: 130, label: "Hold Power 30s (unplugged EC drain)" },
      { x: 320, y: 232, lx: 320, ly: 278, label: "Reinstall ACPI Battery driver; check report" },
    ]},
    "MUX-BLACK-SCREEN": { tpl: "laptop_internal", fig: "FIG-LP-MUX", title: "dGPU MUX Switch & External Display", hl: ["gpu", "mux", "screen", "hdmi"], pins: [
      { x: 358, y: 172, lx: 358, ly: 112, label: "dGPU handshake hung in Ultimate mode" },
      { x: 498, y: 206, lx: 560, ly: 244, label: "Test external HDMI monitor" },
      { x: 498, y: 170, lx: 560, ly: 130, label: "Switch back to Hybrid/MSHybrid in BIOS" },
    ]},
    "USBC-PD-DEAD": { tpl: "laptop_internal", fig: "FIG-LP-PD", title: "USB-C / Thunderbolt PD Controller", hl: ["usbc", "charger", "powerbtn"], pins: [
      { x: 143, y: 167, lx: 70, ly: 114, label: "Unplug all docks & inspect port" },
      { x: 498, y: 170, lx: 560, ly: 130, label: "60s Power Drain resets frozen PD chip" },
      { x: 56, y: 201, lx: 56, ly: 256, label: "Test certified PD cable / second port" },
    ]},
    "LAPTOP-HINGE-CLICK": { tpl: "laptop_internal", fig: "FIG-LP-HINGE", title: "Hinge Brackets & LCD eDP Cable (STOP!)", hl: ["hinge", "lid", "screen"], pins: [
      { x: 209, y: 129, lx: 92, ly: 76, label: "Cracked hinge mount — DO NOT SUPERGLUE" },
      { x: 431, y: 129, lx: 548, ly: 76, label: "Do not force lid shut (protects LCD)" },
      { x: 320, y: 84, lx: 320, ly: 274, label: "Back up files & visit technician" },
    ]},
    "NO BOOTABLE DEVICE": { tpl: "laptop_internal", fig: "FIG-LP-BOOT", title: "NVMe SSD & BIOS Boot Order", hl: ["ssd", "powerbtn"], pins: [
      { x: 440, y: 212, lx: 544, ly: 244, label: "Check SSD detected inside BIOS (F2/Del)" },
      { x: 498, y: 170, lx: 560, ly: 130, label: "Disconnect USB drives & power-cycle" },
    ]},
    "MAC-STUCK-1PCT": { tpl: "laptop_internal", fig: "FIG-MAC-1PCT", title: "MacBook USB-C / MagSafe Power Check", hl: ["usbc", "charger", "battery"], pins: [
      { x: 56, y: 201, lx: 56, ly: 150, label: "Use official 60W–140W Mac charger" },
      { x: 143, y: 167, lx: 84, ly: 96, label: "Try a different USB-C / MagSafe port" },
      { x: 320, y: 232, lx: 320, ly: 278, label: "Check System Info → Power → Condition" },
    ]},

    // --- PC / OS / GPU ARCHITECTURE (16) ---
    "BSOD": { tpl: "bsod_screen", fig: "FIG-PC-BSOD", stopCode: "CRITICAL_PROCESS_DIED", title: "Windows Blue Screen (BSOD) & Recovery", hl: ["os", "driver", "update"], pins: [
      { x: 220, y: 236, lx: 220, ly: 274, label: "Photo/note the exact Stop Code line" },
      { x: 520, y: 46, lx: 520, ly: 24, label: "Boot Safe Mode (Shift + Restart)" },
      { x: 606, y: 145, lx: 622, ly: 145, label: "Undo recent driver or Windows patch" },
    ]},
    "VIDEO_TDR_FAILURE / TDR": { tpl: "bsod_screen", fig: "FIG-GPU-TDR", stopCode: "VIDEO_TDR_FAILURE", title: "Windows GPU Timeout Blue Screen", hl: ["driver", "os"], pins: [
      { x: 220, y: 236, lx: 220, ly: 274, label: "Press Win+Ctrl+Shift+B to reload GPU" },
      { x: 606, y: 145, lx: 622, ly: 145, label: "Clean install GPU driver (NVIDIA/AMD)" },
      { x: 520, y: 248, lx: 520, ly: 274, label: "Check laptop temps & SFC scan" },
    ]},
    "NVLDDMKM": { tpl: "bsod_screen", fig: "FIG-NV-CRSH", stopCode: "nvlddmkm.sys (NVIDIA)", title: "NVIDIA nvlddmkm.sys Crash Screen", hl: ["driver", "os"], pins: [
      { x: 220, y: 236, lx: 220, ly: 274, label: "Reload driver: Win+Ctrl+Shift+B" },
      { x: 606, y: 145, lx: 622, ly: 145, label: "Clean install NVIDIA Game Ready driver" },
      { x: 520, y: 248, lx: 520, ly: 274, label: "Remove GPU overclock & check temps" },
    ]},
    "AMDKMDAG / AMDWDDMG": { tpl: "bsod_screen", fig: "FIG-AMD-TDR", stopCode: "amdkmdag.sys (AMD)", title: "AMD Radeon Timeout Blue Screen", hl: ["driver", "os"], pins: [
      { x: 220, y: 236, lx: 220, ly: 274, label: "Clean install AMD Adrenalin WHQL" },
      { x: 606, y: 145, lx: 622, ly: 145, label: "Reset shader cache & turn off MPO" },
      { x: 520, y: 248, lx: 520, ly: 274, label: "Check GPU hotspot temperatures" },
    ]},
    "DXGI_ERROR_DEVICE_REMOVED / HUNG": { tpl: "laptop_software_gpu", fig: "FIG-DX-HUNG", title: "DirectX GPU Hang / Reset", hl: ["app", "driver", "reset"], pins: [
      { x: 79, y: 124, lx: 79, ly: 56, label: "Verify game files & try DX11 mode" },
      { x: 351, y: 124, lx: 351, ly: 56, label: "Update/clean-install GPU driver" },
      { x: 506, y: 223, lx: 506, ly: 276, label: "Disable overlays & GPU overclock" },
    ]},
    "CODE 43": { tpl: "laptop_software_gpu", fig: "FIG-DEV-43", title: "Device Manager Code 43 Fault", hl: ["driver", "hw"], pins: [
      { x: 351, y: 124, lx: 351, ly: 56, label: "Driver reported hardware fault" },
      { x: 134, y: 223, lx: 134, ly: 276, label: "Uninstall + clean-install official driver" },
      { x: 487, y: 124, lx: 487, ly: 56, label: "Tech check if Code 43 persists" },
    ]},
    "CODE 10": { tpl: "laptop_software_gpu", fig: "FIG-DEV-10", title: "Device Manager Code 10 Start Fail", hl: ["driver", "reset"], pins: [
      { x: 351, y: 124, lx: 351, ly: 56, label: "Update/rollback device driver" },
      { x: 320, y: 223, lx: 320, ly: 276, label: "Restart + EC power drain" },
    ]},
    "IRQL_NOT_LESS_OR_EQUAL": { tpl: "bsod_screen", fig: "FIG-BSOD-IRQL", stopCode: "IRQL_NOT_LESS_OR_EQUAL", title: "IRQL Kernel Driver / RAM Crash", hl: ["driver", "update"], pins: [
      { x: 606, y: 145, lx: 622, ly: 145, label: "Update/remove buggy driver or AV" },
      { x: 520, y: 248, lx: 520, ly: 274, label: "Run mdsched.exe & sfc /scannow" },
    ]},
    "DPC_WATCHDOG_VIOLATION": { tpl: "bsod_screen", fig: "FIG-BSOD-DPC", stopCode: "DPC_WATCHDOG_VIOLATION", title: "DPC Watchdog Driver / SSD Crash", hl: ["driver", "update"], pins: [
      { x: 606, y: 145, lx: 622, ly: 145, label: "Update NVMe SSD & SATA drivers" },
      { x: 520, y: 46, lx: 520, ly: 24, label: "Disable Fast Startup & update BIOS" },
    ]},
    "WHEA_UNCORRECTABLE_ERROR": { tpl: "bsod_screen", fig: "FIG-BSOD-WHEA", stopCode: "WHEA_UNCORRECTABLE_ERROR", title: "CPU / Hardware Fault Blue Screen", hl: ["os", "update"], pins: [
      { x: 220, y: 236, lx: 220, ly: 274, label: "Remove overclocks/undervolts now" },
      { x: 520, y: 248, lx: 520, ly: 274, label: "Back up data & schedule tech check" },
    ]},
    "0x80070005": { tpl: "laptop_software_gpu", fig: "FIG-WIN-0005", title: "Update Access Denied Permissions", hl: ["os", "update"], pins: [
      { x: 213, y: 124, lx: 213, ly: 56, label: "Run Windows Update Troubleshooter" },
      { x: 134, y: 223, lx: 134, ly: 276, label: "Pause 3rd-party AV & run sfc /scannow" },
    ]},
    "0x80070422": { tpl: "laptop_software_gpu", fig: "FIG-WIN-0422", title: "Windows Update Service Disabled", hl: ["os", "update"], pins: [
      { x: 213, y: 124, lx: 213, ly: 56, label: "Open services.msc → Windows Update" },
      { x: 134, y: 223, lx: 134, ly: 276, label: "Set Startup Type: Automatic → Start" },
    ]},
    "WIN11-UPDATE-AUDIO-CAM": { tpl: "laptop_software_gpu", fig: "FIG-WIN-24H2", title: "24H2 Audio, Mic & Webcam Privacy", hl: ["os", "driver", "out"], pins: [
      { x: 213, y: 124, lx: 213, ly: 56, label: "Re-enable Mic/Camera Privacy toggles" },
      { x: 351, y: 124, lx: 351, ly: 56, label: "Roll back audio driver in Device Mgr" },
      { x: 589, y: 124, lx: 560, ly: 56, label: "Check physical webcam kill-switch" },
    ]},
    "DNS_PROBE_FINISHED_NXDOMAIN": { tpl: "chrome_aw_snap", fig: "FIG-NET-DNS", errCode: "DNS_PROBE_FINISHED_NXDOMAIN", title: "Browser DNS Lookup Error Page", hl: ["repair"], pins: [
      { x: 231, y: 236, lx: 231, ly: 274, label: "Run ipconfig /flushdns & reboot router" },
      { x: 527, y: 76, lx: 527, ly: 28, label: "Switch DNS to 1.1.1.1 or 8.8.8.8" },
    ]},
    "KERNEL PANIC": { tpl: "laptop_software_gpu", fig: "FIG-MAC-KP", title: "macOS Kernel Panic Recovery", hl: ["os", "driver", "hw"], pins: [
      { x: 213, y: 124, lx: 213, ly: 56, label: "Disconnect hubs & boot Safe Mode" },
      { x: 351, y: 124, lx: 351, ly: 56, label: "Update macOS & remove old kexts" },
    ]},
    "FLASHING FOLDER (?)": { tpl: "mac_folder_q", fig: "FIG-MAC-FOLD", title: "MacBook Flashing Question Mark Folder", hl: ["update", "hw"], pins: [
      { x: 527, y: 50, lx: 527, ly: 28, label: "M1–M4: Hold Power → Options" },
      { x: 527, y: 232, lx: 527, ly: 266, label: "Intel Mac: Hold Cmd + R → Disk Utility" },
      { x: 255, y: 144, lx: 80, ly: 144, label: "Startup disk not found — run First Aid" },
    ]},

    // --- SMARTPHONES (10) ---
    "ERROR 4013 / ERROR 9": { tpl: "smartphone_external", fig: "FIG-PH-4013", title: "iPhone Restore Cable & DFU Check", hl: ["usbc", "charger", "keys"], pins: [
      { x: 495, y: 86, lx: 422, ly: 44, label: "Use original Apple USB cable (no hub)" },
      { x: 344, y: 120, lx: 394, ly: 140, label: "Force restart & update Finder/iTunes" },
      { x: 495, y: 200, lx: 580, ly: 200, label: "Plug direct into PC rear USB port" },
    ]},
    "FASTBOOT": { tpl: "xiaomi_fastboot", fig: "FIG-PH-FAST", title: "Xiaomi / Redmi FASTBOOT Bunny Screen", hl: ["keys", "vol"], pins: [
      { x: 320, y: 168, lx: 274, ly: 184, label: "Hold POWER 12–15s until vibration" },
      { x: 320, y: 122, lx: 274, ly: 102, label: "Make sure Volume Down isn't stuck" },
      { x: 528, y: 212, lx: 528, ly: 258, label: "Photos & data stay completely safe" },
    ]},
    "BOOTLOOP / RECOVERY": { tpl: "smartphone_external", fig: "FIG-PH-BOOT", title: "Force Restart & Safe Mode Exit", hl: ["keys", "screen"], pins: [
      { x: 344, y: 142, lx: 396, ly: 158, label: "Hold Power + Vol Down 10–15 sec" },
      { x: 344, y: 104, lx: 396, ly: 96, label: "Verify buttons aren't jammed by case" },
      { x: 155, y: 140, lx: 46, ly: 140, label: "Choose Reboot (never Wipe unless backed up)" },
    ]},
    "MOISTURE DETECTED": { tpl: "samsung_moisture", fig: "FIG-PH-WET", title: "Galaxy Water Drop Warning & Dry-Out", hl: ["usbc"], pins: [
      { x: 454, y: 101, lx: 584, ly: 101, label: "Air dry port-down 2–4 hrs (no heat!)" },
      { x: 531, y: 244, lx: 531, ly: 274, label: "Wireless charge safely while drying" },
    ]},
    "NO SIM / EMERGENCY CALLS ONLY": { tpl: "smartphone_external", fig: "FIG-PH-SIM", title: "SIM Tray Re-Seat & Network Toggle", hl: ["sim", "screen"], pins: [
      { x: 306, y: 181, lx: 256, ly: 214, label: "Eject tray, wipe gold contacts dry" },
      { x: 155, y: 120, lx: 46, ly: 120, label: "Toggle Airplane Mode ON 30s → OFF" },
    ]},
    "DF-DFERH-01 / PLAY STORE": { tpl: "smartphone_external", fig: "FIG-PH-PLAY", title: "Play Store Cache & Account Sync", hl: ["storage", "screen"], pins: [
      { x: 155, y: 136, lx: 44, ly: 136, label: "Clear Play Store Cache (keeps apps)" },
      { x: 155, y: 107, lx: 44, ly: 86, label: "Remove & re-add Google account if needed" },
    ]},
    "SYSTEM UI NOT RESPONDING": { tpl: "smartphone_external", fig: "FIG-PH-UI", title: "Launcher Freeze & Safe Mode Check", hl: ["keys", "storage"], pins: [
      { x: 344, y: 142, lx: 396, ly: 158, label: "Force restart device cleanly" },
      { x: 155, y: 136, lx: 44, ly: 136, label: "Free >10% storage & update apps" },
    ]},
    "OLED-GREEN-LINE": { tpl: "oled_green_line", fig: "FIG-PH-OLED", title: "OLED Green Line vs Screenshot Test", hl: ["oledline"], pins: [
      { x: 184, y: 138, lx: 64, ly: 138, label: "Line visible here = OLED flex fault" },
      { x: 520, y: 148, lx: 582, ly: 148, label: "No line in screenshot = hardware!" },
      { x: 172, y: 232, lx: 64, ly: 232, label: "Back up & visit service center" },
    ]},
    "PHONE-GHOST-TOUCH": { tpl: "smartphone_external", fig: "FIG-PH-TOUCH", title: "Digitizer, Charger Ripple & Swell Check", hl: ["touch", "charger", "battery"], pins: [
      { x: 495, y: 200, lx: 582, ly: 200, label: "Unplug cheap/noisy charger first" },
      { x: 155, y: 140, lx: 46, ly: 138, label: "Clean glass & test without protector" },
      { x: 325, y: 150, lx: 392, ly: 162, label: "Check side profile for swollen battery" },
    ]},
    "STORAGE-OTHER-BLOAT": { tpl: "smartphone_external", fig: "FIG-PH-STOR", title: "Reclaim Hidden 'Other' / Cache Storage", hl: ["storage"], pins: [
      { x: 155, y: 136, lx: 46, ly: 150, label: "Clear app Cache (never Clear Data!)" },
      { x: 155, y: 107, lx: 46, ly: 86, label: "Prune Telegram/WhatsApp forwarded media" },
    ]},

    // --- TV & AUDIO (2) ---
    "HDCP / NO SIGNAL": { tpl: "tv_hdmi", fig: "FIG-TV-HDMI", title: "HDMI Cable & HDCP Handshake Reset", hl: ["source", "cable", "hdcp", "power"], pins: [
      { x: 112, y: 139, lx: 112, ly: 66, label: "Power-cycle source & lower to 1080p/60Hz" },
      { x: 240, y: 139, lx: 240, ly: 84, label: "Swap certified HDMI 2.0/2.1 cable" },
      { x: 302, y: 139, lx: 368, ly: 194, label: "Reseat HDMI & match TV Input" },
      { x: 216, y: 250, lx: 112, ly: 250, label: "Unplug TV 60s to reset HDCP chip" },
    ]},
    "BT-HANDSFREE-MUFFLED": { tpl: "bluetooth_audio", fig: "FIG-BT-HFP", title: "Windows A2DP Stereo vs HFP Mono", hl: ["hfp", "mic"], pins: [
      { x: 318, y: 99, lx: 318, ly: 56, label: "Target: Keep A2DP high-quality stereo" },
      { x: 318, y: 198, lx: 318, ly: 252, label: "Uncheck Hands-Free Telephony in Win" },
      { x: 115, y: 184, lx: 115, ly: 244, label: "Set Discord/Zoom mic to laptop built-in" },
    ]},

    // --- v7.6 GAMING ERRORS (10) ---
    "DIRECTX-D3D": { tpl: "gaming_pipeline", fig: "FIG-GM-DX", title: "DirectX / D3D11 / D3D12 Pipeline", hl: ["dx", "gpu", "display"], pins: [
      { x: 472, y: 76, lx: 472, ly: 48, label: "Clean-install NVIDIA / AMD / Intel driver" },
      { x: 339, y: 76, lx: 339, ly: 48, label: "Test -dx11 launch option in Steam/Epic" },
      { x: 583, y: 148, lx: 583, ly: 174, label: "Disable overlays & select High-Perf GPU" },
      { x: 91, y: 246, lx: 91, ly: 274, label: "Verify game files & run sfc /scannow" },
    ]},
    "DLL-VCRUNTIME": { tpl: "gaming_pipeline", fig: "FIG-GM-DLL", title: "Visual C++ / Legacy DirectX Runtimes", hl: ["anticheat", "launcher", "storage"], pins: [
      { x: 204, y: 76, lx: 204, ly: 48, label: "Install official VC++ x64 AND x86" },
      { x: 73, y: 76, lx: 73, ly: 48, label: "Never download single DLLs from web" },
      { x: 91, y: 246, lx: 91, ly: 274, label: "Run DirectX End-User Runtime Web Setup" },
    ]},
    "VAN-9001": { tpl: "valorant_van", fig: "FIG-GM-VAN", title: "Valorant VAN 9001 & BIOS/VGC Fix", hl: ["anticheat", "thermal", "launcher"], pins: [
      { x: 508, y: 46, lx: 508, ly: 26, label: "services.msc → vgc → Auto → Start" },
      { x: 508, y: 148, lx: 400, ly: 148, label: "Enable TPM 2.0 + Secure Boot (UEFI)" },
      { x: 508, y: 248, lx: 508, ly: 274, label: "Back up BitLocker key before BIOS" },
    ]},
    "EAC-BE-ERR": { tpl: "gaming_pipeline", fig: "FIG-GM-EAC", title: "Easy Anti-Cheat / BattlEye Service Check", hl: ["anticheat", "launcher", "storage"], pins: [
      { x: 73, y: 76, lx: 73, ly: 48, label: "Verify game files in Steam / Epic / EA" },
      { x: 204, y: 76, lx: 204, ly: 48, label: "Run EasyAntiCheat Setup → Repair" },
      { x: 91, y: 246, lx: 91, ly: 274, label: "Close RGB / Cheat Engine / VPN apps" },
      { x: 243, y: 246, lx: 243, ly: 274, label: "Delete EasyAntiCheat.sys for Error 30005" },
    ]},
    "STEAM-DISK-ERR": { tpl: "steam_disk_err", fig: "FIG-GM-STM", title: "Steam Disk Write Error & Library Fix", hl: ["launcher", "storage"], pins: [
      { x: 509, y: 48, lx: 509, ly: 26, label: "Restart Steam as Administrator" },
      { x: 509, y: 147, lx: 404, ly: 147, label: "Settings → Storage → Repair Folder" },
      { x: 509, y: 244, lx: 509, ly: 274, label: "Clear Download Cache + ≥20 GB free" },
    ]},
    "FPS-STUTTER": { tpl: "gaming_pipeline", fig: "FIG-GM-FPS", title: "FPS, dGPU Selection & Thermal Path", hl: ["gpu", "thermal", "display"], pins: [
      { x: 550, y: 246, lx: 550, ly: 274, label: "Plug in AC charger & clear vents" },
      { x: 472, y: 76, lx: 472, ly: 48, label: "Select High-Perf dGPU in Win Graphics" },
      { x: 583, y: 76, lx: 583, ly: 48, label: "Switch Fullscreen + close Task Mgr hogs" },
    ]},
    "PING-LOSS": { tpl: "gaming_pipeline", fig: "FIG-GM-PNG", title: "Online Game Ping & Packet Loss Path", hl: ["network", "launcher"], pins: [
      { x: 243, y: 246, lx: 243, ly: 274, label: "Test Ethernet / 5 GHz + nearest region" },
      { x: 73, y: 76, lx: 73, ly: 48, label: "Pause Steam/cloud downloads" },
      { x: 91, y: 246, lx: 91, ly: 274, label: "ipconfig /flushdns & netsh winsock reset" },
    ]},
    "OUT-OF-VRAM": { tpl: "gaming_pipeline", fig: "FIG-GM-VRM", title: "UE5 Shader Compile & Pagefile Path", hl: ["dx", "gpu", "storage", "thermal"], pins: [
      { x: 550, y: 246, lx: 550, ly: 274, label: "Intel 13/14th Gen: Update BIOS microcode" },
      { x: 91, y: 246, lx: 91, ly: 274, label: "Set System-managed Pagefile on SSD" },
      { x: 339, y: 76, lx: 339, ly: 48, label: "Reset GPU shader cache & recompile" },
    ]},
    "CTRL-NO-INPUT": { tpl: "controller_gamepad", fig: "FIG-GM-CTR", title: "Gamepad USB-C Port & Drift Test", hl: ["input"], pins: [
      { x: 250, y: 71, lx: 112, ly: 48, label: "Use USB DATA cable (not charge-only)" },
      { x: 288, y: 172, lx: 356, ly: 266, label: "Check joy.cpl for off-center drift" },
      { x: 610, y: 155, lx: 622, ly: 155, label: "Use Steam Input OR DS4Win (not both)" },
    ]},
    "GAME-NO-LAUNCH": { tpl: "gaming_pipeline", fig: "FIG-GM-LCH", title: "Game Launch, Display Mode & Config", hl: ["launcher", "display", "storage"], pins: [
      { x: 583, y: 76, lx: 583, ly: 48, label: "Press Alt+Enter on black screen w/ audio" },
      { x: 73, y: 76, lx: 73, ly: 48, label: "Verify files & disable overlays" },
      { x: 91, y: 246, lx: 91, ly: 274, label: "Rename Config → .bak (keep Saves!)" },
    ]},

    // --- v7.6 SOFTWARE & OS ERRORS (8) ---
    "ERR-AW-SNAP": { tpl: "chrome_aw_snap", fig: "FIG-SW-WEB", errCode: "OUT_OF_MEMORY", title: "Chrome 'Aw, Snap!' & SSL Fix", hl: ["app", "repair", "runtime"], pins: [
      { x: 527, y: 46, lx: 527, ly: 26, label: "Set Date/Time Auto (fixes SSL)" },
      { x: 527, y: 149, lx: 438, ly: 149, label: "Test Incognito & disable extensions" },
      { x: 527, y: 252, lx: 527, ly: 274, label: "Memory Saver + Clear Cache (keep PW)" },
    ]},
    "OFFICE-ERR": { tpl: "office_err_win", fig: "FIG-SW-OFF", title: "Office 'Unlicensed Product' & Repair", hl: ["safemode", "runtime", "app"], pins: [
      { x: 520, y: 42, lx: 520, ly: 22, label: "Run winword /safe (check add-ins)" },
      { x: 520, y: 149, lx: 422, ly: 149, label: "Sign out & back in under File → Account" },
      { x: 520, y: 256, lx: 520, ly: 276, label: "Quick / Online Repair (docs stay safe)" },
    ]},
    "WIN-UPD-0x8007": { tpl: "software_stack", fig: "FIG-SW-UPD", title: "Windows Update & Component Store Repair", hl: ["service", "repair", "io"], pins: [
      { x: 556, y: 78, lx: 556, ly: 48, label: "Keep ≥20–25 GB free on C: drive" },
      { x: 320, y: 246, lx: 320, ly: 274, label: "Run DISM /RestoreHealth & sfc /scannow" },
      { x: 252, y: 78, lx: 252, ly: 48, label: "Reset SoftwareDistribution cache" },
    ]},
    "AUDIO-CRACKLE": { tpl: "software_stack", fig: "FIG-SW-AUD", title: "Windows Audio Service & Sample Rate", hl: ["service", "io", "repair"], pins: [
      { x: 252, y: 78, lx: 252, ly: 48, label: "Restart Windows Audio in services.msc" },
      { x: 556, y: 78, lx: 556, ly: 48, label: "Set 24-bit / 48000 Hz (Enhancements Off)" },
      { x: 320, y: 246, lx: 320, ly: 274, label: "Turn off Exclusive Mode + rear USB port" },
    ]},
    "USB-DESC-FAIL": { tpl: "software_stack", fig: "FIG-SW-USB", title: "USB Descriptor Handshake & Controller", hl: ["io", "service", "monitor"], pins: [
      { x: 556, y: 78, lx: 556, ly: 48, label: "Plug straight into rear motherboard USB" },
      { x: 252, y: 78, lx: 252, ly: 48, label: "Disable USB Selective Suspend in Power" },
      { x: 517, y: 246, lx: 517, ly: 274, label: "Uninstall Unknown USB & Scan Changes" },
    ]},
    "DISK-100-PCT": { tpl: "taskmgr_disk_100", fig: "FIG-SW-DSK", title: "Task Manager 100% Disk Culprits", hl: ["service", "io"], pins: [
      { x: 404, y: 66, lx: 422, ly: 32, label: "Click Disk header to sort highest" },
      { x: 522, y: 46, lx: 522, ly: 24, label: "Stop/disable SysMain in services.msc" },
      { x: 522, y: 250, lx: 522, ly: 274, label: "Check SMART health & keep ≥15% free" },
    ]},
    "PORT-IN-USE": { tpl: "software_stack", fig: "FIG-SW-PRT", title: "Port Binding (EADDRINUSE) & Permissions", hl: ["runtime", "monitor", "app"], pins: [
      { x: 517, y: 246, lx: 517, ly: 274, label: "netstat -ano (Win) / lsof -i (Mac/Linux)" },
      { x: 410, y: 78, lx: 410, ly: 48, label: "Kill ONLY stuck app PID (never PID 4)" },
      { x: 92, y: 78, lx: 92, ly: 48, label: "Avoid Program Files for dev projects" },
    ]},
    "MEET-AV-ERR": { tpl: "zoom_meet_cam", fig: "FIG-SW-CAM", title: "Webcam Shutter & Zoom/Teams Self-View", hl: ["io", "service"], pins: [
      { x: 134, y: 78, lx: 28, ly: 78, label: "Slide physical webcam shutter open" },
      { x: 52, y: 200, lx: 28, ly: 200, label: "Press Fn + F6/F8 or side cam switch" },
      { x: 470, y: 224, lx: 470, ly: 272, label: "Enable OS Privacy & close OBS/Discord" },
    ]},
  };

  function resolveSpec(data) {
    const code = data && (data.detected_error_code || data.code || "");
    if (code && SPECS[code]) return SPECS[code];

    // Fuzzy code prefix match (e.g., "OE" or "dE")
    if (code) {
      const cu = String(code).toUpperCase().trim();
      const found = Object.entries(SPECS).find(([k]) => {
        const parts = k.toUpperCase().split("/").map((x) => x.trim());
        return k.toUpperCase() === cu || parts.includes(cu);
      });
      if (found) return found[1];
    }

    // Fallback by machine category so EVERY custom/unlisted device also gets a crisp technical diagram
    const cat = String((data && data.category_id) || (data && data.category) || "").toLowerCase();
    const dev = String((data && data.device_name) || (data && data.brands) || "").toLowerCase();
    if (/washer|wash|laundry/.test(dev)) {
      const isRightFilter = /samsung|bosch|siemens|ifb|whirlpool|bauknecht|miele/.test(dev);
      const bLbl = /samsung/.test(dev) ? "SAMSUNG FRONT-LOAD" : (/bosch|siemens/.test(dev) ? "BOSCH / SIEMENS" : "FRONT-LOAD WASHER");
      return {
        tpl: "washer_front",
        fig: "FIG-WM-GEN",
        brandLbl: bLbl,
        filterSide: isRightFilter ? "right" : "left",
        disp: isRightFilter ? "5E" : "OE",
        title: isRightFilter ? "Front-Load Washer Filter (Bottom-Right)" : "Front-Load Washer Filter (Bottom-Left)",
        hl: ["filter", "inlet", "power"],
        pins: [
          { x: 594, y: 202, lx: 612, ly: 170, label: "Unplug before checking parts" },
          isRightFilter
            ? { x: 212, y: 234, lx: 294, ly: 234, label: "Bottom-RIGHT drain filter door" }
            : { x: 98, y: 234, lx: 42, ly: 218, label: "Bottom-LEFT drain filter door" },
          { x: 530, y: 72, lx: 465, ly: 48, label: "Water inlet tap & screen" },
        ],
      };
    }
    if (/dish/.test(dev)) {
      return SPECS["E24"];
    }
    if (/\bac\b|air cond|split/.test(dev)) {
      return SPECS["CH05 / E5 / U4"];
    }
    if (/fridge|refrigerator/.test(dev)) {
      return SPECS["Er FF / Er rF / 22E"];
    }
    if (cat === "appliance") {
      return { tpl: "washer_front", fig: "FIG-APP-GEN", title: "Appliance External Inspection Zones", hl: ["filter", "inlet", "power"], pins: [
        { x: 594, y: 202, lx: 612, ly: 170, label: "Unplug safely before checking" },
        { x: 98, y: 235, lx: 46, ly: 218, label: "Accessible filter / trap" },
        { x: 530, y: 76, lx: 465, ly: 52, label: "External water / hose supply" },
      ]};
    }
    const isSwSym = Boolean(data && (data.is_software_symptom || data.is_followup || (data.device_intel && (data.device_intel.is_software_symptom || data.device_intel.is_pure_software))));
    const symTxt = String((data && (data.user_query || (data.parsed_device && data.parsed_device.symptom) || "")) || "").toLowerCase();
    const isPhysicalSym = /\b(charge|charging|charger|usb-?c|port|cable|water|liquid|wet|moisture|drop|cracked|screen\s+damage|swollen|dead|won'?t\s+turn\s+on|not\s+turning\s+on|no\s+power|boot|power|button|hinge|bezel|speaker|mic|fan|overheat|hot|smell|burn|spark)\b/.test(symTxt);
    if (!isSwSym && isPhysicalSym && (cat === "phone" || /phone|iphone|galaxy|xiaomi|redmi|honor|huawei|pixel|nothing|fairphone|redmagic|oneplus|blackberry/.test(dev))) {
      return { tpl: "smartphone_external", fig: "FIG-PH-GEN", title: "Smartphone External Inspection Points (External Only)", hl: ["usbc", "keys", "charger"], pins: [
        { x: 344, y: 142, lx: 396, ly: 158, label: "Force restart (Power / Vol Down)" },
        { x: 495, y: 86, lx: 422, ly: 44, label: "Inspect USB-C port (dry, lint-free)" },
        { x: 495, y: 200, lx: 582, ly: 200, label: "Test certified original charger" },
      ]};
    }
    if (cat === "laptop" || /laptop|asus|acer|dell|alienware|lenovo|msi|hp|macbook|amd|nvidia|intel|windows|pc/.test(dev)) {
      return { tpl: "laptop_internal", fig: "FIG-LP-GEN", title: "Laptop Hardware & Port Quick Check", hl: ["charger", "powerbtn", "fan"], pins: [
        { x: 56, y: 201, lx: 56, ly: 150, label: "Verify original AC adapter & outlet" },
        { x: 498, y: 170, lx: 560, ly: 130, label: "30–40s EC / Power button reset" },
        { x: 206, y: 170, lx: 120, ly: 96, label: "Keep cooling intake vents clear" },
      ]};
    }
    if (cat === "tv" || /tv|hdmi|monitor/.test(dev)) {
      return SPECS["HDCP / NO SIGNAL"];
    }
    if (cat === "audio" || /bud|airpod|headphone|bluetooth|speaker/.test(dev)) {
      return SPECS["BT-HANDSFREE-MUFFLED"];
    }
    if (cat === "gaming" || /steam|valorant|fortnite|directx|vanguard|anti[\s-]?cheat|gamepad|controller|fps|unreal/.test(dev)) {
      return SPECS["DIRECTX-D3D"];
    }
    if (cat === "software" || /chrome|edge|office|word|excel|zoom|teams|windows update|eaddrinuse/.test(dev)) {
      return SPECS["ERR-AW-SNAP"];
    }
    return {
      tpl: "generic_device",
      fig: "FIG-GEN-01",
      title: "Universal Safe Troubleshooting Flow",
      hl: ["power", "cable", "soft"],
      pins: [
        { x: 103, y: 138, lx: 103, ly: 66, label: "Safe power-cycle (unplug 60s)" },
        { x: 256, y: 138, lx: 256, ly: 66, label: "External cables, ports & filters" },
        { x: 413, y: 138, lx: 413, ly: 66, label: "Note error code or blinking LED" },
        { x: 552, y: 138, lx: 552, ly: 66, label: "Stop & visit authorized tech" },
      ],
    };
  }

  function renderDiagramHtml(data, opts = {}) {
    const spec = resolveSpec(data);
    const sev = (data && (data.status || data.severity)) || "answered";
    const normSev = sev === "escalate" ? "escalate" : (sev === "caution" ? "caution" : "ok");
    const SOFT_TPLS = new Set(["gaming_pipeline", "software_stack", "bsod_screen", "chrome_aw_snap", "valorant_van", "steam_disk_err", "taskmgr_disk_100", "controller_gamepad", "office_err_win", "zoom_meet_cam"]);
    const isSoftTpl = SOFT_TPLS.has(spec.tpl);
    const sevLabel =
      normSev === "escalate"
        ? "TECHNICIAN / STOP"
        : normSev === "caution"
          ? (isSoftTpl ? "CAUTION / ADMIN" : "UNPLUG / CAUTION")
          : (isSoftTpl ? "SAFE SOFTWARE" : "SAFE EXTERNAL");
    const tplFn = TEMPLATES[spec.tpl] || TEMPLATES.generic_device;
    const svg = `
      <svg class="bp-svg" viewBox="${VB}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="${esc(spec.fig)}: ${esc(spec.title)}">
        <defs>
          <pattern id="bpGrid" width="20" height="20" patternUnits="userSpaceOnUse">
            <path d="M 20 0 L 0 0 0 20" fill="none" class="bp-grid-line" stroke-width="0.6" />
          </pattern>
        </defs>
        <rect width="640" height="300" fill="url(#bpGrid)" />
        ${tplFn(spec.hl || [], normSev, spec)}
        ${drawPins(spec.pins, normSev)}
      </svg>`;

    const legendHtml = (spec.pins || [])
      .map(
        (p, i) => `
        <button type="button" class="bp-leg-item" data-pin="${i + 1}">
          <span class="bp-leg-num ${pinColor(normSev)}">${i + 1}</span>
          <span class="bp-leg-txt">${esc(p.label)}</span>
        </button>`
      )
      .join("");

    const compactCls = opts.compact ? " bp-compact" : "";
    return `
      <figure class="bp-card${compactCls}" data-fig="${esc(spec.fig)}">
        <div class="bp-head">
          <div class="bp-head-left">
            <span class="bp-fig">${esc(spec.fig)}</span>
            <span class="bp-title">${esc(spec.title)}</span>
          </div>
          <div class="bp-head-right">
            <span class="bp-sev ${pinColor(normSev)}">${esc(sevLabel)}</span>
            ${opts.hideZoom ? "" : `<button type="button" class="bp-zoom-btn" title="Open full-size blueprint">&#10530; Zoom</button>`}
          </div>
        </div>
        <div class="bp-canvas">${svg}</div>
        <div class="bp-legend">${legendHtml}</div>
      </figure>`;
  }

  function wireDiagramInteractions(rootEl, onZoom) {
    if (!rootEl) return;
    rootEl.querySelectorAll(".bp-card").forEach((card) => {
      const selectPin = (num) => {
        card.querySelectorAll(".bp-pin-group, .bp-leg-item").forEach((el) => {
          el.classList.toggle("active", el.dataset.pin === String(num));
        });
        // Pulse matching checklist step inside the same message if present
        const host = card.closest(".msg-body, .tut-details");
        if (host) {
          host.querySelectorAll(".step-check-item").forEach((li, idx) => {
            li.classList.toggle("bp-step-focus", idx + 1 === Number(num));
          });
        }
      };
      card.querySelectorAll(".bp-pin-group, .bp-leg-item").forEach((el) => {
        el.addEventListener("click", () => selectPin(el.dataset.pin));
        el.addEventListener("keydown", (e) => {
          if (e.key === "Enter" || e.key === " ") {
            e.preventDefault();
            selectPin(el.dataset.pin);
          }
        });
      });
      const zoomBtn = card.querySelector(".bp-zoom-btn");
      if (zoomBtn && typeof onZoom === "function") {
        zoomBtn.addEventListener("click", () => {
          onZoom(card.querySelector(".bp-head-left")?.innerText || "Technical Diagram", card.querySelector(".bp-canvas")?.innerHTML || "", card.querySelector(".bp-legend")?.innerHTML || "");
        });
      }
    });
  }

  window.CeleronovaDiagrams = {
    SPECS,
    COUNT: Object.keys(SPECS).length,
    resolveSpec,
    renderDiagramHtml,
    wireDiagramInteractions,
  };
})();
