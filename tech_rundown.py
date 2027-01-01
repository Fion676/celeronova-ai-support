"""Structured technician engineering rundowns for Celeronova v8.0.

Provides deep, bench-ready diagnostic notes (subsystems, probable failing
IC/FPCB/rails, measurement checkpoints, CLI/service-menu tools, ESD/safety
warnings, and model-specific part-ID tips) when the user switches Celeronova
from Normal User (layman) mode to Technician mode.
"""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional


# Model-specific hardware / repair-bench notes (verified part & layout tips)
MODEL_BENCH_NOTES: List[tuple[str, Dict[str, str]]] = [
    (
        r"s24\s*ultra|s928",
        {
            "model_label": "Samsung Galaxy S24 Ultra (SM-S928)",
            "dimensions": "162.3 × 79.0 × 8.6 mm · 232 g · Titanium frame",
            "key_parts": "Main PBA (top), SUB PBA (bottom USB-C — B/U variants NOT interchangeable!), IF SUB CtC FPCB (left), Display CtC FPCB (right), Digitizer FPCB, Spen DET FPCB, Batt FPCB, 5000 mAh cell",
            "bench_tip": "Always disconnect Batt FPCB first before pulling Display CtC or IF SUB CtC flex cables. Check SM-S928B vs SM-S928U revision before ordering SUB PBA (GH96-16497A).",
        },
    ),
    (
        r"s24\+|s24\s*plus|s926",
        {
            "model_label": "Samsung Galaxy S24+ (SM-S926)",
            "dimensions": "158.5 × 75.9 × 7.7 mm · 196 g · Armor Aluminum",
            "key_parts": "Main PBA (top), SUB PBA (bottom), IF SUB CtC FPCB, Display CtC FPCB, 4900 mAh Li-ion, NFC/Qi coil pad",
            "bench_tip": "Back-glass heat ~75°C; watch NFC wireless-charging pad glue near the top camera rings.",
        },
    ),
    (
        r"\bs24\b|s921",
        {
            "model_label": "Samsung Galaxy S24 (SM-S921)",
            "dimensions": "147.0 × 70.6 × 7.6 mm · 167 g · Armor Aluminum",
            "key_parts": "Compact Main PBA, SUB PBA, single/dual CtC FPCB routing, 4000 mAh battery, ultrasonic UD FP sensor",
            "bench_tip": "Noticeably shorter/narrower than S24 Ultra (15.3 mm shorter). Unplug Batt FPCB before touching Display/SUB FPCBs.",
        },
    ),
    (
        r"a55|a35|a54|a\s*series",
        {
            "model_label": "Samsung Galaxy A-Series (e.g. A55 5G)",
            "dimensions": "161.1 × 77.4 × 8.2 mm · 213 g · Key Island frame",
            "key_parts": "Exynos Mainboard, Sub-PBA charging board, long center CtC flex across 5000 mAh battery, optical UD FP module",
            "bench_tip": "Verify Key Island side-flex clearance during frame swap; optical FP requires calibration after panel replacement.",
        },
    ),
    (
        r"m35|m15|m55|m34|m\s*series",
        {
            "model_label": "Samsung Galaxy M-Series (e.g. M35 5G)",
            "dimensions": "162.3 × 78.6 × 9.1 mm · 222 g · Thick 6000 mAh chassis",
            "key_parts": "Main PBA, Sub-PBA USB-C, oversized 6000 mAh battery cell, side-mounted FP/power flex (on select M models)",
            "bench_tip": "Plastic mid-frame clips release around SIM tray first; disconnect side-FP ribbon gently so it does not tear.",
        },
    ),
    (
        r"iphone\s*1[56]\s*pro\s*max|iphone\s*pro\s*max",
        {
            "model_label": "Apple iPhone 16 Pro Max",
            "dimensions": "163.0 × 77.6 × 8.25 mm · 227 g · Grade-5 Titanium",
            "key_parts": "Dual-layer stacked Logic Board, L-shaped Li-ion battery, MagSafe coil, USB-C port flex, Taptic Engine, TrueDepth/LiDAR",
            "bench_tip": "Remove pentalobe screws; disconnect battery bracket FIRST. Pairing/True Tone calibration requires iOS Repair Assistant.",
        },
    ),
    (
        r"iphone\s*1[456]|\biphone\b",
        {
            "model_label": "Apple iPhone 16 Standard",
            "dimensions": "147.6 × 71.6 × 7.8 mm · 170 g · Aluminum frame",
            "key_parts": "Compact Logic Board, vertical pill dual-cam module, rectangular battery w/ ionic pull tabs, USB-C flex",
            "bench_tip": "Rear-glass entry on iPhone 15/16 non-Pro; inspect wireless coil flex taped to back cover before lifting wide.",
        },
    ),
    (
        r"xiaomi\s*14\s*ultra|13\s*ultra",
        {
            "model_label": "Xiaomi 14 Ultra",
            "dimensions": "161.4 × 75.3 × 9.2 mm · 219 g · Circular Leica island",
            "key_parts": "Large 1-inch quad-cam module, L-shaped/dual-cell 5000 mAh battery, vapor chamber, dual charging pump IC",
            "bench_tip": "Leica lens ring screws sit beneath trim bezel; watch coaxial antenna cables routing along right frame edge.",
        },
    ),
    (
        r"xiaomi|redmi|poco",
        {
            "model_label": "Xiaomi / Redmi / POCO Smartphone",
            "dimensions": "161.4 × 74.2 × 8.9 mm (avg) · 5000 mAh dual/single cell",
            "key_parts": "Mainboard + copper graphite sheet, dual-path fast-charge IC, Sub-board USB-C, coax RF jumper, battery flex",
            "bench_tip": "Check fast-charge sub-board pins for oxidation; Mi Flash / Fastboot logs verify PMIC vs storage fault.",
        },
    ),
    (
        r"huawei\s*pura|p70|p60",
        {
            "model_label": "Huawei Pura 70 Pro / Ultra",
            "dimensions": "162.6 × 75.1 × 8.4 mm · Triangular camera array",
            "key_parts": "Kirin SoC mainboard, variable-aperture camera assembly, wireless Qi coil, dual-cell SuperCharge battery",
            "bench_tip": "Retractable/variable-aperture lens mechanism is sensitive to heat/alcohol — mask optics before back-glass removal.",
        },
    ),
    (
        r"huawei|mate\s*60",
        {
            "model_label": "Huawei Mate 60 Pro",
            "dimensions": "163.7 × 79.0 × 8.1 mm · 225 g · Space Ring two-tone",
            "key_parts": "Kirin 9000S PCB, circular Space Ring triple-cam, ToF 3D Face ID array, 5000 mAh 88W SuperCharge cell",
            "bench_tip": "Dual-tone metal/glass mid-housing has recessed antenna seams; verify RF coax seating after reassembly.",
        },
    ),
    (
        r"honor",
        {
            "model_label": "Honor Magic 6 Pro",
            "dimensions": "162.5 × 75.8 × 8.9 mm · 225 g · Star-Wheel squircle",
            "key_parts": "Snapdragon Mainboard, centered squircle triple-cam + periscope, silicon-carbon 5600 mAh battery, Sub-board",
            "bench_tip": "Silicon-carbon battery packs sit tightly glued — avoid metal prying tools; use pull tabs + minimal IPA.",
        },
    ),
    (
        r"vivo|iqoo",
        {
            "model_label": "Vivo X100 / X200 Pro",
            "dimensions": "164.1 × 75.3 × 8.9 mm · ZEISS circular camera ring",
            "key_parts": "Stacked upper Mainboard, large circular ZEISS module, dual-cell FlashCharge battery, copper vapor chamber",
            "bench_tip": "Keep metal shield plates matched with exact screw lengths to prevent long-screw board trace damage.",
        },
    ),
    (
        r"nothing",
        {
            "model_label": "Nothing Phone (2)",
            "dimensions": "162.1 × 76.4 × 8.6 mm · 201 g · Transparent Glyph",
            "key_parts": "Transparent back glass, segmented Glyph LED strips (11 zones), centered Qi wireless coil, Main PBA + Sub PBA",
            "bench_tip": "Glyph LED flexes adhere directly to mid-cover — unplug Glyph FPC gently before lifting the decorative shield.",
        },
    ),
    (
        r"red\s*magic|redmagic|nubia",
        {
            "model_label": "RedMagic 9 Pro Gaming Phone",
            "dimensions": "164.0 × 76.4 × 8.9 mm · 229 g · Active Turbo Fan",
            "key_parts": "Active centrifugal turbo cooling fan + duct, dual-cell 6500 mAh battery, capacitive shoulder triggers, flat flush rear",
            "bench_tip": "Inspect fan intake/exhaust ducts for lint blockage before diagnosing thermal throttling; disconnect trigger FPCs carefully.",
        },
    ),
    (
        r"fairphone",
        {
            "model_label": "Fairphone 5 (Modular)",
            "dimensions": "161.6 × 75.8 × 9.6 mm · 212 g · Screw-modular",
            "key_parts": "User-swappable battery, USB-C module, individual camera blocks, OLED panel, speaker & ear-piece modules (Phillips #00)",
            "bench_tip": "Zero adhesive back cover — swap faulty USB-C/camera block directly after removing the 4200 mAh pack.",
        },
    ),
    (
        r"oneplus",
        {
            "model_label": "OnePlus 12 / 13",
            "dimensions": "164.3 × 75.8 × 9.2 mm · 220 g · Hasselblad dial",
            "key_parts": "Left-offset circular Hasselblad module, dual-cell 5400 mAh SuperVOOC battery, dual vapor chamber, alert slider flex",
            "bench_tip": "Dual-cell battery shows split voltage rails — test both cells at battery FPC when diagnosing 1% or fast-drain.",
        },
    ),
    (
        r"pixel",
        {
            "model_label": "Google Pixel 9 Pro",
            "dimensions": "152.8 × 72.0 × 8.5 mm · 199 g · Horizontal visor",
            "key_parts": "Tensor G4 PCB, pill-bar triple camera assembly, front-entry OLED display, vapor chamber, battery w/ pull tabs",
            "bench_tip": "Screen-first or dual-entry architecture depending on gen — avoid flexing OLED corner cables during removal.",
        },
    ),
    (
        r"asus\s*(tuf|rog)|asus",
        {
            "model_label": "ASUS TUF / ROG Gaming Laptop",
            "dimensions": "354 × 251 × 22.4 mm (15.6\") · Dual-fan heatpipe deck",
            "key_parts": "CPU/dGPU dual vapor/heatpipe array, twin blowers, M.2 Key-E Wi-Fi slot (MediaTek/Realtek below NVMe SSD!), 2× SO-DIMM, Li-Po pack",
            "bench_tip": "On TUF A15/F15, M.2 Wi-Fi card sits directly beneath the primary NVMe SSD — thermal soak causes drops. Swap to Intel AX210 if chronic.",
        },
    ),
    (
        r"acer|nitro|aspire",
        {
            "model_label": "Acer Aspire / Nitro Laptop",
            "dimensions": "362 × 238 × 19.9 mm (15.6\") · Battery Reset Pinhole",
            "key_parts": "Underside EC battery-reset pinhole switch, Li-Po battery pack (check BATT_DET pin), barrel/DC-IN jack, BQ24780/charger IC",
            "bench_tip": "Measure 19V DC_IN rail → charger IC → BATT+ pin. Dead cell often drops pack voltage below 3.0V/cell BMS cutoff.",
        },
    ),
    (
        r"macbook|apple\s*mac",
        {
            "model_label": "Apple MacBook Air / Pro (Apple Silicon)",
            "dimensions": "312.6 × 221.2 × 15.5 mm (14\" MBP) · Unified SoC board",
            "key_parts": "Compact logic board (soldered M-series SoC/NAND), MagSafe 3 / CD3217 USB-C PD controllers, multi-cell Li-Po pack, eDP flex",
            "bench_tip": "Check USB-C amp-meter negotiation (5V stuck = CD3217/ACE controller fault; 20V 0A = battery/PMIC rail fault).",
        },
    ),
    (
        r"lg.*wash|wash.*lg",
        {
            "model_label": "LG Front-Load Direct Drive Washer",
            "dimensions": "600 × 850 × 565 mm · Drain pump filter BOTTOM-LEFT",
            "key_parts": "Front-left coin trap & drain pump (120/230V AC synchronous), rear Direct Drive BLDC stator + Hall sensor, inlet solenoids, pressure switch",
            "bench_tip": "Measure drain pump winding (~15–35 Ω open = dead pump). For LE, check Hall sensor continuity (6501KW2002A) & stator phase balance.",
        },
    ),
    (
        r"samsung.*wash|ecobubble|wash.*samsung",
        {
            "model_label": "Samsung EcoBubble Front-Load Washer",
            "dimensions": "600 × 850 × 550 mm · Debris filter BOTTOM-RIGHT",
            "key_parts": "Front-right debris filter & EcoBubble pump, Digital Inverter PCB (sealed resin!), NTC thermistor, door interlock solenoid, MEMS balance sensor",
            "bench_tip": "Measure pump motor coil resistance and Triac drive output on main PCB before swapping pump. Check thermistor (~10–50 kΩ at room temp).",
        },
    ),
    (
        r"bosch|siemens",
        {
            "model_label": "Bosch / Siemens Front-Load / Dishwasher",
            "dimensions": "600 × 848 × 590 mm · Pump cap BOTTOM-RIGHT",
            "key_parts": "Lower-right drain pump + emergency hose, AquaStop double-walled inlet solenoid, base-pan styrofoam float microswitch",
            "bench_tip": "For E18/E15: inspect AquaStop float switch continuity and drain pump impeller shaft wear (excessive radial play causes intermittent stall).",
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
            "Open-circuit battery check: 3.7–4.35 V nominal; <3.2 V indicates deep-discharge BMS lock",
        ],
        "cli_tools": [
            "adb shell dumpsys battery  # cycle count, temp, voltage (mV)",
            "adb shell dumpsys thermalservice  # thermal throttling zones",
            "Samsung *#0*# hardware menu (touch / OLED / sensors) · *#9900# SysDump",
        ],
        "esd_warning": "ESD wrist strap mandatory. Always disconnect Batt FPCB BEFORE unseating Display/Camera/Sub FPCBs. Never pry swollen Li-ion cells with metal tools.",
    },
    "laptop": {
        "subsystem": "EC / Power-Rail Delivery / Thermal / M.2 PCIe Bus",
        "probable_faults": [
            "EC / CMOS latch-up requiring battery + AC disconnect drain",
            "Thermal paste dry-out or dust-clogged fin stack causing throttling/TDR",
            "M.2 Key-E Wi-Fi card instability (MediaTek/Realtek) or NVMe link reset",
        ],
        "measurements": [
            "DC-IN rail: verify 19–20 V steady under load; check USB-C PD contract (20V/3.25–5A)",
            "VRM & MOSFET short check on main rail (resistance to GND > tens of ohms)",
            "Battery wear report: compare Full Charge vs Design Capacity (<40% = replace pack)",
        ],
        "cli_tools": [
            "powercfg /batteryreport /output %TEMP%\\batt.html",
            "sfc /scannow && DISM /Online /Cleanup-Image /RestoreHealth",
            "Get-PnpDevice -Status Error | Format-Table -AutoSize  (PowerShell)",
        ],
        "esd_warning": "Unplug AC brick AND disconnect internal battery harness BEFORE touching RAM, NVMe, Wi-Fi card, or eDP display connector (eDP backlight fuse blows instantly if live!).",
    },
    "gaming": {
        "subsystem": "Graphics Pipeline (DX12/Vulkan → Driver → Kernel Anti-Cheat → VRAM/PSU)",
        "probable_faults": [
            "Kernel driver timeout / TDR (`nvlddmkm` / `amdkmdag`) or corrupted shader cache",
            "TPM 2.0 / Secure Boot / UEFI firmware mismatch blocking Ring-0 anti-cheat (`vgc`/`EAC`)",
            "Transient PSU rail droop (12VHPWR / PCIe 8-pin) or unstable XMP/EXPO RAM timings",
        ],
        "measurements": [
            "Log GPU core, hotspot (ΔT < 20°C expected), VRAM temps, and 12V rail droop under FurMark/OCCT",
            "Verify TPM 2.0 PCR state (`tpm.msc`) and Secure Boot (`Confirm-SecureBootUEFI`)",
            "Check Event Viewer System log for `Display 4101`, `Kernel-Power 41`, or `WHEA-Logger 19`",
        ],
        "cli_tools": [
            "msinfo32  # BIOS Mode=UEFI, Secure Boot State=On",
            "sc query vgc && sc config vgc start= auto",
            "winmdsched.exe  # or TestMem5 / MemTest86 for DDR4/DDR5 errors",
        ],
        "esd_warning": "Back up BitLocker 48-digit recovery key BEFORE toggling TPM, CSM, or Secure Boot in BIOS. Power off PSU switch before reseating PCIe GPU / RAM.",
    },
    "software": {
        "subsystem": "User-Mode Process / OS Service Control Manager / Storage & Network Stack",
        "probable_faults": [
            "Corrupt DLL/runtime registration, broken service ACL, or stuck background updater",
            "High I/O queue saturation (`SysMain`, Defender, dying NVMe/HDD SMART sectors)",
            "Conflicting Winsock LSP, stale DNS resolver cache, or TLS/system-clock skew",
        ],
        "measurements": [
            "Check SMART health attributes (`05` Reallocated, `C5` Pending, `E7` SSD Wear)",
            "Inspect Resource Monitor Disk Queue Length (>2 sustained = I/O bottleneck)",
            "Capture crash minidump / Event ID (`1000` App Error, `1001` BugCheck, `0x8007xxxx`)",
        ],
        "cli_tools": [
            "wmic diskdrive get status,model && Get-PhysicalDisk | Select FriendlyName,HealthStatus",
            "netsh winsock reset && ipconfig /flushdns && ipconfig /registerdns",
            "netstat -ano | findstr :PORT  # identify conflicting PID before kill",
        ],
        "esd_warning": "Software changes only — still export a System Restore Point and avoid deleting user `%AppData%` profiles or game save directories without backing up first.",
    },
    "appliance": {
        "subsystem": "AC Mains / Relay-Triac Control PCB / Electromechanical Actuators & Sensors",
        "probable_faults": [
            "Stalled drain pump winding, open stator coil, or jammed rotor impeller",
            "Failed door-interlock wax/PTC latch, NTC thermistor drift, or fouled pressure tube",
            "Tripped base-pan AquaStop/flood microswitch or cold solder joint on heater relay",
        ],
        "measurements": [
            "Disconnect MAINS before continuity/Ω tests! Drain pump winding: ~15–40 Ω (OL = open)",
            "Inlet solenoid valve coil: ~2.5–5 kΩ; NTC thermistor: ~10–50 kΩ @ 25°C (drops when warmed)",
            "Base-pan leak float microswitch: verify NO/NC transition cleanly with zero moisture bridging",
        ],
        "cli_tools": [
            "Enter OEM diagnostic/test mode (model-specific button combo) to cycle valves/pump/heater",
            "Check insulation resistance (megohmmeter > 1 MΩ) on heater element to earth before powering",
            "Inspect main PCB for bulging electrolytics, blown varistor (MOV), or darkened heater relay pins",
        ],
        "esd_warning": "MAINS VOLTAGE HAZARD (120/230 V AC) + WATER! Always unplug physically (not just standby), discharge inverter bus caps ≥5 min, and perform earth-continuity test post-repair.",
    },
    "washer": {
        "subsystem": "Drain/Inlet Hydraulics · BLDC Motor / Hall Sensor · Heater & Main PCB",
        "probable_faults": [
            "Debris-jammed drain impeller, kinked hose, or open synchronous drain-pump coil",
            "Hall/tacho sensor drop, unbalanced suspension dampers, or worn door interlock",
            "Failed heater element / NTC drift or base-pan leak sensor activation",
        ],
        "measurements": [
            "Unplug mains! Drain pump coil: 15–40 Ω; heater element: 20–35 Ω (>1 MΩ to ground)",
            "Hall sensor DC supply & pulse check on Direct Drive stator harness",
            "Pressure transducer air-hose blow test for leaks or soap-scum blockage",
        ],
        "cli_tools": [
            "LG: Hold Spin+Soil+Power (Smart Diagnosis / QT test mode); check filter bottom-LEFT",
            "Samsung: Hold Delay+Option+Power (Service test mode); check filter bottom-RIGHT",
            "Bosch: Inspect E-Nr label inside door rim for exact pump/AquaStop revision",
        ],
        "esd_warning": "MAINS 230V + STANDING WATER HAZARD. Always isolate breaker/unplug, drain residual water via emergency tube first, and verify chassis earthing before test spin.",
    },
    "tv": {
        "subsystem": "SMPS Power Board → Mainboard SoC → T-Con / LVDS-eDP → Backlight LEDs",
        "probable_faults": [
            "HDCP 2.2/2.3 handshake drop or marginal HDMI TMDS clock on uncertified cable",
            "Backlight LED string open-circuit (audio present, dim flashlight image visible)",
            "T-Con VGH/VGL gate-driver fault or swollen SMPS standby caps",
        ],
        "measurements": [
            "Flashlight screen test separates backlight LED fault from mainboard/T-Con",
            "Verify SMPS standby rail (3.3V/5V/12V) and BL_ON / DIM enable signals",
            "Test certified Ultra High Speed HDMI 2.1 cable directly bypassing AVR/splitter",
        ],
        "cli_tools": [
            "Source PC: Win+P / Display Settings → test 1080p 60Hz RGB 8-bit to isolate bandwidth",
            "Check EDID handshake & disable HDMI-CEC / VRR temporarily during fault isolation",
        ],
        "esd_warning": "HIGH VOLTAGE: SMPS primary bulk capacitors retain 320–400 V DC after unplugging! Discharge safely & never touch backlight LED inverter terminals live.",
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
            "Compare Windows Playback device: `(Stereo)` vs `(Hands-Free AG Audio)`",
        ],
        "cli_tools": [
            "Windows: control.exe mmsys.cpl  # Disable Hands-Free Telephony in Device Properties",
            "Check Bluetooth codec negotiation (SBC / AAC / aptX / LDAC) in phone Developer Options",
        ],
        "esd_warning": "Keep liquids/metal tools away from speaker driver voice-coil diaphragms; clean mesh dry with soft brush only.",
    },
}


