"""Fact-checked technician engineering rundowns for Celeronova v8.1.

All OEM part numbers, cross-compatible battery codes, socket revisions, and
electrical ranges listed here were cross-checked against manufacturer specs
and distributor catalogs. Where a part code depends on regional SKU or revision,
this module explicitly instructs technicians to verify the physical label
rather than guessing.
"""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional


ACCURACY_DISCLAIMER = (
    "Educational reference only — not an official manufacturer service manual or CAD file. "
    "Hardware revisions, connector pinouts, voltages (120 V vs 230 V AC), and spare-part SKUs vary by "
    "region and production batch. Always verify exact model/SKU on the device label and follow OEM "
    "service procedures before ordering parts or opening equipment."
)


# Fact-checked model hardware notes, verified OEM part codes, cross-compatibles & warnings
MODEL_BENCH_NOTES: List[tuple[str, Dict[str, Any]]] = [
    (
        r"s24\s*ultra|s928",
        {
            "model_label": "Samsung Galaxy S24 Ultra (SM-S928 family)",
            "dimensions": "162.3 × 79.0 × 8.6 mm · 232 g · Grade-2 Titanium frame",
            "key_parts": (
                "Main PBA (top), SUB PBA (bottom USB-C), IF SUB CtC FPCB (left), "
                "Display CtC FPCB (right), Digitizer FPCB, Spen DET FPCB, Batt FPCB, "
                "5000 mAh Li-ion (3.88 V / 19.40 Wh)"
            ),
            "bench_tip": (
                "Disconnect Batt FPCB FIRST before pulling Display CtC or IF SUB CtC flex cables. "
                "Check regional model (SM-S928B/DS Intl, SM-S928U/U1 US, SM-S928W CA, SM-S928N KR, SM-S9280 CN/HK) "
                "because antenna/mmWave brackets & SUB PBA revisions differ."
            ),
            "compatible_parts": {
                "batteries": [
                    "OEM Battery: EB-BS928ABY (Service Pack GH82-33387A) — 3.88 V, 5000 mAh typical.",
                    "Always match connector polarity & BMS IC; avoid uncertified high-mAh aftermarket cells.",
                ],
                "sockets_boards": [
                    "SUB PBA Charging Board (Intl SM-S928B): GH96-16497A — DO NOT assume cross-fit with US SM-S928U (mmWave/bracket diff).",
                    "Main-to-Sub CtC Ribbon: GH82-33391A · NFC/Wireless Coil: GH97-29540A · Speaker/Antenna: GH97-29538A · Buzzer: GH96-16562A.",
                ],
                "upgrades_alts": [
                    "USB-C port-only micro-soldering avoids replacing full SUB PBA when CC1/CC2 pads are intact.",
                    "Swap pull-tab adhesive & back-glass gasket to help preserve dust/splash resistance (not guaranteed IP68 post-repair).",
                ],
                "fault_cause_chain": "No charge / moisture alert → check lint/salt on USB-C CC1/CC2 → isolate SUB PBA → inspect IF SUB CtC FPCB → test Batt FPCB/OVP IC on Main PBA.",
            },
        },
    ),
    (
        r"s24\+|s24\s*plus|s926",
        {
            "model_label": "Samsung Galaxy S24+ (SM-S926 family)",
            "dimensions": "158.5 × 75.9 × 7.7 mm · 196 g · Armor Aluminum",
            "key_parts": "Main PBA (top), SUB PBA (bottom), IF SUB CtC FPCB, Display CtC FPCB, 4900 mAh Li-ion",
            "bench_tip": "Verify SM-S926B / N / T / U1 / V / W SKU before ordering sub-board or antenna flex.",
            "compatible_parts": {
                "batteries": [
                    "OEM Battery: EB-BS926ABY (4900 mAh typical — fits SM-S926 regional variants).",
                ],
                "sockets_boards": [
                    "Model-specific SM-S926 SUB PBA USB-C board (verify revision suffix B/U/W printed on board before ordering).",
                ],
                "upgrades_alts": [
                    "Replace NFC/Qi adhesive pad carefully if lifted during back-glass entry.",
                ],
                "fault_cause_chain": "Intermittent charging → test cable/5V-9V PD → inspect SUB PBA port → reseat CtC flex → verify EB-BS926ABY cell voltage.",
            },
        },
    ),
    (
        r"\bs24\b|s921",
        {
            "model_label": "Samsung Galaxy S24 (SM-S921 family)",
            "dimensions": "147.0 × 70.6 × 7.6 mm · 167 g · Armor Aluminum",
            "key_parts": "Compact Main PBA, SUB PBA (USB-C), CtC FPCB, 3880 mAh rated / 4000 mAh typical Li-ion (3.88 V)",
            "bench_tip": "15.3 mm shorter & 8.4 mm narrower than S24 Ultra — parts are NOT interchangeable with S24+ or S24 Ultra.",
            "compatible_parts": {
                "batteries": [
                    "OEM Battery: EB-BS921ABY / cross-ref EB-BS922ABY (3.88 V, 3880 mAh rated / 4000 mAh typical, ~15.06–15.13 Wh).",
                ],
                "sockets_boards": [
                    "SM-S921 USB-C SUB PBA (match regional B/U/U1/W/E/N SKU printed on original board).",
                ],
                "upgrades_alts": [
                    "Ultrasonic in-display fingerprint sensor requires optical-free clean bonding if replacing display frame.",
                ],
                "fault_cause_chain": "Fast drain / shutdown → check battery voltage & ESR via dumpsys → inspect SUB PBA draw → verify no VPH_PWR leak on Main PBA.",
            },
        },
    ),
    (
        r"a55|a35|a54|a34|a25",
        {
            "model_label": "Samsung Galaxy A55 / A35 / A54 / A34 / A25 family",
            "dimensions": "A55 5G: 161.1 × 77.4 × 8.2 mm · 213 g · Key Island frame",
            "key_parts": "Mainboard, Sub-PBA USB-C, long center CtC flex, 5000 mAh Li-ion (3.88 V), optical UD fingerprint sensor",
            "bench_tip": "Verify exact A-series SKU (e.g. SM-A556B vs SM-A556E) — screens & SUB PBAs differ across A34/A35/A54/A55 even when the battery matches!",
            "compatible_parts": {
                "batteries": [
                    "Cross-compatible OEM Battery: EB-BA546ABY (Service Pack GH82-34311A / GH82-31204A, 3.88 V, 5000 mAh) — documented cross-fit across Galaxy A55 (A556), A54 (A546), A35 (A356), A34 (A346), and A25 (A256).",
                ],
                "sockets_boards": [
                    "Charging SUB PBA is model-specific (do NOT mix A546/A556/A356 SUB PBAs without matching PCB revision).",
                ],
                "upgrades_alts": [
                    "Always verify old vs new battery B2B connector alignment before pressing down.",
                ],
                "fault_cause_chain": "No charge → clean USB-C pocket lint → test 5V/9V draw → swap SUB PBA → check center CtC ribbon & EB-BA546ABY voltage.",
            },
        },
    ),
    (
        r"m35|m15|m34|f15",
        {
            "model_label": "Samsung Galaxy M35 / M15 / F15 / M34 (6000 mAh family)",
            "dimensions": "M35 5G: 162.3 × 78.6 × 9.1 mm · 222 g · Thick 6000 mAh chassis",
            "key_parts": "Main PBA, Sub-PBA USB-C, 6000 mAh battery, side-mounted FP/power flex (on select models)",
            "bench_tip": "Confirm original battery code printed on the cell — M35/F15/M15 use EB-BM156ABY whereas M34 5G (SM-M346B) lists EB-BM146ABY (GH82-31349A).",
            "compatible_parts": {
                "batteries": [
                    "Galaxy M35 5G / F15 5G / M15 5G: EB-BM156ABY (6000 mAh) — verify exact connector against original cell!",
                    "Galaxy M34 5G (M346B): EB-BM146ABY (GH82-31349A / GH82-32103A, 6000 mAh).",
                ],
                "sockets_boards": [
                    "Model-specific USB-C charging SUB PBA; inspect side-button FP ribbon near mid-frame clips during disassembly.",
                ],
                "upgrades_alts": [
                    "Check charging IC draw BEFORE blaming battery if a fresh pack drains or fails to charge.",
                ],
                "fault_cause_chain": "Won't turn on / charging warning → ensure battery B2B click-seated → verify SUB PBA output → test cell open-circuit voltage.",
            },
        },
    ),
    (
        r"iphone\s*16\s*pro\s*max",
        {
            "model_label": "Apple iPhone 16 Pro Max (A3084 / A3295 / A3296 / A3297)",
            "dimensions": "163.0 × 77.6 × 8.25 mm · 227 g · Grade-5 Titanium",
            "key_parts": "Dual-layer stacked Logic Board, L-shaped 4685 mAh Li-ion, MagSafe coil, USB-C port flex, Taptic Engine, Camera Control",
            "bench_tip": "Verify regional model in Settings → General → About: A3084 (US/PR mmWave), A3295 (ME/select), A3296 (India/Global), A3297 (China). Disconnect battery FIRST.",
            "compatible_parts": {
                "batteries": [
                    "iPhone 16 Pro Max uses a steel-cased/adhesive L-shaped 4685 mAh cell — use exact A16PM part matching regional housing; run iOS Repair Assistant for pairing/health calibration.",
                ],
                "sockets_boards": [
                    "USB-C charging flex differs by region/SIM-tray cavity (US eSIM-only A3084 vs nano-SIM tray A3296/A3297).",
                ],
                "upgrades_alts": [
                    "Replace display & rear-glass perimeter adhesive seals on every reassembly.",
                ],
                "fault_cause_chain": "Error 4013 / bootloop → rule out cable/host USB & DFU restore → isolate front proximity/earpiece flex → suspect NAND/sandwich board interposer.",
            },
        },
    ),
    (
        r"iphone\s*16\b|\biphone\b",
        {
            "model_label": "Apple iPhone 16 (reference — verify exact model A-number)",
            "dimensions": "iPhone 16: 147.6 × 71.6 × 7.8 mm · 170 g · 3561 mAh typical",
            "key_parts": "Compact Logic Board, vertical dual-camera module, electrically-releasable battery adhesive (iPhone 16/16 Plus), USB-C flex",
            "bench_tip": "Verify exact A-number in Settings → General → About before ordering ANY battery, screen, or USB-C flex.",
            "compatible_parts": {
                "batteries": [
                    "iPhone 16 standard (3561 mAh) uses model-specific battery — NOT interchangeable with 16 Plus, 16 Pro, or 15 series.",
                ],
                "sockets_boards": [
                    "USB-C port flex varies by model & SIM-tray vs eSIM-only housing.",
                ],
                "upgrades_alts": [
                    "Note iPhone 16 non-Pro uses low-voltage electrical battery adhesive release — apply regulated DC carefully per Apple Self Service Manual.",
                ],
                "fault_cause_chain": "No charge / Error 4013 → test certified USB-C cable directly into rear PC port → inspect USB-C pins → isolate logic-board USB controller.",
            },
        },
    ),
    (
        r"oneplus\s*12",
        {
            "model_label": "OnePlus 12 (PJD110 / CPH2573 / CPH2581 / CPH2583)",
            "dimensions": "164.3 × 75.8 × 9.2 mm · 220 g · Hasselblad left-offset dial",
            "key_parts": "Stacked PCB, dual vapor chamber, dual-cell 5400 mAh (7.82 V) SuperVOOC battery, USB-C sub-board",
            "bench_tip": "Dual-cell pack charges via split rails — confirm BOTH cell halves & flex pins when diagnosing sudden shutdowns or slow SuperVOOC.",
            "compatible_parts": {
                "batteries": [
                    "Cross-compatible OEM Battery: BLPA25 (7.82 V dual-cell, 5400 mAh typical, OnePlus code 621035000060) — documented cross-fit with Realme GT 5 Pro (RMX3888) and OnePlus 12 (PJD110/CPH2573/CPH2581/CPH2583).",
                ],
                "sockets_boards": [
                    "Verify exact CPH25xx / PJD110 charging board & RF coax layout before ordering.",
                ],
                "upgrades_alts": [
                    "Always test genuine 100 W SuperVOOC cable/brick first — generic PD adapters cap charging wattage.",
                ],
                "fault_cause_chain": "Slow charge / 1% stuck → test SuperVOOC cable & brick → inspect USB-C D+/CC pins → verify BLPA25 dual-cell balance.",
            },
        },
    ),
    (
        r"fairphone\s*5|fairphone",
        {
            "model_label": "Fairphone 5 (FP5 — Modular Repairable Design)",
            "dimensions": "161.6 × 75.8 × 9.6 mm · 212 g · Zero-glue modular chassis",
            "key_parts": "Removable battery, modular USB-C port, individual camera blocks, OLED display, speaker/earpiece (Phillips #00)",
            "bench_tip": "Zero adhesive back cover — swap individual modules directly after removing the battery pack. Supports 30 W QC 4+ (no wireless charging).",
            "compatible_parts": {
                "batteries": [
                    "OEM Removable Battery: F5BATT-1ZW-WW1 (3.87 V, 4200 mAh, 15.5 Wh, rated 1,150+ cycles).",
                ],
                "sockets_boards": [
                    "Modular USB-C Port assembly (swap as drop-in module — zero micro-soldering needed).",
                ],
                "upgrades_alts": [
                    "Official Fairphone spare modules preserve warranty & repairability.",
                ],
                "fault_cause_chain": "No charge → remove F5BATT-1ZW-WW1 → clean gold contacts → swap modular USB-C block → verify cable & QC4+ brick.",
            },
        },
    ),
    (
        r"asus\s*(tuf|rog)|asus",
        {
            "model_label": "ASUS TUF / ROG Gaming Laptop (verify exact FA/FX/G-model)",
            "dimensions": "Typical 15.6\" (e.g. FA506): ~359 × 256 × 22.8–24.5 mm",
            "key_parts": "Dual-fan heatpipe array, M.2 Key-E Wi-Fi slot (MediaTek MT7921/MT7922 or Realtek), 2× M.2 NVMe, 2× SO-DIMM, Li-Po battery",
            "bench_tip": "On many TUF A15/F15 boards, the M.2 Wi-Fi card sits beneath the primary NVMe SSD — thermal soak causes dropouts.",
            "compatible_parts": {
                "batteries": [
                    "Verify exact ASUS battery part code printed on original pack (e.g. C31Nxxxx / C41Nxxxx) & voltage/Wh before ordering — never rely on 'TUF A15' alone across model years!",
                ],
                "sockets_boards": [
                    "M.2 2230 Key-E WLAN slot (standard PCIe + USB BT) · Barrel DC-IN or USB-C PD controller (on newer models).",
                ],
                "upgrades_alts": [
                    "Verified Wi-Fi drop-in upgrades for MediaTek MT7921/MT7922: Intel AX200NGW (Wi-Fi 6), Intel AX210NGW (Wi-Fi 6E — works on BOTH AMD & Intel!), or Intel BE200NGW (Wi-Fi 7 — check BIOS support). DO NOT use Intel AX201/AX211 (CNVio2) on AMD laptops!",
                    "Adding a thin thermal pad or moving primary OS NVMe to the secondary M.2 bay reduces Wi-Fi heat soak.",
                ],
                "fault_cause_chain": "Wi-Fi vanishes after sleep → 40s EC drain → disable Windows power-saving → inspect IPEX antennas → swap MT7921 → AX210NGW.",
            },
        },
    ),
    (
        r"acer|nitro|aspire",
        {
            "model_label": "Acer Aspire / Nitro Laptop (verify exact AN/A-model SKU)",
            "dimensions": "Verify exact chassis code on bottom sticker (e.g. A515-xx / AN515-xx)",
            "key_parts": "Underside EC battery-reset pinhole switch, Li-Po pack (SMBus BATT_DET), barrel DC-IN jack, charger IC",
            "bench_tip": "Unplug AC, press underside pinhole 4s with paperclip, wait 30s before reconnecting charger to clear EC latch-up.",
            "compatible_parts": {
                "batteries": [
                    "Match exact Acer AP18/AP19/AP20 battery code printed on the internal pack (voltage & pin count differ across revisions even within the same Aspire/Nitro series!).",
                ],
                "sockets_boards": [
                    "Verify barrel DC-IN plug outer/inner diameter (3.0×1.1 mm / 5.5×1.7 mm etc.) & watt rating (45W/65W/135W/180W+) on original brick.",
                ],
                "upgrades_alts": [
                    "Original high-watt Acer barrel charger required for full charging under load; weak USB-C PD bricks may trigger battery drain while plugged in.",
                ],
                "fault_cause_chain": "Only runs plugged in → 4s pinhole EC reset → powercfg /batteryreport → measure DC-IN rail vs BATT+ → check SMBus/charger IC.",
            },
        },
    ),
    (
        r"lg.*wash|wash.*lg",
        {
            "model_label": "LG Front-Load Direct Drive Washer (filter BOTTOM-LEFT)",
            "dimensions": "Standard EU/IN ~600 × 850 × 565 mm (verify model nameplate)",
            "key_parts": "Front-LEFT coin trap & drain pump, Direct Drive BLDC stator + Hall/RPS sensor, inlet solenoids, door lock",
            "bench_tip": "ALWAYS check voltage rating on the pump sticker before measuring or ordering: 120 VAC (North America) vs 230 VAC (India/EU) have completely different coil resistances!",
            "compatible_parts": {
                "batteries": [
                    "N/A (AC mains appliance — verify 120 V / 60 Hz vs 230 V / 50 Hz nameplate!).",
                ],
                "sockets_boards": [
                    "Drain Pump Motor (120 VAC NA models): 4681EA2001T (80 W — cross-replaces 4681EA1007G, 4681EA1007D, 4681EA2001D, 4681EA2001N, 4681EA2001U, LP2001T, 2003273, AP5328388). India/EU 230 V models require 230 V pump SKU!",
                    "Rotor Position / Hall Sensor (LE fix): 6501KW2002A (cross-replaces 1268238, AP4440680; verify clip length — some models need 6501KW2001B!).",
                    "Front-Load Door Lock reference: EBF61315801 (confirm exact model suffix).",
                ],
                "upgrades_alts": [
                    "Reuse original volute pump housing when swapping motor-only drain pump cartridges to save cost.",
                ],
                "fault_cause_chain": "OE no drain → clean bottom-LEFT trap → check impeller & hose kink → verify pump coil Ω (open/OL = replace) → check PCB Triac AC output.",
            },
        },
    ),
    (
        r"samsung.*wash|ecobubble|wash.*samsung",
        {
            "model_label": "Samsung EcoBubble Front-Load Washer (filter BOTTOM-RIGHT)",
            "dimensions": "Standard ~600 × 850 × 550 mm (verify model nameplate)",
            "key_parts": "Front-RIGHT debris filter & pump, Digital Inverter PCB (resin-sealed), NTC thermistor, door interlock, MEMS balance sensor",
            "bench_tip": "CHECK NAMEPLATE VOLTAGE: NA 120 V pump DC31-00054A measures ~14 Ω winding. India/EU 230 V Askoll-style synchronous pumps typically read ~150–250 Ω!",
            "compatible_parts": {
                "batteries": [
                    "N/A (AC mains appliance — match 120 V vs 230 V supply & drain-pump watt rating).",
                ],
                "sockets_boards": [
                    "Drain Pump (120 VAC NA models): DC31-00054A / AP4202690 (~14 Ω winding verified; inspect impeller shaft for cracked magnet!).",
                    "India/EU 230 V models: match exact DC31-/DC97- code printed on original pump & EcoBubble housing.",
                ],
                "upgrades_alts": [
                    "Check harness spade terminals for moisture corrosion before condemning main PCB or pump.",
                ],
                "fault_cause_chain": "5E/5C no drain → clear bottom-RIGHT filter → check hose & standpipe → measure pump winding (14 Ω 120V / ~150–250 Ω 230V) → test PCB output.",
            },
        },
    ),
    (
        r"bosch|siemens",
        {
            "model_label": "Bosch / Siemens Front-Load / Dishwasher (filter BOTTOM-RIGHT)",
            "dimensions": "Standard 600 × 848 × 590 mm (verify E-Nr inside door rim!)",
            "key_parts": "Lower-RIGHT pump cap + emergency hose, AquaStop inlet solenoid, base-pan styrofoam float microswitch",
            "bench_tip": "Always record the exact E-Nr and FD code laser-etched inside the door rim — Bosch/Siemens parts change mid-generation.",
            "compatible_parts": {
                "batteries": [
                    "N/A (AC mains appliance — verify E-Nr label & 230 V/50 Hz vs 120 V/60 Hz).",
                ],
                "sockets_boards": [
                    "Order exact drain pump, AquaStop hose, or base float switch by E-Nr lookup — do NOT cross-swap visually similar pumps across series.",
                ],
                "upgrades_alts": [
                    "Check impeller radial play before reassembly; worn bushings stall intermittently under hot water load.",
                ],
                "fault_cause_chain": "E18 / E15 → drain via emergency tube → clear lower-RIGHT pump cap → inspect AquaStop base pan → test pump winding & float switch.",
            },
        },
    ),
]


