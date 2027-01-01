"""
Celeronova v5.0 — Comprehensive Error-Code & Issue Tutorial Library (50+ Real Errors)
Covers:
  - Washing Machines & Dishwashers (LG, Samsung, Bosch/Siemens, Whirlpool/IFB/Haier)
  - Air Conditioners & Refrigerators (Daikin, LG, Samsung, Voltas, Blue Star)
  - Windows PC / Gaming Laptops / AMD / NVIDIA / Intel Drivers
  - macOS / MacBook & Apple Restore Errors
  - Smartphones (Android, Samsung, Huawei, Honor, Xiaomi/Redmi Fastboot, iPhone, RedMagic, Fairphone, Nothing, BlackBerry)
  - Networking, Browser & Smart TV Errors

Every entry includes:
  what_it_means, severity ('safe' | 'caution' | 'escalate'), tools_needed,
  estimated_time, data_risk, steps (proper actionable tutorial), verify_fix, when_to_stop.
"""

from __future__ import annotations

from typing import Any, Dict

ERROR_TUTORIALS: Dict[str, Dict[str, Any]] = {
    # =========================================================================
    # WASHING MACHINES — LG
    # =========================================================================
    "oe": {
        "code": "OE", "category": "appliance", "severity": "caution",
        "brands": "LG Washing Machine",
        "title": "OE — Drainage Error (Water Won't Drain)",
        "what_it_means": "The washer could not pump water out within the allowed time — almost always caused by a clogged bottom drain filter, coins/hairpins jamming the impeller, or a kinked drain hose.",
        "tools_needed": "Shallow baking tray or bowl, 2 towels, flashlight",
        "estimated_time": "10–15 minutes",
        "data_risk": "None (hardware check only)",
        "steps": [
            "Pause the cycle and press Power to turn off the machine. Unplug it from the wall outlet safely (hands dry).",
            "Locate the small rectangular access flap at the bottom-left front of the washer and flip it open.",
            "Lay towels and a shallow tray beneath the flap. Pull out the small black rubber drain hose, remove its white stopper plug, and drain all trapped water slowly into the tray.",
            "Once empty, turn the large round pump filter cap counterclockwise to remove it. Rinse off lint, coins, hairpins, or buttons under warm tap water.",
            "Shine a flashlight inside the filter housing and gently sweep out any loose debris (don't force the plastic impeller fan blades).",
            "Screw the filter cap back clockwise until snug, re-plug and tuck the small drain hose, close the flap, and verify the rear gray drain hose isn't kinked or shoved too far down the wall pipe."
        ],
        "verify_fix": "Plug back in, select Rinse + Spin, and watch water drain briskly without OE appearing.",
        "when_to_stop": "If the pump buzzes loudly while empty, leaks around the filter cap, or OE returns immediately after cleaning, call LG authorized service."
    },
    "ie": {
        "code": "IE", "category": "appliance", "severity": "caution",
        "brands": "LG Washing Machine",
        "title": "IE — Water Inlet Error (Not Filling)",
        "what_it_means": "Insufficient water reached the drum within ~8 minutes. Usually a closed/half-open faucet, kinked inlet hose, low house water pressure, or sand blocking the rear mesh screen.",
        "tools_needed": "Towel, soft toothbrush, flashlight",
        "estimated_time": "10 minutes",
        "data_risk": "None",
        "steps": [
            "Power off the washer and turn both cold/hot water wall faucets completely counterclockwise (fully open).",
            "Pull the machine slightly forward and inspect the water supply hose behind it — straighten any sharp bends or pinches.",
            "Turn the water faucet OFF, place a towel behind the washer, and unscrew the inlet hose by hand from the back of the machine.",
            "Look inside the threaded inlet valve on the washer: you'll see a tiny plastic/metal mesh filter screen. Gently brush away sand, rust, or lime scale using a clean toothbrush (don't puncture it).",
            "Reattach the hose tightly by hand (don't overtighten plastic threads), turn the faucet back ON, and confirm zero drips."
        ],
        "verify_fix": "Start a Quick Wash cycle and confirm you hear steady water rushing into the detergent drawer.",
        "when_to_stop": "If water drips from the rear valve or no water enters despite full tap pressure, the inlet solenoid valve needs a licensed technician."
    },
    "ue": {
        "code": "UE / UB", "category": "appliance", "severity": "caution",
        "brands": "LG / Samsung Washing Machine",
        "title": "UE / UB — Unbalanced Load Error",
        "what_it_means": "The washer detected heavy uneven weight inside the drum (common with a single soaked blanket, jeans balling up, or unlevel floor feet) and refused to spin at high RPM to prevent damage.",
        "tools_needed": "None (spirit level optional)",
        "estimated_time": "5 minutes",
        "data_risk": "None",
        "steps": [
            "Pause the cycle and wait for the door lock icon to turn off (1–2 minutes).",
            "Open the drum and untangle knotted sheets or heavy towels. If washing just 1 heavy item (like a bath mat or jeans), add 1–2 medium towels to balance the drum weight.",
            "Do NOT overload the drum — leave a hand-width of space at the top.",
            "Close the door, push gently on opposite diagonal top corners of the washer: if it rocks, adjust the bottom rubber leveling feet until rock-solid flat."
        ],
        "verify_fix": "Run the Spin Only cycle — the drum should ramp smoothly up to high speed without loud banging.",
        "when_to_stop": "If the drum still slams loudly or shows UE even completely empty, suspension rods/shock absorbers need a technician."
    },
    "le": {
        "code": "LE", "category": "appliance", "severity": "caution",
        "brands": "LG Washing Machine",
        "title": "LE — Motor Locked / Overload Error",
        "what_it_means": "The direct-drive drum motor is jammed, overloaded with heavy wet clothes, tripped by excessive soap suds, or overheated.",
        "tools_needed": "None",
        "estimated_time": "15 minutes",
        "data_risk": "None",
        "steps": [
            "Press Power off and unplug the washer from the wall for **10 full minutes** to reset the motor controller and let it cool.",
            "Remove about half of the wet laundry if the load is very heavy, and scoop out excess foam if over-sudsed (use HE detergent only!).",
            "Gently spin the empty/lightened drum by hand — confirm it turns smoothly with zero scraping or wedged coins/underwires.",
            "Plug back in and run a short **Spin** cycle on a light load."
        ],
        "verify_fix": "The drum spins smoothly and completes the countdown without stopping at LE.",
        "when_to_stop": "If the drum won't turn freely by hand or LE repeats on an empty drum, the Hall/rotor sensor needs authorized repair."
    },
    "de": {
        "code": "dE / dE1 / dE2", "category": "appliance", "severity": "caution",
        "brands": "LG / Samsung Washing Machine",
        "title": "dE / dC — Door Not Closed or Latch Fault",
        "what_it_means": "The safety door switch does not sense a locked door, so the machine refuses to fill or spin.",
        "tools_needed": "Clean dry cloth",
        "estimated_time": "3–5 minutes",
        "data_risk": "None",
        "steps": [
            "Open the door fully and inspect the gray rubber gasket — remove any trapped sock, sleeve, or zipper.",
            "Wipe the metal door latch hook and the slot on the machine frame with a dry cloth.",
            "Push the door firmly shut until you hear a solid mechanical click, then press Start/Pause.",
            "If still showing dE/dC, unplug for 2 minutes, plug back in, close firmly, and start a fresh cycle."
        ],
        "verify_fix": "The red padlock/door-lock light stays steady and water begins filling.",
        "when_to_stop": "Never tape or bypass a door latch switch. If the plastic hook is cracked or won't click, replace the latch via authorized service."
    },
    "cl": {
        "code": "CL", "category": "appliance", "severity": "safe",
        "brands": "LG / Samsung / Bosch Washing Machine",
        "title": "CL — Child Lock Active (Not a Breakdown!)",
        "what_it_means": "Child Lock is turned ON — all panel buttons are intentionally locked so kids can't change cycles mid-wash.",
        "tools_needed": "None",
        "data_risk": "None",
        "steps": [
            "Look carefully at the control panel for a tiny padlock icon or bracket line connecting two buttons.",
            "**LG washers**: press and hold **Rinse + Spin** (or the button labeled *Child Lock / Pre Wash* with an asterisk `*`) together for **3–5 seconds** until it beeps and CL disappears.",
            "**Samsung washers**: press and hold **Temp + Rinse** (or the two buttons bridged by a small smiling/lock icon) together for **3 seconds** until the lock light turns off.",
            "**Bosch washers**: press and hold **Start/Pause** or the **key-icon button** for 3–5 seconds."
        ],
        "verify_fix": "CL vanishes from the display and panel buttons respond normally again.",
        "when_to_stop": "If buttons stay unresponsive even after unplugging for 5 minutes, check your model label for the exact two-button lock shortcut."
    },
    "sud": {
        "code": "SUD / 5UD / SD", "category": "appliance", "severity": "safe",
        "brands": "Samsung / LG / Whirlpool Washer",
        "title": "SUD / 5UD — Too Much Detergent Foam",
        "what_it_means": "Excessive soap suds built up inside the drum. The machine automatically pauses to let foam settle before rinsing so it doesn't leak or overload the motor.",
        "tools_needed": "None",
        "data_risk": "None",
        "steps": [
            "Wait patiently for 10–15 minutes — the machine will automatically dissipate suds and resume when safe.",
            "If suds remain thick, cancel the cycle and run a **Rinse + Spin** cycle using **cold water and zero detergent**.",
            "Wipe any visible soap residue from the rubber door seal and detergent drawer.",
            "Going forward, switch to **HE (High-Efficiency)** detergent and cut your dose in half (especially with soft water)."
        ],
        "verify_fix": "The Rinse + Spin cycle finishes with clear water and no error code.",
        "when_to_stop": "If SUD displays when no detergent was used at all, a pressure hose or suds sensor may need inspection."
    },
    "fe": {
        "code": "FE", "category": "appliance", "severity": "escalate",
        "brands": "LG Washing Machine",
        "title": "FE — Overfill Error (Water Valve Hazard)",
        "what_it_means": "Water is rising higher than the safe drum level, typically due to a stuck-open inlet valve.",
        "tools_needed": "Towel (to protect floor)",
        "estimated_time": "Immediate",
        "data_risk": "None",
        "steps": [
            "Turn **OFF the wall water faucet** immediately so water stops entering the machine.",
            "Unplug the washer safely only if the floor and plug are completely dry.",
            "Do NOT restart the wash cycle — call an authorized LG technician to inspect the inlet valve and water-level pressure sensor."
        ],
        "verify_fix": "Water stops rising after the faucet is turned off.",
        "when_to_stop": "Stop immediately — an overfilling valve can flood the room or reach electrical components."
    },
    "ae": {
        "code": "AE", "category": "appliance", "severity": "escalate",
        "brands": "LG Washing Machine",
        "title": "AE — Internal Water Leak Detected (Safety Stop)",
        "what_it_means": "Moisture triggered the washer's bottom leak sensor. Running it risks electrical shock or floor flooding.",
        "tools_needed": "Dry towels",
        "estimated_time": "Immediate",
        "data_risk": "None",
        "steps": [
            "Turn **OFF the wall water supply faucet** immediately.",
            "Unplug the machine from the outlet ONLY if your hands, floor, and plug are completely dry (otherwise trip the circuit breaker).",
            "Do NOT tilt the washer or open its back panel — call an authorized LG technician to locate the internal leak."
        ],
        "verify_fix": "Faucet shut off and power safely disconnected pending inspection.",
        "when_to_stop": "Immediate stop — never bypass a leak sensor."
    },
    "pe": {
        "code": "PE / 1E / 1C", "category": "appliance", "severity": "caution",
        "brands": "LG (PE) / Samsung (1E, 1C) Washer",
        "title": "PE / 1E / 1C — Water Level Sensor Error",
        "what_it_means": "The pressure sensor couldn't accurately read how much water is in the drum.",
        "tools_needed": "None",
        "data_risk": "None",
        "steps": [
            "Turn the washer off and unplug it from the wall for **5 minutes** to reset the control board.",
            "Plug back in and check that the rear water hose isn't leaking or kinked.",
            "Run a short empty **Rinse + Spin** cycle to test if the reading clears."
        ],
        "verify_fix": "Machine fills to a normal height and drains cleanly with no code.",
        "when_to_stop": "If PE/1E/1C returns on the next cycle, the pressure switch or thin internal air tube needs a technician."
    },
    "te": {
        "code": "tE / tC / HE / HC", "category": "appliance", "severity": "caution",
        "brands": "LG / Samsung Washer",
        "title": "tE / HE / HC — Water Heater / Temperature Sensor Error",
        "what_it_means": "The thermistor sensor or heating element reported an abnormal water temperature.",
        "tools_needed": "None",
        "data_risk": "None",
        "steps": [
            "Press Power off and unplug the washer for **10 minutes** to let the heater and sensor cool down.",
            "Plug back in and try running a **Cold Wash** cycle temporarily to confirm the drum washes normally without heating.",
            "Avoid hot/sanitize cycles until inspected if the error came back on warm water."
        ],
        "verify_fix": "Cold cycle completes without error.",
        "when_to_stop": "Do NOT open the washer to test heating elements — call authorized service if tE/HE/HC returns."
    },
    "pf": {
        "code": "PF", "category": "appliance", "severity": "safe",
        "brands": "LG Washing Machine",
        "title": "PF — Power Failure Interrupted Cycle",
        "what_it_means": "Electricity blinked or went out during a wash cycle (common during outages or loose plug sockets).",
        "tools_needed": "None",
        "data_risk": "None",
        "steps": [
            "Check that the washer plug sits firmly in a dedicated wall socket (avoid daisy-chained power strips).",
            "Press **Start/Pause** to resume the interrupted cycle, or press **Power** off/on and pick a fresh cycle.",
            "If clothes sat soaking, run **Rinse + Spin** to refresh and drain water."
        ],
        "verify_fix": "The cycle completes normally with steady power.",
        "when_to_stop": "If PF happens repeatedly without house power outages, have a licensed electrician inspect the wall outlet."
    },

    # =========================================================================
    # WASHING MACHINES — SAMSUNG / BOSCH / WHIRLPOOL / IFB
    # =========================================================================
    "4e": {
        "code": "4E / 4C", "category": "appliance", "severity": "caution",
        "brands": "Samsung Washing Machine",
        "title": "4E / 4C — Water Supply Error",
        "what_it_means": "The drum isn't receiving enough water pressure within the fill window.",
        "tools_needed": "Towel, soft toothbrush",
        "estimated_time": "10 minutes",
        "data_risk": "None",
        "steps": [
            "Open the cold/hot water taps fully and straighten any bent/kinked supply hose behind the washer.",
            "Verify the detergent drawer isn't jammed with hardened powder blocking water flow.",
            "Turn water OFF, place a towel behind the hose, unscrew the rear inlet hose by hand, and gently rinse the small mesh screen with a toothbrush.",
            "Reconnect tightly by hand, open the tap, check zero drips, and press Start."
        ],
        "verify_fix": "Run Quick Wash — water pours cleanly through the dispenser drawer.",
        "when_to_stop": "If water pressure at the tap is strong and 4E/4C persists, the inlet valve needs certified service."
    },
    "4c": {
        "code": "4C / 4E", "category": "appliance", "severity": "caution",
        "brands": "Samsung Washing Machine",
        "title": "4C / 4E — Water Supply Error",
        "what_it_means": "Insufficient water flow or closed tap detected during fill.",
        "tools_needed": "Towel, soft toothbrush",
        "estimated_time": "10 minutes",
        "data_risk": "None",
        "steps": [
            "Confirm both water faucets are fully open and check the inlet hose isn't pinched behind the machine.",
            "Turn off the tap, unscrew the inlet hose gently, and brush lint/sediment from the mesh inlet filter.",
            "Reconnect, open the tap, verify no leaks, and restart the wash cycle."
        ],
        "verify_fix": "Water fills steadily with no 4C warning.",
        "when_to_stop": "If 4C returns with open taps and a clean screen, call Samsung authorized service."
    },
    "5e": {
        "code": "5E / 5C", "category": "appliance", "severity": "caution",
        "brands": "Samsung Washing Machine",
        "title": "5E / 5C — Drain Error (Debris Filter Blocked)",
        "what_it_means": "Water isn't draining out of the drum — typically lint, coins, or buttons clogging the bottom-right debris filter.",
        "tools_needed": "Shallow pan/tray, 2 towels, flashlight",
        "estimated_time": "10–15 minutes",
        "data_risk": "None",
        "steps": [
            "Power off and unplug the washer safely.",
            "Open the small square debris-filter door at the bottom-right front corner.",
            "Place a tray & towels underneath. Pull the emergency drain tube, unplug the stopper, and let trapped water drain completely.",
            "Twist the large debris filter counterclockwise to remove it. Wash away lint, coins, and hairpins under running water and check the recess with a flashlight.",
            "Screw the filter back clockwise snugly, re-plug the emergency tube, close the cover, and straighten the rear drain hose."
        ],
        "verify_fix": "Run a short Rinse + Spin cycle and confirm rapid draining with no 5E/5C code.",
        "when_to_stop": "If the pump hums loudly without moving water or leaks around the cap, schedule Samsung service."
    },
    "5c": {
        "code": "5C / 5E", "category": "appliance", "severity": "caution",
        "brands": "Samsung Washing Machine",
        "title": "5C / 5E — Drain Error",
        "what_it_means": "Clogged bottom debris filter or pinched rear drain hose preventing water exit.",
        "tools_needed": "Shallow tray, towels, flashlight",
        "estimated_time": "10–15 minutes",
        "data_risk": "None",
        "steps": [
            "Unplug safely and open the bottom-right front access cover.",
            "Drain residual water into a tray via the emergency drain tube.",
            "Unscrew the debris filter counterclockwise, rinse clean, clear the recess, and screw back tight.",
            "Check the rear drain hose for kinks or blockage."
        ],
        "verify_fix": "Run Rinse + Spin and verify the drum empties fully.",
        "when_to_stop": "Call authorized service if 5C returns with a clean filter and straight hose."
    },
    "lc": {
        "code": "LC / LC1", "category": "appliance", "severity": "escalate",
        "brands": "Samsung Washing Machine",
        "title": "LC — Water Leak Detected (Safety Stop)",
        "what_it_means": "The base leak sensor detected moisture or a hose leak inside/under the machine.",
        "tools_needed": "Dry towels",
        "estimated_time": "Immediate",
        "data_risk": "None",
        "steps": [
            "Turn **OFF the wall water faucet** immediately.",
            "Unplug the washer ONLY if the floor and plug are completely dry (otherwise switch off the breaker).",
            "Do NOT run another cycle or tilt/disassemble the machine. Call Samsung authorized service to inspect the leak."
        ],
        "verify_fix": "Water supply closed and power safely isolated.",
        "when_to_stop": "Immediate stop — water near mains voltage is dangerous."
    },
    "3e": {
        "code": "3E / 3C", "category": "appliance", "severity": "caution",
        "brands": "Samsung Washing Machine",
        "title": "3E / 3C — Motor / Overload Fault",
        "what_it_means": "The motor tachometer detected abnormal spin resistance or an overloaded drum.",
        "tools_needed": "None",
        "estimated_time": "10 minutes",
        "data_risk": "None",
        "steps": [
            "Unplug the washer for **10 minutes** to reset the motor board.",
            "Remove half the load if the drum is tightly packed with heavy wet fabrics.",
            "Turn the drum gently by hand to check for trapped socks/objects in the seal, then run **Spin Only**."
        ],
        "verify_fix": "Drum spins evenly without halting on 3E/3C.",
        "when_to_stop": "If 3E/3C repeats on an empty drum, the motor or control PCB requires authorized repair."
    },
    "dc": {
        "code": "dC / dE", "category": "appliance", "severity": "caution",
        "brands": "Samsung Washing Machine",
        "title": "dC / dE — Door Open or Latch Fault",
        "what_it_means": "The washer detects the door isn't latched securely.",
        "tools_needed": "Dry cloth",
        "estimated_time": "3 minutes",
        "data_risk": "None",
        "steps": [
            "Check no cloth is pinched in the rubber gasket.",
            "Wipe the latch area dry and push the door firmly until it clicks.",
            "If still showing dC, unplug 2 minutes, reconnect, and restart."
        ],
        "verify_fix": "Lock icon turns solid and cycle starts.",
        "when_to_stop": "Never force or bypass the lock mechanism; call service if damaged."
    },
    "e18": {
        "code": "E18 / F21 / F02", "category": "appliance", "severity": "caution",
        "brands": "Bosch / Siemens / Whirlpool / IFB Washer",
        "title": "E18 / F21 / F02 — Drainage Pump / Filter Blocked",
        "what_it_means": "The washer took too long to drain water — clogged bottom pump filter or blocked drain hose.",
        "tools_needed": "Shallow pan, 2 towels, flashlight",
        "estimated_time": "10–15 minutes",
        "data_risk": "None",
        "steps": [
            "Power off and unplug the washer safely.",
            "Open the bottom-right service flap and place a tray & towels underneath.",
            "Drain trapped water through the small hose plug, then unscrew the pump cap counterclockwise.",
            "Clear lint, hairpins, coins, and slime from the cap and housing, then tighten back snugly.",
            "Inspect the rear drain hose for kinks or wall-pipe blockage."
        ],
        "verify_fix": "Run Rinse/Drain and confirm brisk emptying without E18/F21.",
        "when_to_stop": "Call Bosch/Whirlpool/IFB service if the pump makes grinding noises or leaks."
    },
    "e17": {
        "code": "E17 / FH / F01", "category": "appliance", "severity": "caution",
        "brands": "Bosch / Siemens / Whirlpool Washer",
        "title": "E17 / FH — Water Inlet Timeout",
        "what_it_means": "Water is entering too slowly or the tap is closed/blocked.",
        "tools_needed": "Towel, toothbrush",
        "estimated_time": "10 minutes",
        "data_risk": "None",
        "steps": [
            "Open the water supply tap completely and straighten kinked supply hoses.",
            "Turn off the tap, unscrew the inlet hose gently, and rinse the mesh screen behind the washer.",
            "Reattach tightly, turn tap back ON, check for drips, and restart."
        ],
        "verify_fix": "Washer fills smoothly without E17/FH.",
        "when_to_stop": "Call authorized service if inlet pressure is good yet no water enters."
    },
    "e15": {
        "code": "E15 / E23", "category": "appliance", "severity": "escalate",
        "brands": "Bosch / Siemens Dishwasher & Washer",
        "title": "E15 / E23 — AquaStop Base Leak Activated (Safety Stop)",
        "what_it_means": "Water collected in the bottom drip tray and triggered the AquaStop flood-protection switch.",
        "tools_needed": "Dry towels",
        "estimated_time": "Immediate",
        "data_risk": "None",
        "steps": [
            "Turn **OFF the water supply tap** immediately.",
            "Unplug safely only if dry (or switch off the circuit breaker).",
            "Do NOT tip the dishwasher/washer violently or open electrical panels — book a certified technician to find and seal the leak."
        ],
        "verify_fix": "Water & power safely isolated.",
        "when_to_stop": "Immediate stop — never bypass AquaStop flood protection."
    },
    "e24": {
        "code": "E24", "category": "appliance", "severity": "caution",
        "brands": "Bosch / Siemens Dishwasher",
        "title": "E24 — Dishwasher Drain Error",
        "what_it_means": "Food scraps or glass shards are blocking the bottom sump filter or sink drain hose.",
        "tools_needed": "Towel, gloves, warm soapy water, soft brush",
        "estimated_time": "10 minutes",
        "data_risk": "None",
        "steps": [
            "Power off and unplug (or turn off breaker) before reaching into the tub.",
            "Pull out the bottom dish rack and twist the cylindrical mesh filter counterclockwise to lift it out.",
            "Rinse food grease/debris thoroughly under warm water with a soft brush.",
            "Check the recessed sump area carefully (wear gloves — watch for broken glass!) and verify the white pump cover snaps back firmly.",
            "Check under the sink that the dishwasher drain hose has a high loop and isn't kinked or blocked at the sink trap."
        ],
        "verify_fix": "Run a short Rinse cycle and confirm zero standing water afterward.",
        "when_to_stop": "Call service if E24 persists after cleaning filter + sink trap."
    },

    # =========================================================================
    # AIR CONDITIONERS & REFRIGERATORS
    # =========================================================================
    "ch05": {
        "code": "CH05 / E5 / U4", "category": "appliance", "severity": "caution",
        "brands": "LG (CH05) / Voltas / Blue Star (E5) / Daikin (U4) AC",
        "title": "CH05 / E5 / U4 — Indoor-Outdoor AC Communication Error",
        "what_it_means": "The indoor AC unit lost its data signal to the outdoor compressor unit — often from a voltage dip or loose outdoor power supply.",
        "tools_needed": "None",
        "estimated_time": "10 minutes",
        "data_risk": "None",
        "steps": [
            "Turn off the AC with the remote, then switch **OFF the AC's main isolator/MCB breaker**.",
            "Wait a full **5–10 minutes** so both indoor and outdoor inverter boards discharge completely.",
            "Switch the breaker back **ON**, wait 1 minute, and turn the AC on in **Cool Mode (24°C)**.",
            "Check whether a power stabilizer tripped (if installed)."
        ],
        "verify_fix": "Cool air flows within 3–5 minutes and the error code clears.",
        "when_to_stop": "Do NOT open the outdoor unit or touch wiring — if CH05/E5/U4 returns, a certified AC technician must check signal wiring/PCB."
    },
    "erff": {
        "code": "Er FF / Er rF / 22E", "category": "appliance", "severity": "caution",
        "brands": "LG (Er FF, Er rF) / Samsung (22E) Refrigerator",
        "title": "Er FF / Er rF / 22E — Fridge Fan / Frost Blockage",
        "what_it_means": "Frost buildup or an obstructed interior fan is stopping cold air from circulating evenly.",
        "tools_needed": "Towels",
        "estimated_time": "10 minutes (check) / defrost time",
        "data_risk": "Move perishable food to a cooler if unplugging for defrost",
        "steps": [
            "Check inside the fridge & freezer: make sure food boxes aren't jammed tight against the rear air vents.",
            "Confirm both doors seal cleanly with zero gap (test with a sheet of paper — it should resist pulling out).",
            "Unplug the refrigerator for **5 minutes** to reset the control board, then plug back in.",
            "If heavy visible ice covers the back freezer wall, safely defrost per your brand manual (never chip ice with knives or screwdrivers!)."
        ],
        "verify_fix": "Error clears and steady cool airflow returns from vents.",
        "when_to_stop": "If frost returns within 2–3 days or fan makes scraping noise, call authorized appliance service."
    },

    # =========================================================================
    # WINDOWS PC / GAMING LAPTOPS / AMD / NVIDIA / INTEL
    # =========================================================================
    "bsod": {
        "code": "BSOD", "category": "laptop", "severity": "caution",
        "brands": "Windows 10 / 11 PC (Dell, ASUS, Lenovo, Acer, MSI, HP)",
        "title": "BSOD — Windows Blue Screen of Death",
        "what_it_means": "A critical driver, memory, overheating, or corrupted OS file forced Windows to stop safely to prevent data corruption.",
        "tools_needed": "None (phone camera helpful to photograph the STOP code)",
        "estimated_time": "15–20 minutes",
        "data_risk": "Low — sfc/DISM & driver updates keep all personal files intact",
        "steps": [
            "Photograph the bottom **STOP code** (e.g., `VIDEO_TDR_FAILURE`, `IRQL_NOT_LESS_OR_EQUAL`, `DPC_WATCHDOG_VIOLATION`).",
            "Unplug unnecessary USB hubs/drives and restart into Windows (or Safe Mode: hold **Shift** while clicking **Restart** > Troubleshoot > Advanced options > Startup Settings > Restart > **F4**).",
            "Open **Start > type `cmd` > right-click Command Prompt > Run as administrator**, then run: `sfc /scannow` and wait for 100%.",
            "If SFC finds issues it can't repair, run: `DISM /Online /Cleanup-Image /RestoreHealth`, then restart.",
            "Update or **roll back** your most recent GPU / chipset / Wi-Fi driver (Device Manager > right-click device > Properties > Driver > Roll Back Driver).",
            "Open **Task Manager** and check CPU/GPU temps and SSD free space (keep ≥15% free)."
        ],
        "verify_fix": "PC runs normally for 30+ minutes under typical load with zero blue screens.",
        "when_to_stop": "If you get `WHEA_UNCORRECTABLE_ERROR` repeatedly or burning heat, back up your files immediately and run hardware diagnostics (F12/F2 at boot)."
    },
    "tdr": {
        "code": "VIDEO_TDR_FAILURE / TDR", "category": "laptop", "severity": "safe",
        "brands": "NVIDIA / AMD / Intel Windows PC",
        "title": "VIDEO_TDR_FAILURE — Graphics Driver Timeout / Crash",
        "what_it_means": "Your GPU driver froze and Windows failed to reset it within ~2 seconds (`nvlddmkm.sys` for NVIDIA or `amdkmdag.sys` for AMD).",
        "tools_needed": "Internet connection (for official driver download)",
        "estimated_time": "15 minutes",
        "data_risk": "None (games & files stay untouched)",
        "steps": [
            "Immediate recovery when frozen: press **Win + Ctrl + Shift + B** to reload the graphics driver without losing open work.",
            "Turn **OFF** any GPU overclock, undervolt, or aggressive fan/tuning curve inside MSI Afterburner, Armoury Crate, or AMD Adrenalin.",
            "Download the latest **official WHQL driver** from NVIDIA (Game Ready/Studio) or AMD (Adrenalin) — during NVIDIA setup choose **Custom > Perform a clean installation**; during AMD setup check **Factory Reset**.",
            "Open **Windows Settings > System > Display > Graphics**, pick the crashing game/app, and set **High performance** (dedicated GPU).",
            "Monitor GPU temps while gaming: clean dust from laptop exhaust vents and elevate the back on a hard desk."
        ],
        "verify_fix": "Launch the game or app for 20+ minutes — no black-screen flicker or TDR crash.",
        "when_to_stop": "If artifacts (purple/green checkerboards) appear even inside BIOS, the GPU hardware likely needs warranty service."
    },
    "nvlddmkm": {
        "code": "NVLDDMKM", "category": "laptop", "severity": "safe",
        "brands": "NVIDIA GeForce RTX / GTX",
        "title": "nvlddmkm.sys Crash — NVIDIA Driver Reset Error",
        "what_it_means": "The NVIDIA kernel driver stopped responding during a game, render, or wake-from-sleep.",
        "tools_needed": "Internet connection",
        "estimated_time": "15 minutes",
        "data_risk": "None",
        "steps": [
            "Press **Win + Ctrl + Shift + B** if the screen froze.",
            "Download the newest (or previous stable) **NVIDIA Game Ready / Studio driver** directly from nvidia.com.",
            "Run the installer → choose **Custom (Advanced)** → check **Perform a clean installation** → restart PC.",
            "In **NVIDIA Control Panel > Manage 3D settings**, set **Power management mode** to *Prefer maximum performance* (or *Normal* on laptops for thermals).",
            "Disable Hardware-Accelerated GPU Scheduling temporarily (`Settings > System > Display > Graphics > Default graphics settings`) if browser videos/games still flicker."
        ],
        "verify_fix": "Check **Event Viewer > Windows Logs > System** — no new `nvlddmkm` errors during gaming.",
        "when_to_stop": "If it still crashes after a clean driver rollback + normal temperatures, contact laptop/GPU warranty support."
    },
    "amdkmdag": {
        "code": "AMDKMDAG / AMDWDDMG", "category": "laptop", "severity": "safe",
        "brands": "AMD Radeon / Ryzen",
        "title": "AMD Driver Timeout (amdkmdag / amdwddmg)",
        "what_it_means": "AMD Software: Adrenalin detected a graphics driver timeout (often triggered by Windows Update overwriting your Radeon driver or unstable overlays/Anti-Lag).",
        "tools_needed": "Internet connection",
        "estimated_time": "15 minutes",
        "data_risk": "None",
        "steps": [
            "Download the latest **AMD Software: Adrenalin Edition (WHQL)** and **AMD Chipset Drivers** straight from amd.com.",
            "Run the Adrenalin installer and expand **Additional Options > check Factory Reset** (clean install), then restart.",
            "Inside Adrenalin > **Gaming > Graphics**, temporarily turn **OFF** *Radeon Anti-Lag*, *Enhanced Sync*, and *GPU Overclocking/Undervolting*.",
            "Turn **OFF** Discord / Steam / browser Hardware Acceleration while testing stability.",
            "Pause Windows Update from replacing AMD drivers if it keeps downgrading versions."
        ],
        "verify_fix": "Play your game for 20+ minutes without the 'AMD detected a driver timeout' popup.",
        "when_to_stop": "If crashes persist at stock settings with temps under 85°C, check BIOS updates or RMA/warranty."
    },
    "dxgi": {
        "code": "DXGI_ERROR_DEVICE_REMOVED / HUNG", "category": "laptop", "severity": "safe",
        "brands": "NVIDIA / AMD / Intel Gaming PC",
        "title": "DXGI_ERROR_DEVICE_REMOVED — DirectX GPU Hang",
        "what_it_means": "A DirectX 11/12 game lost connection to your GPU due to driver crashes, unstable XMP/overclock, or corrupted game shaders.",
        "tools_needed": "None",
        "estimated_time": "10–15 minutes",
        "data_risk": "None",
        "steps": [
            "Perform a clean install of your NVIDIA/AMD/Intel GPU driver.",
            "Disable overlays (GeForce/NVIDIA overlay, Steam Overlay, Discord Overlay, RivaTuner).",
            "In your game launcher (Steam/Epic), run **Verify integrity of game files** and try switching between **DirectX 12 and DirectX 11**.",
            "Remove any GPU overclock/undervolt and cap FPS slightly below your monitor refresh rate to ease GPU spikes."
        ],
        "verify_fix": "Run the game's benchmark or play for 20 minutes with zero DXGI popup.",
        "when_to_stop": "If happening across every single game at stock clocks, test GPU thermals and RAM stability."
    },
    "code43": {
        "code": "CODE 43", "category": "laptop", "severity": "caution",
        "brands": "Windows Device Manager (GPU / USB / Wi-Fi)",
        "title": "Device Manager Error Code 43 — Driver Stopped Device",
        "what_it_means": "Windows halted a device (commonly GPU, USB port, or Bluetooth/Wi-Fi card) because it reported a malfunction or driver conflict.",
        "tools_needed": "None",
        "estimated_time": "10 minutes",
        "data_risk": "None",
        "steps": [
            "Right-click **Start > Device Manager** and find the device with a yellow triangle (!).",
            "Right-click the device > **Uninstall device** (do *not* delete driver software unless replacing it right away).",
            "For laptops: unplug charger + ALL USB cables, hold **Power 30 seconds** (hard power/EC drain) to reset stuck hardware.",
            "Boot Windows back up — it automatically reinstalls the device driver. Then install the latest official GPU/chipset driver from ASUS/Dell/Lenovo/MSI/AMD/NVIDIA."
        ],
        "verify_fix": "Open Device Manager > Properties — status now reads *'This device is working properly.'*",
        "when_to_stop": "If **Code 43 persists on a GPU even after a clean driver install & EC reset**, it often indicates a hardware/VRAM fault requiring warranty service."
    },
    "code10": {
        "code": "CODE 10", "category": "laptop", "severity": "safe",
        "brands": "Windows Device Manager (Wi-Fi / Audio / USB)",
        "title": "Device Manager Error Code 10 — Device Cannot Start",
        "what_it_means": "A driver failed to initialize a hardware component (very common on Intel/MediaTek Wi-Fi cards after Windows sleep).",
        "tools_needed": "None",
        "estimated_time": "5–10 minutes",
        "data_risk": "None",
        "steps": [
            "Open **Device Manager** > right-click the flagged device > **Disable device**, wait 5 seconds, then **Enable device**.",
            "If it stays failed: unplug the laptop and hold **Power 30 seconds** to perform a full hardware power cycle (resets Wi-Fi/USB chips!).",
            "Reinstall the latest official driver from your laptop maker's support page (MyASUS, Dell SupportAssist, Lenovo Vantage, Intel DSA)."
        ],
        "verify_fix": "Yellow warning icon disappears and Wi-Fi/Audio/USB works normally.",
        "when_to_stop": "If Code 10 returns on a Wi-Fi card every single boot, check BIOS or have the M.2 wireless module inspected."
    },
    "irql": {
        "code": "IRQL_NOT_LESS_OR_EQUAL", "category": "laptop", "severity": "caution",
        "brands": "Windows 10 / 11 PC",
        "title": "IRQL_NOT_LESS_OR_EQUAL — Driver / Memory BSOD",
        "what_it_means": "A driver or faulty RAM stick attempted to access invalid kernel memory.",
        "tools_needed": "None",
        "estimated_time": "15–20 minutes",
        "data_risk": "None",
        "steps": [
            "Uninstall any recently added antivirus, RGB software, VPN, or game anti-cheat temporarily to test.",
            "Run **Admin Command Prompt**: `sfc /scannow`, then restart.",
            "Test RAM safely using the built-in tool: press **Win + R**, type **`mdsched.exe`**, press Enter, and pick **Restart now and check for problems** (takes ~10 mins).",
            "Update BIOS, chipset, and GPU drivers from your laptop/motherboard maker."
        ],
        "verify_fix": "Windows Memory Diagnostic finishes with zero errors and BSOD stops recurring.",
        "when_to_stop": "If Memory Diagnostic reports hardware errors, back up files and contact warranty support for RAM replacement."
    },
    "dpc": {
        "code": "DPC_WATCHDOG_VIOLATION", "category": "laptop", "severity": "caution",
        "brands": "Windows 10 / 11 PC",
        "title": "DPC_WATCHDOG_VIOLATION — Driver / SSD Stall BSOD",
        "what_it_means": "A driver (often SSD NVMe firmware, Wi-Fi, or GPU driver) took too long to respond and stalled Windows.",
        "tools_needed": "None",
        "estimated_time": "15 minutes",
        "data_risk": "None",
        "steps": [
            "Unplug external USB hubs, docking stations, and card readers to isolate peripheral drivers.",
            "Update **SSD/NVMe firmware** (via Samsung Magician, WD Dashboard, or laptop maker app) and **chipset/Wi-Fi/GPU drivers**.",
            "Disable **Fast Startup** temporarily: Control Panel > Power Options > Choose what the power buttons do > uncheck *Turn on fast startup*.",
            "Run `sfc /scannow` in Admin Terminal and restart."
        ],
        "verify_fix": "System wakes from sleep and runs smoothly with zero DPC freeze.",
        "when_to_stop": "Back up files immediately if SSD health shows warnings."
    },
    "whea": {
        "code": "WHEA_UNCORRECTABLE_ERROR", "category": "laptop", "severity": "escalate",
        "brands": "Windows 10 / 11 PC (CPU / SSD / Thermal)",
        "title": "WHEA_UNCORRECTABLE_ERROR — Hardware / Thermal Fault",
        "what_it_means": "Windows Hardware Error Architecture detected a serious CPU, SSD, voltage, or overheating fault.",
        "tools_needed": "None",
        "estimated_time": "10 minutes",
        "data_risk": "BACK UP IMPORTANT FILES FIRST when PC boots",
        "steps": [
            "If the PC boots safely, **back up important files immediately** to cloud or USB drive.",
            "Remove **all CPU/GPU/RAM overclocks and undervolts** (load BIOS Optimized Defaults if you tuned settings).",
            "Place laptops on a hard flat desk — verify fans spin freely and intake vents aren't clogged with dust.",
            "Run manufacturer diagnostics at boot (**Dell/Alienware: F12**, **HP: Esc > F2**, **Lenovo: F10/Vantage**)."
        ],
        "verify_fix": "Diagnostics pass cleanly and error stops recurring at stock settings.",
        "when_to_stop": "If WHEA repeats at stock settings or while cool, stop stressing the PC and book authorized hardware service."
    },
    "0x80070005": {
        "code": "0x80070005", "category": "laptop", "severity": "safe",
        "brands": "Windows 10 / 11 Update / Store",
        "title": "Error 0x80070005 — Access Denied (Windows Update / App)",
        "what_it_means": "Missing administrator permissions or third-party antivirus software blocked Windows Update or Microsoft Store from modifying files.",
        "tools_needed": "Administrator Windows account",
        "estimated_time": "10 minutes",
        "data_risk": "None",
        "steps": [
            "Confirm you are signed into an **Administrator** account (Settings > Accounts > Your info).",
            "Run **Windows Update Troubleshooter**: Settings > System > Troubleshoot > Other troubleshooters > Windows Update > **Run**.",
            "Temporarily pause third-party antivirus shields during the update (remember to turn them back ON afterward!).",
            "Run **`sfc /scannow`** in Admin Command Prompt, restart, and retry Windows Update."
        ],
        "verify_fix": "Windows Update downloads and installs cleanly without 0x80070005.",
        "when_to_stop": "Never download random DLLs from third-party websites."
    },
    "0x80070422": {
        "code": "0x80070422", "category": "laptop", "severity": "safe",
        "brands": "Windows 10 / 11 Update",
        "title": "Error 0x80070422 — Windows Update Service Disabled",
        "what_it_means": "The background Windows Update service was turned off or stopped (often by a debloat script or optimizer tool).",
        "tools_needed": "Administrator Windows account",
        "estimated_time": "3 minutes",
        "data_risk": "None",
        "steps": [
            "Press **Win + R**, type **`services.msc`**, and press Enter.",
            "Scroll down to **Windows Update** and double-click it.",
            "Change **Startup type** to **Automatic** (or Manual), click **Start** if stopped, then **Apply > OK**.",
            "Restart your PC and check **Settings > Windows Update > Check for updates**."
        ],
        "verify_fix": "Windows Update checks successfully with no 0x80070422 code.",
        "when_to_stop": "Re-enable Windows Firewall / Background Intelligent Transfer Service too if disabled."
    },
    "noboot": {
        "code": "NO BOOTABLE DEVICE", "category": "laptop", "severity": "caution",
        "brands": "Dell / ASUS / Lenovo / Acer / HP / MSI PC",
        "title": "No Bootable Device / BOOTMGR Missing",
        "what_it_means": "The PC couldn't find Windows on your SSD/HDD — either an accidental USB drive is plugged in, BIOS boot order changed, or the SSD loosened/failed.",
        "tools_needed": "None",
        "estimated_time": "10 minutes",
        "data_risk": "None (do NOT format the drive!)",
        "steps": [
            "**Unplug ALL USB flash drives, SD cards, and external hard drives** (PCs often try booting from an empty USB stick!).",
            "Force power off (hold Power 10s), wait 15 seconds, and press Power again.",
            "Enter **BIOS/UEFI** on startup (tap **F2** on ASUS/Dell/Acer, **F10** on HP, **Del** on MSI, **F1/F2** on Lenovo).",
            "Look under **Storage / Boot Order**: verify your internal SSD/NVMe appears and is set to **Windows Boot Manager** first. Save & Exit (**F10**)."
        ],
        "verify_fix": "Windows login screen loads normally.",
        "when_to_stop": "If your SSD is **completely missing inside BIOS**, stop and contact authorized service for drive inspection & data recovery options."
    },

    # =========================================================================
    # MACBOOK / MACOS & APPLE RESTORE
    # =========================================================================
    "kernel_panic": {
        "code": "KERNEL PANIC", "category": "laptop", "severity": "caution",
        "brands": "Apple MacBook / iMac / Mac",
        "title": "macOS Kernel Panic ('Your computer restarted because of a problem')",
        "what_it_means": "A critical macOS driver, USB hub, low SSD space, or corrupted app forced Mac to reboot safely.",
        "tools_needed": "None",
        "estimated_time": "10–15 minutes",
        "data_risk": "None (Safe Mode keeps all files safe)",
        "steps": [
            "Unplug ALL external docks, hubs, monitors, and USB drives and test if the panic stops.",
            "Make sure you have at least **15% free SSD storage** (System Settings > General > Storage).",
            "Install pending macOS & app updates (System Settings > General > Software Update).",
            "Test in **Safe Mode**: Apple Silicon (M1–M4) → shut down, hold Power until *Loading startup options*, pick disk, hold **Shift**, click *Continue in Safe Mode*."
        ],
        "verify_fix": "Mac runs stably in Safe Mode and normal boot with zero restart loops.",
        "when_to_stop": "If panics keep looping even with nothing plugged in and in Safe Mode, back up with Time Machine and contact Apple Support."
    },
    "flashing_folder": {
        "code": "FLASHING FOLDER (?)", "category": "laptop", "severity": "caution",
        "brands": "Apple MacBook / iMac",
        "title": "Flashing Question-Mark Folder on Mac Startup",
        "what_it_means": "Your Mac can't locate a valid macOS Startup Disk — either boot selection reset or the macOS volume needs repair.",
        "tools_needed": "Wi-Fi connection",
        "estimated_time": "15 minutes",
        "data_risk": "Low — First Aid & reinstalling macOS keeps data (avoid Erase Disk!)",
        "steps": [
            "Force shut down: hold the Power/Touch ID button for **10 seconds**.",
            "Boot into **macOS Recovery**: Apple Silicon (hold **Power** until *Options* appears) | Intel Mac (hold **Cmd + R** immediately after pressing Power).",
            "Open **Disk Utility**, click your internal drive (`Macintosh HD`), and run **First Aid**.",
            "If First Aid succeeds, go to **Apple menu > Startup Disk**, pick `Macintosh HD`, and restart."
        ],
        "verify_fix": "Apple logo and loading bar appear normally instead of the folder icon.",
        "when_to_stop": "Do NOT erase the disk without a backup. If no internal drive appears in Disk Utility, book Apple service."
    },
    "error4013": {
        "code": "ERROR 4013 / ERROR 9", "category": "phone", "severity": "caution",
        "brands": "Apple iPhone / iPad",
        "title": "Apple Error 4013 / Error 9 — Update / Restore Interrupted",
        "what_it_means": "Communication dropped between your iPhone/iPad and computer during an iOS update/restore — often caused by a damaged cable, USB hub, or outdated Finder/Apple Devices app.",
        "tools_needed": "Original Apple cable, Mac or Windows PC",
        "estimated_time": "15 minutes",
        "data_risk": "Choose UPDATE first (keeps data); RESTORE erases device",
        "steps": [
            "Unplug from any USB hub and plug an **original Apple cable** directly into a rear/main USB port on the computer.",
            "Update **macOS** (Finder) or the **Apple Devices / iTunes** app on Windows to the latest version.",
            "Force restart your iPhone/iPad while plugged in (Vol Up, Vol Down, hold Side until Apple logo/Recovery appears).",
            "Choose **Update** (NOT Restore) first so iOS reinstalls without wiping personal data."
        ],
        "verify_fix": "iOS update finishes and returns to your Lock Screen.",
        "when_to_stop": "If Error 4013 repeats across two genuine cables and two computers, it can indicate a logic-board/NAND issue — contact Apple Support."
    },

    # =========================================================================
    # SMARTPHONES (ALL BRANDS)
    # =========================================================================
    "fastboot": {
        "code": "FASTBOOT", "category": "phone", "severity": "safe",
        "brands": "Xiaomi / Redmi / POCO / OnePlus / Android",
        "title": "Stuck on FASTBOOT Bunny / Text Screen",
        "what_it_means": "Holding Volume Down while booting accidentally launched Android's Fastboot maintenance screen — your phone is usually NOT broken!",
        "tools_needed": "None",
        "estimated_time": "2 minutes",
        "data_risk": "None (force exit keeps all data safe)",
        "steps": [
            "Check that your **phone case isn't squeezing the Volume Down button** — remove a tight case temporarily.",
            "Press and **hold the Power button continuously for 10–15 seconds** until the screen goes black and vibrates.",
            "Release Power immediately as soon as the brand logo (Xiaomi / Redmi / POCO / OnePlus) appears.",
            "Do NOT plug into unknown fastboot flash tools or type erase commands."
        ],
        "verify_fix": "Phone boots straight back into your normal Lock Screen with all apps & photos intact.",
        "when_to_stop": "If it loops straight back into Fastboot 3+ times without touching volume keys, inspect for a stuck Volume Down switch or visit authorized service."
    },
    "bootloop": {
        "code": "BOOTLOOP / RECOVERY", "category": "phone", "severity": "caution",
        "brands": "Any Android / Samsung / Honor / Huawei / Nothing / iPhone",
        "title": "Bootloop / Stuck Restarting on Logo",
        "what_it_means": "A stuck button, failed OS update, nearly 100% full storage, or crashing app keeps restarting the phone before Home Screen loads.",
        "tools_needed": "Charger (if battery low)",
        "estimated_time": "10 minutes",
        "data_risk": "None for Reboot/Safe Mode/Cache wipe — avoid Factory Reset without backup!",
        "steps": [
            "Remove any case and press the Power + Volume buttons gently several times to confirm none are physically stuck.",
            "Plug into a verified wall charger for 15 minutes (weak dying batteries can cause restart loops!).",
            "Force restart: Android (**Power + Volume Down 10–15s**) | iPhone (**Vol Up, Vol Down, hold Side**).",
            "If it boots to **Recovery Menu** (Android): use Volume keys to pick **Reboot system now** first (NOT Wipe Data!). If it still loops, try **Wipe cache partition** if listed (keeps personal files safe)."
        ],
        "verify_fix": "Phone finishes loading past the logo into your Lock Screen.",
        "when_to_stop": "If Recovery shows *no* data option or loops endlessly after Wipe Cache, visit authorized service to protect your data."
    },
    "moisture": {
        "code": "MOISTURE DETECTED", "category": "phone", "severity": "caution",
        "brands": "Samsung / Any USB-C Smartphone",
        "title": "Moisture Detected in Charging Port Warning",
        "what_it_means": "Your phone safely paused wired charging because moisture, sweat, or humid condensation was sensed on the USB-C pins.",
        "tools_needed": "Lint-free dry cloth, cool fan/airflow (NO hair dryer!)",
        "estimated_time": "1–2 hours air-dry",
        "data_risk": "None",
        "steps": [
            "**Unplug the charging cable immediately** — forcing wired charge risks corroding pins.",
            "Gently tap the phone port-side down onto a dry cloth to shake out loose droplets.",
            "Leave the phone in a **cool, dry, well-ventilated spot for 1–2 hours** (a cool desk fan helps; **never** use a hair dryer, heater, oven, or rice!).",
            "If your phone supports wireless charging (e.g., S24 Ultra, Z Flip6, iPhone) and its back is completely dry, you may charge wirelessly while the port dries.",
            "Once fully dry, restart the phone while unplugged before reconnecting USB-C."
        ],
        "verify_fix": "Plug in USB-C — charging starts smoothly with no droplet icon.",
        "when_to_stop": "If the warning stays for 24+ hours after complete drying (especially after saltwater or coffee), visit authorized service."
    },
    "nosim": {
        "code": "NO SIM / EMERGENCY CALLS ONLY", "category": "phone", "severity": "safe",
        "brands": "Any Smartphone (Samsung, Honor, Huawei, Xiaomi, iPhone, Nothing, Fairphone)",
        "title": "No SIM / Emergency Calls Only / No Service",
        "what_it_means": "The phone lost contact with your physical SIM card, eSIM profile, or local cell tower.",
        "tools_needed": "SIM ejector pin (never a sharp needle)",
        "estimated_time": "5–10 minutes",
        "data_risk": "None",
        "steps": [
            "Toggle **Airplane Mode ON for 20 seconds**, then OFF to force fresh cell-tower registration.",
            "Check **Settings > Connections/Cellular > SIM Manager / Mobile Data** — confirm your SIM/eSIM toggle is ON and set as active.",
            "If using a physical SIM: power off the phone, insert the SIM pin into the **tray pinhole** (NOT the mic hole!), slide out the tray, wipe the gold contacts gently with a dry cloth, and reinsert flat.",
            "Try switching Network Mode temporarily from **5G/LTE auto** to **4G/LTE only** if indoor 5G is flaky.",
            "Still missing? Run **Reset Mobile Network Settings** (keeps all photos, contacts, and apps safe)."
        ],
        "verify_fix": "Signal bars and your carrier name appear at the top status bar.",
        "when_to_stop": "Test your SIM in another phone — if it fails there too, ask your carrier for a replacement SIM/eSIM."
    },
    "playstore": {
        "code": "DF-DFERH-01 / PLAY STORE", "category": "phone", "severity": "safe",
        "brands": "Android Phones (Samsung, Honor, Xiaomi, Redmi, Nothing, Fairphone)",
        "title": "DF-DFERH-01 / Google Play Store Error",
        "what_it_means": "A stale Google Play Store cache or account sync glitch stopped downloads or app updates.",
        "tools_needed": "Internet connection",
        "estimated_time": "5 minutes",
        "data_risk": "None (keeps installed apps & data)",
        "steps": [
            "Open **Settings > Apps > Google Play Store > Storage > Clear cache** AND **Clear data** (safe — does not delete installed apps!).",
            "Go to **Settings > Apps > Google Play Services > Storage > Clear cache**.",
            "Confirm your device **Date & Time** are set to **Automatic**.",
            "Restart the phone and open Play Store again."
        ],
        "verify_fix": "Apps search, download, and update normally.",
        "when_to_stop": "Note: Huawei phones without Google Mobile Services use AppGallery / Petal Search instead of Play Store."
    },
    "systemui": {
        "code": "SYSTEM UI NOT RESPONDING", "category": "phone", "severity": "safe",
        "brands": "Android Phones",
        "title": "System UI / Process Isn't Responding",
        "what_it_means": "The Android status bar/navigation layer stalled — usually due to <10% free storage, a buggy launcher/widget, or pending update.",
        "tools_needed": "None",
        "estimated_time": "5–10 minutes",
        "data_risk": "None",
        "steps": [
            "Tap **Wait** once if it just froze briefly; if repeated, perform a force restart (**Power + Volume Down 7–10s**).",
            "Free storage immediately if >90% full (**Settings > Storage** — delete old videos/downloads).",
            "Clear System UI / Launcher cache or temporarily remove third-party live wallpapers/widgets.",
            "Check **Settings > Software update** and update Google Play System / all apps."
        ],
        "verify_fix": "Phone switches apps and pulls down notifications smoothly with no popup.",
        "when_to_stop": "If popups return immediately on boot, test in **Safe mode** and uninstall your most recently added app."
    },

    # =========================================================================
    # NETWORKING, BROWSER & SMART TV
    # =========================================================================
    "dns": {
        "code": "DNS_PROBE_FINISHED_NXDOMAIN", "category": "laptop", "severity": "safe",
        "brands": "Windows / macOS / Android / Chrome / Edge",
        "title": "DNS_PROBE_FINISHED_NXDOMAIN — Domain Lookup Failed",
        "what_it_means": "Your browser couldn't translate the website name into an IP address — caused by stale DNS cache, router glitch, VPN, or mistyped URL.",
        "tools_needed": "None",
        "estimated_time": "5 minutes",
        "data_risk": "None",
        "steps": [
            "Double-check the website spelling and test if the same site opens on your phone using mobile data (rules out site outage).",
            "Disconnect any active **VPN / Private DNS / Ad-blocker** temporarily.",
            "Reboot your Wi-Fi router (unplug 30 seconds).",
            "**Flush DNS**: Windows (Admin CMD → `ipconfig /flushdns`) | macOS (Terminal → `sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder`).",
            "Optional: set DNS temporarily to Google (`8.8.8.8`) or Cloudflare (`1.1.1.1`)."
        ],
        "verify_fix": "Refresh the page — the website loads cleanly.",
        "when_to_stop": "If only one website fails across all networks, that website's server itself is down."
    },
    "hdcp": {
        "code": "HDCP / NO SIGNAL", "category": "tv", "severity": "safe",
        "brands": "Any Smart TV / Monitor / Console / Laptop HDMI",
        "title": "HDCP Error / HDMI No Signal",
        "what_it_means": "The encrypted HDMI handshake between your TV/monitor and connected laptop/console/streaming box failed.",
        "tools_needed": "None (spare HDMI cable optional)",
        "estimated_time": "5 minutes",
        "data_risk": "None",
        "steps": [
            "Power off **both** the TV/monitor and the connected laptop/console/box.",
            "**Unplug the HDMI cable from BOTH ends**, and unplug the TV from the wall for **60 seconds**.",
            "Plug the HDMI cable firmly straight into the TV (skip HDMI splitters/capture cards while testing) and power TV ON first, then the source device.",
            "Confirm the TV Input matches the exact port label (**HDMI 1 / 2 / 3**). On Windows press **Win + P > Extend/Duplicate**.",
            "Try a different HDMI port or certified High-Speed HDMI cable if still blank."
        ],
        "verify_fix": "Clear picture and audio appear on the selected HDMI input.",
        "when_to_stop": "Never open the back panel of a TV/monitor — high-voltage capacitors stay charged even unplugged.",
        "counter_questions": [
            "Why does HDMI work for a minute then go blank?",
            "Could the HDMI port itself be damaged?",
            "Should I take the TV to a technician?"
        ]
    },

    # =========================================================================
    # RECENT REAL-WORLD & NICHE ERRORS (ASUS Wi-Fi, Acer Battery, OLED, MUX, etc.)
    # =========================================================================
    "asus_wifi_drop": {
        "code": "ASUS-WIFI-DROP", "category": "laptop", "severity": "caution",
        "brands": "ASUS TUF / ROG / ZenBook / VivoBook (MediaTek MT7921 / Realtek RTL8852BE / Intel AX211)",
        "title": "ASUS Laptop Randomly Losing Wi-Fi / Adapter Disappearing",
        "what_it_means": "A widely reported ASUS laptop issue — usually triggered by Windows sleep putting the MediaTek/Realtek/Intel M.2 Wi-Fi card into a stuck power state, or a driver conflict after Armoury Crate / Windows updates.",
        "tools_needed": "None (phone USB tethering or Ethernet helpful if Wi-Fi is completely gone)",
        "estimated_time": "10–15 minutes",
        "data_risk": "None (files & games stay safe; only saved Wi-Fi passwords reset if you do Network Reset)",
        "steps": [
            "**ASUS 40-Second EC Hard Reset (fixes disappeared Wi-Fi cards!):** Save work, Shut Down, unplug charger + ALL USB accessories, then **hold the Power button continuously for 40 full seconds**. Plug back in and boot normally.",
            "**Stop Windows from turning Wi-Fi off:** Press **Win + X > Device Manager > Network adapters** → right-click your Wi-Fi card (MediaTek / Realtek / Intel) → **Properties > Power Management** → **uncheck** *Allow the computer to turn off this device to save power*.",
            "**Disable PCIe Link State Power Saving:** Control Panel > Power Options > Change plan settings > Advanced > **PCI Express > Link State Power Management** → set both to **Off**.",
            "**Clean driver update:** Plug in phone USB tethering or Ethernet, open **MyASUS > Live Update**, and install the latest **Wireless LAN + Chipset + BIOS** updates.",
            "**Clear stuck Windows network stack:** Admin CMD → run `netsh winsock reset` and `netsh int ip reset`, then **Restart**."
        ],
        "verify_fix": "Close the lid for 5 minutes (Sleep), wake the laptop, and confirm Wi-Fi stays connected with zero vanishing adapter.",
        "when_to_stop": "If Wi-Fi **still vanishes from Device Manager** right after a 40s EC reset and clean driver install (especially after moving/bumping the laptop), the internal M.2 Wi-Fi card may be loose or failing — take it to an authorized ASUS technician (many users also upgrade MediaTek cards cleanly via a pro).",
        "counter_questions": [
            "Why does my ASUS Wi-Fi disappear after sleep?",
            "Will network reset delete my files or games?",
            "What if Wi-Fi disappears from Device Manager completely?",
            "Should I take it to a technician?"
        ]
    },
    "acer_plugged_only": {
        "code": "ACER-BATT-PLUG", "category": "laptop", "severity": "caution",
        "brands": "Acer Nitro / Aspire / Predator / Swift (and Windows Laptops)",
        "title": "Acer Laptop Only Works Plugged In / Dies Instantly Unplugged",
        "what_it_means": "Either the embedded controller (EC) lost calibration with the battery, the battery driver is corrupted, or the lithium-ion battery cells have degraded below safe voltage and can no longer hold charge without wall power.",
        "tools_needed": "Paperclip (ONLY if your Acer has a bottom battery-reset pinhole — check your model first!)",
        "estimated_time": "15 minutes",
        "data_risk": "None (power/battery checks never touch your files)",
        "steps": [
            "**Check real battery health (takes 30s):** Right-click Start > **Terminal (Admin)** → run **`powercfg /batteryreport`** → open the saved `battery-report.html` file. Compare **Full Charge Capacity** vs. **Design Capacity** (if Full Charge is `< 30%` of Design or shows `0 mWh`, the battery hardware is worn out!).",
            "**Acer EC / Battery Reset:** Shut down completely, unplug the AC adapter. If your Acer underside has a tiny **battery pinhole icon**, insert a straightened paperclip gently for **5 seconds** (do NOT force!). Wait 5 minutes, plug AC in, and power on. *(No pinhole? Hold Power button 30–40 seconds unplugged instead.)*",
            "**Reinstall ACPI Battery driver:** Press **Win + X > Device Manager > Batteries** → right-click *Microsoft ACPI-Compliant Control Method Battery* → **Uninstall device** → Restart Windows so it reinstalls cleanly.",
            "**Check Acer Care Center / NitroSense:** Verify *Battery Charge Limit (80%)* isn't confusing your reading, and run **Battery Calibration** if health is still > 50%.",
            "**Check charger & port wiggle:** Gently note if the power LED flickers when moving the barrel plug — a loose DC jack can prevent charging while running."
        ],
        "verify_fix": "Charge to 100%, unplug the AC cable — the laptop should stay powered on smoothly on battery alone.",
        "when_to_stop": "If **`powercfg /batteryreport` shows < 30% capacity / `0 mWh` / `Not Present`**, if the laptop **turns off instantly** when unplugged even after the reset, OR if the base looks **slightly bulged/warm**, stop relying on the battery and take it to an **authorized Acer technician** for a genuine battery replacement (do NOT pry glued lithium-ion packs yourself).",
        "counter_questions": [
            "How do I run the battery health report?",
            "Is it safe to keep my Acer plugged in all the time?",
            "What if the battery report shows 0% or missing?",
            "Should I take it to a technician?"
        ]
    },
    "laptop_battery_stuck_0": {
        "code": "BATT-STUCK-0", "category": "laptop", "severity": "caution",
        "brands": "Windows Laptops (Acer, Dell, HP, Lenovo, ASUS, MSI)",
        "title": "Laptop Stuck at '0% Available (Plugged In, Not Charging)'",
        "what_it_means": "Windows sees the charger powering the laptop, but the battery isn't accepting charge — caused by a hung EC chip, under-wattage charger, deep-discharged cell, or disconnected/dead battery.",
        "tools_needed": "Original laptop AC adapter",
        "estimated_time": "15 minutes",
        "data_risk": "None",
        "steps": [
            "Confirm you're using the **original high-wattage charger** plugged straight into a wall outlet (low-wattage phone USB-C bricks can keep a laptop at 0% forever).",
            "Shut down, unplug AC + all USB devices, and hold **Power for 30–40 seconds** (EC hard reset).",
            "Run **`powercfg /batteryreport`** in Admin Terminal and inspect **Design Capacity vs Full Charge Capacity**.",
            "In **Device Manager > Batteries**, uninstall *Microsoft ACPI-Compliant Control Method Battery*, then restart while plugged in."
        ],
        "verify_fix": "Hover over the taskbar battery icon — it should climb past 1% with 'Charging' status.",
        "when_to_stop": "If it stays stuck at **0%** after an hour plugged in with the original adapter (or `batteryreport` shows 0 mWh), a battery cell or charging IC failed — **take it to a technician**.",
        "counter_questions": [
            "Could a faulty charger cause 0% plugged in?",
            "Is it safe to keep using it plugged in?",
            "Should I take it to a technician?"
        ]
    },
    "gpu_mux_black": {
        "code": "MUX-BLACK-SCREEN", "category": "laptop", "severity": "caution",
        "brands": "ASUS ROG/TUF · Lenovo Legion · MSI · Alienware · Acer Predator",
        "title": "Gaming Laptop Black Screen After Switching MUX / Ultimate GPU Mode",
        "what_it_means": "Switching directly to dGPU/Ultimate mode disconnected the integrated GPU before the dedicated GPU driver finished handshaking with the built-in display.",
        "tools_needed": "External HDMI monitor or TV (optional, super helpful)",
        "estimated_time": "10 minutes",
        "data_risk": "None (your games & files remain untouched)",
        "steps": [
            "Wait 2 full minutes after switching — sometimes the first boot takes longer to initialize the dGPU.",
            "Press **Win + Ctrl + Shift + B** once and wait 10 seconds for a short beep/blink.",
            "Plug an **HDMI monitor or TV** straight into the laptop's HDMI port (often wired directly to the dedicated GPU) — if image appears there, reopen **Armoury Crate / Vantage / MSI Center / AWCC** and switch GPU Mode back to **Standard / MSHybrid / Optimus**.",
            "If no external monitor: force shut down (hold Power 10s), power on while tapping **F2** (ASUS/Acer/Dell) or **Del** (MSI) to enter **BIOS**, find **Display Mode / GPU Mode**, switch back to **Dynamic / MSHybrid**, and press **F10** to Save & Exit."
        ],
        "verify_fix": "Built-in laptop screen lights up cleanly on reboot and displays Windows login.",
        "when_to_stop": "If **even the BIOS logo stays completely black** on both the laptop screen and external HDMI after a 40s EC reset, stop guessing and take it to an **authorized technician**.",
        "counter_questions": [
            "Why did Ultimate GPU mode cause a black screen?",
            "Will I lose my games or files resetting BIOS?",
            "Should I take it to a technician?"
        ]
    },
    "usb_c_port_dead": {
        "code": "USBC-PD-DEAD", "category": "laptop", "severity": "caution",
        "brands": "Windows Laptops / MacBook / Thunderbolt 4",
        "title": "USB-C / Thunderbolt Port Stopped Charging or Detecting Displays",
        "what_it_means": "The USB-C Power Delivery (PD) controller chip froze in a protective lock state (common after cheap hubs, static shocks, or power surges).",
        "tools_needed": "Flashlight, dry wooden toothpick (never metal)",
        "estimated_time": "10 minutes",
        "data_risk": "None",
        "steps": [
            "Unplug **EVERYTHING** from all USB-C ports and power off the laptop completely.",
            "Hold the **Power button 30–60 seconds** unplugged to fully drain and reboot the USB-C PD controller chip.",
            "Inspect the USB-C port with a flashlight for packed lint or bent center tongue (clear loose dust gently with a wooden toothpick — **never** metal!).",
            "Test flipping the USB-C cable upside down and plug directly into a known-working wall charger (skip hubs/docks).",
            "Once booted, install pending **Thunderbolt / USB4 / Chipset / BIOS** firmware updates from your laptop maker."
        ],
        "verify_fix": "Charging LED turns on and USB-C drives/displays detect immediately.",
        "when_to_stop": "If the port feels loose/wobbly, smells burnt, gets hot, or stays dead after the 60s PD reset, the port or PD controller IC needs **micro-soldering / board repair by a technician**.",
        "counter_questions": [
            "Why does one USB-C port work while the other is dead?",
            "Can a cheap dock fry a USB-C port?",
            "Should I take it to a technician?"
        ]
    },
    "win11_24h2_audio_cam": {
        "code": "WIN11-UPDATE-AUDIO-CAM", "category": "laptop", "severity": "safe",
        "brands": "Windows 11 (24H2 / Cumulative Updates)",
        "title": "Windows 11 Update Broke Audio, Microphone, or Webcam",
        "what_it_means": "Recent Windows 11 feature updates frequently reset privacy toggles, enable incompatible Audio Enhancements, or replace vendor Intel SST / Realtek audio drivers.",
        "tools_needed": "None",
        "estimated_time": "10 minutes",
        "data_risk": "None",
        "steps": [
            "**Check Windows Privacy & physical kill-switch:** Settings > Privacy & security > **Camera** / **Microphone** → ensure access is ON. Check laptop **F-key camera shutter** or physical side switch!",
            "**Disable Audio Enhancements:** Settings > System > Sound > click your speaker/mic → set **Audio enhancements** to **Off**.",
            "**Roll back the broken driver:** Win + X > **Device Manager** > expand *Sound, video and game controllers* (or *Cameras*) → right-click Realtek / Intel SST → **Properties > Driver > Roll Back Driver** (if clickable).",
            "**Restart Windows Audio service:** Press **Win + R** → `services.msc` → right-click **Windows Audio** → **Restart**.",
            "Install the official audio/camera driver from MyASUS / Dell SupportAssist / Lenovo Vantage / HP Support Assistant."
        ],
        "verify_fix": "Run the **Test** button under Settings > System > Sound and open the **Camera** app to confirm clear video & audio.",
        "when_to_stop": "If camera disappears completely from Device Manager after checking the physical shutter and rolling back updates, the internal camera flex cable may need technician inspection.",
        "counter_questions": [
            "Why did Windows Update break my mic?",
            "Will rolling back a driver delete my files?",
            "What if my webcam is missing in Device Manager?"
        ]
    },
    "bluetooth_handsfree_muffled": {
        "code": "BT-HANDSFREE-MUFFLED", "category": "audio", "severity": "safe",
        "brands": "Windows 10/11 + AirPods / Sony / JBL / Galaxy Buds / Headphones",
        "title": "Bluetooth Headphones Sound Terrible / Muffled on Windows PC",
        "what_it_means": "Windows switched your headphones from crisp **Stereo (A2DP)** mode to low-quality **Hands-Free Telephony (HFP)** mode so the built-in Bluetooth mic can stay active (super common with Discord, Zoom, or games!).",
        "tools_needed": "None",
        "estimated_time": "2 minutes",
        "data_risk": "None",
        "steps": [
            "Press **Win + R**, type **`control printers`** (Devices and Printers), press Enter (on Win 11: Settings > Bluetooth & devices > Devices > *More devices and printer settings*).",
            "Right-click your headphones → **Properties > Services** tab.",
            "**Uncheck *Hands-Free Telephony*** → click **Apply > OK**. *(Tip: use your laptop's built-in mic or a USB mic for calls while enjoying full stereo sound!)*",
            "Alternatively inside **Discord / Zoom / Teams**, switch **Input Device (Mic)** from *Headset (Hands-Free)* to your laptop's built-in microphone array."
        ],
        "verify_fix": "Play music while Discord/Zoom is open — audio stays crisp, clear, and full stereo!",
        "when_to_stop": "If audio stays muffled even after disabling Hands-Free Telephony, clean the earbud speaker mesh gently with a dry soft brush.",
        "counter_questions": [
            "Why does sound get muffled only when I open Discord/Zoom?",
            "How do I turn the Bluetooth mic back on later?",
            "Does this work on AirPods and Sony headphones?"
        ]
    },
    "laptop_hinge_click": {
        "code": "LAPTOP-HINGE-CLICK", "category": "laptop", "severity": "escalate",
        "brands": "All Laptops (HP, Lenovo, Dell, Acer, ASUS, MSI)",
        "title": "Laptop Hinge Stiff, Clicking, or Screen Bezel Popping Open",
        "what_it_means": "A metal hinge bracket or brass threaded mount inside the lid/chassis has cracked or seized — opening/closing it repeatedly can snap the LCD panel or Wi-Fi/display cables right through!",
        "tools_needed": "None (DO NOT use superglue!)",
        "estimated_time": "Immediate stop & backup",
        "data_risk": "HIGH if screen breaks — BACK UP FILES RIGHT NOW",
        "steps": [
            "**STOP closing and opening the lid repeatedly.** Leave the laptop propped open gently on a flat desk like a desktop PC.",
            "**Do NOT apply superglue or squeeze the bezel shut** — glue leaks into the LCD/cables and worsens repair costs.",
            "**Back up your important files immediately** to cloud storage or a USB drive while the screen still works.",
            "**Take it to a qualified laptop repair technician** — hinge mounts need professional epoxy/bracket replacement and hinge-tension loosening (never a quick DIY tape fix)."
        ],
        "verify_fix": "Data safely backed up and hinge repaired smoothly by a technician without bezel flex.",
        "when_to_stop": "Stop flexing the lid **immediately** — one bad snap can crack the entire screen.",
        "counter_questions": [
            "Can I superglue the laptop hinge myself?",
            "How do I back up my files before taking it in?",
            "Is it safe to keep using it open on a desk?"
        ]
    },
    "phone_green_line": {
        "code": "OLED-GREEN-LINE", "category": "phone", "severity": "escalate",
        "brands": "OnePlus / Samsung / iPhone / Xiaomi / Realme / Nothing (OLED Screens)",
        "title": "Phone Screen Green / Pink / White Vertical Line",
        "what_it_means": "A permanent thin colored vertical line on an OLED screen is almost always a **hardware failure** (damaged display flex bond/COF trace, often appearing after drops, heat, or post-update thermal stress) — software updates cannot physically repair it.",
        "tools_needed": "None",
        "estimated_time": "2 minutes (confirm hardware) + service visit",
        "data_risk": "Back up photos & chats BEFORE sending for screen repair",
        "steps": [
            "**Take a screenshot and view it on another device** (or zoom/rotate the screenshot): if the green line **does NOT appear in the saved screenshot**, it is 100% confirmed **OLED hardware damage**.",
            "**Ignore sketchy 'lighter / heat / squeeze' videos online** — heat or pressure permanently ruins the screen and voids brand replacement programs.",
            "**Back up your data now** (Google Backup / Samsung Cloud / iCloud) before lines multiply or touch fails.",
            "**Contact the official manufacturer service center** — several brands (like OnePlus & Samsung on select models) periodically offer free/discounted screen replacement programs for green-line defects with zero physical damage!"
        ],
        "verify_fix": "Screenshot test confirms hardware vs. software; authorized center replaces the display assembly.",
        "when_to_stop": "Take it to an **official service center / technician** — no software reset can fix a physical OLED line.",
        "counter_questions": [
            "Why didn't the green line show up in my screenshot?",
            "Will a factory reset remove the green line?",
            "Should I take it to a service center right away?"
        ]
    },
    "phone_ghost_touch": {
        "code": "PHONE-GHOST-TOUCH", "category": "phone", "severity": "caution",
        "brands": "Any Smartphone (Samsung, iPhone, Xiaomi, Honor, Huawei, RedMagic, Nothing)",
        "title": "Phone Ghost Touch (Screen Tapping Randomly by Itself)",
        "what_it_means": "Random phantom taps are usually triggered by a noisy/cheap wall charger, trapped moisture/bubbles under a screen protector, tight case edges, or a failing digitizer / swollen battery pressing upward.",
        "tools_needed": "Clean dry microfiber cloth",
        "estimated_time": "5–10 minutes",
        "data_risk": "Back up data if ghost touches risk typing wrong PINs/deleting items",
        "steps": [
            "**Unplug your charger immediately** — poorly insulated third-party adapters leak electrical ripple that makes touchscreens go wild while plugged in!",
            "**Remove your case and inspect the screen protector** for cracked glass, lifted edges, moisture, or trapped lint — clean the glass thoroughly with a dry cloth.",
            "**Check if the screen looks slightly bowed or lifted** (sign of a **swollen battery** pressing upward! If yes, STOP immediately and see a technician).",
            "**Restart the phone** (and toggle **Touch sensitivity OFF** if accidentally enabled without a thick protector).",
            "Test briefly in **Safe mode** to rule out a buggy screen-overlay or accessibility app."
        ],
        "verify_fix": "Lock/unlock the screen and hold still for 1 minute — zero phantom taps or scrolling.",
        "when_to_stop": "If ghost touches happen **unplugged, without a case/protector, and in Safe mode** (especially after a drop or liquid spill), the display digitizer is failing — **back up data now and take it to a technician** before it locks you out with wrong passcodes!",
        "counter_questions": [
            "Why does ghost touch happen only while charging?",
            "Could a swollen battery cause ghost touch?",
            "Should I take it to a technician?"
        ]
    },
    "android_storage_other": {
        "code": "STORAGE-OTHER-BLOAT", "category": "phone", "severity": "safe",
        "brands": "Xiaomi / Redmi / Samsung / Honor / Huawei / Android / iPhone",
        "title": "Phone 'Other' / 'System' Storage Bloated (>30 GB)",
        "what_it_means": "Hidden app caches, WhatsApp/Telegram downloaded media, Recycle Bins, and old update packages silently pile up inside the 'Other' bucket.",
        "tools_needed": "None",
        "estimated_time": "10 minutes",
        "data_risk": "None when clearing cache (double-check Trash/WhatsApp media before deleting!)",
        "steps": [
            "**Empty hidden Trash / Recycle Bins:** Open **Gallery / Photos > Trash / Recently Deleted** AND **Files > Trash** — deleted videos sit there for 30 days!",
            "**Clear giant app caches:** Settings > Apps → sort by **Size** → check **Telegram, Instagram, TikTok, Chrome, YouTube, Spotify** → Storage > **Clear cache** (safe!). On Telegram use *Settings > Data and Storage > Storage Usage > Clear Cache*.",
            "**Review WhatsApp forwarded media:** WhatsApp > Settings > Storage and data > **Manage storage** → delete duplicated forwarded videos safely.",
            "**Clear old APK / download leftovers** in **My Files > Downloads** and restart the phone so Android recounts free space accurately."
        ],
        "verify_fix": "Reopen Settings > Storage — free space jumps significantly and 'Other' drops.",
        "when_to_stop": "Keep ≥10–15% storage free so OS updates never trigger bootloops.",
        "counter_questions": [
            "Will clearing app cache delete my chats or photos?",
            "Why is Telegram/WhatsApp taking 20+ GB?",
            "Does this work on Xiaomi / Redmi HyperOS?"
        ]
    },
    "mac_no_charge_1pct": {
        "code": "MAC-STUCK-1PCT", "category": "laptop", "severity": "caution",
        "brands": "Apple MacBook Air / MacBook Pro (M1–M4 & Intel)",
        "title": "MacBook Stuck at 1% / 'Battery Is Not Charging'",
        "what_it_means": "Usually caused by an under-wattage charger, lint in the USB-C/MagSafe port, Optimized Battery Charging pause, or a degraded/disconnected battery.",
        "tools_needed": "Genuine Apple charger, flashlight, dry wooden toothpick",
        "estimated_time": "10 minutes",
        "data_risk": "None",
        "steps": [
            "Confirm you're using the **right wattage Apple adapter** (30W+ Air, 60–140W Pro) plugged straight into a wall outlet — try a **different USB-C/MagSafe port**.",
            "Inspect the charging port for lint or blackened pins; gently brush dust out with a dry wooden toothpick (never metal).",
            "Hold **Option** and click the **Apple menu > System Information > Power** — check **Condition** (*Normal* vs *Service Recommended*) and **Cycle Count**.",
            "**Reset power controller:** Apple Silicon (M1–M4) → shut down, unplug 30s, hold Power 10s, plug back in. Intel Mac → shut down, hold **Shift + Control + Option + Power** for 10s (SMC reset), release, then power on."
        ],
        "verify_fix": "Battery icon switches to charging bolt and climbs past 2–5% within 10 minutes.",
        "when_to_stop": "If Condition reads **Service Recommended**, Cycle Count is very high, or it dies instantly unplugged, book an **Apple Authorized Service Provider / technician**.",
        "counter_questions": [
            "Why does MacBook say 'Battery Is Not Charging'?",
            "Is it safe to use a phone charger on a MacBook?",
            "Should I take it to a technician?"
        ]
    },
    "washer_smell_mold": {
        "code": "WASHER-ODOR-MOLD", "category": "appliance", "severity": "safe",
        "brands": "LG / Samsung / Bosch / Whirlpool / IFB Front-Load Washers",
        "title": "Washing Machine Musty Smell or Black Mold on Door Seal",
        "what_it_means": "Trapped moisture, excess fabric softener, and cold-only washes let mildew grow behind the rubber gasket and detergent drawer.",
        "tools_needed": "Old toothbrush, microfiber cloth, white vinegar or washing-machine tub cleaner tablet",
        "estimated_time": "15 min active + Tub Clean cycle",
        "data_risk": "None",
        "steps": [
            "Pull back the **gray rubber door gasket folds** gently — wipe out slimy buildup, hair, and coins with warm soapy water + cloth.",
            "Slide out the **detergent dispenser drawer** (press the small release tab inside), rinse away hardened softener gunk, and brush the upper spray nozzles.",
            "Run the machine's **Tub Clean / Drum Clean** cycle (or hottest empty cycle) with a **tub-cleaner tablet** (never mix bleach + vinegar!).",
            "After every wash going forward: wipe the door seal dry, crack the **washer door slightly open**, and leave the detergent drawer pulled out 2 inches so it airs dry!"
        ],
        "verify_fix": "Drum and rubber gasket smell neutral and fresh after the Tub Clean cycle.",
        "when_to_stop": "If you smell a **burning electrical or sulfur/sewer odor**, unplug safely and check drain trap or call a licensed technician.",
        "counter_questions": [
            "Can I mix bleach and vinegar in the washer?",
            "How often should I run Tub Clean?",
            "Why does my front-loader smell even when empty?"
        ]
    },
    # =========================================================================
    # v7.6 — GAMING ERRORS (10 tutorials)
    # =========================================================================
    "directx_d3d": {
        "code": "DIRECTX-D3D", "category": "gaming", "severity": "caution",
        "brands": "Windows PC / Gaming Laptops (NVIDIA, AMD, Intel, Steam, Epic)",
        "title": "DirectX / D3D11 / D3D12 Error (0x887A0005 / Not Supported)",
        "what_it_means": "The game's graphics API (DirectX 11/12) crashed, couldn't talk to your GPU, or hit a missing feature level — commonly triggered by outdated drivers, corrupted shader cache, overlays, or a game launching on the weak integrated GPU.",
        "tools_needed": "Windows PC, internet connection",
        "estimated_time": "10–20 minutes",
        "data_risk": "None (game saves stay safe)",
        "steps": [
            "**Update or clean-install your GPU driver** from the official NVIDIA, AMD, or Intel website (choose *Clean Install* / *Factory Reset* option so old shader configs clear out).",
            "**Force DirectX 11 launch flag as a quick test:** In Steam, right-click the game → **Properties → Launch Options** → type **`-dx11`** (Epic: Settings → Manage Game → Additional Command Line Arguments).",
            "**Verify Windows has the right GPU selected:** Settings → **System → Display → Graphics** → select the game → Options → **High performance** (NVIDIA/AMD dGPU).",
            "**Turn off in-game overlays** (Discord, GeForce Experience, MSI Afterburner / RivaTuner, Xbox Game Bar) and verify the game files via Steam/Epic.",
            "**Run System File Check** in Command Prompt (Admin): **`sfc /scannow`**, then reboot and launch the game."
        ],
        "verify_fix": "The game loads past the title screen into gameplay with zero DirectX / 0x887A0005 popup.",
        "when_to_stop": "If you get D3D12 errors across *every* game even after a clean driver install (DDU in Safe Mode) and Windows reports your GPU with **Code 43**, your GPU may have a hardware/VRAM fault — consult a technician.",
        "counter_questions": [
            "What does `-dx11` do — will it hurt my graphics?",
            "Why did DirectX 12 crash right after a game update?",
            "Should I download missing DirectX DLLs from the web?"
        ]
    },
    "vcruntime_dll": {
        "code": "DLL-VCRUNTIME", "category": "gaming", "severity": "safe",
        "brands": "Windows 10 / 11 PC Games & Desktop Software",
        "title": "Missing VCRUNTIME140.dll / MSVCP140.dll / d3dx9_43.dll",
        "what_it_means": "Windows is missing the official Microsoft Visual C++ or legacy DirectX runtime libraries that games and apps need to start — **never** download single `.dll` files from random websites (malware risk!).",
        "tools_needed": "Official Microsoft installer, internet connection",
        "estimated_time": "5–10 minutes",
        "data_risk": "None",
        "steps": [
            "**Do NOT download individual `.dll` files** from third-party DLL sites — they are often outdated or bundled with malware.",
            "**Install Microsoft Visual C++ Redistributable (Latest 2015–2022):** Download **BOTH** `vc_redist.x64.exe` **AND** `vc_redist.x86.exe` from Microsoft's official site (`aka.ms/vs/17/release/vc_redist.x64.exe`) — even on 64-bit Windows, many games need the x86 version!",
            "If you already see it installed, click **Repair** inside the installer instead of Uninstall.",
            "**For `d3dx9_43.dll` / `XINPUT1_3.dll` errors**, download Microsoft's official **DirectX End-User Runtime Web Installer**.",
            "**Restart Windows** and re-launch the game or app."
        ],
        "verify_fix": "The game or app opens cleanly with zero 'DLL was not found' popups.",
        "when_to_stop": "If installing the official redistributable fails with `0x80070666` or permission errors, run `sfc /scannow` or temporarily pause third-party antivirus during Microsoft's signed install.",
        "counter_questions": [
            "Why do I need both x64 and x86 Visual C++ installers?",
            "Why shouldn't I download DLL files directly?",
            "Is repairing Visual C++ safe for my other apps?"
        ]
    },
    "anticheat_vanguard": {
        "code": "VAN-9001", "category": "gaming", "severity": "caution",
        "brands": "Valorant / League of Legends / Riot Vanguard (Windows 11/10)",
        "title": "Riot Vanguard Error (VAN 9001 / VAN 9003 / VAN 1067 / VAN -81)",
        "what_it_means": "Riot's kernel-level anti-cheat (**Vanguard / `vgc`**) requires Windows 11 security features (**TPM 2.0** + **Secure Boot**) to be enabled in BIOS, or the `vgc` background service was stopped.",
        "tools_needed": "Admin access (BIOS access for TPM/Secure Boot)",
        "estimated_time": "10–15 minutes",
        "data_risk": "None (do NOT disable BitLocker without backing up your recovery key before touching BIOS!)",
        "steps": [
            "**Check TPM 2.0 & Secure Boot status first:** Press **Win + R**, type **`msinfo32`** → check **Secure Boot State** (*On* vs *Off*). Then press **Win + R** → **`tpm.msc`** → confirm **TPM 2.0 Ready**.",
            "**If VAN 1067 or VAN -81 (service stopped):** Press **Win + R** → **`services.msc`** → find **`vgc`** → double-click → set **Startup type: Automatic** → click **Start** → reboot.",
            "**If Secure Boot / TPM is Off (VAN 9001 / 9003):** Restart into BIOS (tap `Del` / `F2` / `F10` at boot), enable **Intel PTT / AMD fTPM** and set **Secure Boot → Enabled (Standard Mode)** — make sure boot mode is **UEFI** (not Legacy/CSM). *Back up any BitLocker key first!*",
            "**Reinstall Vanguard if still broken:** Open Settings → Apps → uninstall **Riot Vanguard**, then launch the Riot Client so it cleanly downloads a fresh copy and reboot."
        ],
        "verify_fix": "The Riot Vanguard icon sits calmly in your taskbar tray and Valorant reaches the lobby without VAN popups.",
        "when_to_stop": "If your motherboard is very old (no TPM 2.0 / Legacy MBR disk), **don't force CSM off without converting MBR→GPT safely** — ask a technician or stay on Windows 10 supported config.",
        "counter_questions": [
            "Will turning on Secure Boot erase my Windows files?",
            "What's the fastest fix for VAN 1067 / vgc stopped?",
            "Should I back up my BitLocker key before changing BIOS?"
        ]
    },
    "anticheat_eac_battleye": {
        "code": "EAC-BE-ERR", "category": "gaming", "severity": "caution",
        "brands": "Easy Anti-Cheat / BattlEye (Fortnite, Apex, Elden Ring, PUBG, Rust)",
        "title": "Easy Anti-Cheat / BattlEye Error (30005 / 10011 / Failed to Start)",
        "what_it_means": "Anti-cheat failed to initialize because a game file is corrupted, its Windows service is blocked by antivirus/firewall, an old overlay/RGB driver conflicts with it, or Windows Core Isolation is clashing.",
        "tools_needed": "Admin access",
        "estimated_time": "10–15 minutes",
        "data_risk": "None",
        "steps": [
            "**Verify / Repair game files** inside Steam (*Properties → Installed Files → Verify*), Epic (*Manage → Verify*), or EA App (*Repair*).",
            "**Repair Easy Anti-Cheat directly:** Open the game install folder → **`EasyAntiCheat`** → run **`EasyAntiCheat_EOS_Setup.exe`** (or right-click `EasyAntiCheat_Setup.exe` as Admin) → choose **Repair Service**.",
            "**Close conflicting background apps:** Exit RGB software, cheats/trainers (even for offline single-player games!), Cheat Engine, AutoHotkey, RivaTuner/Afterburner, or VPNs while testing.",
            "**Allow the anti-cheat folder in Windows Security** (Virus & threat protection → Exclusions) and test **Windows Updates** so expired root certificates update.",
            "**For Error 30005 (`CreateFile failed`):** Delete **`EasyAntiCheat.sys`** inside the game's `EasyAntiCheat` folder, restart your PC, and verify game files so a clean copy installs."
        ],
        "verify_fix": "The anti-cheat splash bar fills smoothly and the game connects into online matchmaking.",
        "when_to_stop": "Never download 'anti-cheat bypass' tools — they cause permanent account bans and malware infections.",
        "counter_questions": [
            "Can RGB software or Cheat Engine trigger anti-cheat errors?",
            "How do I repair Easy Anti-Cheat Error 30005 safely?",
            "Will verifying game files delete my progress?"
        ]
    },
    "steam_disk_write": {
        "code": "STEAM-DISK-ERR", "category": "gaming", "severity": "caution",
        "brands": "Steam / Epic Games / Xbox App (Windows, macOS, Steam Deck)",
        "title": "Steam 'Disk Write Error' / 'Corrupt Update Files' / File Locked",
        "what_it_means": "Steam couldn't save or modify game files — usually due to a locked background process, read-only library folder permissions, antivirus quarantine, a full drive, or a failing SSD/HDD.",
        "tools_needed": "Admin access",
        "estimated_time": "10 minutes",
        "data_risk": "Low (never delete `steamapps/common` without backing up non-cloud saves)",
        "steps": [
            "**Fully close Steam & check Task Manager** for any stuck game or launcher process, then reopen Steam **as Administrator**.",
            "**Check free disk space:** Keep at least **15–20 GB free** on the game drive (updates temporarily need double space while unpacking!).",
            "**Clear Download Cache:** Steam → **Settings → Downloads → Clear Cache** (you'll just sign back into Steam — installed games stay!).",
            "**Repair Library Folder:** Steam → **Settings → Storage → `...` menu → Repair Folder** to reset folder permissions automatically.",
            "**Check Windows Security Protection History** in case Defender falsely quarantined a game `.exe` file, and restore/allow only if it's from the official Steam install."
        ],
        "verify_fix": "The download/update finishes to 100% and transitions smoothly to the green Play button.",
        "when_to_stop": "If Disk Write Error hits **multiple games** with freezing or disappearing drives, back up your files immediately and check SSD/HDD SMART health — the drive may be failing.",
        "counter_questions": [
            "Will clearing Steam Download Cache uninstall my games?",
            "Why does an update say Disk Write Error with 10 GB free?",
            "Could this mean my SSD or hard drive is dying?"
        ]
    },
    "game_low_fps_stutter": {
        "code": "FPS-STUTTER", "category": "gaming", "severity": "safe",
        "brands": "All Gaming Laptops & PCs (NVIDIA, AMD, Intel, Windows 10/11)",
        "title": "Low FPS, Sudden Frame Drops, or Micro-Stutter in Games",
        "what_it_means": "Games suddenly drop to 15–30 FPS or stutter when running on the laptop's weak **integrated GPU**, running on battery power, thermal throttling from dusty vents, compiling shaders, or background RAM/CPU hogs.",
        "tools_needed": "Original AC charger",
        "estimated_time": "10–15 minutes",
        "data_risk": "None",
        "steps": [
            "**Laptop check first: PLUG IN the original charger!** Gaming laptops cut GPU wattage by 50–80% on battery alone.",
            "**Force High-Performance GPU:** Windows Settings → **System → Display → Graphics** → select your game → Options → **High performance (NVIDIA/AMD)**.",
            "**Close background hogs:** Open **Task Manager (`Ctrl+Shift+Esc`)** → sort by CPU/Memory → close Chrome tabs, OBS, Wallpaper Engine, or Windows updates downloading mid-game.",
            "**Reset shader stutter / test settings:** Switch to **Fullscreen (Exclusive)**, update GPU drivers, enable **Game Mode**, and lower **Ray Tracing / Volumetric Shadows / Texture Quality** one notch if VRAM is full.",
            "**Check temperatures:** If FPS drops only *after* 10–15 minutes, lift the laptop rear slightly for airflow and gently blow dust from external vents (never open the chassis if under warranty!)."
        ],
        "verify_fix": "Frame rate stays steady and smooth with flat frame times during a 10-minute gameplay test.",
        "when_to_stop": "If CPU/GPU temps hit **95–100°C immediately** with loud grinding fans or instant shutdowns, book a **thermal paste & fan-cleaning service** with a technician.",
        "counter_questions": [
            "Why does my FPS tank after 10 minutes of gaming?",
            "How do I make sure my game uses NVIDIA/AMD instead of Intel?",
            "Will clearing shader cache delete my saves?"
        ]
    },
    "game_high_ping_packet": {
        "code": "PING-LOSS", "category": "gaming", "severity": "safe",
        "brands": "Online Games (Valorant, CS2, Warzone, Fortnite, FC, PUBG, Roblox)",
        "title": "High Ping, Packet Loss, or Rubberbanding in Online Games",
        "what_it_means": "High ping (latency) and packet loss happen when game packets queue up over congested Wi-Fi, background updates/cloud sync hog upload bandwidth, you're routed to a far server region, or your ISP/router is dropping packets.",
        "tools_needed": "Ethernet cable (recommended for test)",
        "estimated_time": "10 minutes",
        "data_risk": "None",
        "steps": [
            "**Check the game server region** first — confirm you're queued on your nearest region (e.g. Mumbai/Singapore/EU/NA) and not auto-routed across continents.",
            "**Pause background bandwidth hogs:** Steam/Epic updates, OneDrive/Google Drive sync, Windows Update Delivery Optimization, torrents, and 4K streams on other devices.",
            "**Flush DNS & refresh IP** in Command Prompt (Admin): run **`ipconfig /flushdns`**, then **`netsh winsock reset`**, and reboot.",
            "**Power-cycle router/modem** (unplug 30 seconds) and **test an Ethernet cable** (or switch from crowded 2.4 GHz Wi-Fi to **5 GHz / 6 GHz**).",
            "**Run a quick ping stability test:** Open Command Prompt and type **`ping -n 20 1.1.1.1`** — watch for `Request timed out` (packet loss) or wild spikes (>100 ms)."
        ],
        "verify_fix": "In-game ping drops steady with `0%` packet loss and zero rubberbanding.",
        "when_to_stop": "If Ethernet still shows heavy packet loss straight to `1.1.1.1`, capture the screenshot and report line noise / routing issues to your **ISP**.",
        "counter_questions": [
            "What's the difference between high ping and packet loss?",
            "Does flushing DNS help gaming lag?",
            "Why do I lag on Wi-Fi even with fast download speed?"
        ]
    },
    "shader_crash_ue5": {
        "code": "OUT-OF-VRAM", "category": "gaming", "severity": "caution",
        "brands": "Unreal Engine 5 / AAA Games (Intel 13th/14th Gen, NVIDIA, AMD)",
        "title": "Unreal Engine 'Out of Video Memory' / Shader Compile Crash",
        "what_it_means": "Either your GPU actually ran out of VRAM/pagefile during shader compilation, **or** (very common on **Intel Core i7/i9 13th & 14th Gen desktop CPUs**) unstable CPU voltage/clock defaults trigger fake 'Out of Video Memory' crashes!",
        "tools_needed": "Admin access",
        "estimated_time": "10–15 minutes",
        "data_risk": "None",
        "steps": [
            "**Check if you have an Intel 13th/14th Gen CPU (13700K/13900K/14700K/14900K):** Update your motherboard **BIOS to the latest Intel Default Settings microcode** — this single fix stops thousands of fake UE5 VRAM crashes!",
            "**Increase Windows Virtual Memory (Pagefile):** Press **Win + R** → **`sysdm.cpl`** → Advanced → Performance **Settings** → Advanced → Virtual memory **Change** → set `System managed size` on your fastest SSD (with ≥25 GB free).",
            "**Delete corrupted shader cache** for that game (or in NVIDIA Control Panel / AMD Adrenalin → *Reset Shader Cache*) so it compiles cleanly once.",
            "**Test at lower Texture Quality & disable XMP/GPU overclock** temporarily to check stability."
        ],
        "verify_fix": "Shader compilation reaches 100% and enters the game smoothly without crashing to desktop.",
        "when_to_stop": "If crashes happen across multiple UE5 games and decompression tasks even after updating BIOS to Intel Default Settings, your CPU may be degraded — contact **Intel / builder warranty support**.",
        "counter_questions": [
            "Why does a 24GB GPU say Out of Video Memory?",
            "How do I check if my Intel 13th/14th Gen CPU needs a BIOS update?",
            "Is changing Virtual Memory / Pagefile safe?"
        ]
    },
    "controller_not_detected": {
        "code": "CTRL-NO-INPUT", "category": "gaming", "severity": "safe",
        "brands": "Xbox, PlayStation PS5 DualSense / PS4, Switch Pro, 8BitDo (PC / Mac)",
        "title": "Controller / Gamepad Not Detected, Double Input, or Stick Drift",
        "what_it_means": "Usually caused by a charge-only USB cable (no data lines!), Steam Input conflicting with native game support, outdated controller firmware, or worn analog potentiometer/drift.",
        "tools_needed": "USB data cable",
        "estimated_time": "5–10 minutes",
        "data_risk": "None",
        "steps": [
            "**Test a genuine USB *data* cable** (many cheap cables only carry power, not controller data!) plugged straight into the PC.",
            "**Check Windows detects it:** Press **Win + R** → **`joy.cpl`** → confirm your controller appears and buttons/sticks light up under *Properties*.",
            "**Fix Steam Input conflicts:** Right-click the game in Steam → **Properties → Controller** → toggle between **Enable Steam Input** and **Disable Steam Input** (close DS4Windows when using Steam Input to prevent double inputs!).",
            "**Update controller firmware:** Use **Xbox Accessories** app (Xbox) or **PlayStation Accessories** app (DualSense) over USB.",
            "**Test for stick drift:** Check the raw crosshair inside `joy.cpl` or `hardwaretester.com/gamepad` — slightly raise **in-game deadzone** for tiny drift, or clean gently around the stick base with compressed air."
        ],
        "verify_fix": "Every button and stick registers cleanly with zero double-inputs or uncommanded drift.",
        "when_to_stop": "If the stick crosshair stays stuck off-center at >15–20% even after firmware update and deadzone check, the analog stick module needs physical replacement by a technician.",
        "counter_questions": [
            "Why isn't my controller showing up with my USB cable?",
            "Should I use Steam Input or DS4Windows?",
            "Can software fix heavy stick drift?"
        ]
    },
    "game_no_launch_black": {
        "code": "GAME-NO-LAUNCH", "category": "gaming", "severity": "safe",
        "brands": "All PC Games (Steam, Epic, Xbox Game Pass, Battle.net, EA, Ubisoft)",
        "title": "Game Won't Launch, Crashes on Splash Screen, or Black Screen",
        "what_it_means": "Commonly caused by a broken resolution/display config file, missing game patch file, overlay conflict, or Windows blocking the game folder.",
        "tools_needed": "None",
        "estimated_time": "10 minutes",
        "data_risk": "None (back up local save folder before resetting config files)",
        "steps": [
            "**Press `Alt + Enter`** if the game launches to a black screen with sound — this forces Windowed mode if the saved resolution isn't supported.",
            "**Verify / Repair game files** in Steam/Epic/Xbox App (catches truncated patches immediately).",
            "**Disable overlays & background apps** (Discord overlay, GeForce Experience, MSI Afterburner, Overwolf, ReShade) and test launching cleanly.",
            "**Reset only the game's graphics config file** (usually inside `Documents\\My Games\\<Game>` or `%LOCALAPPDATA%\\<Game>\\Saved\\Config`) — rename the folder to `.bak` (never delete `Saves`!).",
            "**Run once with Run as Administrator** and check **Windows Security → Protection History** for blocked `.exe` files."
        ],
        "verify_fix": "The game displays properly past the splash screen and reaches the main menu.",
        "when_to_stop": "If *no* games launch and Windows crashes or shows Device Manager errors, check GPU drivers and system RAM/storage health.",
        "counter_questions": [
            "Will renaming the Config folder delete my game saves?",
            "Why do I hear game audio on a black screen?",
            "Could my antivirus be blocking the game?"
        ]
    },
    # =========================================================================
    # v7.6 — SOFTWARE, OS & APP ERRORS (8 tutorials)
    # =========================================================================
    "chrome_aw_snap": {
        "code": "ERR-AW-SNAP", "category": "software", "severity": "safe",
        "brands": "Google Chrome / Microsoft Edge / Brave / Firefox (Windows, macOS, Android)",
        "title": "Browser 'Aw, Snap!' / OUT_OF_MEMORY / ERR_SSL_PROTOCOL_ERROR",
        "what_it_means": "Browser tabs crash or refuse sites due to exhausted RAM, a buggy extension, corrupted cache/GPU acceleration, wrong system date/time (breaks SSL certificates!), or stuck DNS.",
        "tools_needed": "None",
        "estimated_time": "5–10 minutes",
        "data_risk": "None (don't clear Saved Passwords unless intended!)",
        "steps": [
            "**Check your PC/phone Date & Time first** for `ERR_SSL_PROTOCOL_ERROR` — enable **Set time automatically** (a clock off by even days breaks HTTPS everywhere!).",
            "**Test in an Incognito / Private window** (`Ctrl+Shift+N`): if the site works there, disable extensions one by one at `chrome://extensions` (ad-blockers or old downloaders are top culprits).",
            "**For `Aw, Snap! / OUT_OF_MEMORY`:** Close unused tabs, enable **Memory Saver** (`chrome://settings/performance`), and toggle **Use graphics acceleration** OFF inside *Settings → System* to test.",
            "**Clear only Cached images & cookies** for the broken site (leave Passwords unchecked!) and flush DNS (`ipconfig /flushdns` on Windows).",
            "**Update the browser** (`chrome://settings/help`) and restart it completely."
        ],
        "verify_fix": "Sites load securely with the padlock icon and stay open with zero tab crashes.",
        "when_to_stop": "If *every* app crashes with memory errors (`STATUS_ACCESS_VIOLATION`), run **Windows Memory Diagnostic** — a RAM stick may be faulty.",
        "counter_questions": [
            "Will clearing cache delete my saved passwords or bookmarks?",
            "Why does my browser say ERR_SSL_PROTOCOL_ERROR?",
            "Why do tabs keep crashing with OUT_OF_MEMORY?"
        ]
    },
    "office_unlicensed_crash": {
        "code": "OFFICE-ERR", "category": "software", "severity": "safe",
        "brands": "Microsoft 365 / Word / Excel / PowerPoint (Windows & macOS)",
        "title": "Office / Word / Excel Crashing, Freezing, or 'Unlicensed Product'",
        "what_it_means": "Office crashes are usually triggered by a broken add-in or corrupted install cache, while 'Unlicensed Product' happens when Windows caches an expired sign-in token or has two conflicting Office editions.",
        "tools_needed": "Your Microsoft account email/password",
        "estimated_time": "10–15 minutes",
        "data_risk": "None (AutoRecover keeps unsaved docs)",
        "steps": [
            "**Test Office in Safe Mode:** Press **Win + R** → type **`winword /safe`** (or `excel /safe`). If it runs smoothly, go to *File → Options → Add-ins → COM Add-ins → Go* and uncheck third-party add-ins!",
            "**Fix 'Unlicensed Product' sign-in:** Open Word → **File → Account** → **Sign out**, close all Office apps, reopen, and sign back in with the exact licensed Microsoft 365 account. Also check **Date & Time** is automatic.",
            "**Run Quick Repair (offline, fast):** Settings → **Apps → Installed apps → Microsoft 365 → Modify → Quick Repair**.",
            "If crashes continue, run **Online Repair** from the same menu (reinstalls core Office files cleanly — keeps your documents safe!).",
            "**Rescue unsaved files:** Word → *File → Info → Manage Document → Recover Unsaved Documents*."
        ],
        "verify_fix": "Word/Excel opens fast, allows editing/saving normally, and shows your active license under File → Account.",
        "when_to_stop": "If your license truly expired or belongs to a school/work org account that was deactivated, contact your **IT admin** or renew via Microsoft.",
        "counter_questions": [
            "Will Online Repair delete my Word or Excel documents?",
            "How do I start Word or Excel in Safe Mode?",
            "Why does Office say Unlicensed Product after I paid?"
        ]
    },
    "windows_update_stuck": {
        "code": "WIN-UPD-0x8007", "category": "software", "severity": "caution",
        "brands": "Windows 10 / Windows 11 (Home, Pro)",
        "title": "Windows Update Stuck at 0% / 100% or Error 0x80070002 / 0x800f081f",
        "what_it_means": "A partially downloaded update file or corrupted Windows component store is blocking updates from installing.",
        "tools_needed": "Admin Command Prompt, ≥20 GB free on C:",
        "estimated_time": "15–30 minutes",
        "data_risk": "None (personal files stay safe)",
        "steps": [
            "**Check free space on `C:`** — Windows feature updates need at least **20–25 GB free** (run *Disk Cleanup* if low).",
            "**Run Windows Update Troubleshooter:** Settings → **System → Troubleshoot → Other troubleshooters → Windows Update → Run**.",
            "**Repair Windows image & system files** in **Command Prompt (Admin)** — run these two commands one at a time:\n`DISM /Online /Cleanup-Image /RestoreHealth`\n`sfc /scannow`",
            "**Clear stuck update cache (if still stuck):** In Command Prompt (Admin), stop services, rename cache, and restart:\n`net stop wuauserv & net stop bits`\n`ren C:\\Windows\\SoftwareDistribution SoftwareDistribution.old`\n`net start wuauserv & net start bits`",
            "**Restart your PC** and click **Check for updates** again."
        ],
        "verify_fix": "Windows Update finishes downloading, installs cleanly, and reaches *You're up to date* after reboot.",
        "when_to_stop": "Never force-power-off the PC while the screen says *'Working on updates — Don't turn off your computer'* unless frozen completely >3 hours!",
        "counter_questions": [
            "What do DISM and SFC actually do?",
            "Is it safe to turn off my PC if an update is stuck?",
            "Will resetting SoftwareDistribution delete my files?"
        ]
    },
    "audio_crackling_nosound": {
        "code": "AUDIO-CRACKLE", "category": "software", "severity": "safe",
        "brands": "Windows 10/11 PCs, Realtek, USB DACs, Headphones & Speakers",
        "title": "PC Audio Crackling, Popping, or 'Audio Service Not Responding'",
        "what_it_means": "Crackling and dropouts are usually caused by a mismatched sample rate, buggy audio enhancements, a stalled Windows Audio service, or power-saving / driver latency spikes.",
        "tools_needed": "None",
        "estimated_time": "5–10 minutes",
        "data_risk": "None",
        "steps": [
            "**Restart Windows Audio Service:** Press **Win + R** → **`services.msc`** → find **Windows Audio** → right-click → **Restart** (also restart *Windows Audio Endpoint Builder*).",
            "**Set clean sample rate & turn off Enhancements:** Press **Win + R** → **`mmsys.cpl`** → Playback → double-click your speaker/headset → **Advanced** → pick **`24-bit, 48000 Hz (Studio Quality)`** (or `16-bit, 48000 Hz`), and turn **Audio enhancements → Off**.",
            "**Disable Exclusive Mode** (same *Advanced* tab — uncheck *Allow applications to take exclusive control*) if audio cuts out when switching apps/games.",
            "**Try a different USB port** (rear motherboard port for USB headsets/DACs) and switch **Power plan → Balanced / High Performance** briefly to test CPU-throttling pops.",
            "**Reinstall Realtek / audio driver:** Device Manager → *Sound, video and game controllers* → Uninstall device (don't check delete driver first) → restart PC."
        ],
        "verify_fix": "Play music and a video simultaneously — clear sound with zero pops, static, or dropouts.",
        "when_to_stop": "If crackling happens only through *one* 3.5mm jack or laptop speaker even on a different OS/phone, the jack or speaker cone is physically damaged — visit a technician.",
        "counter_questions": [
            "What sample rate should I choose for Windows audio?",
            "Why does audio crackle only when my PC is under load?",
            "How do I restart the Windows Audio service?"
        ]
    },
    "usb_not_recognized": {
        "code": "USB-DESC-FAIL", "category": "software", "severity": "safe",
        "brands": "Windows 10/11 PCs, Flash Drives, Keyboards, Mice, Hubs & External SSDs",
        "title": "USB Device Not Recognized (Device Descriptor Request Failed)",
        "what_it_means": "Windows saw a device plug in electrically, but its data handshake timed out — usually due to a weak unpowered USB hub, loose cable, stuck static charge, or Windows USB Selective Suspend.",
        "tools_needed": "None",
        "estimated_time": "5–10 minutes",
        "data_risk": "None (avoid formatting an external drive if it holds important data!)",
        "steps": [
            "**Plug straight into a rear motherboard USB port** — bypass front-panel ports, extension cables, and unpowered hubs.",
            "**Do a quick USB controller power drain:** Shut down the PC, unplug the power cord (or laptop charger + USB devices), hold Power for **20–30 seconds**, then boot back up.",
            "**Disable USB Selective Suspend:** Control Panel → *Power Options → Change plan settings → Change advanced power settings → USB settings → USB selective suspend setting* → **Disabled**.",
            "**Reinstall the failed controller:** Device Manager → *Universal Serial Bus controllers* → right-click the yellow-triangle **Unknown USB Device** → **Uninstall device** → click **Action → Scan for hardware changes**.",
            "**Test the USB device on another PC/phone** to confirm whether the cable/device itself failed."
        ],
        "verify_fix": "Device appears cleanly by name in File Explorer / Device Manager with no yellow exclamation mark.",
        "when_to_stop": "If an external drive makes **clicking/beeping sounds**, unplug immediately and consult a **data recovery technician** — do NOT run format or CHKDSK!",
        "counter_questions": [
            "Why does Windows say Device Descriptor Request Failed?",
            "Should I format my USB drive if Windows prompts me?",
            "Why do front PC USB ports fail more often than rear ports?"
        ]
    },
    "disk_100_usage": {
        "code": "DISK-100-PCT", "category": "software", "severity": "caution",
        "brands": "Windows 10 / 11 PCs & Laptops (HDD & SSD)",
        "title": "Task Manager '100% Disk Usage' — PC Freezing or Super Slow",
        "what_it_means": "Your storage drive is maxed out by heavy background indexing, SysMain prefetching, Windows Update, antivirus scans, low RAM paging, or a failing HDD/SSD.",
        "tools_needed": "None",
        "estimated_time": "10–15 minutes",
        "data_risk": "Low — **back up important files immediately if the drive is an older HDD!**",
        "steps": [
            "**Find the exact culprit:** Press **`Ctrl + Shift + Esc`** → Processes → click the **Disk** column header to sort highest-to-lowest (common culprits: *Windows Update, TiWorker, Antimalware Service, SysMain, Search Indexer*).",
            "**Pause temporary background hogs** (let Windows Update or Defender finish once if they just started) and keep **≥15% free space** on `C:` (full SSDs slow to a crawl!).",
            "**Test disabling `SysMain` (Superfetch) safely:** Press **Win + R** → **`services.msc`** → **SysMain** → Stop → Startup type: **Manual/Disabled** (great quick win on HDDs).",
            "**Run a quick SSD/HDD health check** in Command Prompt (Admin): **`wmic diskdrive get status`** (or CrystalDiskInfo free) — confirm it reports **`OK`** (not *Caution/Bad*).",
            "**Run a Windows Security Quick Scan** to rule out hidden malware hammering the disk."
        ],
        "verify_fix": "Idle disk usage in Task Manager drops under **5–10%** within 2 minutes of booting.",
        "when_to_stop": "If disk stays at 100% with **zero heavy process**, clicking noises, or `Caution/Bad` SMART health, **back up data immediately** and upgrade/replace the drive via a technician.",
        "counter_questions": [
            "Is disabling SysMain safe on Windows 10/11?",
            "Why does my laptop run at 100% disk on a hard drive?",
            "Should I upgrade from HDD to SSD?"
        ]
    },
    "app_permission_port_busy": {
        "code": "PORT-IN-USE", "category": "software", "severity": "safe",
        "brands": "Developer & Desktop Apps (Node.js, Python, Docker, VS Code, Windows/macOS/Linux)",
        "title": "App / Dev Error: EADDRINUSE ('Port Already in Use') or Access Denied",
        "what_it_means": "Another crashed or background process is still holding the network port (like `3000`, `5173`, `8000`, `8080`), or Windows/macOS denied write access because a non-admin shell tried modifying a protected folder.",
        "tools_needed": "Terminal / Command Prompt",
        "estimated_time": "3–5 minutes",
        "data_risk": "None",
        "steps": [
            "**Find what process is using the port (replace `8000` with your port):**\n- **Windows (Admin CMD):** `netstat -ano | findstr :8000`\n- **macOS / Linux:** `lsof -i :8000`",
            "**Stop ONLY that stuck PID safely:**\n- **Windows:** `taskkill /PID <PID> /F`\n- **macOS / Linux:** `kill -9 <PID>`\n*(Or simply start your dev server on another port like `--port 8001`!)*",
            "**For `Access Denied` / `EACCES`:** Close the running app (so its files unlock!), check folder permissions, avoid installing dev projects directly inside `Program Files` or `System32`, and retry in a normal user folder (or Admin terminal only when required).",
            "**If Windows SmartScreen / Defender blocked an installer you trust**, verify the official checksum/publisher first before clicking *More info → Run anyway*."
        ],
        "verify_fix": "Your app or dev server starts cleanly with zero `EADDRINUSE` or `Access Denied` errors.",
        "when_to_stop": "Never blindly kill unknown system PIDs like `System` (PID 4) — switch your app's port instead.",
        "counter_questions": [
            "What command frees a stuck port on Windows vs Mac?",
            "Why shouldn't I kill PID 4 on Windows?",
            "How do I fix EACCES permission denied safely?"
        ]
    },
    "zoom_teams_cam_mic": {
        "code": "MEET-AV-ERR", "category": "software", "severity": "safe",
        "brands": "Zoom, Microsoft Teams, Google Meet, Discord, OBS (Windows & macOS)",
        "title": "Zoom / Teams / Meet Camera Black or Mic Not Working",
        "what_it_means": "Video call apps usually fail to show video or pick up voice because of a physical camera shutter/Fn lock, OS privacy permission set to Off, another app hogging the webcam, or the wrong mic selected.",
        "tools_needed": "None",
        "estimated_time": "3–5 minutes",
        "data_risk": "None",
        "steps": [
            "**Check physical privacy switches FIRST!** Look for a tiny **sliding webcam shutter** above the screen, a **side laptop camera switch** (HP/Lenovo), or an **`F8` / `Fn + F6/F10` camera/mic mute key**.",
            "**Allow OS Privacy permissions:**\n- **Windows:** Settings → *Privacy & security → Camera / Microphone* → turn **ON** for desktop apps & browser.\n- **macOS:** System Settings → *Privacy & Security → Camera / Microphone* → toggle ON, then restart the app.",
            "**Close competing apps holding the camera** (only ONE app can grab a webcam at a time — close Zoom/OBS/Camera app/Discord tabs!).",
            "**Manually select the right Mic & Camera** inside the call app's Audio/Video settings (avoid *Default* if Bluetooth headsets keep switching).",
            "**Test in the built-in Windows Camera app or browser** (`meet.google.com`) to separate an app bug from a hardware fault."
        ],
        "verify_fix": "Self-view video shows clearly and the mic level bar bounces while speaking.",
        "when_to_stop": "If the camera isn't even detected in **Device Manager** (under *Cameras* / *Imaging devices*) after an EC reset, the internal webcam cable may be loose — consult a technician.",
        "counter_questions": [
            "Why is my webcam black only in Zoom/Teams?",
            "Where is the laptop physical camera privacy switch?",
            "What if my camera is missing from Device Manager?"
        ]
    },
}