# Targeted per-code technician overrides for high-value tutorials
CODE_TECH_OVERRIDES: Dict[str, Dict[str, Any]] = {
    "OLED-GREEN-LINE": {
        "subsystem": "OLED Panel → COF (Chip-on-Flex) Gate/Source Bond → Display CtC FPCB",
        "probable_faults": [
            "Thermal-stress delamination/micro-crack on COF bonding strip along bottom OLED chin",
            "Oxidized/damaged Display CtC FPCB or loose B2B pin (rare — usually vertical group/flicker)",
        ],
        "measurements": [
            "Screenshot isolation: absent in PNG = confirmed post-framebuffer hardware (COF/panel)",
            "Check thermal history (often triggered post-OTA update at high SoC load near bottom flex)",
            "Microscope inspection of bottom OLED bezel flex under mild pressure (wear ESD strap)",
        ],
        "bench_tip": "Full OLED panel assembly swap required for COF failure; laser bonding works only in specialized refurb labs.",
    },
    "MOISTURE DETECTED": {
        "subsystem": "SUB PBA USB-C Port → CC1/CC2 & SBU Moisture-Detection Impedance Network",
        "probable_faults": [
            "Conductive mineral/salt film bridging CC1/CC2 or SBU pins to GND on SUB PBA USB-C jack",
            "Corroded USB-C shield pins or shorted OVP/moisture sensor resistor on SUB PBA",
        ],
        "measurements": [
            "Microscope-inspect USB-C tongue pins for green copper-oxide deposits",
            "Diode-mode impedance check on CC1/CC2/SBU vs known-good SUB PBA spec",
            "After IPA 99% cleaning + forced cool air dry, clear `USBSettings` app cache",
        ],
        "bench_tip": "If warning returns dry after IPA scrub, replace the entire SUB PBA (remember SM-S928B vs SM-S928U SKU match!).",
    },
    "ACER-BATT-PLUG": {
        "subsystem": "DC-IN → Charger IC (BQ24780/ISL923x) → BMS / Battery Pack",
        "probable_faults": [
            "BMS deep-discharge lockout or dead Li-ion cell (<2.8 V/cell or unbalanced string)",
            "EC latch-up requiring 4-sec underside battery-reset pinhole press",
            "Failing high-side/low-side input MOSFET or broken battery sense (`SMBus SDA/SCL`)",
        ],
        "measurements": [
            "Unplug AC & press underside pinhole 4s; wait 30s before reconnecting charger",
            "Verify DC-IN 19V rail AND battery connector `BATT+` (~11.1–16.8 V charged)",
            "Check `powercfg /batteryreport` Full Charge vs Design Capacity",
        ],
        "bench_tip": "On Aspire/Nitro, confirm original watt-rating brick (undersized USB-C adapter prevents battery charge boost).",
    },
    "ASUS-WIFI-DROP": {
        "subsystem": "M.2 Key-E WLAN Card (MediaTek MT7921/MT7922 · Realtek RTL8852) · PCIe ASPM",
        "probable_faults": [
            "PCIe Link State Power Management / Modern Standby (`S0ix`) hang after sleep",
            "Thermal soak from primary NVMe SSD mounted directly above/beside Wi-Fi card",
        ],
        "measurements": [
            "Check Event Viewer for `Netwtw` / `mtkwl6ex` Event ID `5002` / `5007`",
            "Disable `Allow computer to turn off this device` & switch PCIe ASPM OFF",
            "Inspect antenna IPEX snap connectors (MAIN/AUX) for strain or loose seating",
        ],
        "bench_tip": "Permanent hardware upgrade for chronic TUF A15/F15 drops: swap MediaTek card to Intel AX210NGW (non-CNVio).",
    },
    "VAN-9001": {
        "subsystem": "UEFI Firmware → TPM 2.0 (fTPM/PTT) → Secure Boot PK → Vanguard (`vgc`)",
        "probable_faults": [
            "Legacy CSM enabled or Secure Boot in `Setup/User` mode without Factory Keys enrolled",
            "AMD fTPM / Intel PTT disabled after BIOS reset or `vgc` service set to Manual/Stopped",
        ],
        "measurements": [
            "Run `msinfo32`: confirm `BIOS Mode = UEFI` and `Secure Boot State = On`",
            "Run `tpm.msc`: confirm Specification Version `2.0` and `TPM is ready for use`",
            "Run `sc query vgc`: confirm `STATE : 4 RUNNING` and `START_TYPE : AUTO_START`",
        ],
        "bench_tip": "ALWAYS export the 48-digit BitLocker recovery key before toggling fTPM/CSM/Secure Boot.",
    },
    "OE": {
        "subsystem": "LG Front-Load Drain Path (Lower-LEFT Filter → Synchronous Pump → Standpipe)",
        "probable_faults": [
            "Impeller stalled by coins/hairpins inside lower-LEFT pump chamber",
            "Open pump winding, worn rotor bushing (magnet chatter), or PCB pump Triac open",
        ],
        "measurements": [
            "Unplug MAINS! Pump winding resistance: ~15–35 Ω (OL = replace drain pump motor)",
            "Measure 230 V AC (or 120 V AC) output to pump terminals during Drain/Spin test mode",
        ],
        "bench_tip": "LG front-load filter is ALWAYS behind the **bottom-LEFT** flap; check standpipe height (60–100 cm) to prevent siphoning.",
    },
    "5E / 5C": {
        "subsystem": "Samsung Front-Load Drain Path (Lower-RIGHT Filter → Pump → Pressure Tube)",
        "probable_faults": [
            "Blocked lower-RIGHT debris filter, impeller obstruction, or open pump coil",
            "Resin-potted PCB Triac failure or clogged pressure-switch air dome",
        ],
        "measurements": [
            "Unplug MAINS! Measure pump coil ~20–40 Ω & inspect harness connector for moisture corrosion",
        ],
        "bench_tip": "Samsung front-load debris filter is behind the **bottom-RIGHT** access panel.",
    },
}


