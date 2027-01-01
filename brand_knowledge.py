"""
Celeronova v4.0 — Universal Brand, Chip, OS, Appliance & Error-Code Profiles
Used by the hybrid RAG engine to tailor answers for ANY device brand,
gaming laptop, GPU/CPU chip, OS, phone, or washing machine — even offline!
"""

from __future__ import annotations

from typing import Any, Dict, List

# Common user spelling variations / typos normalized before lookup
TYPO_MAP: Dict[str, str] = {
    "huwaei": "huawei",
    "huawai": "huawei",
    "hawei": "huawei",
    "xiomi": "xiaomi",
    "xaomi": "xiaomi",
    "readmi": "redmi",
    "nividia": "nvidia",
    "nvdia": "nvidia",
    "invidia": "nvidia",
    "mxi": "msi",
    "asus tuff": "asus tuf",
    "tuff": "tuf",
    "allienware": "alienware",
    "alenware": "alienware",
    "red magic": "redmagic",
    "blueberry": "blackberry",
    "black berry": "blackberry",
    "lenova": "lenovo",
    "linovo": "lenovo",
    "accer": "acer",
    "del ": "dell ",
    "fair phone": "fairphone",
    "honour": "honor",
    "samsng": "samsung",
    "samung": "samsung",
    "aple": "apple",
    "windoes": "windows",
    "windos": "windows",
    "mac book": "macbook",
    "waching machine": "washing machine",
    "washng machine": "washing machine",
    "nviddmkm": "nvlddmkm",
    "nvlldmkm": "nvlddmkm",
}

