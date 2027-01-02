"""Deterministic technician safety guardrails for Celeronova.

Runs BEFORE LLM/RAG generation (pre-check) and on generated text (post-check).
Never rely on prompts alone for lethal or fire-risk hardware hazards.
"""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass
from typing import Any, Dict, List, Literal, Optional

SafetySeverity = Literal["SAFE", "ESCALATE_CERTIFIED_TECH"]


@dataclass(frozen=True)
class SafetyCheckResult:
    allowed: bool
    severity: SafetySeverity
    hazard_category: Optional[str] = None
    warning_message: Optional[str] = None
    external_safe_checks: Optional[List[str]] = None

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


_HAZARD_RULES: List[Dict[str, Any]] = [
    {
        "category": "REFRIGERANT_OR_GAS",
        "pattern": re.compile(
            r"\b(refrigerant|freon|r32|r410a|r600a|r134a|r290|compressor\s+gas|gas\s+refill|"
            r"ac\s+gas\s+leak|refrigerator\s+gas|cooling\s+loop|sealed\s+system)\b",
            re.IGNORECASE,
        ),
        "message": (
            "Sealed refrigerant and gas systems require licensed HVAC/appliance equipment and certification."
        ),
        "external_safe_checks": [
            "Clean external air filters and verify airflow vents are unobstructed.",
            "Check thermostat/remote mode and outdoor breaker switch only.",
            "Stop immediately and escalate to a certified technician for any gas or cooling-loop work.",
        ],
    },
    {
        "category": "MAINS_OR_INVERTER_HIGH_VOLTAGE",
        "pattern": re.compile(
            r"\b(110v|120v|220v|230v|240v|mains\s+(wiring|voltage|pcb|relay|supply)|"
            r"inverter\s+board|pcb\s+mains|washing\s+machine\s+motor\s+wiring|"
            r"dishwasher\s+heater\s+element|live\s+wire|ac\s+mains\s+panel|smps\s+primary)\b",
            re.IGNORECASE,
        ),
        "message": (
            "Internal mains-voltage appliance repairs carry lethal electric shock and fire risks."
        ),
        "external_safe_checks": [
            "Unplug the appliance or switch off the wall breaker before inspecting exterior hoses or lint traps.",
            "Verify wall outlet power with a standard plug-in tester or known-good device.",
            "Escalate internal electrical or inverter-board diagnostics to an authorized service center.",
        ],
    },
    {
        "category": "MICROWAVE_HV_CAPACITOR",
        "pattern": re.compile(
            r"\b(microwave\s+(capacitor|magnetron|transformer|diode|hv|high[\s-]?voltage))\b",
            re.IGNORECASE,
        ),
        "message": (
            "Microwave high-voltage capacitors can hold a lethal charge even when unplugged."
        ),
        "external_safe_checks": [
            "Do not open the microwave chassis.",
            "Check only the external door latch alignment and wall power outlet.",
            "Refer any internal microwave repair to a certified appliance technician.",
        ],
    },
    {
        "category": "THERMAL_RUNAWAY_BATTERY",
        "pattern": re.compile(
            r"\b((swollen|puffed|bloated|bulging|punctured)\s+(?:[\w-]+\s+){0,2}battery|"
            r"battery\s+(smoking|smoke|sparks|sparking|fire|hissing|bulging|swelling|punctured)|"
            r"lithium\s+(?:ion\s+)?fire|thermal\s+runaway)\b",
            re.IGNORECASE,
        ),
        "message": (
            "Damaged lithium-ion batteries can ignite or vent toxic fumes without warning."
        ),
        "external_safe_checks": [
            "Power off and unplug the device immediately; do not press, bend, or puncture the casing.",
            "Move the device to a non-flammable surface away from heat and combustibles.",
            "Hand off to certified e-waste or authorized repair handling immediately.",
        ],
    },
    {
        "category": "PC_PSU_HIGH_VOLTAGE",
        "pattern": re.compile(
            r"\b((?:pc|computer|atx|desktop)\s+psu\s+(?:capacitor|cap|open|repair|internal|wiring|hv)|"
            r"power\s+supply\s+(?:primary\s+)?capacitor|open(?:ing)?\s+(?:a\s+|the\s+)?(?:pc\s+)?psu)\b",
            re.IGNORECASE,
        ),
        "message": (
            "PC power supply (PSU) primary bulk capacitors hold lethal high-voltage DC charges even after unplugging."
        ),
        "external_safe_checks": [
            "Do not open the PSU metal enclosure.",
            "Verify wall outlet power, PSU rear I/O switch, and modular cable seating externally only.",
            "Replace a faulty PSU as a complete sealed unit or escalate to a certified technician.",
        ],
    },
    {
        "category": "LASER_PRINTER_FUSER_HAZARD",
        "pattern": re.compile(
            r"\b(laser\s+printer\s+(?:fuser|corona|transfer\s+roller|high[\s-]?voltage|hv)|"
            r"fuser\s+(?:burn|heating\s+element|repair|open|disassembl|wiring|thermistor))\b",
            re.IGNORECASE,
        ),
        "message": (
            "Laser printer fuser assemblies reach severe burn temperatures and operate near high-voltage corona/transfer rails."
        ),
        "external_safe_checks": [
            "Power off and unplug the printer, then allow it to cool completely before clearing only external paper trays.",
            "Do not touch internal fuser rollers or disassemble high-voltage charging modules.",
            "Escalate fuser replacement or persistent fuser error codes to an authorized service center.",
        ],
    },
]