# Lookup aliases -> canonical key inside ERROR_TUTORIALS
ERROR_ALIASES: Dict[str, str] = {
    "oe": "oe", "ie": "ie", "ue": "ue", "ub": "ue", "le": "le",
    "de": "de", "de1": "de", "de2": "de", "cl": "cl", "child lock": "cl",
    "sud": "sud", "5ud": "sud", "sd": "sud", "fe": "fe", "ae": "ae",
    "pe": "pe", "1e": "pe", "1c": "pe", "te": "te", "tc": "te", "he": "te", "hc": "te",
    "pf": "pf",
    "4e": "4e", "4c": "4c", "5e": "5e", "5c": "5c",
    "lc": "lc", "lc1": "lc", "3e": "3e", "3c": "3e", "dc": "dc",
    "e18": "e18", "f21": "e18", "f02": "e18",
    "e17": "e17", "fh": "e17", "f01": "e17",
    "e15": "e15", "e23": "e15", "aquastop": "e15", "e24": "e24",
    "ch05": "ch05", "e5": "ch05", "u4": "ch05",
    "er ff": "erff", "er rf": "erff", "22e": "erff",
    "bsod": "bsod", "blue screen": "bsod",
    "tdr": "tdr", "video_tdr_failure": "tdr", "video tdr failure": "tdr",
    "nvlddmkm": "nvlddmkm", "amdkmdag": "amdkmdag", "amdwddmg": "amdkmdag",
    "dxgi": "dxgi", "dxgi_error_device_removed": "dxgi", "device_hung": "dxgi",
    "code 43": "code43", "error 43": "code43",
    "code 10": "code10", "error 10": "code10",
    "irql": "irql", "irql_not_less_or_equal": "irql",
    "dpc": "dpc", "dpc_watchdog_violation": "dpc",
    "whea": "whea", "whea_uncorrectable_error": "whea",
    "0x80070005": "0x80070005", "0x80070422": "0x80070422",
    "no bootable device": "noboot", "bootmgr": "noboot", "bootmgr missing": "noboot",
    "kernel panic": "kernel_panic",
    "flashing folder": "flashing_folder", "question mark folder": "flashing_folder",
    "error 4013": "error4013", "error 9": "error4013", "4013": "error4013",
    "fastboot": "fastboot", "bootloop": "bootloop",
    "moisture detected": "moisture", "water droplet": "moisture",
    "no sim": "nosim", "emergency calls only": "nosim", "no service": "nosim",
    "df-dferh-01": "playstore", "play store error": "playstore",
    "system ui not responding": "systemui", "system ui": "systemui",
    "dns_probe_finished_nxdomain": "dns", "nxdomain": "dns",
    "hdcp": "hdcp", "no signal": "hdcp",
    # v7.0 recent & niche error aliases
    "asus-wifi-drop": "asus_wifi_drop", "asus wifi drop": "asus_wifi_drop", "mt7921": "asus_wifi_drop", "rtl8852be": "asus_wifi_drop",
    "acer-batt-plug": "acer_plugged_only", "acer battery": "acer_plugged_only",
    "batt-stuck-0": "laptop_battery_stuck_0", "0% plugged in": "laptop_battery_stuck_0", "0% available": "laptop_battery_stuck_0",
    "mux-black-screen": "gpu_mux_black", "mux switch": "gpu_mux_black", "ultimate mode black screen": "gpu_mux_black",
    "usbc-pd-dead": "usb_c_port_dead", "usb-c dead": "usb_c_port_dead", "thunderbolt dead": "usb_c_port_dead",
    "win11-update-audio-cam": "win11_24h2_audio_cam", "24h2 audio": "win11_24h2_audio_cam", "24h2 webcam": "win11_24h2_audio_cam",
    "bt-handsfree-muffled": "bluetooth_handsfree_muffled", "hands-free telephony": "bluetooth_handsfree_muffled", "bluetooth muffled": "bluetooth_handsfree_muffled",
    "laptop-hinge-click": "laptop_hinge_click", "hinge click": "laptop_hinge_click", "bezel popping": "laptop_hinge_click",
    "oled-green-line": "phone_green_line", "green line": "phone_green_line", "pink line": "phone_green_line",
    "phone-ghost-touch": "phone_ghost_touch", "ghost touch": "phone_ghost_touch", "phantom touch": "phone_ghost_touch",
    "storage-other-bloat": "android_storage_other", "other storage": "android_storage_other",
    "mac-stuck-1pct": "mac_no_charge_1pct", "battery is not charging": "mac_no_charge_1pct",
    "washer-odor-mold": "washer_smell_mold", "washer mold": "washer_smell_mold",
    # v7.6 gaming error aliases
    "directx-d3d": "directx_d3d", "0x887a0005": "directx_d3d", "d3d11": "directx_d3d", "d3d12": "directx_d3d", "dx12 not supported": "directx_d3d", "directx error": "directx_d3d",
    "dll-vcruntime": "vcruntime_dll", "vcruntime140.dll": "vcruntime_dll", "vcruntime140": "vcruntime_dll", "msvcp140.dll": "vcruntime_dll", "msvcp140": "vcruntime_dll", "d3dx9_43.dll": "vcruntime_dll", "xinput1_3.dll": "vcruntime_dll",
    "van-9001": "anticheat_vanguard", "van 9001": "anticheat_vanguard", "van9001": "anticheat_vanguard", "van 9003": "anticheat_vanguard", "van9003": "anticheat_vanguard", "van 1067": "anticheat_vanguard", "van1067": "anticheat_vanguard", "van -81": "anticheat_vanguard", "vanguard error": "anticheat_vanguard",
    "eac-be-err": "anticheat_eac_battleye", "easy anti-cheat": "anticheat_eac_battleye", "easy anti cheat": "anticheat_eac_battleye", "battleye": "anticheat_eac_battleye", "error 30005": "anticheat_eac_battleye", "error 10011": "anticheat_eac_battleye",
    "steam-disk-err": "steam_disk_write", "disk write error": "steam_disk_write", "corrupt update files": "steam_disk_write", "content file locked": "steam_disk_write",
    "fps-stutter": "game_low_fps_stutter", "low fps": "game_low_fps_stutter", "fps drop": "game_low_fps_stutter", "micro stutter": "game_low_fps_stutter",
    "ping-loss": "game_high_ping_packet", "high ping": "game_high_ping_packet", "packet loss": "game_high_ping_packet", "rubberbanding": "game_high_ping_packet",
    "out-of-vram": "shader_crash_ue5", "out of video memory": "shader_crash_ue5", "shader compile crash": "shader_crash_ue5",
    "ctrl-no-input": "controller_not_detected", "stick drift": "controller_not_detected", "controller not detected": "controller_not_detected", "dualsense not detected": "controller_not_detected",
    "game-no-launch": "game_no_launch_black", "game won't launch": "game_no_launch_black", "game crash on startup": "game_no_launch_black",
    # v7.6 software & OS error aliases
    "err-aw-snap": "chrome_aw_snap", "aw snap": "chrome_aw_snap", "aw, snap": "chrome_aw_snap", "out_of_memory": "chrome_aw_snap", "err_ssl_protocol_error": "chrome_aw_snap", "err_connection_reset": "chrome_aw_snap", "status_access_violation": "chrome_aw_snap",
    "office-err": "office_unlicensed_crash", "unlicensed product": "office_unlicensed_crash", "office crashed": "office_unlicensed_crash",
    "win-upd-0x8007": "windows_update_stuck", "0x80070002": "windows_update_stuck", "0x800f081f": "windows_update_stuck", "0x80240017": "windows_update_stuck", "windows update stuck": "windows_update_stuck",
    "audio-crackle": "audio_crackling_nosound", "audio crackling": "audio_crackling_nosound", "audio service not responding": "audio_crackling_nosound", "sound crackling": "audio_crackling_nosound",
    "usb-desc-fail": "usb_not_recognized", "usb device not recognized": "usb_not_recognized", "device descriptor request failed": "usb_not_recognized",
    "disk-100-pct": "disk_100_usage", "100% disk": "disk_100_usage", "100 percent disk": "disk_100_usage", "disk usage 100": "disk_100_usage",
    "port-in-use": "app_permission_port_busy", "eaddrinuse": "app_permission_port_busy", "address already in use": "app_permission_port_busy", "port already in use": "app_permission_port_busy", "eacces": "app_permission_port_busy",
    "meet-av-err": "zoom_teams_cam_mic",
}

