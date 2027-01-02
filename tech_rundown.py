"""Fact-checked technician engineering rundowns for Celeronova v8.2.

Covers ALL 27 BRAND_PROFILES in brand_knowledge.py plus OPPO Find X10/X10 Pro Max/X8,
Tablets (Galaxy Tab S9, iPad Air M3), Vivo X200 Pro, Pixel 9 Pro, Honor Magic 6 Pro,
Huawei Pura 70 Pro / Mate 60 Pro, Xiaomi/Redmi/POCO, RedMagic, Nothing, BlackBerry,
all laptop/chip brands (ASUS ROG/TUF/ASUS, Alienware, Dell, MSI, Lenovo, Acer, HP,
MacBook, NVIDIA, AMD, Intel, Windows), and appliances (LG, Samsung, Bosch/Siemens, general).

All OEM part numbers, cross-compatible battery codes, socket revisions, and electrical
ranges listed here were cross-checked against manufacturer specs and distributor catalogs.
Where a part code is not publicly verified or depends on regional SKU/revision, this
module explicitly instructs technicians to verify the physical label rather than guessing.
"""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional


ACCURACY_DISCLAIMER = (
    "Educational reference only — not an official manufacturer service manual or CAD file. "
    "Hardware revisions, connector pinouts, regional electrical ratings, and spare-part SKUs vary by "
    "region and production batch. Always verify exact model/SKU on the device label and follow OEM "
    "service procedures before ordering parts or opening equipment."
)