# Brand-specific, chip-specific, and OS-specific guidance injected dynamically into answers
BRAND_PROFILES: List[Dict[str, Any]] = [
    # --- Phones ---
    {
        "id": "honor", "name": "Honor", "category": "phone",
        "aliases": ["honor", "magic6", "magic 6", "magic5", "magic v3", "honor x9", "honor 200", "magicbook"],
        "os_note": "MagicOS (Android)",
        "tips": [
            "Open **System Manager** (Optimizer) > **Battery** > **App launch** to disable unwanted background auto-launch.",
            "For updates or diagnostics, check **My Honor** app > Support > Checkup.",
        ],
    },
    {
        "id": "huawei", "name": "Huawei", "category": "phone",
        "aliases": ["huawei", "mate 60", "mate 50", "pura 70", "p60", "p50", "nova", "matebook", "harmonyos", "emui"],
        "os_note": "EMUI / HarmonyOS",
        "tips": [
            "Use **Optimizer** > **App launch** > switch heavy apps to *Manage manually* to stop background drain or missed notifications.",
            "For app crashes or updates, verify apps through **AppGallery** / **Petal Search** (many Huawei models do not include Google Play Services).",
            "Run **My Huawei** > Support > Diagnostics to test hardware safely.",
        ],
    },
    {
        "id": "xiaomi", "name": "Xiaomi / Redmi / POCO", "category": "phone",
        "aliases": ["xiaomi", "redmi", "poco", "hyperos", "miui", "redmi note", "xiaomi 14", "xiaomi 15", "mi "],
        "os_note": "HyperOS / MIUI (Android)",
        "tips": [
            "Open **Security** app > **Boost speed** / **Battery** > set heavy drain apps to *Restrict background activity*.",
            "If Wi-Fi or Bluetooth lags after an update, go to **Settings > More connectivity options > Reset Wi-Fi, mobile networks, and Bluetooth**.",
            "Disable unnecessary system app ads/recommendations inside Settings to reduce background wakeups.",
        ],
    },
    {
        "id": "redmagic", "name": "RedMagic (Nubia Gaming)", "category": "phone",
        "aliases": ["redmagic", "nubia", "redmagic 9", "redmagic 10", "redmagic 8"],
        "os_note": "RedMagic OS (Android Gaming Phone)",
        "tips": [
            "Check the **built-in internal cooling fan vents** — brush loose dust away gently with a dry soft brush (never liquids) and toggle fan mode inside **Game Space**.",
            "During heavy gaming, enable **Charge Separation (Bypass Charging)** in Game Space so power runs straight to the phone instead of heating the battery.",
            "Switch refresh rate from 120Hz/144Hz to Auto when not gaming to extend standby battery.",
        ],
    },
    {
        "id": "fairphone", "name": "Fairphone", "category": "phone",
        "aliases": ["fairphone", "fairphone 5", "fairphone 4", "fairphone 3"],
        "os_note": "Fairphone OS (Modular Repairable Android)",
        "tips": [
            "Fairphone is uniquely designed with **user-replaceable modules** (battery, camera, USB-C port, display) — follow ONLY the official **Fairphone Repair Guide** for your model if a hardware module needs reseating or swapping.",
            "Power off completely before touching any removable back cover or battery module, and inspect the gold spring contacts for lint.",
        ],
    },
    {
        "id": "nothing", "name": "Nothing Phone", "category": "phone",
        "aliases": ["nothing phone", "nothing 2", "nothing 2a", "nothing 1", "cmf phone", "glyph"],
        "os_note": "Nothing OS (Android)",
        "tips": [
            "Check **Settings > Glyph Interface** if rear LEDs drain battery or stay stuck — toggle Flip to Glyph off/on to test.",
            "Force restart by holding **Power + Volume Up** or **Power + Volume Down** for 10–15 seconds until the Nothing logo appears.",
        ],
    },
    {
        "id": "blackberry", "name": "BlackBerry", "category": "phone",
        "aliases": ["blackberry", "bb10", "key2", "keyone", "bold", "curve", "z10", "q10"],
        "os_note": "BlackBerry OS (Legacy) / BlackBerry Android",
        "tips": [
            "Note: Classic **BlackBerry OS / BB10 cloud services** reached end-of-life (Jan 2022), so carrier provisioning, BBID, and older TLS websites may no longer connect reliably even on working hardware.",
            "For **Android BlackBerry models (KEYone / KEY2)**, use standard Android Safe Mode, clear app cache, and perform a Power + Vol Down force restart.",
            "If physical keyboard keys stick or miss taps, tilt gently and brush dust out with a dry soft brush.",
        ],
    },
    {
        "id": "apple-phone", "name": "Apple iPhone", "category": "phone",
        "aliases": ["iphone", "ios", "iphone 15", "iphone 16", "iphone 14", "iphone 13", "iphone 12"],
        "os_note": "iOS",
        "tips": [
            "Force restart (iPhone 8 / X / 11–16): quickly press **Volume Up**, quickly press **Volume Down**, then **hold Side button** until the Apple logo appears.",
            "Check **Settings > Battery > Battery Health & Charging** — below 80% maximum capacity means an official battery replacement is recommended.",
        ],
    },
    {
        "id": "samsung-phone", "name": "Samsung Galaxy", "category": "phone",
        "aliases": ["s24", "s23", "s25", "a55", "a54", "a35", "galaxy a15", "z flip", "z fold", "samsung phone", "galaxy"],
        "os_note": "One UI (Android)",
        "tips": [
            "Run built-in hardware checks inside **Samsung Members > Support > Phone diagnostics**.",
            "Force restart: hold **Side button + Volume Down** for 7–10 seconds (keeps all data).",
        ],
    },
    {
        "id": "other-phone", "name": "Android / Smartphone", "category": "phone",
        "aliases": ["oneplus", "pixel", "google pixel", "motorola", "moto", "sony xperia", "realme", "oppo", "vivo", "iqoo", "nokia", "tecno", "infinix", "phone", "smartphone", "android", "mobile"],
        "os_note": "Android",
        "tips": [
            "Use **Settings > Battery** to restrict idle drainers and test in **Safe mode** to rule out misbehaving downloaded apps.",
        ],
    },

    # --- Gaming & Consumer Laptops ---
    {
        "id": "asus-rog", "name": "ASUS ROG", "category": "laptop",
        "aliases": ["asus rog", "rog strix", "rog zephyrus", "rog flow", "rog ally", "zephyrus"],
        "os_note": "Windows 11 · ASUS ROG Gaming",
        "tips": [
            "Open **Armoury Crate** (or G-Helper) > switch GPU mode between **Standard / Eco / Ultimate** if battery drains fast or games stutter on the wrong GPU.",
            "Switch Performance Mode to **Silent** on battery or **Performance/Turbo** only when plugged into the original high-wattage barrel/USB-C charger.",
            "Update BIOS, chipset, and VGA drivers through **MyASUS** before reinstalling Windows.",
        ],
    },
    {
        "id": "asus-tuf", "name": "ASUS TUF Gaming", "category": "laptop",
        "aliases": ["asus tuf", "tuf gaming", "tuf a15", "tuf f15", "tuf a16", "tuf f16"],
        "os_note": "Windows 11 · ASUS TUF Gaming",
        "tips": [
            "Check **Armoury Crate > Device > GPU Power Saving** — if Wi-Fi drops or screen flickers, update the Realtek/MediaTek Wi-Fi driver via **MyASUS**.",
            "Keep the laptop elevated on a hard surface so rear & bottom intake vents stay clear during gaming.",
            "For black screen or no-boot, unplug everything and hold the Power button for **40 seconds** (ASUS EC reset), then reconnect the original charger.",
        ],
    },
    {
        "id": "asus", "name": "ASUS", "category": "laptop",
        "aliases": ["asus", "zenbook", "vivobook", "proart", "expertbook"],
        "os_note": "Windows 11 · ASUS",
        "tips": [
            "Run **MyASUS > System Diagnosis** and **Live Update** to pull verified chipset, BIOS, and Wi-Fi drivers.",
            "Hold Power for 40 seconds while unplugged to clear stuck EC/static power states.",
        ],
    },
    {
        "id": "alienware", "name": "Alienware (Dell Gaming)", "category": "laptop",
        "aliases": ["alienware", "m16", "m18", "x14", "x16", "aurora"],
        "os_note": "Windows 11 · Alienware",
        "tips": [
            "Open **Alienware Command Center (AWCC)** to check Thermal Profile (Balanced / Quiet / Performance) and monitor CPU/GPU fan RPMs.",
            "Run **Dell SupportAssist** or press **F12 at boot > Diagnostics** to test RAM, SSD, battery, and cooling fans.",
            "Avoid blocking the rear hexagonal exhaust vents with curtains or soft surfaces.",
        ],
    },
    {
        "id": "dell", "name": "Dell", "category": "laptop",
        "aliases": ["dell", "xps", "inspiron", "latitude", "precision", "vostro", "dell g15", "dell g16"],
        "os_note": "Windows 11 · Dell",
        "tips": [
            "Press **F12 on startup > Diagnostics** (ePSA) for built-in hardware tests without booting Windows.",
            "Check **Dell Command | Update** / **SupportAssist** for BIOS and Intel/AMD/NVIDIA driver updates.",
        ],
    },
    {
        "id": "msi", "name": "MSI", "category": "laptop",
        "aliases": ["msi", "katana", "raider", "stealth", "vector", "cyborg", "thin", "prestige", "titan"],
        "os_note": "Windows 11 · MSI",
        "tips": [
            "Open **MSI Center > User Scenario** — set *Balanced / Silent* on battery, or *Extreme Performance* (with Cooler Boost only temporarily) when gaming plugged in.",
            "For black screen/power glitches, locate the small **EC Reset pinhole** (or hold Power 30s while unplugged on newer MSI models) — check your exact model manual before poking any pinhole.",
            "Update GPU + chipset drivers cleanly via MSI Center or directly from AMD/NVIDIA.",
        ],
    },
    {
        "id": "lenovo", "name": "Lenovo", "category": "laptop",
        "aliases": ["lenovo", "thinkpad", "legion", "loq", "ideapad", "yoga", "thinkbook"],
        "os_note": "Windows 11 · Lenovo",
        "tips": [
            "Use **Lenovo Vantage** (or **Fn + Q** on Legion/LOQ/IdeaPad) to cycle thermal modes: Blue (Quiet), White (Auto), Red (Performance).",
            "For a dead/black screen, unplug everything and hold Power for **30–60 seconds** (Lenovo static discharge), then press the **Novo button** only if BIOS recovery is needed.",
        ],
    },
    {
        "id": "acer", "name": "Acer", "category": "laptop",
        "aliases": ["acer", "predator", "helios", "nitro", "nitro 5", "nitro v", "aspire", "swift"],
        "os_note": "Windows 11 · Acer",
        "tips": [
            "Open **NitroSense / PredatorSense** to verify fan speed curves and check whether the laptop is stuck in Power Saver mode.",
            "Update wireless and GPU drivers via **Acer Care Center** or official Acer Support using your serial number (SNID).",
        ],
    },
    {
        "id": "hp", "name": "HP", "category": "laptop",
        "aliases": ["hp ", "hewlett", "omen", "victus", "pavilion", "envy", "spectre", "elitebook", "probook"],
        "os_note": "Windows 11 · HP",
        "tips": [
            "Use **OMEN Gaming Hub** (on Omen/Victus) to check Performance mode and temps, or **HP Support Assistant** for BIOS/driver updates.",
            "Press **Esc > F2 at startup** to run HP PC Hardware Diagnostics.",
        ],
    },
    {
        "id": "macbook", "name": "Apple MacBook / Mac", "category": "laptop",
        "aliases": ["macbook", "macbook air", "macbook pro", "imac", "mac mini", "mac studio", "macos", "apple silicon", "m1", "m2", "m3", "m4"],
        "os_note": "macOS (Apple Silicon / Intel)",
        "tips": [
            "Apple Silicon (M1–M4) force restart: hold **Power/Touch ID 10s** until completely off. To enter **Safe Mode**, hold Power until 'Loading startup options', pick disk, hold **Shift**, and click Continue in Safe Mode.",
            "Check **Activity Monitor** > CPU / Memory / Energy tabs for runaway background processes causing heat or battery drain.",
        ],
    },

    # --- Computer Chips / GPUs / CPUs / OS ---
    {
        "id": "nvidia", "name": "NVIDIA GeForce GPU", "category": "laptop",
        "aliases": ["nvidia", "geforce", "rtx", "gtx", "cuda", "nvenc", "game ready", "rtx 4060", "rtx 4070", "rtx 4080", "rtx 4090", "rtx 3060", "rtx 3050"],
        "os_note": "NVIDIA GPU Drivers (Windows / Linux)",
        "tips": [
            "Update or **Clean Install** the **NVIDIA Game Ready** (or Studio) driver via the **NVIDIA App / GeForce Experience** (choose *Custom > Perform a clean installation*).",
            "Stuttering or wrong GPU used? Open **Windows Settings > System > Display > Graphics**, select your app/game, and force **High performance (NVIDIA GPU)**.",
            "Reset stuck display drivers instantly with **Win + Ctrl + Shift + B** — no reboot required.",
            "For stubborn driver crashes (black screen / TDR), verify temperatures and try rolling back one driver version.",
        ],
    },
    {
        "id": "amd", "name": "AMD Ryzen / Radeon", "category": "laptop",
        "aliases": ["amd", "ryzen", "radeon", "adrenalin", "rx 7600", "rx 7800", "rx 6600", "ryzen 5", "ryzen 7", "ryzen 9", "freesync", "fsr"],
        "os_note": "AMD CPU / GPU Drivers (Windows / Linux)",
        "tips": [
            "Update **AMD Software: Adrenalin Edition** (and **AMD Chipset Drivers**) directly from AMD's official site — skip Windows Update overwriting Radeon drivers if crashes happen.",
            "Stuttering or driver timeout? Turn off **Radeon Anti-Lag / Enhanced Sync / Overclocking** temporarily inside Adrenalin to isolate instability.",
            "On laptops with dual GPUs (AMD iGPU + dedicated GPU), make sure BIOS & chipset power-plan drivers are current and **Windows Power Mode** matches your workload.",
        ],
    },
    {
        "id": "intel", "name": "Intel Core / Arc / Iris", "category": "laptop",
        "aliases": ["intel", "core i5", "core i7", "core i9", "core ultra", "iris xe", "intel arc"],
        "os_note": "Intel CPU / GPU / Wi-Fi Drivers",
        "tips": [
            "Use **Intel Driver & Support Assistant (DSA)** to cleanly update graphics, Wi-Fi, and Bluetooth drivers.",
            "Note: if Wi-Fi drops after sleep, open **Device Manager > Network adapters > Intel Wi-Fi > Power Management** and uncheck *Allow the computer to turn off this device*.",
        ],
    },
    {
        "id": "windows", "name": "Windows PC (10 / 11)", "category": "laptop",
        "aliases": ["windows", "windows 11", "windows 10", "win11", "win10", "bsod", "blue screen", "pc"],
        "os_note": "Microsoft Windows 10 / 11",
        "tips": [
            "For corrupted system files or random crashes, open **Terminal / CMD as Administrator** and run: `sfc /scannow` (safe built-in Windows integrity check).",
            "For black screen or GPU freeze, press **Win + Ctrl + Shift + B** to reload graphics drivers safely.",
            "Check **Task Manager (Ctrl + Shift + Esc)** for >80% CPU, RAM, or Disk hogs and review **Startup apps**.",
        ],
    },

    # --- Washing Machines & Home Appliances ---
    {
        "id": "lg-washer", "name": "LG Washing Machine", "category": "appliance",
        "aliases": ["lg washing machine", "lg washer", "turbowash", "lg direct drive", "lg front load", "lg top load", "lg"],
        "os_note": "LG Home Appliance",
        "tips": [
            "Common LG codes: **OE** = Drain error (check kinked hose & clean front bottom drain filter when unplugged/cool); **IE** = Water inlet (check tap open & inlet mesh filter); **UE** = Unbalanced load (redistribute laundry evenly); **dE/dE1** = Door lock; **LE** = Motor locked (pause, unplug 10 min, lighten load).",
            "Use **LG ThinQ Smart Diagnosis** (if supported) to read the exact fault code without opening any panel.",
        ],
    },
    {
        "id": "samsung-washer", "name": "Samsung Washing Machine", "category": "appliance",
        "aliases": ["samsung washing machine", "samsung washer", "ecobubble", "addwash", "samsung front load", "samsung top load"],
        "os_note": "Samsung Home Appliance",
        "tips": [
            "Common Samsung codes: **4E / 4C** = Water supply (check faucets & inlet hose kink); **5E / 5C** = Drain issue (clean bottom debris filter when unplugged/cool); **UE / UB** = Unbalanced load (redistribute clothes & level feet); **dE / dC** = Door open/latch; **LC** = Leak detected (turn off water & call service!).",
            "Note: **LC / water leak near power** or burning smell requires shutting off water/power safely and calling a certified technician.",
        ],
    },
    {
        "id": "other-appliance", "name": "Home Appliance", "category": "appliance",
        "aliases": ["bosch", "whirlpool", "ifb", "haier", "siemens", "miele", "panasonic", "godrej", "voltas", "daikin", "blue star", "washing machine", "washer", "dryer", "fridge", "refrigerator", "ac", "air conditioner", "microwave", "dishwasher", "purifier"],
        "os_note": "General Home Appliance",
        "tips": [
            "Record the exact blinking pattern or alphanumeric **error code** shown on the panel and check the manufacturer's official code lookup page.",
            "Only clean accessible external lint/air/drain filters while **unplugged and cool** — never open back panels or electrical boxes.",
        ],
    },
]