# Short 2-letter codes that MUST be paired with error/code/showing/flashing context to avoid false matches
SHORT_CODE_CONTEXT_ONLY = {
    "oe", "ie", "ue", "ub", "le", "de", "cl", "sd", "fe", "ae", "pe", "te", "tc",
    "he", "hc", "pf", "4e", "4c", "5e", "5c", "lc", "3e", "3c", "dc", "fh", "e5", "u4",
}

# Plain-English layman symptom rules -> canonical tutorial key (when user doesn't know the error code!)
SYMPTOM_TO_TUTORIAL = [
    # Appliances (brand-aware drain/fill/foam/lock/spin/AC/fridge/odor)
    ("e24", r"\bdishwasher\b.*\b(?:isn['’]?t|is\s+not|not|won['’]?t|doesn['’]?t)\s+drain\w*|\bdishwasher\b.*\b(standing\s+water|water\s+stuck|clogged)\b"),
    ("5e", r"\bsamsung\b.*\b(wash\w*|machine)\b.*\b((?:isn['’]?t|is\s+not|not|won['’]?t|doesn['’]?t)\s+drain\w*|water\s+stuck|not\s+emptying)\b"),
    ("e18", r"\b(bosch|siemens|whirlpool|ifb)\b.*\b(wash\w*|machine)\b.*\b((?:isn['’]?t|is\s+not|not|won['’]?t|doesn['’]?t)\s+drain\w*|water\s+stuck|not\s+emptying)\b"),
    ("oe", r"\b(wash\w*|machine)\b.*\b((?:isn['’]?t|is\s+not|not|won['’]?t|doesn['’]?t)\s+drain\w*|water\s+stuck|not\s+emptying)\b"),
    ("4e", r"\bsamsung\b.*\b(wash\w*|machine)\b.*\b((?:isn['’]?t|is\s+not|not|won['’]?t)\s+fill\w*|no\s+water|water\s+not\s+coming)\b"),
    ("e17", r"\b(bosch|siemens|whirlpool)\b.*\b(wash\w*|machine)\b.*\b((?:isn['’]?t|is\s+not|not|won['’]?t)\s+fill\w*|no\s+water)\b"),
    ("ie", r"\b(wash\w*|machine)\b.*\b((?:isn['’]?t|is\s+not|not|won['’]?t)\s+fill\w*|no\s+water|water\s+not\s+coming)\b"),
    ("sud", r"(?=.*\b(wash\w*|machine)\b)(?=.*\b(too\s+much\s+(?:foam|soap|suds)|overflowing\s+foam|full\s+of\s+bubbles|sudsy|foamy)\b)"),
    ("cl", r"\b(wash\w*|machine)\b.*\b((?:buttons?|keys?|panel)\s+(?:are|is|stay|seem)?\s*(?:locked|won['’]?t\s+work|not\s+responding)|child\s*lock)\b"),
    ("de", r"\b(wash\w*|machine)\b.*\b(door\s+(?:won['’]?t|not|doesn['’]?t)\s+(?:lock|close|latch))\b"),
    ("ue", r"\b(wash\w*|machine)\b.*\b(vibrat\w+|shaking\s+violently|banging|unbalanced|won['’]?t\s+spin)\b"),
    ("washer_smell_mold", r"(?=.*\b(wash\w*|front[\s-]?load\w*)\b)(?=.*\b(smell\w*|stink\w*|odor|odour|musty|mold\w*|mould\w*|mildew|black\s+spots?\s+on\s+(?:the\s+)?(?:seal|gasket|rubber))\b)"),
    ("ch05", r"\b(ac|air\s+conditioner)\b.*\b(blinking|comm\w*\s+error|not\s+cooling\s+after\s+power)\b"),
    ("erff", r"\b(fridge|refrigerator)\b.*\b(not\s+cooling|frost\s+build\w*|ice\s+build\w*|fan\s+not\s+blowing)\b"),

    # v7.6 gaming plain-English rules (placed BEFORE generic laptop/GPU rules)
    ("anticheat_vanguard", r"(?=.*\b(valorant|league\s+of\s+legends|riot|vanguard|vgc)\b)(?=.*\b(van\s*-?\s*\d+|tpm|secure\s+boot|error|crash\w*|won['’]?t\s+open|kick\w*|not\s+running)\b)"),
    ("anticheat_eac_battleye", r"(?=.*\b(easy\s+anti[\s-]?cheat|eac|battleye|fortnite|apex|elden\s+ring|rust|pubg)\b)(?=.*\b(anti[\s-]?cheat|30005|10011|failed\s+to\s+(?:start|initialize)|createfile|blocked|launch\s+error)\b)"),
    ("vcruntime_dll", r"\b(missing|not\s+found)\b.*\b(dll|vcruntime|msvcp|d3dx9|xinput)\b|\b(vcruntime|msvcp|d3dx9|xinput)\w*\b.*\b(missing|not\s+found|error)\b"),
    ("shader_crash_ue5", r"\b(out\s+of\s+video\s+memory|shader\s+compil\w*\s+crash|unreal\s+engine.*crash)\b"),
    ("directx_d3d", r"\b(directx|dx11|dx12|d3d11|d3d12|0x887a0005)\b.*\b(error|crash\w*|not\s+supported|failed|hung|removed)\b"),
    ("steam_disk_write", r"(?=.*\b(steam|epic\s+games?)\b)(?=.*\b(disk\s+write|corrupt\s+update|file\s+locked|won['’]?t\s+download|stuck\s+downloading|update\s+error)\b)"),
    ("game_low_fps_stutter", r"\b(low\s+fps|fps\s+drop\w*|stutter\w*|lagging\s+badly\s+in\s+games?|frame\s+drops?|games?\s+(?:are|is)\s+(?:laggy|choppy|running\s+slow|low\s+fps))\b"),
    ("game_high_ping_packet", r"\b(high\s+ping|packet\s+loss|rubberband\w*|ping\s+spik\w*|online\s+game\w*\s+lag\w*)\b"),
    ("controller_not_detected", r"(?=.*\b(controller|gamepad|xbox\s+controller|ps5|dualsense|ps4|dualshock|joystick|switch\s+pro)\b)(?=.*\b(not\s+detect\w*|not\s+working|won['’]?t\s+connect|drift\w*|double\s+input|not\s+showing)\b)"),
    ("game_no_launch_black", r"(?=.*\b(game|steam\s+game|pc\s+game|epic\s+game)\b)(?=.*\b(won['’]?t\s+launch|won['’]?t\s+open|won['’]?t\s+start|crash\w*\s+on\s+(?:startup|launch|splash)|black\s+screen\s+with\s+sound)\b)"),

    # v7.6 software & OS plain-English rules
    ("zoom_teams_cam_mic", r"(?=.*\b(zoom|teams|google\s+meet|discord|meet|obs|video\s+call)\b)(?=.*\b(camera|webcam|mic|microphone)\b)(?=.*\b(black|not\s+working|off|blocked|muted|no\s+video|no\s+sound|can['’]?t\s+hear)\b)"),
    ("office_unlicensed_crash", r"(?=.*\b(office|microsoft\s+365|word|excel|powerpoint)\b)(?=.*\b(unlicensed|won['’]?t\s+open|crash\w*|freezing|not\s+responding|frozen|activation\s+failed)\b)"),
    ("chrome_aw_snap", r"(?=.*\b(chrome|edge|brave|firefox|browser)\b)(?=.*\b(aw,?\s*snap|out\s+of\s+memory|ssl\s+error|keep\w*\s+crashing|tab\w*\s+crash\w*|freezing|won['’]?t\s+load\s+https)\b)"),
    ("windows_update_stuck", r"(?=.*\b(windows\s+update|win\s*11\s+update|win\s*10\s+update)\b)(?=.*\b(stuck|0\s*%|100\s*%|0x8007|0x800f|0x8024|won['’]?t\s+finish|keeps?\s+failing)\b)"),
    ("audio_crackling_nosound", r"\b(audio|sound|speakers?|headset)\b.*\b(crackl\w*|popping|static|audio\s+service\s+not\s+responding)\b"),
    ("usb_not_recognized", r"\busb\b.*\b(not\s+recognized|descriptor|unknown\s+usb|keeps?\s+disconnect\w*)\b"),
    ("disk_100_usage", r"\b(100\s*%\s*disk|disk\s+(?:usage\s+)?(?:at|stuck\s+at|hits?)\s+100\s*%?|task\s+manager\s+disk\s+100)\b"),
    ("app_permission_port_busy", r"\b(eaddrinuse|port\s+(?:is\s+)?already\s+in\s+use|address\s+already\s+in\s+use|eacces)\b"),

    # v7.0 recent & niche laptop / PC / audio rules (placed BEFORE generic rules)
    ("asus_wifi_drop", r"(?=.*\b(asus|tuf|tuff|rog|zenbook|vivobook|zephyrus)\b)(?=.*\b(wi[\s-]?fi|wireless|wifi\s+adapter|wifi\s+card|mt7921|rtl8852)\b)(?=.*\b(los\w*|lost|drop\w*|disappear\w*|vanish\w*|disconnect\w*|keeps?\s+turning\s+off|gone|missing|not\s+working|stopped\s+working|after\s+sleep)\b)"),
    ("acer_plugged_only", r"(?=.*\b(acer|nitro|predator|aspire|swift|laptop|notebook)\b)(?=.*\b(only\s+works?\s+(?:when\s+)?plugged|constantly\s+(?:being\s+)?plugged|always\s+plugged|without\s+(?:being\s+)?plugged|dies?\s+(?:immediately|instantly|right\s+away)\s+(?:when\s+)?unplugged|shuts?\s+off\s+(?:when\s+)?unplugged|won['’]?t\s+(?:work|turn\s+on|stay\s+on)\s+(?:on\s+battery|without\s+(?:the\s+)?charger|unplugged)|only\s+turns?\s+on\s+(?:with|when)\s+plug\w*)\b)"),
    ("laptop_battery_stuck_0", r"(?=.*\b(laptop|pc|notebook|windows|battery|acer|dell|hp|lenovo|asus|msi)\b)(?=.*\b(0\s*%|zero\s+percent)\b)(?=.*\b(stuck|plugged\s+in|not\s+charging|available)\b)"),
    ("gpu_mux_black", r"(?=.*\b(mux|ultimate\s+(?:gpu\s+)?mode|dgpu\s+only|discrete\s+gpu\s+mode|armoury\s+crate|gpu\s+mode)\b)(?=.*\b(black\s+screen|no\s+display|blank\s+screen|won['’]?t\s+display|screen\s+off)\b)"),
    ("laptop_hinge_click", r"(?=.*\b(laptop|screen|lid|notebook|hp|lenovo|dell|acer|asus|msi)\b)(?=.*\b(hinge\w*\s*(?:is|are|was|keeps?|started|feels?|got)?\s*(?:click\w*|crack\w*|stiff|snap\w*|pop\w*|loose|broken|separated|separating)|bezel\s*(?:is|are|was|keeps?|started)?\s*(?:pop\w*|open\w*|separat\w*|crack\w*|lift\w*)|cracking\s+sound\s+when\s+(?:opening|closing))\b)"),
    ("usb_c_port_dead", r"(?=.*\b(usb[\s-]?c|type[\s-]?c|thunderbolt)\b)(?=.*\b(port\w*)\b)(?=.*\b(dead|stopped\s+working|not\s+working|not\s+charging|stopped\s+charging|not\s+detect\w*|no\s+display|won['’]?t\s+charge|won['’]?t\s+detect)\b)"),
    ("win11_24h2_audio_cam", r"(?=.*\b(windows\s*11|win\s*11|24h2|windows\s+update)\b)(?=.*\b(broke|broken|stopped\s+working|not\s+working|no\s+sound|missing|gone|disabled)\b)(?=.*\b(audio|sound|mic|microphone|webcam|camera)\b)"),
    ("bluetooth_handsfree_muffled", r"(?=.*\b(bluetooth|airpods|earbuds?|headphones?|headset|galaxy\s+buds|sony|jbl)\b)(?=.*\b(muffled|terrible|bad\s+quality|robotic|tinny|low\s+quality|underwater|mono|hands[\s-]?free)\b)"),
    ("mac_no_charge_1pct", r"(?=.*\b(mac|macbook)\b)(?=.*\b(stuck\s+at\s+1\s*%|1\s*%\s+not\s+charging|battery\s+is\s+not\s+charging|won['’]?t\s+go\s+(?:past|above)\s+1\s*%)\b)"),

    # Windows / GPUs / Mac
    ("nvlddmkm", r"\bnvidia|rtx|gtx|geforce\b.*\b(driver\s+crash|driver\s+stopped|screen\s+flicker|game\s+crash\w*|black\s+screen\s+in\s+game)\b"),
    ("amdkmdag", r"\b(amd|radeon)\b.*\b(driver\s+timeout|driver\s+crash|driver\s+stopped|game\s+crash\w*)\b"),
    ("tdr", r"\b(graphics|gpu|display)\s+driver\s+(?:stopped\s+responding|crashed|keeps?\s+crashing|timeout|reset)\b"),
    ("bsod", r"\b(blue\s+screen|windows\s+crashed\s+blue|stop\s+code)\b"),
    ("0x80070005", r"\bwindows\s+update\b.*\b(access\s+denied|won['’]?t\s+install|failed|failing|error)\b"),
    ("noboot", r"\b(pc|laptop|computer)\b.*\b(can['’]?t\s+find\s+(?:windows|drive|ssd|boot)|no\s+operating\s+system|boot\s+device\s+not\s+found)\b"),
    ("flashing_folder", r"\b(mac|macbook)\b.*\b(folder\s+with\s+(?:a\s+)?question\s+mark|question\s+mark\s+folder)\b"),
    ("kernel_panic", r"\b(mac|macbook)\b.*\b(restarted\s+because\s+of\s+a\s+problem|keeps?\s+crashing\s+and\s+restarting)\b"),

    # v7.0 niche phone rules
    ("phone_green_line", r"(?=.*\b(phone|screen|display|oled|amoled|oneplus|samsung|iphone|xiaomi|realme|nothing|honor|huawei|redmi)\b)(?=.*\b((?:green|pink|white|purple)\s+(?:vertical\s+)?line|vertical\s+(?:green|pink|white)\s+line)\b)"),
    ("phone_ghost_touch", r"(?=.*\b(phone|screen|display|touch\w*|samsung|iphone|xiaomi|redmi|honor|huawei|red\s*magic|nothing|oneplus)\b)(?=.*\b(ghost\s+touch|phantom\s+(?:tap\w*|touch\w*)|tapping\s+(?:by\s+itself|randomly|on\s+its\s+own)|touching\s+(?:by\s+itself|itself|randomly)|pressing\s+(?:by\s+itself|randomly))\b)"),
    ("android_storage_other", r"(?=.*\b(phone|android|iphone|xiaomi|redmi|hyperos|samsung|honor|huawei|storage)\b)(?=.*\b(other\s+storage|system\s+data|\"other\"|'other'|other\s+taking\s+up|bloated\s+storage|storage\s+full\s+from\s+other)\b)"),

    # Phones / Web / TV
    ("fastboot", r"\b(bunny\s+screen|stuck\s+on\s+fastboot|mi\s+bunny|repair\s+bunny)\b"),
    ("bootloop", r"\b(keeps?\s+restarting\s+on\s+logo|stuck\s+on\s+(?:the\s+)?logo|won['’]?t\s+stop\s+restarting|boot\s*loop)\b"),
    ("moisture", r"\b(water\s+droplet|liquid\s+in\s+charging\s+port|moisture\s+in\s+(?:the\s+)?port|won['’]?t\s+charge\s+water)\b"),
    ("nosim", r"\b(can['’]?t\s+make\s+calls|sim\s+not\s+detected|no\s+sim\s+card|no\s+network\s+bars|emergency\s+calls?\s+only)\b"),
    ("playstore", r"\bplay\s*store\b.*\b(won['’]?t\s+download|not\s+downloading|stuck\s+pending|error|crash\w*)\b"),
    ("systemui", r"\b(system\s+ui|home\s+screen\s+(?:keeps?\s+stopping|not\s+responding)|phone\s+ui\s+frozen)\b"),
    ("dns", r"\b(can['’]?t\s+reach\s+this\s+page|server\s+ip\s+address\s+could\s+not\s+be\s+found|dns\s+error|this\s+site\s+can['’]?t\s+be\s+reached)\b"),
    ("hdcp", r"\b(tv|monitor)\b.*\b(no\s+picture|no\s+signal|blank\s+hdmi|hdmi\s+not\s+working|screen\s+blank\s+on\s+hdmi)\b"),
]


