"""Grounded universal tutorial engine for Celeronova v8.6.

Separates STRICTLY:
  1. Verified Device Facts (only from Wikimedia / Repair.wiki / EPREL)
  2. Model/OS-Tailored Diagnostic Steps (safe software, settings, port, firmware, external checks)
Zero fabricated voltages, pinouts, screw sizes, battery part codes, or unverified dialer codes.
Outputs are cached in ttl_cache.py by normalized (exact_model, symptom, error_code).
"""

from __future__ import annotations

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
) -> List[Dict[str, Any]]:
    sym_l = (symptom or "").lower()
    code_u = (error_code or "").upper()
    is_wifi = any(k in sym_l for k in ("wi-fi", "wifi", "internet", "network", "disconnect", "red light", "red internet"))
    is_power = any(k in sym_l for k in ("turn on", "charge", "charging", "boot", "dead", "power"))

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

    ck = normalize_cache_key("utut_v2", f"{exact_model}|{symptom}|{error_code or ''}|{intel.get('has_verified_internal_guide')}")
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
    )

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

    result = {
        "title": f"{exact_model} — {error_code or symptom or 'Diagnostic Walkthrough'}",
        "intro": intro,
        "verified_facts": verified_facts,
        "steps": steps,
        "os_or_platform": os_name,
        "category": category,
    }
    cache_set(ck, result, TTL_QUERY_S)
    return result