CATEGORY_DEFAULTS: Dict[str, Dict[str, Any]] = {
    "phone": {
        "subsystem": "Main PBA / SUB PBA / Battery & CtC FPCB Power Path",
        "probable_faults": [
            "Loose/oxidized CtC FPCB board-to-board connector (IF SUB or Display)",
            "Shorted VPH_PWR / VBAT decoupling cap or failing PMIC / OVP charging IC",
            "Degraded Li-ion cell (high ESR causing brownout shutdowns under load)",
        ],
        "measurements": [
            "USB-C inline amp meter: check 5V/9V PD negotiation & stable ≥1.5A draw",
            "Diode mode on USB-C CC1/CC2 & D+/D- lines vs known-good reference",
            "Open-circuit Li-ion check: ~3.7–4.35 V nominal; <3.0 V indicates deep-discharge BMS lock",
        ],
        "cli_tools": [
            "adb shell dumpsys battery  # cycle count, temp, voltage (mV)",
            "adb shell dumpsys thermalservice  # thermal throttling zones",
            "Samsung *#0*# hardware test (touch / OLED / sensors) · *#9900# SysDump",
        ],
        "esd_warning": "ESD wrist strap mandatory. Disconnect Batt FPCB BEFORE unseating Display/Camera/Sub FPCBs. Never pry swollen Li-ion cells with metal tools.",
        "compatible_parts": {
            "batteries": [
                "Always match the exact printed OEM battery model code (e.g. Samsung EB-*, Xiaomi BM*/BN*, OnePlus BLP*, Fairphone F5BATT-*) and nominal voltage (3.85–3.88 V single-cell vs 7.6–7.82 V dual-cell!).",
            ],
            "sockets_boards": [
                "Verify regional SKU suffix before ordering any USB-C SUB PBA (mmWave/antenna layouts often differ between Intl / US / CN versions).",
            ],
            "upgrades_alts": [
                "USB-C jack-only swap works when SUB PBA IC & traces are healthy; full SUB PBA swap is faster and avoids moisture-damaged passives.",
            ],
            "fault_cause_chain": "No power / no charge → rule out cable & lint → inline amp meter → inspect SUB PBA → verify CtC ribbon → test battery cell → check Main PBA PMIC/OVP.",
        },
    },
    "laptop": {
        "subsystem": "EC / Power-Rail Delivery / Thermal / M.2 PCIe Bus",
        "probable_faults": [
            "EC / CMOS latch-up requiring battery + AC disconnect drain",
            "Thermal paste dry-out or dust-clogged fin stack causing throttling/TDR",
            "M.2 Key-E Wi-Fi card instability (MediaTek/Realtek) or NVMe link reset",
        ],
        "measurements": [
            "DC-IN rail: verify rated adapter voltage (commonly 19–20 V) steady under load",
            "Check USB-C PD negotiation contract (e.g. 20V / 3.25–5A on supported laptops)",
            "Battery wear report: compare Full Charge vs Design Capacity (<40% = replace pack)",
        ],
        "cli_tools": [
            "powercfg /batteryreport /output %TEMP%\\batt.html",
            "sfc /scannow && DISM /Online /Cleanup-Image /RestoreHealth",
            "Get-PnpDevice -Status Error | Format-Table -AutoSize  (PowerShell)",
        ],
        "esd_warning": "Unplug AC brick AND disconnect internal battery harness BEFORE touching RAM, NVMe, Wi-Fi card, or eDP display connector (eDP backlight fuse blows if live!).",
        "compatible_parts": {
            "batteries": [
                "Match exact printed OEM battery code, cell count (3-cell ~11.4 V vs 4-cell ~15.4 V), screw ears, and cable length — never mix across sub-models.",
            ],
            "sockets_boards": [
                "Confirm DC-IN barrel diameter/center-pin wattage ID or USB-C PD controller IC before ordering replacement jack/board.",
            ],
            "upgrades_alts": [
                "For standard M.2 2230 Key-E PCIe Wi-Fi slots (non-CNVio), Intel AX210NGW (Wi-Fi 6E) works on both AMD & Intel. Avoid Intel AX201/AX211 (CNVio2) on AMD boards!",
            ],
            "fault_cause_chain": "No boot / battery fault → EC reset → check adapter rail → verify battery report → test RAM single-stick → inspect VRM/charger IC.",
        },
    },
    "gaming": {
        "subsystem": "Graphics Pipeline (DX12/Vulkan → Driver → Kernel Anti-Cheat → VRAM/PSU)",
        "probable_faults": [
            "Kernel driver timeout / TDR (nvlddmkm / amdkmdag) or corrupted shader cache",
            "TPM 2.0 / Secure Boot / UEFI mismatch blocking Ring-0 anti-cheat (vgc / EAC)",
            "Transient PSU rail droop (PCIe 8-pin / 12V-2x6) or unstable XMP/EXPO RAM timings",
        ],
        "measurements": [
            "Log GPU core, hotspot (ΔT < 20°C typical target), VRAM temps, and +12 V rail droop under load",
            "Verify TPM 2.0 state (tpm.msc) and Secure Boot (msinfo32 / Confirm-SecureBootUEFI)",
            "Check Event Viewer System log for Display 4101, Kernel-Power 41, or WHEA-Logger 19",
        ],
        "cli_tools": [
            "msinfo32  # BIOS Mode=UEFI, Secure Boot State=On",
            "sc query vgc && sc config vgc start= auto",
            "mdsched.exe  # Windows Memory Diagnostic (or MemTest86 USB)",
        ],
        "esd_warning": "Back up 48-digit BitLocker recovery key BEFORE toggling TPM, CSM, or Secure Boot in BIOS. Power off PSU switch before reseating PCIe GPU / RAM.",
        "compatible_parts": {
            "batteries": [
                "Desktop CMOS coin cell: CR2032 (3 V lithium) — dead cell resets BIOS/TPM/Secure Boot settings!",
            ],
            "sockets_boards": [
                "Use only the PSU brand's exact modular PCIe / 12V-2x6 cables — mixing modular cables across PSU brands can DESTROY GPU/drives!",
            ],
            "upgrades_alts": [
                "Ensure PCIe 8-pin power uses separate cables (avoid daisy-chaining high-TDP GPUs).",
            ],
            "fault_cause_chain": "Crash/TDR/VAN error → verify UEFI/TPM/BitLocker → clean GPU driver → check temps & PSU rails → test single RAM stick.",
        },
    },
    "software": {
        "subsystem": "User-Mode Process / OS Service Control Manager / Storage & Network Stack",
        "probable_faults": [
            "Corrupt DLL/runtime registration, broken service ACL, or stuck background updater",
            "High I/O queue saturation (SysMain, Defender, failing NVMe/HDD SMART sectors)",
            "Conflicting Winsock LSP, stale DNS resolver cache, or TLS/system-clock skew",
        ],
        "measurements": [
            "Check SMART health attributes (05 Reallocated, C5 Pending, E7 SSD Wear)",
            "Inspect Resource Monitor Disk Queue Length (>2 sustained = I/O bottleneck)",
            "Capture Event ID (1000 App Error, 1001 BugCheck, 0x8007xxxx Update)",
        ],
        "cli_tools": [
            "Get-PhysicalDisk | Select FriendlyName,HealthStatus,MediaType",
            "netsh winsock reset && ipconfig /flushdns && ipconfig /registerdns",
            "netstat -ano | findstr :PORT  # identify conflicting PID before kill",
        ],
        "esd_warning": "Software changes only — still create a System Restore Point and back up %AppData% / save files before resetting apps.",
        "compatible_parts": {
            "batteries": ["If system clock keeps losing time/TLS breaks on reboot, replace desktop CMOS CR2032 (3 V) battery."],
            "sockets_boards": ["Check SATA data cable/M.2 standoff & heatsink contact if SMART CRC errors climb."],
            "upgrades_alts": ["HDD stuck at 100% Disk → cloning OS to a DRAM-cached SATA or NVMe SSD permanently fixes I/O bottleneck."],
            "fault_cause_chain": "Slow/crash → check Task Manager & Event Viewer → verify SMART health → repair SFC/DISM → update runtimes (VC++ x64/x86).",
        },
    },
    "appliance": {
        "subsystem": "AC Mains / Relay-Triac Control PCB / Electromechanical Actuators & Sensors",
        "probable_faults": [
            "Stalled drain pump winding, open stator coil, or jammed rotor impeller",
            "Failed door-interlock switch, NTC thermistor drift, or fouled pressure tube",
            "Tripped base-pan AquaStop/flood microswitch or burnt heater relay solder joint",
        ],
        "measurements": [
            "UNPLUG MAINS FIRST! Check nameplate voltage (120 V NA vs 230 V IN/EU): 120 V pumps ~12–20 Ω; 230 V synchronous pumps ~150–250 Ω!",
            "Heater element typically ~20–35 Ω (>1 MΩ to earth); NTC thermistor drops Ω smoothly when warmed.",
            "Inlet solenoid valve coil resistance: check ~2–5 kΩ (OL = open coil).",
        ],
        "cli_tools": [
            "Enter OEM diagnostic/test mode (model-specific) to cycle valves, pump, and heater",
            "Inspect main PCB for bulging electrolytics, blown MOV varistor, or darkened relay pins",
        ],
        "esd_warning": "MAINS VOLTAGE HAZARD (120/230 V AC) + WATER! Physically unplug, discharge inverter DC-bus caps ≥5 min, and verify chassis earthing post-repair.",
        "compatible_parts": {
            "batteries": ["N/A (AC mains appliance — ALWAYS match regional 120 V/60 Hz vs 230 V/50 Hz rating!)."],
            "sockets_boards": ["Order pump, valve, thermistor & PCB strictly by full model/serial/E-Nr nameplate sticker."],
            "upgrades_alts": ["Clean harness spade connectors & replace leaking shaft seals/gaskets alongside water-damaged pumps."],
            "fault_cause_chain": "Error code → external tap/filter/hose check → drain water safely → verify winding Ω vs nameplate voltage → check PCB Triac/relay.",
        },
    },
    "washer": {
        "subsystem": "Drain/Inlet Hydraulics · BLDC Motor / Hall Sensor · Heater & Main PCB",
        "probable_faults": [
            "Debris-jammed drain impeller, kinked hose, or open synchronous drain-pump coil",
            "Hall/tacho sensor drop, unbalanced suspension dampers, or worn door interlock",
            "Failed heater element / NTC drift or base-pan leak sensor activation",
        ],
        "measurements": [
            "UNPLUG MAINS FIRST! Drain pump Ω depends on mains voltage: 120 V NA ~12–20 Ω (e.g. DC31-00054A ≈14 Ω) vs 230 V IN/EU ~150–250 Ω!",
            "Heater element ~20–35 Ω (>1 MΩ to ground — any leakage trips RCD/GFCI).",
            "Hall/RPS sensor DC supply & pulse check on Direct Drive stator harness.",
        ],
        "cli_tools": [
            "LG front-load filter: BOTTOM-LEFT · Smart Diagnosis / QT test mode",
            "Samsung front-load filter: BOTTOM-RIGHT · Service test mode",
            "Bosch/Siemens filter: BOTTOM-RIGHT · verify E-Nr laser-etched inside door rim",
        ],
        "esd_warning": "MAINS 120/230 V + STANDING WATER HAZARD. Physically unplug, drain residual water via emergency tube first, and verify chassis earth continuity.",
        "compatible_parts": {
            "batteries": ["N/A (AC mains appliance — match voltage & Hz on nameplate!)."],
            "sockets_boards": ["LG 120 V pump 4681EA2001T / Hall 6501KW2002A (verify 6501KW2001B clip variant); Samsung 120 V pump DC31-00054A. For 230 V India/EU models, use exact regional pump SKU."],
            "upgrades_alts": ["Inspect shock absorbers/suspension rods when recurring UE/UB unbalanced errors occur on empty/balanced loads."],
            "fault_cause_chain": "No drain → filter trap (LG=L, Samsung/Bosch=R) → drain hose kink/height → pump winding Ω → PCB Triac AC output.",
        },
    },
    "tv": {
        "subsystem": "SMPS Power Board → Mainboard SoC → T-Con / LVDS-eDP → Backlight LEDs",
        "probable_faults": [
            "HDCP 2.2/2.3 handshake drop or marginal HDMI TMDS clock on uncertified cable",
            "Backlight LED strip open-circuit (audio present, faint image visible with flashlight)",
            "T-Con VGH/VGL gate-driver fault or swollen SMPS standby caps",
        ],
        "measurements": [
            "Flashlight screen test separates backlight LED fault from mainboard/T-Con",
            "Verify SMPS standby rail (3.3V/5V/12V) and BL_ON / DIM enable signals",
            "Test certified Ultra High Speed HDMI 2.1 cable directly bypassing AVR/splitter",
        ],
        "cli_tools": [
            "Source PC: Win+P / Display Settings → test 1080p 60Hz RGB 8-bit",
            "Disable HDMI-CEC / VRR temporarily during handshake fault isolation",
        ],
        "esd_warning": "HIGH VOLTAGE: SMPS primary bulk capacitors retain 320–400 V DC after unplugging! Discharge safely & never touch LED inverter terminals live.",
        "compatible_parts": {
            "batteries": ["Remote control: verify AAA/AA or CR2032 cell before troubleshooting IR receiver."],
            "sockets_boards": ["Match exact TV panel code + Mainboard/T-Con/SMPS board BN94-/EAX/etc. part sticker — identical TV model names can ship with different panels!"],
            "upgrades_alts": ["Always replace full backlight LED strip sets together to avoid uneven brightness & early repeat burnout."],
            "fault_cause_chain": "No signal/black screen → HDMI cable/input swap → flashlight test → SMPS standby rail → T-Con / LED strip test.",
        },
    },
    "audio": {
        "subsystem": "Bluetooth RF Stack (A2DP Stereo vs HFP Mono) · DAC/Amp · Li-ion Charging Case",
        "probable_faults": [
            "Windows Hands-Free Telephony (HFP/SCO 8/16 kHz) hijacking A2DP 48 kHz channel",
            "Oxidized pogo charging pins on TWS stem/case preventing charge negotiation",
            "Ear-tip acoustic mesh clogged with wax reducing SPL by 10–20 dB",
        ],
        "measurements": [
            "Case pogo pin output: ~5.0 V DC when lid opened; inspect for spring-pin sag",
            "Compare Windows Playback device: (Stereo) vs (Hands-Free AG Audio)",
        ],
        "cli_tools": [
            "Windows: control.exe mmsys.cpl  # Disable Hands-Free Telephony in Device Properties",
            "Check BT codec negotiation (SBC / AAC / aptX / LDAC) in Developer Options",
        ],
        "esd_warning": "Keep liquids/metal tools away from speaker driver voice-coil diaphragms; clean mesh dry with soft brush only.",
        "compatible_parts": {
            "batteries": ["TWS coin/pouch cells (e.g. CP1254/ZeniPower) must match EXACT diameter, height & 3.7–3.85 V chemistry — verify label before soldering."],
            "sockets_boards": ["Inspect USB-C charge-case board for dry solder joints & pogo-pin debris."],
            "upgrades_alts": ["Clean mesh & replace silicone ear-tips first — solves most muffled/low-volume complaints without disassembly."],
            "fault_cause_chain": "Muffled/dead bud → check A2DP vs HFP mode → clean mesh & pogo pins → measure 5V case pins → inspect cell voltage.",
        },
    },
}