# Ordered specific -> general. First match wins.
MODEL_BENCH_NOTES: List[tuple[str, Dict[str, Any]]] = [
    # --- Samsung Flagships & Series ---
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
        r"\b(a55|a35|a54|a34|a25)\b|sm-a[235][45]\d",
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
        r"\b(m35|m34)\b|sm-m(15|34|35)\d|sm-e15\d|galaxy\s*(m15|m34|m35|f15)",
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

    # --- Tablets (MUST come before phone brands so Galaxy Tab & iPad match Tablets!) ---
    (
        r"tab\s*s9\s*fe\+?|galaxy\s*tab|sm-x[789]1[06]",
        {
            "model_label": "Samsung Galaxy Tab S9 (SM-X710 Wi-Fi / SM-X716B 5G)",
            "dimensions": "254.3 × 165.8 × 5.9 mm · 498 g (Wi-Fi) / 500 g (5G) · 11\" 2560×1600 120 Hz · IP68",
            "key_parts": "Snapdragon 8 Gen 2 for Galaxy, 8400 mAh Li-Po (Tab S9 FE+: 10090 mAh), quad AKG speakers, S Pen magnetic strip, USB-C 3.2, 45 W fast charge",
            "bench_tip": "Display-first entry using controlled low heat & thin suction — avoid metal picks near AMOLED edges & rear S Pen wireless charging coil. Confirm exact SM-X710/X716B/X810/X910 SKU.",
            "compatible_parts": {
                "batteries": [
                    "Galaxy Tab S9 (SM-X710/X716B): 8400 mAh typical Li-Po (Tab S9 FE+ uses 10090 mAh). Verify exact EB-BXxxx code printed on the cell before ordering!",
                ],
                "sockets_boards": [
                    "Model-specific USB-C charging daughterboard & pogo keyboard connector strip — verify Wi-Fi vs 5G SKU (antenna routing differs).",
                ],
                "upgrades_alts": [
                    "Test with a verified 45 W PPS USB-C brick (20 V / 2.25 A or 15 V / 3 A) before blaming charging IC.",
                ],
                "fault_cause_chain": "No charge / black screen → hard reset (Power + Vol Down 10s) → test 45 W PPS charger → clean USB-C pins → inspect display flex & battery B2B.",
            },
        },
    ),
    (
        r"ipad\s*air|ipad\s*pro|ipad\s*mini|\bipad\b|tablet",
        {
            "model_label": "Apple iPad Air 11\" (M3, 2025: A3266 / A3267 / A3270) · Tablet Reference",
            "dimensions": "247.6 × 178.5 × 6.1 mm · 460 g · 11.0\" Liquid Retina (1640×2360) · Apple M3",
            "key_parts": "Logic Board (Apple M3, 8 GB RAM), 7606 mAh / 28.93 Wh Li-Po battery, top-button Touch ID flex, USB-C port, stereo speakers",
            "bench_tip": "Check exact A-number etched on back shell / Settings → General → About (A3266/A3267/A3270 for iPad Air 11\" M3) — M2, M3, and Pro batteries/LCDs are NOT interchangeable.",
            "compatible_parts": {
                "batteries": [
                    "iPad Air 11\" (M3, 2025): 7606 mAh / 28.93 Wh Li-Po (verify printed Apple APN on original cell; never bend the thin aluminum pouch!).",
                ],
                "sockets_boards": [
                    "USB-C charging port assembly is soldered on select iPads vs flex-mounted on others — confirm board revision before micro-soldering.",
                ],
                "upgrades_alts": [
                    "Test certified 20 W+ USB-C PD charger & DFU restore via Finder/Apple Devices before condemning NAND or Tristar/Hydra charging IC.",
                ],
                "fault_cause_chain": "Won't boot / black screen → Force Restart (Vol Up, Vol Down, hold Top 10s) → 20 W PD amp test → inspect USB-C pins → DFU check → battery/backlight rail test.",
            },
        },
    ),

    # --- Apple iPhones ---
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

    # --- OPPO (Find X10 Pro Max, Find X10, Find X8, general OPPO) ---
    (
        r"find\s*x10\s*pro\s*max|cph2913",
        {
            "model_label": "OPPO Find X10 Pro Max (CPH2913)",
            "dimensions": "161.32 × 76.57 mm · 6.78\" 144 Hz OLED · (Note: UK retail listing erroneously copies base X10 dims — use CPH2913 label!)",
            "key_parts": "MediaTek Dimensity 9600 Pro, ColorOS 17.0, 8000 mAh high-density battery (80 W SUPERVOOC / 50 W AIRVOOC), triple 200 MP rear camera array, Wi-Fi 7",
            "bench_tip": "Late-2026 flagship model (CPH2913). Verify physical battery code printed inside housing before ordering spares — public aftermarket BLP-codes are not yet standardized.",
            "compatible_parts": {
                "batteries": [
                    "8000 mAh typical silicon-carbon pack — OEM BLP spare code NOT yet verified in public spare catalogs; match exact printed cell code & BMS connector from original unit!",
                ],
                "sockets_boards": [
                    "Match CPH2913 regional PCB/sub-board revision; DO NOT assume parts cross-fit with base Find X10 (CPH2911) or Find X8.",
                ],
                "upgrades_alts": [
                    "Test genuine 80 W SUPERVOOC brick & thick high-current USB-C cable before diagnosing slow charging (generic PD bricks cap wattage).",
                ],
                "fault_cause_chain": "No power / slow charge → force restart (Power + Vol Up 10–15s) → test original 80 W SUPERVOOC brick → inspect USB-C pins → check sub-board CtC & cell voltage.",
            },
        },
    ),
    (
        r"find\s*x10|cph2911",
        {
            "model_label": "OPPO Find X10 (CPH2911)",
            "dimensions": "156.51 × 74.29 × 8.35 mm · ~210 g · 6.59\" 1.5K (1272×2768) 144 Hz OLED",
            "key_parts": "MediaTek Dimensity 9600M, ColorOS 17.0 (Android 17), 8000 mAh / 30 Wh typical (7770 mAh / 29.14 Wh rated), 200 MP main (f/1.6, 2-axis OIS) + 50 MP UW + tele, Wi-Fi 7",
            "bench_tip": "Verify model CPH2911 in Settings → About device. Note OPPO official caution: tinted/colored screen protectors over the top hidden light sensor hole can break auto-brightness & proximity sensing!",
            "compatible_parts": {
                "batteries": [
                    "8000 mAh / 30 Wh typical (7770 mAh / 29.14 Wh rated), 80 W SUPERVOOC wired / 50 W AIRVOOC wireless. Physical OEM BLP code NOT publicly listed yet — verify printed code inside chassis!",
                ],
                "sockets_boards": [
                    "Charging sub-board & display flex are specific to CPH2911 — do NOT swap with Find X10 Pro Max (CPH2913) or Find X8.",
                ],
                "upgrades_alts": [
                    "Verify with genuine 80 W SUPERVOOC adapter & clean USB-C tongue before condemning battery or charging IC.",
                ],
                "fault_cause_chain": "Won't boot / charging / sensor fault → remove dark screen protector (if proximity bug) → force restart (Power + Vol Up 10–15s) → test 80 W SUPERVOOC brick → inspect sub-PBA & battery B2B.",
            },
        },
    ),
    (
        r"find\s*x8|\boppo\b|reno\s*14",
        {
            "model_label": "OPPO Smartphone (Find X8 / Find X / Reno series)",
            "dimensions": "Verify exact CPH-model on Settings → About device (dimensions vary widely across Find X / Reno / F series)",
            "key_parts": "Mainboard, USB-C sub-PBA, CtC flex, high-voltage SUPERVOOC Li-ion / silicon-carbon battery",
            "bench_tip": "Always record exact CPHxxxx model code before ordering screens, cameras, or batteries.",
            "compatible_parts": {
                "batteries": [
                    "Verified OPPO reference codes: Find X8 5G → BLPB07 (5630 mAh); Reno 14 Pro → BLPC19 (6200 mAh); F29 5G → BLPC13 (6500 mAh). For any other OPPO model, match the exact BLPxxxx code printed on the cell!",
                ],
                "sockets_boards": [
                    "Order exact CPHxxxx USB-C sub-board & camera modules (India/EU/CN variants can differ in 5G bands & NFC coils).",
                ],
                "upgrades_alts": [
                    "Test genuine SUPERVOOC cable/adapter first — standard USB-PD bricks negotiate lower charging speeds.",
                ],
                "fault_cause_chain": "Slow/no charge → test SUPERVOOC cable/brick → clean USB-C lint → inspect sub-PBA → verify exact BLP battery code & OCV.",
            },
        },
    ),

    # --- OnePlus ---
    (
        r"oneplus\s*12|oneplus|one\s*plus",
        {
            "model_label": "OnePlus 12 (PJD110 / CPH2573 / CPH2581 / CPH2583)",
            "dimensions": "164.3 × 75.8 × 9.2 mm · 220 g · Hasselblad left-offset dial",
            "key_parts": "Stacked PCB, dual vapor chamber, dual-cell 5400 mAh (7.82 V) SuperVOOC battery, USB-C sub-board",
            "bench_tip": "Dual-cell pack charges via split rails — confirm BOTH cell halves & flex pins when diagnosing sudden shutdowns or slow SuperVOOC.",
            "compatible_parts": {
                "batteries": [
                    "Cross-compatible OEM Battery (OnePlus 12): BLPA25 (7.82 V dual-cell, 5400 mAh typical, OnePlus code 621035000060) — documented cross-fit with Realme GT 5 Pro (RMX3888). For other OnePlus models, verify printed BLPxxxx code!",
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

    # --- Honor ---
    (
        r"honor|magic\s*6|magic\s*5|magic\s*v3",
        {
            "model_label": "Honor Magic 6 Pro (BVL-N49 / BVL-AN16) · Honor Series",
            "dimensions": "162.5 × 75.8 × 8.9 mm · 225 g (eco leather) / 229 g (glass) · 6.8\" LTPO OLED (1280×2800) 120 Hz · IP68",
            "key_parts": "Snapdragon 8 Gen 3, 5600 mAh silicon-carbon Li-Po (80 W wired / 66 W wireless), 50 MP main + 50 MP UW + 180 MP periscope, MagicOS",
            "bench_tip": "Verify exact BVL-N49 (Global) vs BVL-AN16 (China) SKU on Settings → About phone — modem bands & rear-glass/eco-leather frame tolerances differ.",
            "compatible_parts": {
                "batteries": [
                    "Magic 6 Pro uses 5600 mAh high-density silicon-carbon pack — verify exact printed Honor HBxxxx battery code on original cell before ordering!",
                ],
                "sockets_boards": [
                    "Order exact BVL-N49 / model-matched USB-C sub-board & periscope camera flex; avoid mixing Global and CN antennas.",
                ],
                "upgrades_alts": [
                    "Test genuine Honor 80 W SuperCharge adapter & 6A cable before condemning charging port or IC.",
                ],
                "fault_cause_chain": "Drain / no charge → System Manager App Launch check → My Honor Diagnostics → test 80 W brick → inspect USB-C & sub-PBA → verify HB battery OCV.",
            },
        },
    ),

    # --- Huawei ---
    (
        r"pura\s*70|p70|p60|hbn-",
        {
            "model_label": "Huawei Pura 70 Pro (HBN-LX9 / HBN-AL00)",
            "dimensions": "162.6 × 75.1 × 8.4 mm · 220 g · 6.8\" LTPO OLED (1260×2844) 120 Hz · IP68",
            "key_parts": "HiSilicon Kirin 9010, EMUI 14.2 / HarmonyOS 4.2, 5050 mAh typical (4950 mAh rated) Li-Po, 100 W SuperCharge wired / 80 W wireless",
            "bench_tip": "Check HBN-LX9 (Global EMUI, no GMS) vs HBN-AL00 (China HarmonyOS). Run My Huawei → Support → Diagnostics before opening.",
            "compatible_parts": {
                "batteries": [
                    "5050 mAh typical (4950 mAh rated) Li-Po — verify exact printed Huawei HBxxxx code on original battery before ordering!",
                ],
                "sockets_boards": [
                    "Verify HBN-LX9 vs HBN-AL00 USB-C charging board & wireless charging coil flex.",
                ],
                "upgrades_alts": [
                    "Test genuine 100 W Huawei SuperCharge (20 V/5 A) cable/brick to confirm handshake.",
                ],
                "fault_cause_chain": "App crash / drain / no charge → check AppGallery vs GMS dependency → My Huawei Diagnostics → test 100 W brick → inspect USB-C & battery B2B.",
            },
        },
    ),
    (
        r"huawei|mate\s*60|mate\s*50|aln-|harmonyos|emui",
        {
            "model_label": "Huawei Mate 60 Pro (ALN-AL00) · Huawei Series",
            "dimensions": "163.7 × 79.0 × 8.1 mm · 225 g · 6.82\" LTPO OLED · Kirin 9000S",
            "key_parts": "HiSilicon Kirin 9000S, HarmonyOS / EMUI, 5000 mAh Li-Po (88 W wired / 50 W wireless), circular space-ring camera housing",
            "bench_tip": "Verify exact model code (e.g. ALN-AL00) — Mate/P/Nova series internal layouts vary completely across generations.",
            "compatible_parts": {
                "batteries": [
                    "Mate 60 Pro: 5000 mAh Li-Po — confirm exact HBxxxx battery part number printed on original pack before ordering.",
                ],
                "sockets_boards": [
                    "Model-specific USB-C sub-PBA & satellite/RF antenna flex (match ALN-AL00 exact suffix).",
                ],
                "upgrades_alts": [
                    "Verify genuine 88 W SuperCharge brick & cable before replacing charging board.",
                ],
                "fault_cause_chain": "No charge / app issue → AppGallery update check → test 88 W brick → inspect USB-C pins → test battery voltage.",
            },
        },
    ),

    # --- Xiaomi / Redmi / POCO ---
    (
        r"xiaomi\s*14\s*ultra|24030pn60g",
        {
            "model_label": "Xiaomi 14 Ultra (24030PN60G / 24030PN60C)",
            "dimensions": "161.4 × 75.3 × 9.2 mm · 219 g · Circular Leica quad-cam module",
            "key_parts": "Snapdragon 8 Gen 3, HyperOS, 5000 mAh Li-Po (global), dual-layer PCB, variable-aperture 1-inch main camera",
            "bench_tip": "Verify exact SKU (24030PN60G Global 5000 mAh vs CN variant) — battery capacity & wireless coil layouts differ by region!",
            "compatible_parts": {
                "batteries": [
                    "Verify exact Xiaomi BM/BP battery code printed on the original pack (Global vs China capacities differ on 14 Ultra!).",
                ],
                "sockets_boards": [
                    "Match 24030PN60G vs 24030PN60C sub-board & Leica camera flex exactly.",
                ],
                "upgrades_alts": [
                    "Test genuine 90 W HyperCharge brick & Xiaomi 6A cable before diagnosing charging circuit.",
                ],
                "fault_cause_chain": "Bootloop / FASTBOOT / drain → hold Power+Vol Down or exit Fastboot → test 90 W brick → inspect USB-C & sub-PBA → verify battery OCV.",
            },
        },
    ),
    (
        r"redmi\s*note\s*13\s*pro\+|23090ra98|redmi",
        {
            "model_label": "Redmi Note 13 Pro+ 5G (23090RA98G / 23090RA98I / 23090RA98C)",
            "dimensions": "6.67\" AMOLED (1220×2712) 120 Hz · Dimensity 7200 Ultra · 120 W HyperCharge",
            "key_parts": "MediaTek Dimensity 7200 Ultra, 5000 mAh BM5U battery (120 W), 200 MP main camera, optical UD fingerprint",
            "bench_tip": "For other Redmi models, verify exact model code on Settings → About phone (23090RA98I = India, 23090RA98G = Global, 23090RA98C = China).",
            "compatible_parts": {
                "batteries": [
                    "Verified OEM Battery (Redmi Note 13 Pro+ 5G): BM5U (5000 mAh, Xiaomi Service Pack 1330103000037B) — verify exact printed BM/BN code on other Redmi models!",
                ],
                "sockets_boards": [
                    "Order exact 23090RA98G/I/C USB-C sub-PBA & curved 6.67\" AMOLED display frame.",
                ],
                "upgrades_alts": [
                    "Genuine 120 W Xiaomi brick + proprietary 6A USB-A-to-C cable required for full 120 W boost.",
                ],
                "fault_cause_chain": "FASTBOOT / slow charge → exit Fastboot (hold Power 12s) → test genuine 120 W brick/cable → inspect USB-C pins → test BM5U pack.",
            },
        },
    ),
    (
        r"poco|2311drk48",
        {
            "model_label": "POCO X6 Pro 5G (2311DRK48G / 2311DRK48I)",
            "dimensions": "160.45 × 74.34 × 8.25 mm (8.35 mm vegan leather) · 186 g (190 g leather) · IP54",
            "key_parts": "MediaTek Dimensity 8300 Ultra, HyperOS, 6.67\" AMOLED (1220×2712) 120 Hz, 5000 mAh Li-Po",
            "bench_tip": "Verify full code (2311DRK48G Global vs 2311DRK48I India) — do NOT mix Redmi Note 13 Pro 5G display/battery parts blindly with POCO X6 Pro!",
            "compatible_parts": {
                "batteries": [
                    "5000 mAh Li-Po — verify exact printed BM/BP OEM battery code inside original chassis before ordering.",
                ],
                "sockets_boards": [
                    "Model-specific 2311DRK48G/I charging sub-board & mid-frame display assembly.",
                ],
                "upgrades_alts": [
                    "Test genuine 67 W HyperCharge brick & 6A cable before diagnosing charging IC.",
                ],
                "fault_cause_chain": "Drain / FASTBOOT / touch lag → hold Power 12s to exit Fastboot → check HyperOS battery stats → test 67 W brick → inspect sub-board.",
            },
        },
    ),
    (
        r"xiaomi|hyperos|miui|23127pn0cg",
        {
            "model_label": "Xiaomi 14 (23127PN0CG) · Xiaomi Series",
            "dimensions": "152.8 × 71.5 × 8.2 mm · 193 g · Snapdragon 8 Gen 3",
            "key_parts": "Compact flagship Main PBA, Leica triple camera square island, 4610 mAh Li-Po, USB-C sub-PBA",
            "bench_tip": "Verify exact model code (e.g. 23127PN0CG Global) before ordering display, battery, or back glass.",
            "compatible_parts": {
                "batteries": [
                    "4610 mAh Li-Po — match exact printed BM/BP battery code on original pack before ordering.",
                ],
                "sockets_boards": [
                    "Verify exact 23127PN0CG sub-board & flex connector alignment.",
                ],
                "upgrades_alts": [
                    "Reset Wi-Fi/BT settings in HyperOS after OTA updates before assuming hardware Wi-Fi failure.",
                ],
                "fault_cause_chain": "Wi-Fi drop / Fastboot / drain → reset network settings → hold Power 12s → test original charger → inspect sub-PBA & battery.",
            },
        },
    ),

    # --- RedMagic (Nubia Gaming) ---
    (
        r"red\s*magic|redmagic|nubia|nx769j",
        {
            "model_label": "RedMagic 9 Pro / 9S Pro (NX769J)",
            "dimensions": "164.0 × 76.4 × 8.9 mm · 229 g · 6.8\" UDC AMOLED (1116×2480) 120 Hz",
            "key_parts": "Snapdragon 8 Gen 3 + Red Core R2 Pro, ICE 13.0 VC (10182 mm²) + active turbo fan, 6500 mAh dual-cell battery (80 W), flat flush rear cameras",
            "bench_tip": "Dust inside the internal cooling fan duct causes throttling & loud whine — clean air vents dry ONLY (never liquids). Use Bypass Charging (Charge Separation) in Game Space while gaming!",
            "compatible_parts": {
                "batteries": [
                    "Verified OEM Battery (RedMagic 9 Pro / NX769J): Li3932T89P8h613487 (6500 mAh dual-cell) — confirm exact code on original cell for 9S/10 variants!",
                ],
                "sockets_boards": [
                    "Active turbo fan module, capacitive shoulder-trigger flex & USB-C charging sub-board (match NX769J SKU).",
                ],
                "upgrades_alts": [
                    "Replace dried thermal paste/gel carefully when servicing the fan assembly to restore ICE 13.0 cooling.",
                ],
                "fault_cause_chain": "Overheat / slow charge / fan noise → clean dry air ducts → enable Charge Separation → test 80 W brick → inspect fan & Li3932T89P8h613487 battery.",
            },
        },
    ),

    # --- Nothing Phone ---
    (
        r"nothing|cmf\s*phone|a065|glyph",
        {
            "model_label": "Nothing Phone (2) (A065)",
            "dimensions": "162.1 × 76.4 × 8.6 mm · 201.2 g · 6.7\" LTPO OLED 120 Hz · IP54",
            "key_parts": "Snapdragon 8+ Gen 1, transparent glass back with Glyph LED strips, 4700 mAh (45 W PD3.0/PPS/QC4 · 15 W Qi · 5 W reverse), USB-C sub-board",
            "bench_tip": "Glyph LED flex cables adhere directly underneath the transparent rear glass — lift back glass gently with controlled heat to avoid tearing LED ribbons!",
            "compatible_parts": {
                "batteries": [
                    "Nothing Phone (2) (A065): 4700 mAh Li-ion — verify exact printed OEM battery code on original pack (NOT interchangeable with Phone (1) or Phone (2a)!).",
                ],
                "sockets_boards": [
                    "A065-specific USB-C charging board & multi-zone Glyph LED flex harnesses.",
                ],
                "upgrades_alts": [
                    "Use a 45 W PPS / PD 3.0 brick to hit rated wired charging speed.",
                ],
                "fault_cause_chain": "Glyph stuck / drain / won't boot → toggle Flip to Glyph off/on → force restart (Power + Vol Up 10–15s) → test 45 W PPS brick → inspect battery & Glyph flex.",
            },
        },
    ),

    # --- BlackBerry ---
    (
        r"blackberry|blueberry|key\s*2|keyone|bbf100|bbe100|bb10",
        {
            "model_label": "BlackBerry KEY2 (BBF100-1/2/4/6) & KEY2 LE (BBE100)",
            "dimensions": "KEY2: 151.4 × 71.8 × 8.5 mm · 168 g · Physical capacitive QWERTY keyboard",
            "key_parts": "Snapdragon 660, 3500 mAh Li-ion (KEY2) / 3000 mAh (KEY2 LE), physical QWERTY + spacebar FP sensor flex, USB-C sub-board",
            "bench_tip": "IMPORTANT: Classic BB10/BlackBerry OS cloud services reached EOL (Jan 2022) — BBID/provisioning failures are server-side, NOT hardware faults. Android KEY2/KEYone still function normally via Google/Android.",
            "compatible_parts": {
                "batteries": [
                    "Verified OEM Battery — KEY2 (BBF100): TLP035B1 (3500 mAh, 3.8 V).",
                    "Verified OEM Battery — KEY2 LE (BBE100): TLP029C1 / TLP029C7 (3000 mAh). NOT interchangeable with KEY2!",
                ],
                "sockets_boards": [
                    "Model-specific USB-C charging flex & QWERTY keyboard/spacebar fingerprint ribbon.",
                ],
                "upgrades_alts": [
                    "Dry soft-brush clean debris beneath sticking keys before replacing the full keyboard flex.",
                ],
                "fault_cause_chain": "Won't charge / stuck keys / BBID error → confirm Android vs EOL BB10 → brush keyboard dry → force restart (Power + Vol Down) → test TLP035B1 / TLP029C1 cell.",
            },
        },
    ),

    # --- Fairphone ---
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

    # --- Vivo / iQOO ---
    (
        r"vivo|iqoo|x200|x100",
        {
            "model_label": "Vivo X200 Pro · Vivo / iQOO Series",
            "dimensions": "X200 Pro: 162.36 × 75.95 × 8.49 mm (Titanium/Blue, 228 g) / 8.20 mm (Black, 223 g) · IP68/IP69",
            "key_parts": "MediaTek Dimensity 9400, 6.78\" AMOLED (2800×1260), 6000 mAh typical (3.84 V / 23.04 Wh, 90 W FlashCharge), 200 MP ZEISS telephoto, USB 3.2 Gen 1",
            "bench_tip": "Verify exact Vivo/iQOO model code in Settings → About phone (Global Funtouch OS vs China OriginOS variants may differ in battery & 5G antennas).",
            "compatible_parts": {
                "batteries": [
                    "X200 Pro: 6000 mAh / 23.04 Wh single-cell silicon-anode pack (3.84 V). Verify exact printed Vivo B-xxx code inside original device before ordering!",
                ],
                "sockets_boards": [
                    "Model-specific USB-C 3.2 charging sub-board & ZEISS circular camera flex.",
                ],
                "upgrades_alts": [
                    "Use genuine 90 W FlashCharge brick & cable to test peak charging handshake.",
                ],
                "fault_cause_chain": "Slow charge / screen / boot → test genuine 90 W brick → force restart (Power + Vol Down 10s) → inspect USB-C pins → verify battery code & OCV.",
            },
        },
    ),

    # --- Google Pixel ---
    (
        r"pixel\s*9|pixel|gr83y",
        {
            "model_label": "Google Pixel 9 Pro (GR83Y / GEC77 / GWVK6) · Pixel Series",
            "dimensions": "152.8 × 72.0 × 8.5 mm · 199 g · 6.3\" OLED · Google Tensor G4",
            "key_parts": "Google Tensor G4, 4700 mAh typical (4558 mAh minimum), horizontal camera bar, ultrasonic UD fingerprint, USB-C, Qi wireless coil",
            "bench_tip": "Check exact model in Settings → About phone (GR83Y mmWave US vs GEC77/GWVK6 regional). Pixel 9 Pro uses rear-entry design with pull tabs.",
            "compatible_parts": {
                "batteries": [
                    "4700 mAh typical (4558 mAh min) Li-ion — verify exact printed OEM battery code & check genuine parts via Google official store before ordering.",
                ],
                "sockets_boards": [
                    "USB-C port is typically soldered onto the mainboard on recent Pixels — confirm before attempting a 'sub-board swap'!",
                ],
                "upgrades_alts": [
                    "Test certified 45 W USB-C PD 3.0 PPS charger before blaming battery or charge IC.",
                ],
                "fault_cause_chain": "No charge / heat / fingerprint → test 45 W PPS brick → Safe Mode check → inspect USB-C lint → ultrasonic FP calibration after screen swap.",
            },
        },
    ),

    # --- Laptops: ASUS ROG / TUF / General ASUS ---
    (
        r"asus\s*rog|rog\s*(strix|zephyrus|flow|ally)",
        {
            "model_label": "ASUS ROG Gaming Laptop (Strix / Zephyrus / Flow — verify G/GU/GX SKU)",
            "dimensions": "Varies by model (e.g. 14\"–18\" chassis) — verify bottom sticker SKU",
            "key_parts": "Liquid-metal CPU / dual-fan vapor chamber or heatpipe cooling, M.2 Key-E Wi-Fi slot, MUX switch (Eco/Standard/Ultimate), Li-Po battery",
            "bench_tip": "CAUTION: Many newer ROG models use liquid metal on the CPU die — tilt/clean only with lint-free swabs & barrier tape, never smear onto SMD caps! Unplug AC + hold Power 40s for EC reset.",
            "compatible_parts": {
                "batteries": [
                    "Verify exact ASUS battery code printed on original pack (C41Nxxxx / C31Nxxxx) & voltage/Wh — differs across Zephyrus/Strix years!",
                ],
                "sockets_boards": [
                    "M.2 2230 Key-E WLAN slot · Barrel DC-IN or USB-C PD controller (check wattage ID: 180W/240W/280W/330W).",
                ],
                "upgrades_alts": [
                    "Drop-in Wi-Fi upgrade for MT7921/MT7922: Intel AX210NGW (Wi-Fi 6E, AMD & Intel compatible). NEVER use AX201/AX211 (CNVio2) on AMD ROG models!",
                ],
                "fault_cause_chain": "Wi-Fi drop / stutter / black screen → Armoury Crate / G-Helper GPU mode check → 40s EC reset → inspect IPEX & thermals → AX210NGW swap if needed.",
            },
        },
    ),
    (
        r"asus\s*tuf|tuf\s*gaming|tuf\s*[af]1[56]|asus|zenbook|vivobook|proart|expertbook",
        {
            "model_label": "ASUS TUF Gaming / ZenBook / VivoBook (verify exact FA/FX/UX/X SKU)",
            "dimensions": "Typical 15.6\" TUF (e.g. FA506): ~359 × 256 × 22.8–24.5 mm",
            "key_parts": "Dual-fan heatpipe array, M.2 Key-E Wi-Fi slot (MediaTek MT7921/MT7922 or Realtek), 2× M.2 NVMe, 2× SO-DIMM (select models), Li-Po battery",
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

    # --- Laptops: Alienware & Dell ---
    (
        r"alienware|dell|xps|inspiron|latitude|precision|vostro",
        {
            "model_label": "Dell / Alienware Laptop (XPS / Precision / Alienware m15–m18 / G15)",
            "dimensions": "Verify exact Service Tag & Regulatory Model (P-number) on bottom cover",
            "key_parts": "Motherboard with Dell ePSA (F12 diagnostics), center-pin ID barrel DC-IN or USB-C PD, dual fans/heatpipes, 3-cell / 6-cell Li-Po battery",
            "bench_tip": "Press F12 at boot → Diagnostics (ePSA) to capture exact hardware error codes. Dell chargers use a 1-Wire ID pin — broken center pin forces CPU throttling & 'Adapter unknown / plugged in, not charging'!",
            "compatible_parts": {
                "batteries": [
                    "Verified Cross-Fit Pack (select models ONLY): Dell 69KF2 / 8FCTC / 70N2F / M59JH (11.4 V, 86 Wh, 6-cell) — fits select XPS 15 (9500/9510/9520), Precision (5550/5560/5570), Alienware m15 R3–R7 / m17 R3–R4, G15 (5510/5515/5520). ALWAYS verify Service Tag before ordering!",
                ],
                "sockets_boards": [
                    "Dell DC-IN barrel jack cable is modular on many models — check center-pin continuity & PS_ID line if adapter isn't recognized.",
                ],
                "upgrades_alts": [
                    "Check Alienware Command Center / Dell SupportAssist thermal profile before repasting; inspect battery bay clearance if upgrading Wh capacity.",
                ],
                "fault_cause_chain": "Not charging / throttle / overheat → F12 ePSA test → test genuine Dell charger & center pin → verify battery code (e.g. 69KF2) → check cooling fins & VRM.",
            },
        },
    ),

    # --- Laptops: MSI ---
    (
        r"\bmsi\b|\bmxi\b|katana|raider|stealth|vector|cyborg|prestige|titan",
        {
            "model_label": "MSI Laptop (Katana / Pulse / Stealth / Raider / Creator — verify MS-xxxx)",
            "dimensions": "Verify MS-xxxx chassis code on bottom sticker (e.g. MS-1581 / MS-16V2)",
            "key_parts": "Dual-fan Cooler Boost heatsink, M.2 NVMe, SO-DIMM RAM, Li-Po battery (BTY- series), EC Reset pinhole / 30s power hold",
            "bench_tip": "On MSI laptops, check the bottom sticker MS-xxxx code (NOT just 'Katana 15') — hinges, keyboards, and battery packs change across 11th/12th/13th/14th-gen boards!",
            "compatible_parts": {
                "batteries": [
                    "Verified MSI Battery Codes (select models ONLY): BTY-M492 (11.4 V, 53.5 Wh / 4500–4700 mAh, 3-cell — select Katana GF66/GF76, Pulse GL66/GL76, Sword 15); BTY-M6M (15.2–15.3 V, 95 Wh — select GS66 Stealth, Creator 15). Verify printed BTY-xxx label!",
                ],
                "sockets_boards": [
                    "Match barrel DC-IN plug size & watt rating (120W/180W/240W/330W); inspect hinge brass inserts during back-cover service (common MSI wear point).",
                ],
                "upgrades_alts": [
                    "Clean fin stacks & repaste dry factory compound if GPU/CPU hits 95 °C+ under MSI Center Balanced mode.",
                ],
                "fault_cause_chain": "No boot / hot / battery drop → EC reset (pinhole or 30s hold unplugged) → MSI Center check → inspect battery BTY- code → clean fans & repaste.",
            },
        },
    ),

    # --- Laptops: Lenovo ---
    (
        r"lenovo|thinkpad|legion|loq|ideapad|yoga|thinkbook",
        {
            "model_label": "Lenovo Laptop (Legion / LOQ / IdeaPad / ThinkPad — verify MTM SKU)",
            "dimensions": "Verify exact 10-char MTM / Machine Type (e.g. 82RB / 82JW) on bottom sticker",
            "key_parts": "Lenovo Vantage / Fn+Q thermal controller, Novo recovery button pinhole, Slim-Tip / USB-C PD charging, Li-Po battery (LxxM/C/D/L)",
            "bench_tip": "Unplug AC and hold Power 30–60s for Lenovo static discharge. Use Fn+Q (Blue=Quiet, White=Auto, Red=Performance) to check EC mode.",
            "compatible_parts": {
                "batteries": [
                    "Verified Lenovo 60 Wh Cross-Fit Families (verify exact connector!): Gen 6 Legion 5 / IdeaPad Gaming 3 (15ACH6/15ITH6): L20M4PC0 / L20C4PC0 / L20D4PC0 / L20L4PC0 (15.36 V, 60 Wh, 3910 mAh).",
                    "Gen 7 Legion 5 / IdeaPad Gaming 3 (15ARH7/15IAH7): L21M4PC0 / L21C4PC0 / L21D4PC0 / L21L4PC0 (15.44 V, 60 Wh, 3887 mAh). Match printed FRU/SB1x code!",
                ],
                "sockets_boards": [
                    "Rectangular Lenovo Slim-Tip DC-IN (135W/170W/230W/300W) or dual-port USB-C PD on ThinkPad/Yoga.",
                ],
                "upgrades_alts": [
                    "80 Wh upgrades exist on select Legion 5 chassis — only install after confirming physical HDD bay clearance & matching voltage!",
                ],
                "fault_cause_chain": "No boot / battery drain → 30–60s static discharge → Novo button BIOS check → powercfg /batteryreport → match exact L20/L21/FRU code.",
            },
        },
    ),

    # --- Laptops: Acer ---
    (
        r"acer|nitro|aspire|predator|helios|swift",
        {
            "model_label": "Acer Aspire / Nitro / Predator Laptop (verify exact AN/A/PH-model SKU)",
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

    # --- Laptops: HP ---
    (
        r"\bhp\b|hewlett|omen|victus|pavilion|envy|spectre|elitebook|probook",
        {
            "model_label": "HP Laptop (Pavilion / 15s / OMEN / Victus / Envy / EliteBook)",
            "dimensions": "Verify exact Product # & HP Spare Part (SPS Lxxxxx-xxx) on bottom cover",
            "key_parts": "HP PC Hardware Diagnostics (Esc → F2 at boot), blue-tip/barrel Smart Adapter or USB-C PD, 3-cell/4-cell Li-Po pack",
            "bench_tip": "Count Caps Lock LED blink codes on black-screen boot (HP BIOS diagnostic codes: 2–3 blinks = RAM/BIOS, 5 blinks = system board). Always order HP spares by exact SPS number (`Lxxxxx-xxx`).",
            "compatible_parts": {
                "batteries": [
                    "Verified Common HP Pack (select Pavilion 14/15, 15s, 240/250/255 G7/G8 ONLY): HT03XL (SPS L11119-855 / L11421-422 / HSTNN-DB8R / HSTNN-LB8M, 11.4–11.55 V, 41.04–41.9 Wh, 3-cell). OMEN/Victus/EliteBook use different packs — verify printed label!",
                ],
                "sockets_boards": [
                    "HP Smart Pin barrel jack (4.5×3.0 mm blue-tip typical on consumer/gaming lines) — damaged center pin blocks full wattage & charging.",
                ],
                "upgrades_alts": [
                    "Run HP Support Assistant & BIOS UEFI Diagnostics (F2) before replacing RAM, SSD, or battery.",
                ],
                "fault_cause_chain": "No boot / blink code / won't charge → Esc→F2 Diagnostics → check blue-tip charger pin → 30s power drain → verify printed HT03XL / SPS code.",
            },
        },
    ),

    # --- Apple MacBook / Mac ---
    (
        r"macbook|imac|mac\s*mini|mac\s*studio|macos|apple\s*silicon",
        {
            "model_label": "Apple MacBook Pro 14\" (A2442 / A2779 / A2992 / A3112) · Mac Family",
            "dimensions": "MBP 14\": 312.6 × 221.2 × 15.5 mm · ~1.55–1.62 kg · Liquid Retina XDR",
            "key_parts": "Apple Silicon M1/M2/M3/M4 SoC (unified RAM + soldered NAND), MagSafe 3 board, Thunderbolt/USB-C controller ICs (CD3217/ACE3), multi-cell Li-Po pack",
            "bench_tip": "ALWAYS check bottom-case A-number + EMC number before ordering parts. Apple Silicon has NO user-upgradeable RAM/SSD — never pry soldered NAND/PMIC shields without micro-soldering equipment.",
            "compatible_parts": {
                "batteries": [
                    "Verified MacBook Pro 14\" Packs: A2442 (M1 Pro/Max) & A2779 (M2 Pro/Max) → A2519 (~69.6–70 Wh).",
                    "A2992 (M3 Pro/Max, Late 2023, EMC 8407) → A2977 (11.58 V, 72.6 Wh, 6269 mAh). A3112 (M4, 2024): 11.58 V, 72.4 Wh.",
                    "Reference capacities: MacBook Air 13\" M3 = 52.6 Wh · MacBook Pro 16\" M1/M3 = 99.6 Wh.",
                ],
                "sockets_boards": [
                    "Modular MagSafe 3 & USB-C I/O daughterboards on MBP 14\"/16\" (verify exact A-number!).",
                ],
                "upgrades_alts": [
                    "If Mac shows flashing `?` folder or won't boot: enter Apple Silicon Recovery (hold Power at startup) → Disk Utility First Aid / DFU Revive via Apple Configurator.",
                ],
                "fault_cause_chain": "No boot / flashing ? / no charge → hold Power 10s → test MagSafe 3 vs USB-C port → Apple Diagnostics / DFU Revive → check USB-C CD3217/battery cycle health.",
            },
        },
    ),

    # --- GPUs / CPUs / OS ---
    (
        r"nvidia|geforce|\brtx\b|\bgtx\b|cuda|nvenc|nvlddmkm",
        {
            "model_label": "NVIDIA GeForce GPU / Driver Pipeline (RTX / GTX)",
            "dimensions": "Desktop PCIe card (verify TDP & PSU wattage!) or laptop dGPU (Optimus / MUX)",
            "key_parts": "GPU die + VRAM thermal pads, Display Driver (nvlddmkm.sys), 12V-2x6 / PCIe 8-pin power rails, NVIDIA App",
            "bench_tip": "Use Win + Ctrl + Shift + B to reset a frozen driver live. For chronic nvlddmkm TDR crashes (Event ID 4101), perform a DDU clean driver install in Safe Mode!",
            "compatible_parts": {
                "batteries": [
                    "Laptop dGPU note: test on original high-watt AC brick (battery-only throttles dGPU heavily). Desktop CMOS CR2032 resets PCIe Gen / Resizable BAR if dead.",
                ],
                "sockets_boards": [
                    "High-TDP desktop GPUs require separate PSU PCIe 8-pin cables (avoid daisy-chaining) or fully seated 12V-2x6 connector with zero sharp bend near latch!",
                ],
                "upgrades_alts": [
                    "Never mix modular PSU power cables across different PSU brands/series — pinouts differ and WILL destroy the GPU!",
                ],
                "fault_cause_chain": "Black screen / TDR / nvlddmkm → Win+Ctrl+Shift+B → DDU clean install → log GPU core/hotspot/VRAM temps → inspect 8-pin / 12V-2x6 seating & PSU +12 V droop.",
            },
        },
    ),
    (
        r"\bamd\b|ryzen|radeon|adrenalin|amdkmdag|\brx\s*\d{4}",
        {
            "model_label": "AMD Ryzen CPU / Radeon GPU (Adrenalin & Chipset)",
            "dimensions": "Desktop AM4/AM5 socket or laptop Ryzen APU / Radeon dGPU",
            "key_parts": "AMD Chipset Driver, AMD Software: Adrenalin Edition (amdkmdag.sys), fTPM 2.0, EXPO/XMP RAM controller, PCIe lanes",
            "bench_tip": "Windows Update often silently replaces Radeon Adrenalin drivers and breaks features/stability — reinstall official AMD Adrenalin + Chipset drivers directly from amd.com.",
            "compatible_parts": {
                "batteries": [
                    "Desktop CMOS CR2032 (3 V): dead cell resets BIOS fTPM/EXPO/Secure Boot (triggers Vanguard VAN 9001!).",
                ],
                "sockets_boards": [
                    "Wi-Fi note on AMD laptops: NEVER install Intel AX201/AX211 (CNVio2 — Intel CPU only!). Use Intel AX200NGW / AX210NGW (standard PCIe).",
                ],
                "upgrades_alts": [
                    "Temporarily disable Radeon Anti-Lag / Enhanced Sync / undervolt / EXPO to isolate driver timeouts.",
                ],
                "fault_cause_chain": "Driver timeout / stutter / WHEA → disable Anti-Lag & OC → DDU + clean AMD Adrenalin & Chipset → check hotspot ΔT → test RAM at JEDEC default.",
            },
        },
    ),
    (
        r"\bintel\b|core\s*(i[3579]|ultra)|iris\s*xe|intel\s*arc",
        {
            "model_label": "Intel Core / Core Ultra / Arc / Iris Xe Platform",
            "dimensions": "Desktop LGA socket or mobile Core/Ultra platform",
            "key_parts": "Intel DSA (Driver & Support Assistant), Intel Graphics / Arc driver, PTT (TPM 2.0), CNVio2 vs PCIe Wi-Fi interface",
            "bench_tip": "Check Intel Wi-Fi card suffix carefully! AX201/AX211/BE201 are CNVio2 (Intel chipset only), whereas AX200/AX210/BE200 are universal PCIe M.2 Key-E.",
            "compatible_parts": {
                "batteries": [
                    "Desktop CMOS CR2032 (3 V) retains BIOS PTT (TPM 2.0) & XMP profiles.",
                ],
                "sockets_boards": [
                    "Match exact M.2 Key-E Wi-Fi type (CNVio2 vs PCIe) & motherboard LGA socket generation before swapping CPUs/cards.",
                ],
                "upgrades_alts": [
                    "Uncheck 'Allow the computer to turn off this device to save power' on Intel Wi-Fi in Device Manager to prevent post-sleep drops.",
                ],
                "fault_cause_chain": "Wi-Fi / Arc / stability → Intel DSA clean update → disable adapter power-save → check thermal throttling → verify XMP/BIOS microcode update.",
            },
        },
    ),
    (
        r"windows\s*(10|11)|\bwin\s*(10|11)\b|\bbsod\b|blue\s*screen|\bpc\b",
        {
            "model_label": "Microsoft Windows 10 / 11 PC (OS, BSOD & Services)",
            "dimensions": "Desktop ATX/mATX/ITX or x86-64 Laptop (verify UEFI vs Legacy BIOS)",
            "key_parts": "NT Kernel, NTFS/NVMe Storage Stack, Service Control Manager, WinRE Recovery, Winsock/DNS, SFC/DISM image store",
            "bench_tip": "Record the exact BSOD STOP code (e.g. CRITICAL_PROCESS_DIED, IRQL_NOT_LESS_OR_EQUAL, WHEA_UNCORRECTABLE_ERROR) + faulting .sys file in Event Viewer / WhoCrashed before wiping Windows!",
            "compatible_parts": {
                "batteries": [
                    "If Windows loses date/time or fails HTTPS/TLS after power-off, replace desktop CMOS CR2032 (3 V) cell.",
                ],
                "sockets_boards": [
                    "Recurring NTFS/I/O hangs or WHEA errors → check SATA cable seating, M.2 standoff contact, and SMART attributes.",
                ],
                "upgrades_alts": [
                    "Stuck at 100% Disk on HDD? Clone OS to a DRAM-cached SATA/NVMe SSD — eliminates mechanical I/O bottleneck.",
                ],
                "fault_cause_chain": "BSOD / slow / update loop → record Stop Code → SFC/DISM repair → check SMART health & temps → test single RAM stick → WinRE Startup Repair.",
            },
        },
    ),

    # --- Washing Machines & Home Appliances (EXTERNAL CHECKS ONLY — no mains/OEM SKU guesses) ---
    (
        r"lg.*wash|wash.*lg|\blg\b",
        {
            "model_label": "LG Washing Machine — External Checks Only",
            "dimensions": "Verify exact model & serial nameplate inside door rim or rear panel",
            "key_parts": "External water inlet hose & tap, drain hose standpipe, door gasket, accessible front lint/drain trap, OEM Smart Diagnosis / ThinQ code",
            "bench_tip": "CAUTION — EXTERNAL CHECKS ONLY. Never perform live mains voltage, winding resistance, or internal PCB checks without certified appliance training. Look up exact parts only via the official LG support portal using the full model/serial sticker.",
            "compatible_parts": {
                "batteries": [
                    "N/A (AC mains appliance — external visual checks only; verify parts via official LG portal).",
                ],
                "sockets_boards": [
                    "No hardcoded OEM part numbers — look up exact regional SKUs using the full model & serial nameplate on LG Official Support.",
                ],
                "upgrades_alts": [
                    "Inspect external inlet hose washers, drain hose routing, and front drain trap before escalating.",
                ],
                "fault_cause_chain": "Error code / leak → turn off water tap & unplug → inspect external hoses, door gasket & lint trap → log code on LG portal → escalate internal/electrical/motor work to certified technician.",
            },
        },
    ),
    (
        r"samsung.*wash|ecobubble|wash.*samsung|addwash",
        {
            "model_label": "Samsung Washing Machine — External Checks Only",
            "dimensions": "Verify exact model & serial nameplate inside door rim or rear panel",
            "key_parts": "External water inlet hose, drain hose, door gasket, accessible front debris filter cap, official Samsung error code",
            "bench_tip": "CAUTION — EXTERNAL CHECKS ONLY. Escalate all internal pump, motor, wiring, or PCB diagnostics to a certified technician. Look up regional part codes strictly on the official Samsung portal.",
            "compatible_parts": {
                "batteries": [
                    "N/A (AC mains appliance — external visual checks only; verify parts via official Samsung portal).",
                ],
                "sockets_boards": [
                    "No hardcoded OEM part numbers — verify exact regional SKUs by full model/serial sticker on Samsung Official Support.",
                ],
                "upgrades_alts": [
                    "Inspect external hose clamps, rubber washers, and debris filter cap before escalating.",
                ],
                "fault_cause_chain": "Error code / leak → turn off tap & unplug → inspect external hoses, door seal & accessible debris trap → look up code on OEM portal → escalate internal work to certified technician.",
            },
        },
    ),
    (
        r"bosch|siemens",
        {
            "model_label": "Bosch / Siemens Appliance — External Checks Only",
            "dimensions": "Verify exact E-Nr and FD nameplate inside door rim",
            "key_parts": "External supply/drain hoses, door gasket, accessible removable filter trap, official E-Nr error code lookup",
            "bench_tip": "CAUTION — EXTERNAL CHECKS ONLY. Always record the E-Nr and FD code for official OEM lookup; escalate any internal pump, heater, sealed-system, or electrical fault to a certified technician.",
            "compatible_parts": {
                "batteries": [
                    "N/A (AC mains appliance — external visual checks only; verify E-Nr label on OEM portal).",
                ],
                "sockets_boards": [
                    "No hardcoded OEM part numbers — look up exact parts strictly by E-Nr on the official Bosch/Siemens support portal.",
                ],
                "upgrades_alts": [
                    "Inspect external hoses, door seal, and accessible removable filters first.",
                ],
                "fault_cause_chain": "Error code → turn off water/power → check external hoses, gasket & removable filter → OEM E-Nr lookup → escalate internal/electrical work to certified technician.",
            },
        },
    ),
    (
        r"whirlpool|ifb|haier|miele|panasonic|godrej|voltas|daikin|blue\s*star|washer|washing\s*machine|dryer|fridge|refrigerator|\bac\b|air\s*cond|microwave|dishwasher|purifier|appliance",
        {
            "model_label": "Home Appliance — External Checks Only",
            "dimensions": "Verify exact model & serial nameplate (inside door rim, side sticker, or rear rating plate)",
            "key_parts": "External power cord/outlet, user-removable filters, external hoses & door seals, OEM error code lookup",
            "bench_tip": "CAUTION — EXTERNAL CHECKS ONLY. Never open sealed refrigerant loops (AC/fridge), microwave HV enclosures, or mains electrical/PCB compartments. Escalate internal work to a certified technician.",
            "compatible_parts": {
                "batteries": [
                    "N/A (AC mains appliance — external checks only).",
                ],
                "sockets_boards": [
                    "No hardcoded OEM part numbers — verify parts strictly by exact model + serial nameplate on the official manufacturer support portal.",
                ],
                "upgrades_alts": [
                    "Clean only user-removable exterior filters & inspect visible hoses/gaskets before calling service.",
                ],
                "fault_cause_chain": "Error code → unplug & shut off water if applicable → inspect external hoses/filters/seals → OEM portal lookup → mandatory certified technician escalation for internal work.",
            },
        },
    ),

    # --- Generic Phone Fallback (after every specific brand/model!) ---
    (
        r"motorola|\bmoto\b|sony|xperia|realme|nokia|tecno|infinix|smartphone|android|\bmobile\b|\bphone\b",
        {
            "model_label": "Android Smartphone (verify exact model code in Settings → About)",
            "dimensions": "Dimensions & internal layout vary by exact brand/model SKU",
            "key_parts": "Main PBA, USB-C SUB PBA charging board, CtC ribbon flex, Li-ion/Li-Po battery pack, display/touch flex",
            "bench_tip": "Always match the exact printed model number (Settings → About phone or SIM tray / rear text) before ordering ANY battery, screen, or SUB PBA.",
            "compatible_parts": {
                "batteries": [
                    "Verify the exact OEM battery code printed directly on the cell (e.g. Samsung EB-*, OnePlus/OPPO BLP*, Xiaomi BM/BN*, Motorola JK/LZ*) and nominal voltage (3.85–3.88 V single-cell vs 7.6–7.82 V dual-cell).",
                ],
                "sockets_boards": [
                    "Regional SKU differences change mmWave/5G antenna cutouts & USB-C sub-board layouts — verify exact PCB silkscreen!",
                ],
                "upgrades_alts": [
                    "Test with a known-good USB-C PD/OEM cable, clean pocket lint dry, and check Safe Mode before replacing hardware.",
                ],
                "fault_cause_chain": "No charge / boot / crash → clean USB-C & test known-good brick → Safe Mode test → USB-C amp meter → inspect SUB PBA & CtC ribbon → test battery OCV.",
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
                "Always match the exact printed OEM battery model code (e.g. Samsung EB-*, Xiaomi BM*/BN*, OnePlus/OPPO BLP*, Fairphone F5BATT-*, RedMagic Li3932T89P8h613487, BlackBerry TLP035B1) and nominal voltage (3.85–3.88 V single-cell vs 7.6–7.82 V dual-cell!).",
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
    "tablet": {
        "subsystem": "Logic Board / Large-Cell Li-Po / USB-C Power Delivery & Display Flex",
        "probable_faults": [
            "USB-C port lint/corrosion or PD negotiation failure on high-current charger",
            "Loose display/touch flex or bent LCD/AMOLED frame after drop",
            "Degraded high-capacity Li-Po pack or deep-discharge BMS lock",
        ],
        "measurements": [
            "USB-C PD inline meter: verify 9V/15V/20V contract (20–45 W depending on tablet)",
            "Check open-circuit battery voltage & inspect pouch for swelling before resealing",
        ],
        "cli_tools": [
            "Android tablet: adb shell dumpsys battery",
            "iPad: Finder / Apple Devices DFU restore · Settings → Privacy → Analytics & Improvements",
        ],
        "esd_warning": "Large thin tablet panels crack easily — use controlled heat, suction & plastic picks ONLY. Disconnect battery before pulling display flex.",
        "compatible_parts": {
            "batteries": [
                "Match exact tablet A-number / SM-Xxxx SKU and printed battery code (e.g. Tab S9 8400 mAh vs iPad Air 11\" M3 7606 mAh / 28.93 Wh).",
            ],
            "sockets_boards": [
                "Confirm Wi-Fi vs Cellular (5G/LTE) SKU before ordering charging sub-boards or antennas.",
            ],
            "upgrades_alts": [
                "Test certified 20–45 W USB-C PD/PPS adapter before opening chassis.",
            ],
            "fault_cause_chain": "No charge / black screen → hard reset → PD meter test → clean USB-C → DFU/Recovery check → inspect display & battery flex.",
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
        "subsystem": "CAUTION — EXTERNAL CHECKS ONLY (Unplug, External Hoses/Filters, OEM Error-Code Portal)",
        "probable_faults": [
            "External water supply closed, kinked drain hose, or clogged removable lint/air filter",
            "Door gasket/latch not seating cleanly or obstructed exterior airflow vents",
            "Potential internal electrical, PCB, motor, or sealed-system fault (certified technician required)",
        ],
        "measurements": [
            "External visual check only — physically unplug appliance and shut off water tap before touching exterior hoses or removable traps.",
            "Record exact model/serial nameplate and displayed error code for lookup on the official OEM support portal.",
            "No mains-voltage, winding resistance, or PCB measurements — escalate internal electrical, PCB, motor, or sealed-system work to a certified technician.",
        ],
        "cli_tools": [
            "Official OEM Support Portal error-code lookup (use exact model & serial nameplate)",
        ],
        "esd_warning": "CAUTION — EXTERNAL CHECKS ONLY. Never open mains-voltage panels, sealed refrigerant loops, or microwave HV enclosures. Certified technician escalation is mandatory for any internal electrical, PCB, motor, or sealed-system work.",
        "compatible_parts": {
            "batteries": ["N/A (AC mains appliance — external checks only)."],
            "sockets_boards": ["No hardcoded OEM part numbers — verify exact regional part SKUs solely via the official OEM support portal using the nameplate sticker."],
            "upgrades_alts": ["Inspect external hoses, door seals, and user-removable filters before escalating."],
            "fault_cause_chain": "Error code → unplug & shut off water/breaker → check external inlet hose, drain trap & removable filters → OEM portal lookup → mandatory certified technician escalation for internal work.",
        },
    },
    "washer": {
        "subsystem": "CAUTION — EXTERNAL CHECKS ONLY (Unplug, Inlet Hose/Tap, Front Drain Trap, OEM Portal)",
        "probable_faults": [
            "External water inlet hose loose, kinked, or worn rubber washer seal",
            "Clogged accessible front drain/lint trap or improper drain hose routing",
            "Door gasket debris, oversudsing, uneven leveling feet, or internal fault requiring certified service",
        ],
        "measurements": [
            "External visual check only — unplug mains power and shut off the wall water tap before inspecting external hoses or the front drain trap.",
            "Verify door rubber gasket, drain hose height/kinks, and leveling feet visually.",
            "No mains-voltage, winding resistance, or PCB checks — escalate any internal hose, pump, motor, PCB, or electrical fault to a certified technician.",
        ],
        "cli_tools": [
            "Look up exact error code on the official OEM support portal (e.g., LG ThinQ / Samsung Support / Bosch E-Nr lookup)",
        ],
        "esd_warning": "CAUTION — EXTERNAL CHECKS ONLY. Standing water + AC mains hazard. Physically unplug before checking external hoses or lint trap, and escalate all internal electrical, PCB, motor, or pump work to a certified technician.",
        "compatible_parts": {
            "batteries": ["N/A (AC mains appliance — external checks only)."],
            "sockets_boards": ["No hardcoded OEM part numbers — verify exact regional SKUs solely via the official OEM support portal using the full model/serial nameplate."],
            "upgrades_alts": ["Check external inlet hose washers, drain hose routing, and accessible front lint/drain trap before escalating."],
            "fault_cause_chain": "Leak / error code → unplug & turn off water tap → inspect external inlet hose, drain trap & door gasket → OEM portal lookup → certified technician escalation for internal work.",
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
        "subsystem": "CAUTION — EXTERNAL CHECKS ONLY (LG Washer Drain Path)",
        "probable_faults": [
            "Clogged accessible front drain lint trap or kinked external drain hose",
            "Potential internal pump or electrical fault (certified technician required)",
        ],
        "measurements": [
            "UNPLUG & SHUT OFF WATER TAP FIRST. Inspect only the external drain hose routing and accessible front lint trap (place a shallow pan/towel underneath).",
            "Do not test mains voltage, pump windings, or PCB outputs — escalate internal faults to a certified technician.",
        ],
        "bench_tip": "LG front-load external lint trap is typically behind the bottom-LEFT access flap; confirm exact location on the official LG manual.",
    },
    "5E / 5C": {
        "subsystem": "CAUTION — EXTERNAL CHECKS ONLY (Samsung Washer Drain Path)",
        "probable_faults": [
            "Blocked accessible front debris filter or kinked external drain hose",
            "Potential internal pump or electrical fault (certified technician required)",
        ],
        "measurements": [
            "UNPLUG & SHUT OFF WATER TAP FIRST. Inspect only the external drain hose and accessible front debris filter cap.",
            "Do not test mains voltage, pump windings, or PCB outputs — escalate internal faults to a certified technician.",
        ],
        "bench_tip": "Samsung front-load external debris filter is typically behind the bottom-RIGHT access panel; verify on the official Samsung manual.",
    },
}


def build_technician_notes(
    tutorial: Optional[Dict[str, Any]],
    device_name: str = "",
    category_id: str = "",
    error_code: str = "",
    query_text: str = "",
) -> Optional[Dict[str, Any]]:
    """Build a fact-checked, bench-ready technician rundown dict with compatible parts.

    Returns None when category cannot be verified or when a laptop rundown would leak
    onto a non-laptop/PC device.
    """
    cat = (category_id or (tutorial or {}).get("category") or "").lower()
    dev_l = f"{device_name or ''} {query_text or ''}".strip().lower()
    code_key = (error_code or (tutorial or {}).get("code") or "").strip()

    if not cat or cat == "device":
        if re.search(r"wash|ecobubble|lg.*wash|bosch|siemens", dev_l):
            cat = "washer"
        elif re.search(r"fridge|refrigerator|\bac\b|air cond|dish|microwave|dryer|purifier", dev_l):
            cat = "appliance"
        elif re.search(r"\btv\b|hdmi|monitor", dev_l):
            cat = "tv"
        elif re.search(r"bud|airpod|headphone|bluetooth|speaker", dev_l):
            cat = "audio"
        elif re.search(r"valorant|steam|fortnite|game|gpu|directx|vanguard|eac|controller|rtx|gtx|radeon", dev_l):
            cat = "gaming"
        elif re.search(r"chrome|edge|office|word|excel|zoom|teams|windows update|disk 100|bsod", dev_l):
            cat = "software"
        elif re.search(r"ipad|tab\s*s\d|galaxy\s*tab|tablet", dev_l):
            cat = "tablet"
        elif re.search(r"iphone|samsung|galaxy|xiaomi|redmi|poco|huawei|honor|vivo|iqoo|oppo|find\s*x|pixel|nothing|redmagic|fairphone|oneplus|blackberry|blueberry|phone|mobile|android", dev_l):
            cat = "phone"
        elif re.search(r"laptop|notebook|macbook|chromebook|thinkpad|legion|loq|ideapad|yoga|tuf|rog|zenbook|vivobook|xps|inspiron|latitude|alienware|predator|nitro|aspire|katana|stealth|pavilion|omen|victus|envy|elitebook|desktop|workstation|\bpc\b", dev_l):
            cat = "laptop"
        else:
            return None

    # Normalize pc -> laptop ONLY when strictly laptop or pc
    lookup_cat = "laptop" if cat == "pc" else cat
    if lookup_cat not in CATEGORY_DEFAULTS:
        return None
    if lookup_cat == "laptop" and cat not in ("laptop", "pc"):
        return None

    # Match user-supplied device + query FIRST (so 'OPPO Find X10' overrides generic tutorial brands!)
    model_info: Optional[Dict[str, Any]] = None
    for hay in (dev_l, (tutorial or {}).get("brands", "").lower()):
        if not hay:
            continue
        for pat, info in MODEL_BENCH_NOTES:
            if re.search(pat, hay, re.I):
                model_info = info
                break
        if model_info:
            break

    base = dict(CATEGORY_DEFAULTS[lookup_cat])
    override = CODE_TECH_OVERRIDES.get(code_key)
    if override:
        for k in ("subsystem", "probable_faults", "measurements", "bench_tip"):
            if k in override:
                base[k] = override[k]

    compatible_parts = (
        (model_info or {}).get("compatible_parts")
        or base.get("compatible_parts")
        or {}
    )

    from spec_adapters import fetch_verified_spec_or_fallback

    brand_hint = ""
    if model_info:
        brand_hint = model_info["model_label"].split()[0]
    src_meta = fetch_verified_spec_or_fallback(
        brand=brand_hint,
        model_query=device_name or query_text or (tutorial or {}).get("title", ""),
        category=cat,
    ).to_dict()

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
        "source_metadata": src_meta,
        "accuracy_disclaimer": ACCURACY_DISCLAIMER,
    }