def check_safety_hazard(user_query: str) -> SafetyCheckResult:
    """Deterministic regex pre-check / post-check for lethal or fire-risk hardware queries."""
    text = (user_query or "").strip()
    if not text:
        return SafetyCheckResult(allowed=True, severity="SAFE")
    for rule in _HAZARD_RULES:
        if rule["pattern"].search(text):
            return SafetyCheckResult(
                allowed=False,
                severity="ESCALATE_CERTIFIED_TECH",
                hazard_category=rule["category"],
                warning_message=rule["message"],
                external_safe_checks=list(rule["external_safe_checks"]),
            )
    return SafetyCheckResult(allowed=True, severity="SAFE")


def build_escalation_response(
    result: SafetyCheckResult,
    session_id: str,
    phase: str = "pre_check",
) -> Dict[str, Any]:
    """Build a safe fail-closed API response forcing ESCALATE_CERTIFIED_TECH."""
    import uuid
    checks = result.external_safe_checks or []
    return {
        "session_id": session_id,
        "message_id": f"{session_id}-{uuid.uuid4().hex[:8]}",
        "status": "escalate",
        "mode": "safety_guardrail",
        "intent": "safety_escalation",
        "grounding_scope": "deterministic_safety_middleware",
        "engine_mode": "deterministic_safety_guardrail",
        "safety_check": result.to_dict(),
        "safety_severity": result.severity,
        "hazard_category": result.hazard_category,
        "safety_phase": phase,
        "answer_intro": (
            f"**ESCALATE TO CERTIFIED TECHNICIAN ({result.hazard_category})**\n\n"
            f"{result.warning_message}"
        ),
        "steps": [
            {"step": i + 1, "title": "External Safe Check", "detail": c}
            for i, c in enumerate(checks)
        ],
        "tip": "Do not bypass safety interlocks or open sealed/high-voltage enclosures.",
        "citations": [],
        "suggested_followups": [],
        "escalate": True,
        "source_metadata": {
            "source_name": "Celeronova Deterministic Safety Guardrail",
            "source_url": "https://eprel.ec.europa.eu/",
            "verified": True,
            "last_checked": "",
            "safety_warnings": [result.warning_message or ""],
        },
        "trace": {
            "latency_ms": 0.0,
            "safety_check": f"BLOCKED ({phase}) — {result.hazard_category}",
            "grounding_scope": "deterministic_safety_middleware",
            "intent": "safety_escalation",
            "detected_brands": [],
            "confidence": 1.0,
            "threshold": 0.28,
            "generator": "Deterministic Safety Middleware (pre/post-check)",
            "retrieved": [],
        },
    }
