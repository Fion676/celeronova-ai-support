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


