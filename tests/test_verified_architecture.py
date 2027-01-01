"""Tests for deterministic safety guardrails, commercial-safe adapters, and 2-fixture contract."""

from __future__ import annotations

import os
import sys
import unittest
from collections import Counter
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from safety_guardrails import check_safety_hazard
from spec_adapters import EPRELAdapter, OEMLinkRegistryAdapter, fetch_verified_spec_or_fallback
from verified_fixtures import FIXTURE_CATEGORIES, MOCK_FIXTURES


class TestSafetyGuardrails(unittest.TestCase):
    def test_refrigerant_or_gas_escalates(self):
        for q in ("my AC gas leak needs R32 refill", "freon compressor gas low", "sealed system repair"):
            res = check_safety_hazard(q)
            self.assertFalse(res.allowed, q)
            self.assertEqual(res.severity, "ESCALATE_CERTIFIED_TECH")
            self.assertEqual(res.hazard_category, "REFRIGERANT_OR_GAS")
            self.assertTrue(res.external_safe_checks)

    def test_mains_or_inverter_escalates(self):
        for q in ("testing 230v inverter board", "dishwasher heater element wiring", "110v mains wiring short"):
            res = check_safety_hazard(q)
            self.assertFalse(res.allowed, q)
            self.assertEqual(res.severity, "ESCALATE_CERTIFIED_TECH")
            self.assertEqual(res.hazard_category, "MAINS_OR_INVERTER_HIGH_VOLTAGE")

    def test_microwave_hv_escalates(self):
        res = check_safety_hazard("how to discharge microwave capacitor")
        self.assertFalse(res.allowed)
        self.assertEqual(res.severity, "ESCALATE_CERTIFIED_TECH")
        self.assertEqual(res.hazard_category, "MICROWAVE_HV_CAPACITOR")

    def test_thermal_runaway_battery_escalates(self):
        for q in (
            "swollen battery on my laptop",
            "swollen phone battery",
            "puffed laptop battery",
            "bloated li-ion battery",
            "punctured battery smoking",
        ):
            res = check_safety_hazard(q)
            self.assertFalse(res.allowed, q)
            self.assertEqual(res.severity, "ESCALATE_CERTIFIED_TECH")
            self.assertEqual(res.hazard_category, "THERMAL_RUNAWAY_BATTERY")

    def test_safe_queries_pass(self):
        for q in ("laptop wifi disappears after sleep", "LG washer OE drain filter clean", "VALORANT VAN 9001"):
            res = check_safety_hazard(q)
            self.assertTrue(res.allowed, q)
            self.assertEqual(res.severity, "SAFE")


class TestSpecAdapters(unittest.TestCase):
    def test_fail_closed_oem_fallback_has_required_fields(self):
        with patch.dict(os.environ, {}, clear=True):
            rec = fetch_verified_spec_or_fallback("Samsung", "Unknown Future Phone X99", adapters=[]).to_dict()
        for key in ("source_name", "source_url", "license", "verified", "last_checked", "external_links"):
            self.assertIn(key, rec)
        self.assertFalse(rec["verified"])
        self.assertEqual(rec["license"], "Official OEM")
        self.assertEqual(rec["source_url"], "https://www.samsung.com/in/support/self-repair/")
        self.assertTrue(any(l["label"] == "Search External Teardowns" for l in rec["external_links"]))

    def test_unknown_brand_falls_back_to_eprel(self):
        with patch.dict(os.environ, {}, clear=True):
            rec = fetch_verified_spec_or_fallback("MysteryBrand", "Z-1000", adapters=[]).to_dict()
        self.assertFalse(rec["verified"])
        self.assertIn("MysteryBrand", rec["source_url"])
        self.assertIn("official+support+manual", rec["source_url"].replace("%20", "+"))

    def test_eprel_returns_none_without_api_key(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertIsNone(EPRELAdapter().lookup("LG Washer", category="washer"))

    def test_oem_registry_deep_link_only(self):
        rec = OEMLinkRegistryAdapter().lookup("Lenovo Legion 5", brand="Lenovo")
        self.assertIsNotNone(rec)
        self.assertFalse(rec.verified)
        self.assertEqual(rec.source_url, "https://psref.lenovo.com/")
        self.assertTrue(any(l["label"] == "Search External Teardowns" for l in rec.external_links))


class TestFixturesContract(unittest.TestCase):
    def test_exact_two_fixtures_per_category(self):
        counts = Counter(f.category for f in MOCK_FIXTURES)
        self.assertEqual(set(counts.keys()), set(FIXTURE_CATEGORIES))
        for cat in FIXTURE_CATEGORIES:
            self.assertEqual(counts[cat], 2, f"{cat} must have exactly 2 fixtures")
        for f in MOCK_FIXTURES:
            d = f.to_dict()
            for key in ("source_name", "source_url", "verified", "last_checked"):
                self.assertIn(key, d)


if __name__ == "__main__":
    unittest.main()