# Targeted per-code technician overrides
CODE_TECH_OVERRIDES: Dict[str, Dict[str, Any]] = {
    "OLED-GREEN-LINE": {
        "subsystem": "OLED Panel → COF (Chip-on-Flex) Gate/Source Bond → Display CtC FPCB",
        "probable_faults": [
            "Thermal-stress delamination or micro-crack on COF bonding strip along bottom OLED chin",
            "Damaged/oxidized Display CtC FPCB or B2B pin (less common — typically causes grouped lines or flicker)",
        ],
        "measurements": [
            "Screenshot isolation: absent in saved PNG = confirmed post-framebuffer hardware (panel/COF/flex)",
            "Check thermal exposure history (often appears after heavy load / OTA update heat near bottom flex)",
        ],
        "bench_tip": "Full OLED panel assembly swap is the standard durable repair; COF laser re-bonding requires specialized factory equipment.",
    },
    "MOISTURE DETECTED": {
        "subsystem": "SUB PBA USB-C Port → CC1/CC2 & SBU Moisture-Detection Impedance Network",
        "probable_faults": [
            "Conductive mineral/salt residue bridging CC1/CC2 or SBU pins to GND inside USB-C port",
            "Corroded USB-C shield pins or shorted OVP/moisture resistor on SUB PBA",
        ],
        "measurements": [
            "Microscope-inspect USB-C tongue pins for green copper-oxide deposits",
            "Diode-mode impedance check on CC1/CC2/SBU vs known-good SUB PBA",
            "After 99% IPA scrub + cool air dry, clear USBSettings app cache",
        ],
        "bench_tip": "If warning persists dry after IPA cleaning, swap the SUB PBA (match exact regional SKU — e.g. SM-S928B GH96-16497A vs SM-S928U).",
    },
    "ACER-BATT-PLUG": {
        "subsystem": "DC-IN → Charger IC → BMS / Battery Pack",
        "probable_faults": [
            "BMS deep-discharge lockout or degraded Li-ion cell (<2.8 V/cell or unbalanced pack)",
            "EC latch-up requiring 4-sec underside battery-reset pinhole press",
            "Failing input MOSFET or SMBus SDA/SCL battery sense fault",
        ],
        "measurements": [
            "Unplug AC, press underside pinhole 4s; wait 30s before reconnecting original charger",
            "Verify rated DC-IN voltage & BATT+ rail (~11.1–16.8 V charged, pack-dependent)",
            "Check powercfg /batteryreport Full Charge vs Design Capacity",
        ],
        "bench_tip": "Confirm original watt-rating Acer brick — undersized USB-C chargers may not charge under load.",
    },
    "ASUS-WIFI-DROP": {
        "subsystem": "M.2 Key-E WLAN Card (MediaTek MT7921/MT7922 · Realtek RTL8852) · PCIe ASPM",
        "probable_faults": [
            "PCIe Link State Power Management / Modern Standby (S0ix) hang after sleep",
            "Thermal soak from primary NVMe SSD mounted next to/above Wi-Fi slot",
        ],
        "measurements": [
            "Check Event Viewer for Netwtw / mtkwl6ex Event ID 5002 / 5007",
            "Disable Power Management sleep toggle & PCIe ASPM",
            "Inspect IPEX antenna snaps (MAIN/AUX) for strain or loose seating",
        ],
        "bench_tip": "Verified upgrade for chronic MT7921/MT7922 drops: Intel AX210NGW (Wi-Fi 6E, non-CNVio — AMD & Intel compatible). Never buy AX201/AX211 (CNVio2) for AMD.",
    },
    "VAN-9001": {
        "subsystem": "UEFI Firmware → TPM 2.0 (fTPM/PTT) → Secure Boot PK → Vanguard (vgc)",
        "probable_faults": [
            "Legacy CSM enabled or Secure Boot in Setup/User mode without Factory Keys enrolled",
            "AMD fTPM / Intel PTT disabled after BIOS reset or vgc service set to Manual/Stopped",
        ],
        "measurements": [
            "msinfo32: verify BIOS Mode = UEFI & Secure Boot State = On",
            "tpm.msc: verify Specification Version 2.0 & TPM ready",
            "sc query vgc: verify STATE 4 RUNNING & AUTO_START",
        ],
        "bench_tip": "ALWAYS export the 48-digit BitLocker recovery key before toggling fTPM/CSM/Secure Boot.",
    },
    "OE": {
        "subsystem": "LG Front-Load Drain Path (Lower-LEFT Filter → Synchronous Pump → Standpipe)",
        "probable_faults": [
            "Impeller stalled by coins/hairpins inside lower-LEFT pump chamber",
            "Open pump winding, worn rotor bushing, or PCB pump Triac open",
        ],
        "measurements": [
            "UNPLUG MAINS! Check nameplate voltage: 120 V NA pump (4681EA2001T) ≈12–20 Ω vs 230 V IN/EU pump ≈150–250 Ω (OL = dead winding).",
            "Confirm standpipe height (60–100 cm typical per LG manual) to avoid siphoning.",
        ],
        "bench_tip": "LG front-load filter is behind the bottom-LEFT flap.",
    },
    "5E / 5C": {
        "subsystem": "Samsung Front-Load Drain Path (Lower-RIGHT Filter → Pump → Pressure Tube)",
        "probable_faults": [
            "Blocked lower-RIGHT debris filter, impeller obstruction, or open pump coil",
            "Resin-potted PCB Triac fault or clogged pressure-switch air dome",
        ],
        "measurements": [
            "UNPLUG MAINS! Check pump voltage: 120 V NA pump (DC31-00054A) ≈14 Ω vs 230 V IN/EU pump ≈150–250 Ω.",
        ],
        "bench_tip": "Samsung front-load debris filter is behind the bottom-RIGHT access panel.",
    },
}