def build_technician_notes(
    tutorial: Optional[Dict[str, Any]],
    device_name: str = "",
    category_id: str = "",
    error_code: str = "",
) -> Dict[str, Any]:
    """Build a structured, bench-ready technician rundown dict."""
    cat = (category_id or (tutorial or {}).get("category") or "").lower()
    dev_l = (device_name or "").lower()
    code_key = (error_code or (tutorial or {}).get("code") or "").strip()

    # Map device keywords if category is blank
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
    # Merge targeted code override if present
    override = CODE_TECH_OVERRIDES.get(code_key)
    if override:
        for k in ("subsystem", "probable_faults", "measurements", "bench_tip"):
            if k in override:
                base[k] = override[k]

    # Attach exact model hardware/dimensions/part-ID tip
    model_info: Optional[Dict[str, str]] = None
    hay = f"{dev_l} {(tutorial or {}).get('brands', '').lower()}"
    for pat, info in MODEL_BENCH_NOTES:
        if re.search(pat, hay, re.I):
            model_info = info
            break

    return {
        "mode": "technician",
        "code": code_key or "GENERAL",
        "subsystem": base.get("subsystem", "Primary Hardware / Firmware Path"),
        "probable_faults": base.get("probable_faults", []),
        "measurements": base.get("measurements", []),
        "cli_tools": base.get("cli_tools", []),
        "esd_warning": base.get("esd_warning", "Follow standard ESD & mains-isolation procedures."),
        "bench_tip": base.get("bench_tip", ""),
        "model_info": model_info,
    }
