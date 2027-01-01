"""Tests for v8.6 universal open-world parser, parallel resolver, relevance guard, tutorials & safety rules."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import device_resolver
import spec_adapters
import ttl_cache
from device_parser import clean_device_label, parse_device_query
from safety_guardrails import check_safety_hazard
from universal_tutorial import build_universal_tutorial


class TestUniversalOpenWorld(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self._old_db = ttl_cache.CACHE_DB_PATH
        ttl_cache.CACHE_DB_PATH = Path(self._tmp.name) / "cache.json"
        ttl_cache._MEM.clear()

    def tearDown(self):
        ttl_cache.CACHE_DB_PATH = self._old_db
        ttl_cache._MEM.clear()
        self._tmp.cleanup()

    def test_diverse_global_queries_parse_cleanly(self):
        p1 = parse_device_query("ZTE Axon 40 Ultra wifi issue")
        self.assertEqual(p1.brand, "ZTE")
        self.assertEqual(p1.exact_model, "ZTE Axon 40 Ultra")
        self.assertEqual(p1.device_category, "phone")
        self.assertIn("Wi-Fi", p1.symptom)

        p2 = parse_device_query("Redmi not 9 pro max wifi issue")
        self.assertEqual(p2.brand, "Redmi")
        self.assertEqual(p2.exact_model, "Redmi Note 9 Pro Max")
        self.assertIn("Redmi Note 9", p2.model_family)
        self.assertEqual(p2.device_category, "phone")

        p3 = parse_device_query("TP-Link Archer AX55 red internet light")
        self.assertEqual(p3.brand, "TP-Link")
        self.assertEqual(p3.exact_model, "TP-Link Archer AX55")
        self.assertEqual(p3.device_category, "router")

        p4 = parse_device_query("Canon PIXMA G3000 error 5B00")
        self.assertEqual(p4.brand, "Canon")
        self.assertEqual(p4.exact_model, "Canon PIXMA G3000")
        self.assertEqual(p4.device_category, "printer")
        self.assertEqual(p4.error_code, "5B00")

    def test_no_brand_brand_or_bucket_duplication(self):
        self.assertEqual(clean_device_label("Samsung (Samsung)"), "Samsung")
        self.assertEqual(clean_device_label("Samsung Samsung Galaxy S25"), "Samsung Galaxy S25")
        self.assertEqual(clean_device_label("Xiaomi / Redmi / POCO"), "")

    def test_pure_software_error_skips_teardown_and_notice(self):
        for q in ("VAN 9001 error", "DirectX 0x887A0005 crash", "Windows Update 0x80070002"):
            p = parse_device_query(q)
            self.assertTrue(p.is_pure_software, q)
            intel = device_resolver.resolve_device_intel(q, parsed=p)
            self.assertTrue(intel["is_pure_software"])
            self.assertIsNone(intel["internal_notice"])
            labels = [l["label"] for l in intel["external_links"]]
            self.assertNotIn("Search External Teardowns", labels)

    def test_wikimedia_relevance_guard_rejects_unrelated_hits(self):
        self.assertFalse(spec_adapters._is_relevant_wiki_hit("Axon (TV series)", "Television series", "A drama show.", "ZTE", "ZTE Axon 40 Ultra"))
        self.assertFalse(spec_adapters._is_relevant_wiki_hit("Redmi (disambiguation)", "Disambiguation page", "May refer to", "Redmi", "Redmi Note 9 Pro"))
        self.assertTrue(spec_adapters._is_relevant_wiki_hit("ZTE Axon 40 Ultra", "2022 Android smartphone", "The ZTE Axon 40 Ultra is a flagship Android smartphone.", "ZTE", "ZTE Axon 40 Ultra"))

    def test_parallel_merge_wikimedia_and_repairwiki(self):
        rw = spec_adapters.VerifiedRecord(
            source_name="Repair.wiki",
            source_url="https://repair.wiki/w/ZTE_Axon",
            license="CC BY 3.0",
            verified=True,
            data={"title": "ZTE Axon", "summary": "Wi-Fi IC reflow notes."},
        )
        wm = spec_adapters.VerifiedRecord(
            source_name="Wikipedia + Wikidata",
            source_url="https://en.wikipedia.org/wiki/ZTE_Axon_40_Ultra",
            license="CC BY-SA 4.0",
            verified=True,
            image_url="https://upload.wikimedia.org/zte.jpg",
            data={"title": "ZTE Axon 40 Ultra", "summary": "Flagship Android smartphone.", "specs": {"os": "Android 12", "release_year": "2022"}},
        )
        a1 = MagicMock()
        a1.lookup.return_value = rw
        a2 = MagicMock()
        a2.lookup.return_value = wm
        p = parse_device_query("ZTE Axon 40 Ultra wifi issue")
        intel = device_resolver.resolve_device_intel(p.exact_model, brand=p.brand, category=p.device_category, parsed=p, adapters=[a1, a2])
        self.assertEqual(intel["image_url"], "https://upload.wikimedia.org/zte.jpg")
        self.assertEqual(intel["specs"]["os"], "Android 12")
        self.assertTrue(intel["has_verified_internal_guide"])
        self.assertEqual(len(intel["sources"]), 2)
        self.assertEqual(len(intel["guides"]), 1)

        utut = build_universal_tutorial(p.to_dict(), intel)
        self.assertIsNotNone(utut)
        self.assertIn("ZTE Axon 40 Ultra", utut["title"])
        self.assertTrue(any("Android 12" in f for f in utut["verified_facts"]))

    def test_canon_5b00_and_router_tailored_tutorials(self):
        p_pr = parse_device_query("Canon PIXMA G3000 error 5B00")
        ut_pr = build_universal_tutorial(p_pr.to_dict(), {"specs": {}, "guides": [], "has_verified_internal_guide": False})
        self.assertIn("waste ink absorber", " ".join(s["detail"] for s in ut_pr["steps"]).lower())

        p_rt = parse_device_query("TP-Link Archer AX55 red internet light")
        ut_rt = build_universal_tutorial(p_rt.to_dict(), {"specs": {}, "guides": [], "has_verified_internal_guide": False})
        self.assertIn("wan", " ".join(s["title"] for s in ut_rt["steps"]).lower())

    def test_extended_safety_guardrails(self):
        for q, cat in (
            ("AC gas refill R32", "REFRIGERANT_OR_GAS"),
            ("PC PSU capacitor discharge", "PC_PSU_HIGH_VOLTAGE"),
            ("laser printer fuser burn repair", "LASER_PRINTER_FUSER_HAZARD"),
            ("swollen phone battery", "THERMAL_RUNAWAY_BATTERY"),
        ):
            res = check_safety_hazard(q)
            self.assertFalse(res.allowed, q)
            self.assertEqual(res.severity, "ESCALATE_CERTIFIED_TECH")
            self.assertEqual(res.hazard_category, cat)


if __name__ == "__main__":
    unittest.main()
