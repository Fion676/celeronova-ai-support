"""Grounded universal tutorial engine for Celeronova v8.6.

Separates STRICTLY:
  1. Verified Device Facts (only from Wikimedia / Repair.wiki / EPREL)
  2. Model/OS-Tailored Diagnostic Steps (safe software, settings, port, firmware, external checks)
Zero fabricated voltages, pinouts, screw sizes, battery part codes, or unverified dialer codes.
Outputs are cached in ttl_cache.py by normalized (exact_model, symptom, error_code).
"""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional

from device_parser import clean_device_label
from spec_adapters import truncate_sentence
from ttl_cache import TTL_QUERY_S, cache_get, cache_set, normalize_cache_key


def _tailored_steps(
    model_label: str,
    brand: str,
    category: str,
    os_name: str,
    symptom: str,
    error_code: Optional[str],
    has_internal_guide: bool,
    app_or_game: str = "",
    engine: str = "",
) -> List[Dict[str, Any]]:
    sym_l = (symptom or "").lower()
    os_l = (os_name or "").lower()
    mod_l = (model_label or "").lower()
    br_l = (brand or "").lower()
    eng_l = (engine or "").lower()
    code_u = (error_code or "").upper()
    is_wifi = any(k in sym_l for k in ("wi-fi", "wifi", "internet", "network", "disconnect", "red light", "red internet"))
    is_power = any(k in sym_l for k in ("turn on", "charge", "charging", "boot", "dead", "power"))
    is_app_lag = bool(app_or_game) or any(k in sym_l for k in ("lag", "fps", "stutter", "choppy", "frame drop"))

    if is_app_lag and (category in ("pc", "laptop", "tablet", "phone") or app_or_game):
        app_lbl = app_or_game or "the game/app"
        is_ipados_ios = ("ipados" in os_l or "ios" in os_l or "ipad" in mod_l or "iphone" in mod_l)
        is_macos = ("macos" in os_l or "macbook" in mod_l or re.search(r"\b(imac|mac\s+mini|mac\s+studio)\b", mod_l))
        is_windows = ("windows" in os_l or category in ("pc", "laptop")) and not is_macos and not is_ipados_ios

        if is_windows:
            is_lap = category == "laptop" or "laptop" in mod_l
            is_asus = "asus" in br_l or "tuf" in mod_l or "rog" in mod_l
            is_lenovo = "lenovo" in br_l or "legion" in mod_l or "loq" in mod_l
            is_alien = "alienware" in br_l or "alienware" in mod_l

            if is_asus:
                oem_step = {
                    "step": 2,
                    "title": f"Set ASUS Armoury Crate / G-Helper on {model_label}",
                    "detail": f"Keep {model_label} plugged into its original AC adapter. Open ASUS Armoury Crate (or G-Helper) → set GPU Mode to Standard or Ultimate (NOT Eco) and Operating Mode to Performance or Turbo.",
                }
            elif is_lenovo:
                oem_step = {
                    "step": 2,
                    "title": f"Set Lenovo Vantage GPU & Performance mode on {model_label}",
                    "detail": f"Keep {model_label} plugged into its AC adapter. Open Lenovo Vantage → switch GPU Working Mode to dGPU or Hybrid Mode and Thermal Mode to Performance.",
                }
            elif is_alien:
                oem_step = {
                    "step": 2,
                    "title": f"Set Alienware Command Center Performance profile",
                    "detail": f"Keep {model_label} plugged in. Open Alienware Command Center → select the Performance thermal/power profile during play.",
                }
            else:
                pwr_detail = (
                    f"Keep {model_label} connected to its original AC adapter during play (battery mode throttles CPU/GPU clocks). Set Windows Settings → System → Power & battery to Best performance."
                    if is_lap
                    else "Open Windows Settings → System → Power & battery (or Control Panel → Power Options) and select Best performance / High performance."
                )
                oem_step = {
                    "step": 2,
                    "title": f"Plug in {model_label} & switch to Best Performance mode" if is_lap else f"Set Windows power plan to High / Best Performance on {model_label}",
                    "detail": pwr_detail,
                }

            if "unreal engine 5" in eng_l or "ue5" in eng_l:
                eng_step = {
                    "step": 4,
                    "title": f"Allow Unreal Engine 5 shader compilation on {app_lbl}",
                    "detail": f"{app_lbl} uses Unreal Engine 5: stay on the main menu or opening area 2–3 minutes on first launch for shader compilation stutter to settle. Lower Volumetric Clouds/Shadows one tier and enable DLSS/FSR with Render Scale at 80–100%.",
                }
            elif "unity" in eng_l:
                eng_step = {
                    "step": 4,
                    "title": f"Check Unity frame-pacing & V-Sync in {app_lbl}",
                    "detail": f"{app_lbl} uses Unity: toggle between Exclusive Fullscreen and Borderless Windowed, test V-Sync On/Off for frame pacing, and allow shader cache warmup after updates.",
                }
            else:
                eng_step = {
                    "step": 4,
                    "title": "Wait out first-launch shader compilation stutter",
                    "detail": f"If {app_lbl} is newly installed or just updated, let the initial shader compilation finish and stay in-game 5–10 minutes on the first run before judging frame pacing.",
                }

            return [
                {"step": 1, "title": f"Force {app_lbl} onto the dedicated GPU (dGPU)", "detail": f"Open Windows Settings → System → Display → Graphics → select {app_lbl} → Options → choose High performance (NVIDIA/AMD dGPU) instead of integrated graphics."},
                oem_step,
                {"step": 3, "title": "Update to the latest Game Ready GPU driver", "detail": "Install the latest official GPU driver via NVIDIA App, AMD Adrenalin, or Intel Arc Control, then reboot once. New game releases often rely on day-one driver optimizations."},
                eng_step,
                {"step": 5, "title": f"Disable overlays & tune upscaling/render scale in {app_lbl}", "detail": f"Turn off Discord, GeForce, Steam, and Xbox Game Bar overlays. Inside {app_lbl} Graphics settings, enable upscaling (DLSS/FSR/XeSS if supported) or lower Render Scale (1.0x → 0.8x), drop Shadows one tier, and cap FPS to your panel refresh rate."},
                {"step": 6, "title": f"Verify {app_lbl} game files & free SSD space", "detail": f"Run 'Verify integrity of game files' / Repair in your launcher (Steam, Epic, or standalone client) and keep at least 20–30 GB free on your SSD for shader caches and streaming assets."},
                {"step": 7, "title": "Check Task Manager load, temps & intake vents", "detail": "Close high-CPU/RAM background apps and browsers in Task Manager, ensure cooling vents are clear on a hard flat surface, and check CPU/GPU temps aren't thermal throttling."},
                {"step": 8, "title": "Reset GPU shader cache & test network ping", "detail": "Clear your GPU driver shader cache (NVIDIA/AMD panel or Windows Disk Cleanup → DirectX Shader Cache) and test Ethernet vs 5 GHz Wi-Fi to separate network ping spikes from local frame drops."},
            ]

        if is_ipados_ios:
            os_lbl = "iPadOS" if ("ipad" in mod_l or "ipados" in os_l) else "iOS"
            return [
                {"step": 1, "title": f"Turn off Low Power Mode on {model_label}", "detail": f"Open Settings → Battery and disable Low Power Mode ({os_lbl} lowers CPU/GPU clocks and display frame rate when active)."},
                {"step": 2, "title": "Check storage headroom & close background apps", "detail": f"Open Settings → General → {'iPad' if os_lbl == 'iPadOS' else 'iPhone'} Storage and keep at least 15–20 GB free for shader caching and game assets; swipe away heavy background apps."},
                {"step": 3, "title": "Cool the device & remove thick cases", "detail": "Playing while fast-charging or inside thick sleeves causes thermal throttling. Unplug briefly, remove the case, and let the device cool for 5 minutes before relaunching."},
                {"step": 4, "title": f"Lower in-game graphics preset in {app_lbl}", "detail": f"In {app_lbl} Settings → Graphics, step Resolution / Shadow Quality / Frame Rate down one tier (e.g., Medium + 60 FPS) to eliminate stutter during heavy scenes."},
                {"step": 5, "title": f"Update {app_lbl} & {os_lbl}", "detail": f"Check the App Store for {app_lbl} patches and Settings → General → Software Update for {os_lbl} updates."},
                {"step": 6, "title": "Check first-launch shader stutter & screen brightness", "detail": f"After a fresh {app_lbl} patch, allow 5–10 minutes for shader warmup and slightly reduce screen brightness (high OLED/mini-LED brightness adds thermal load)."},
                {"step": 7, "title": "Test network stability & verify save backup", "detail": "Switch between 5 GHz Wi-Fi and another network to isolate ping spikes, ensure your game account is cloud-linked, then restart before considering a clean reinstall."},
            ]

        if is_macos:
            return [
                {"step": 1, "title": f"Check Activity Monitor memory pressure on {model_label}", "detail": "Open Activity Monitor → Memory and CPU tabs; quit high-RAM background apps (browsers, Docker, VMs) if Memory Pressure turns yellow or red."},
                {"step": 2, "title": "Disable Low Power Mode & plug in power", "detail": "Open System Settings → Battery and turn Low Power Mode off so macOS lets the chip sustain boost clocks."},
                {"step": 3, "title": "Check thermals & airflow", "detail": "Place the Mac on a hard flat surface (avoid beds/blankets), unplug unnecessary hubs if hot, and give it a few minutes to cool if throttling."},
                {"step": 4, "title": f"Check native vs compatibility mode for {app_lbl}", "detail": f"Confirm whether {app_lbl} is running natively on Apple Silicon or via Rosetta/compatibility layer, update both macOS and {app_lbl}, and lower in-game graphics presets/resolution."},
                {"step": 5, "title": "Disable overlays & verify game files", "detail": "Quit screen recorders/Discord overlays, verify free SSD headroom (20+ GB), and repair/verify game files in your launcher."},
            ]

        # Android / One UI phone or tablet
        is_oneui = "one ui" in os_l or "samsung" in mod_l
        perf_step = (
            f"On {model_label} ({os_name or 'One UI'}), open Game Booster / Performance Profile and turn off Power saving mode (disable Game Optimization throttling restrictions during play)."
            if is_oneui
            else f"Disable Battery Saver on {model_label} ({os_name or 'Android'}) and switch your phone/tablet to Performance / Gaming Mode if available."
        )
        return [
            {"step": 1, "title": f"Disable Battery Saver & check Game Mode on {model_label}", "detail": perf_step},
            {"step": 2, "title": "Check display refresh rate & close background apps", "detail": "Verify Motion smoothness / Refresh rate in Display settings matches your game target (60 Hz or 120 Hz) and close heavy background apps/floating overlays."},
            {"step": 3, "title": "Let the device cool & remove thick cases", "detail": "Avoid gaming while fast-charging; remove insulating cases if warm and pause 5 minutes to prevent thermal throttling."},
            {"step": 4, "title": f"Clear {app_lbl} cache & check free storage", "detail": f"Open Settings → Apps → {app_lbl} → Storage → Clear cache (do NOT clear data unless account is linked) and keep 15–20 GB free."},
            {"step": 5, "title": f"Tune graphics in {app_lbl} & update {os_name or 'Android'}", "detail": f"Lower Rendering Quality / Shadow Quality one tier, test 60 FPS, and install pending {app_lbl} and {os_name or 'Android'} updates."},
            {"step": 6, "title": "Check shader warmup & test network ping", "detail": f"Allow a few minutes after updates for shader compilation, and toggle Wi-Fi vs mobile data to separate ping spikes from frame drops."},
            {"step": 7, "title": "Back up cloud save & test clean reinstall", "detail": f"Confirm your {app_lbl} account is linked, clear residual resources/reinstall cleanly, and review official game/OEM support notes."},
        ]

    if category == "router":
        return [
            {"step": 1, "title": f"Read WAN / Internet LED on {model_label}", "detail": "Check if the ISP optical modem/ONT upstream shows solid green/white or LOS/red. A red Internet LED on the router usually means the upstream ISP link or PPPoE/DHCP session dropped — not a broken router."},
            {"step": 2, "title": "Power-cycle modem first, then router", "detail": "Unplug both for 30 seconds. Power on the ISP modem/ONT first, wait 2 minutes for sync, then power on the router."},
            {"step": 3, "title": "Inspect WAN Ethernet cable & port", "detail": "Verify the cable clicks firmly into the modem LAN port and the router WAN (Internet) port. Test a spare Cat5e/Cat6 cable if available."},
            {"step": 4, "title": f"Check {brand or 'Router'} WebUI / companion app status", "detail": f"Log in via the official {brand or 'router'} WebUI or app to check WAN IP, PPPoE credentials, DNS, and firmware updates before considering a factory reset."},
            {"step": 5, "title": "ISP escalation / official manual", "detail": "If WAN still shows 'Disconnected' with a known-good cable, contact your ISP to check line outage/MAC binding or verify steps in the official OEM manual below."},
        ]

    if category == "printer":
        if code_u == "5B00" or "5b00" in sym_l:
            return [
                {"step": 1, "title": f"What Error 5B00 means on {model_label}", "detail": "On Canon PIXMA printers, Error 5B00 indicates the internal waste ink absorber counter is full (a protective lockout to prevent ink overflow inside the chassis)."},
                {"step": 2, "title": "Power off & inspect externally only", "detail": "Turn the printer off and unplug power from the wall before inspecting for visible ink leaks or standing residue around the bottom/rear tray."},
                {"step": 3, "title": "Do NOT force-print or ignore the lockout", "detail": "Continuing to force resets without inspecting/replacing a saturated ink absorber pad can cause ink spills inside the printer and damage electronics."},
                {"step": 4, "title": "Use official service support for pad & counter reset", "detail": f"Contact {brand or 'Canon'} authorized service (or check the official OEM manual linked below) to replace/clean the waste ink absorber pad and reset the service counter safely."},
            ]
        return [
            {"step": 1, "title": f"Restart {model_label} & check status lights", "detail": "Power off, unplug from the wall for 60 seconds, then plug back in directly (avoid overloaded power strips). Note the exact blink count or code."},
            {"step": 2, "title": "Clear external paper path & check trays", "detail": "Remove loose sheets and inspect visible paper feed paths gently without forcing rollers or touching hot internal fuser areas (on laser printers)."},
            {"step": 3, "title": "Verify USB / Wi-Fi link & ink/toner levels", "detail": f"Re-open the official {brand or 'printer'} utility app to confirm online status, ink/toner level, and firmware updates."},
            {"step": 4, "title": "Reset print spooler / reinstall official driver", "detail": "Clear stuck print jobs in OS Print Queue and reinstall the official driver directly from the manufacturer support link below."},
        ]

    if category == "phone" and is_wifi:
        os_hint = os_name or "Android"
        if "hyperos" in os_hint.lower() or "miui" in os_hint.lower():
            path_hint = "Settings → Connection & sharing (or More connectivity options) → Reset Wi-Fi, mobile networks, and Bluetooth"
        elif "one ui" in os_hint.lower():
            path_hint = "Settings → General management → Reset → Reset Wi-Fi and Bluetooth settings"
        elif "coloros" in os_hint.lower() or "oxygenos" in os_hint.lower():
            path_hint = "Settings → System / Additional settings → Back up & reset → Reset phone → Reset network settings"
        elif "ios" in os_hint.lower():
            path_hint = "Settings → General → Transfer or Reset iPhone → Reset → Reset Network Settings"
        else:
            path_hint = f"Settings → System → Reset options → Reset Wi-Fi, mobile & Bluetooth ({os_hint})"
        return [
            {"step": 1, "title": f"Toggle Airplane Mode & reboot {model_label}", "detail": "Turn Airplane Mode ON for 15 seconds, turn it OFF, then restart the phone to refresh the radio stack."},
            {"step": 2, "title": "Forget & reconnect to the Wi-Fi network", "detail": "Tap your Wi-Fi network → Forget, then reconnect. If dual-band, test both 2.4 GHz and 5 GHz (router band-steering can stall older radios)."},
            {"step": 3, "title": f"Reset network settings ({os_hint})", "detail": f"Open {path_hint}. This clears broken Wi-Fi/Bluetooth profiles without deleting personal photos or apps."},
            {"step": 4, "title": "Test Safe Mode & check Private DNS / VPN", "detail": "Temporarily disable VPNs and set Private DNS to Automatic/Off to confirm a third-party app isn't blocking traffic."},
            {"step": 5, "title": "Check OS updates & official support", "detail": f"Install pending {os_hint} updates and verify wireless diagnostics via the official {brand or 'OEM'} support portal below." + (" Check the verified Repair.wiki notes above for model-specific faults." if has_internal_guide else "")},
        ]

    if category == "phone" and is_power:
        return [
            {"step": 1, "title": f"Force restart {model_label}", "detail": f"Hold Power (+ Volume Down or Volume Up per {brand or 'model'} instructions) for 10–15 seconds while unplugged to clear a frozen OS state."},
            {"step": 2, "title": "Inspect USB-C port externally (dry only)", "detail": "Shine a flashlight into the charging port and clear loose pocket lint gently with a wooden/plastic toothpick — never use metal tools or liquids."},
            {"step": 3, "title": "Test a certified cable & wall brick for 20 min", "detail": "Try a known-good charger and direct wall outlet for 15–20 minutes (deeply discharged cells stay black briefly before showing the battery icon)."},
            {"step": 4, "title": "Escalation for internal hardware", "detail": "If the phone gets hot, smells unusual, shows swelling, or stays completely dead after testing cables, stop and follow the official OEM manual or external teardown links below."},
        ]

    if category in ("camera", "console", "wearable", "audio", "tv"):
        os_suffix = f" ({os_name})" if os_name else ""
        return [
            {"step": 1, "title": f"Power-cycle {model_label}", "detail": "Power off completely (hold Power 10–15s if frozen), remove external accessories/cards, wait 30 seconds, and restart."},
            {"step": 2, "title": "Inspect external ports, cables & contacts", "detail": "Clean visible dust from ports/pogo pins with a dry soft brush and test with a known-good cable or charger."},
            {"step": 3, "title": f"Check firmware / companion app{os_suffix}", "detail": f"Update firmware via the official {brand or 'OEM'} utility/app and note any exact blink pattern or error code."},
            {"step": 4, "title": "Verify via official OEM support", "detail": "Never open sealed or mains-powered enclosures without training — use the official support & external links below."},
        ]

    if category in ("washer", "appliance"):
        app_sub = "appliance"
        if category == "washer" or re.search(r"\b(washing\s+machine|washer|ecobubble|dryer)\b", mod_l):
            app_sub = "washer"
        elif re.search(r"\b(dish\s*washer)\b", mod_l):
            app_sub = "dishwasher"
        elif re.search(r"\b(fridge|refrigerator|freezer)\b", mod_l):
            app_sub = "fridge"
        elif re.search(r"\b(air\s+conditioner|\bac\b|split\s+ac|window\s+ac)\b", mod_l):
            app_sub = "ac"
        elif re.search(r"\b(microwave|oven)\b", mod_l):
            app_sub = "microwave"
        elif re.search(r"\b(purifier|air\s+purifier)\b", mod_l):
            app_sub = "purifier"

        if app_sub == "washer":
            return [
                {"step": 1, "title": f"Unplug {model_label} & turn off water supply", "detail": "Shut off the wall tap and unplug from the wall outlet (keep dry!) if you see water leaking near the hoses, floor, or outlet."},
                {"step": 2, "title": "Inspect external inlet & drain hoses", "detail": "Check visible rear water inlet hose couplings, rubber washer seals, and the drain hose standpipe for kinks, loose clamps, or splits — tighten by hand only."},
                {"step": 3, "title": "Check door gasket & accessible front drain trap", "detail": "Wipe debris from the door rubber seal/glass and, with a shallow pan and towel underneath while unplugged, check the accessible front drain lint trap cap is seated tightly."},
                {"step": 4, "title": "Check detergent drawer & leveling feet", "detail": "Oversudsing or excessive tilt can cause leaks and vibration. Use HE detergent, verify leveling feet sit firmly, and avoid overloading."},
                {"step": 5, "title": "Record error code & contact certified technician", "detail": f"Note any displayed code and look it up on the official {brand or 'OEM'} support portal. Escalate any internal hose, pump, motor, or electrical leak to a certified technician."},
            ]
        if app_sub == "dishwasher":
            return [
                {"step": 1, "title": f"Unplug / switch off {model_label} & shut water valve", "detail": "Cut power at the outlet/breaker and close the under-sink water supply valve if water is leaking externally."},
                {"step": 2, "title": "Inspect external supply & drain hoses", "detail": "Check under-sink inlet and drain hose connections for drips or kinks without removing internal base panels."},
                {"step": 3, "title": "Check door seal & bottom basket filter", "detail": "Wipe food debris from the perimeter door gasket and rinse the removable bottom tub filter under running water."},
                {"step": 4, "title": "Record error code & escalate internal faults", "detail": f"Look up any error code on the official {brand or 'OEM'} support portal. Call a certified technician for internal leaks, pump, or electrical faults."},
            ]
        if app_sub == "fridge":
            return [
                {"step": 1, "title": f"Check power & door seals on {model_label}", "detail": "Verify the wall outlet works and inspect magnetic door gaskets for gaps, tears, or debris preventing a tight seal."},
                {"step": 2, "title": "Clear interior airflow vents & check temperature dial", "detail": "Ensure food containers aren't blocking cold-air vents and confirm temperature settings weren't bumped."},
                {"step": 3, "title": "Check external clearance & drain/drip awareness", "detail": "Leave manufacturer-recommended airflow clearance around exterior sides/rear. Do not open sealed refrigerant tubing or rear compressor compartments."},
                {"step": 4, "title": "Look up error code / call certified technician", "detail": f"Check the official {brand or 'OEM'} support portal for any code. Sealed cooling-system, gas, or internal electrical faults require a certified technician."},
            ]
        if app_sub == "ac":
            return [
                {"step": 1, "title": f"Check thermostat mode & power breaker on {model_label}", "detail": "Verify Cool mode, set temperature below room temp, and check the outdoor/wall breaker switch without opening any panels."},
                {"step": 2, "title": "Clean removable front air filter", "detail": "With power switched off, gently remove, rinse, and completely dry the accessible front mesh air filter before reinstalling."},
                {"step": 3, "title": "Inspect exterior condensate drain & airflow clearance", "detail": "Confirm the outdoor unit vents aren't blocked by debris and the visible exterior condensate drain tube isn't kinked."},
                {"step": 4, "title": "Record error code & escalate refrigerant/electrical work", "detail": f"Check any blink code on the official {brand or 'OEM'} portal. Never open refrigerant lines, sealed loops, or electrical panels — call a licensed HVAC technician."},
            ]
        if app_sub == "purifier":
            return [
                {"step": 1, "title": f"Unplug {model_label} & inspect power cord", "detail": "Turn off and unplug before removing any exterior cover. Confirm the wall outlet works normally."},
                {"step": 2, "title": "Clean pre-filter & check filter life indicator", "detail": "Vacuum dust from the removable exterior pre-filter and check whether the HEPA/carbon filter has protective plastic wrap removed or needs replacement."},
                {"step": 3, "title": "Clear intake/outlet vents & sensor window", "detail": "Wipe the external dust-sensor opening gently with a dry cotton swab and keep 30 cm clearance around vents."},
                {"step": 4, "title": "Check official manual / certified service", "detail": f"Consult the official {brand or 'OEM'} support portal for model-specific codes or persistent motor/electrical faults."},
            ]
        if app_sub == "microwave":
            return [
                {"step": 1, "title": f"Unplug {model_label} & do not open chassis", "detail": "Microwave enclosures contain high-voltage components that retain lethal charge even unplugged. External checks only."},
                {"step": 2, "title": "Inspect door latch & seal externally", "detail": "Check the door closes flush with no visible damage to the door mesh, frame, or hinge."},
                {"step": 3, "title": "Test wall outlet & external ventilation", "detail": "Confirm the outlet works with a low-power lamp and exterior air vents are unobstructed."},
                {"step": 4, "title": "Escalate any internal fault to certified service", "detail": f"For heating failure, sparking, or error codes, stop use and contact an authorized {brand or 'OEM'} service center."},
            ]
        return [
            {"step": 1, "title": f"Unplug {model_label} & perform visual external check", "detail": "Switch off/unplug at the wall and check outlet power, breaker, and exterior cords or hoses safely."},
            {"step": 2, "title": "Inspect accessible external filters, seals & clearance", "detail": "Clean only user-removable exterior filters/seals per the owner's manual without opening internal panels."},
            {"step": 3, "title": "Record exact error code & consult OEM portal", "detail": f"Look up the exact model nameplate and displayed code on the official {brand or 'OEM'} support site."},
            {"step": 4, "title": "Escalate internal faults to a certified technician", "detail": "Never attempt internal electrical, PCB, motor, or sealed-system work yourself."},
        ]

    # Generic model/OS-tailored walkthrough (no fabricated hardware specs!)
    os_suffix = f" ({os_name})" if os_name else ""
    return [
        {"step": 1, "title": f"Restart {model_label} & isolate external causes", "detail": f"Perform a clean restart{os_suffix}, unplug unnecessary peripherals/accessories, and note whether the symptom ({symptom or 'issue'}) happens immediately or after sleep/load."},
        {"step": 2, "title": "Check external ports, cables & connectivity", "detail": "Verify power/data cables are firmly seated and test a known-good wall outlet or spare cable."},
        {"step": 3, "title": f"Update firmware / drivers / OS{os_suffix}", "detail": f"Check official {brand or 'manufacturer'} software/settings for pending security, driver, or firmware updates."},
        {"step": 4, "title": "Review official documentation", "detail": "For internal hardware faults or schematics, verify exact model/SKU and instructions via the official OEM manual or external teardown search below."},
    ]