def build_technician_notes(
    tutorial: Optional[Dict[str, Any]],
    device_name: str = "",
    category_id: str = "",
    error_code: str = "",
) -> Dict[str, Any]:
    """Build a fact-checked, bench-ready technician rundown dict with compatible parts."""
    cat = (category_id or (tutorial or {}).get("category") or "").lower()
    dev_l = (device_name or "").lower()
    code_key = (error_code or (tutorial or {}).get("code") or "").strip()

    if not cat:
        if re.search(r"wash|ecobubble|lg.*wash|bosch|siemens", dev_l):
            cat = "washer"
        elif re.search(r"fridge|ac\b|air cond|dish", dev_l):
            cat = "appliance"
        elif re.search(r"tv|hdmi|monitor", dev_l):
            cat = "tv"
        elif re.search(r"bud|airpod|headphone|bluetooth|speaker", dev_l):
            cat = "audio"
        elif re.search(r"valorant|steam|fortnite|game|gpu|directx|vanguard|eac|controller", dev_l):
            cat = "gaming"
        elif re.search(r"chrome|edge|office|word|excel|zoom|teams|windows update|disk 100", dev_l):
            cat = "software"
        elif re.search(r"iphone|samsung|galaxy|xiaomi|redmi|poco|huawei|honor|vivo|pixel|nothing|redmagic|fairphone|oneplus|phone", dev_l):
            cat = "phone"
        else:
            cat = "laptop"

    base = dict(CATEGORY_DEFAULTS.get(cat, CATEGORY_DEFAULTS["laptop"]))
    override = CODE_TECH_OVERRIDES.get(code_key)
    if override:
        for k in ("subsystem", "probable_faults", "measurements", "bench_tip"):
            if k in override:
                base[k] = override[k]

    model_info: Optional[Dict[str, Any]] = None
    hay = f"{dev_l} {(tutorial or {}).get('brands', '').lower()}"
    for pat, info in MODEL_BENCH_NOTES:
        if re.search(pat, hay, re.I):
            model_info = info
            break

    compatible_parts = (
        (model_info or {}).get("compatible_parts")
        or base.get("compatible_parts")
        or {}
    )

    return {
        "mode": "technician",
        "code": code_key or "GENERAL",
        "subsystem": base.get("subsystem", "Primary Hardware / Firmware Path"),
        "probable_faults": base.get("probable_faults", []),
        "measurements": base.get("measurements", []),
        "cli_tools": base.get("cli_tools", []),
        "compatible_parts": compatible_parts,
        "esd_warning": base.get("esd_warning", "Follow standard ESD & mains-isolation procedures."),
        "bench_tip": base.get("bench_tip", ""),
        "model_info": {
            "model_label": model_info["model_label"],
            "dimensions": model_info["dimensions"],
            "key_parts": model_info["key_parts"],
            "bench_tip": model_info.get("bench_tip", ""),
        } if model_info else None,
        "accuracy_disclaimer": ACCURACY_DISCLAIMER,
    }