# Error code dictionary recognized directly inside any user query!
ERROR_CODES: Dict[str, Dict[str, str]] = {
    "oe": {
        "category": "appliance",
        "title": "OE — Drainage Error (commonly LG)",
        "explain": "Water isn't draining within the expected time. Usually caused by a clogged bottom drain pump filter, kinked drain hose, or blocked household drain pipe.",
        "check": "Unplug the washer, place a shallow tray & towel under the small bottom-front flap, open the drain hose plug to empty water, unscrew and rinse the lint/debris filter, check for coins/hairpins, and verify the rear drain hose isn't kinked or pushed too deep into the wall pipe.",
    },
    "ie": {
        "category": "appliance",
        "title": "IE — Water Inlet Error (commonly LG)",
        "explain": "The machine isn't filling with enough water in time.",
        "check": "Confirm both cold/hot water taps are fully open, check the supply hose isn't kinked, and (with water shut off) rinse any sand/sediment out of the small inlet mesh screen at the rear valve.",
    },
    "ue": {
        "category": "appliance",
        "title": "UE / UB — Unbalanced Load Error (Samsung / LG)",
        "explain": "The drum couldn't balance clothes properly for a high-speed spin (very common with a single heavy towel/blanket or uneven feet).",
        "check": "Pause/open the door once unlocked, spread bulky items evenly or add 1–2 small towels to balance, reduce overload, and check that all 4 adjustable feet sit firmly flat on the floor.",
    },
    "4e": {
        "category": "appliance",
        "title": "4E / 4C — Water Supply Error (Samsung)",
        "explain": "No water or very low water pressure is reaching the drum.",
        "check": "Ensure the water faucet is fully turned on, straighten kinked inlet hoses, and inspect the mesh filter inside the rear inlet connection (with water turned off).",
    },
    "4c": {
        "category": "appliance",
        "title": "4C / 4E — Water Supply Error (Samsung)",
        "explain": "No water or insufficient water pressure detected during fill.",
        "check": "Confirm the supply tap is fully open, inlet hose isn't bent/frozen, and clean the inlet mesh screen gently.",
    },
    "5e": {
        "category": "appliance",
        "title": "5E / 5C — Drain Error (Samsung)",
        "explain": "Water failed to drain properly from the drum.",
        "check": "Unplug the machine, place towels/pan under the bottom-right debris filter door, drain residual water, clean coins/lint from the filter, and check the drain hose for kinks.",
    },
    "5c": {
        "category": "appliance",
        "title": "5C / 5E — Drain Error (Samsung)",
        "explain": "Drain pump or hose blockage preventing water exit.",
        "check": "Unplug safely, drain via the bottom front access flap, clean the debris filter, and check for a pinched hose.",
    },
    "le": {
        "category": "appliance",
        "title": "LE — Motor Locked / Overload (LG)",
        "explain": "The drum motor couldn't spin freely — often caused by an overloaded drum, excess suds, or a temporary thermal lock.",
        "check": "Unplug for 10 minutes to reset the motor controller, remove half the wet laundry load, check if anything is wedged visibly inside the drum gap, and run Spin only. If LE repeats empty, call authorized service.",
    },
    "de": {
        "category": "appliance",
        "title": "dE / dE1 / dC — Door Lock / Latch Error (LG / Samsung)",
        "explain": "The machine detects the door isn't fully closed or latched safely before starting.",
        "check": "Make sure no sleeve or cloth is pinched in the rubber gasket, push the door firmly until it clicks, wipe the latch area dry, and restart the cycle.",
    },
    "dc": {
        "category": "appliance",
        "title": "dC / dE — Door Open / Latch Error (Samsung)",
        "explain": "The door isn't securely closed or latched.",
        "check": "Check fabric isn't caught in the door seal, close firmly until locked, and press Start again.",
    },
    "lc": {
        "category": "appliance",
        "title": "LC / LC1 — Water Leak Warning (Samsung)",
        "explain": "Moisture/water has been detected in the base leak sensor — SAFETY CHECK.",
        "check": "Turn off the water faucet immediately, unplug if completely dry and safe, check for visible hose drips behind the machine, and call a certified technician before running again.",
    },
    "bsod": {
        "category": "laptop",
        "title": "BSOD — Windows Blue Screen of Death",
        "explain": "A critical driver, memory, overheating, or corrupted OS file forced Windows to stop safely to prevent data corruption.",
        "check": "Note the exact STOP code (e.g. VIDEO_TDR_FAILURE, IRQL_NOT_LESS_OR_EQUAL, WHEA_UNCORRECTABLE_ERROR). Boot normally or into Safe Mode, update/roll back your GPU & chipset drivers, run `sfc /scannow` in Admin Terminal, and check temps/free SSD space.",
    },
    "tdr": {
        "category": "laptop",
        "title": "VIDEO_TDR_FAILURE / GPU Driver Timeout (NVIDIA / AMD)",
        "explain": "Your graphics driver stopped responding and Windows failed to reset it in time.",
        "check": "Press Win + Ctrl + Shift + B to reload the driver; if recurring, clean-install the latest AMD Adrenalin or NVIDIA Game Ready driver (or roll back one version), disable GPU overclocks, and monitor GPU temperatures under load.",
    },
}