def build_universal_tutorial(
    parsed: Dict[str, Any],
    intel: Dict[str, Any],
) -> Optional[Dict[str, Any]]:
    """Return cached, grounded tutorial separating Verified Device Facts vs Tailored Diagnostic Steps."""
    if parsed.get("is_pure_software") or parsed.get("is_followup"):
        return None

    exact_model = clean_device_label(parsed.get("exact_model") or "")
    if not exact_model:
        return None
    brand = (parsed.get("brand") or "").strip()
    category = (parsed.get("device_category") or "device").strip()
    raw_os = (parsed.get("os_or_platform") or "").strip()
    os_name = "" if raw_os.lower().startswith("verify os") else raw_os
    symptom = (parsed.get("symptom") or "").strip()
    error_code = parsed.get("error_code")
    app_or_game = (parsed.get("app_or_game") or "").strip()

    sw = intel.get("software_intel") if isinstance(intel.get("software_intel"), dict) else {}
    sw_engine = str(sw.get("engine") or "").strip()
    sw_genre = str(sw.get("genre") or "").strip()

    ck = normalize_cache_key("utut_v87", f"{exact_model}|{app_or_game}|{sw_engine}|{category}|{os_name}|{symptom}|{error_code or ''}|{intel.get('has_verified_internal_guide')}")
    cached = cache_get(ck)
    if cached is not None:
        return cached

    verified_facts: List[str] = []
    if intel.get("summary"):
        verified_facts.append(truncate_sentence(str(intel["summary"]), max_len=280))
    for g in intel.get("guides") or []:
        if g.get("summary"):
            verified_facts.append(f"Repair.wiki ({g.get('title')}): {truncate_sentence(str(g['summary']), max_len=220)}")

    steps = _tailored_steps(
        model_label=exact_model,
        brand=brand,
        category=category,
        os_name=os_name,
        symptom=symptom,
        error_code=error_code,
        has_internal_guide=bool(intel.get("has_verified_internal_guide")),
        app_or_game=app_or_game,
        engine=sw_engine,
    )

    if app_or_game:
        meta_bits = [app_or_game]
        if sw_engine:
            meta_bits.append(sw_engine)
        elif sw_genre:
            meta_bits.append(sw_genre)
        intro = f"Tailored for **{exact_model}** — {symptom or 'performance issue'} (**{', '.join(meta_bits)}**):"
        title = f"{app_or_game} on {exact_model}"
        tutorial_meta = {
            "tools_needed": "None (settings & drivers only)" if category in ("pc", "laptop") else "None (settings & storage only)",
            "estimated_time": "5–15 minutes",
            "data_risk": "None (non-destructive troubleshooting)",
        }
    else:
        intro = f"**{exact_model}**"
        if error_code:
            intro += f" — Error **`{error_code}`**"
        if symptom and not error_code:
            intro += f" — {symptom}"
        os_note = f" ({os_name})" if os_name else ""
        intro += (
            f"\n\nTailored safe diagnostic walkthrough{os_note}. "
            "Verified external facts are separated below from model/OS-tailored safe checks — "
            "no internal voltages, pinouts, screw sizes, battery part codes, or unverified service codes are assumed."
        )
        title = f"{exact_model} — {error_code or symptom or 'Diagnostic Walkthrough'}"
        is_app = category in ("washer", "appliance")
        tutorial_meta = {
            "tools_needed": "Dry towel / flashlight (external only)" if is_app else "None (settings & standard cables only)",
            "estimated_time": "5–15 minutes",
            "data_risk": "None (external checks only)" if is_app else "None (non-destructive troubleshooting)",
        }

    result = {
        "title": title,
        "intro": intro,
        "verified_facts": verified_facts,
        "steps": steps,
        "tutorial_meta": tutorial_meta,
        "os_or_platform": os_name,
        "category": category,
    }
    cache_set(ck, result, TTL_QUERY_S)
    return result
