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
        self.assertTrue(any("Flagship Android smartphone." in f for f in utut["verified_facts"]))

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

    def test_honkai_on_s25_ultra_separates_app_and_hardware(self):
        import app as app_mod

        q = "Honkai star rail game is lagging on Samsung s25 ultra"
        p = parse_device_query(q)
        self.assertEqual(p.app_or_game, "Honkai: Star Rail")
        self.assertEqual(p.brand, "Samsung")
        self.assertEqual(p.exact_model, "Samsung Galaxy S25 Ultra")
        self.assertIn("lag", p.symptom.lower())
        self.assertFalse(p.is_followup)

        fake_wm = MagicMock()
        fake_wm.lookup.return_value = spec_adapters.VerifiedRecord(
            source_name="Wikipedia + Wikidata",
            source_url="https://en.wikipedia.org/wiki/Samsung_Galaxy_S25",
            license="CC BY-SA 4.0",
            verified=True,
            image_url="https://upload.wikimedia.org/s25.jpg",
            data={"title": "Samsung Galaxy S25 Ultra", "summary": "Samsung Galaxy S25 Ultra is a flagship Android smartphone released in 2025.", "specs": {"os": "Android 15"}},
        )
        intel = device_resolver.resolve_device_intel(p.exact_model, brand=p.brand, category=p.device_category, parsed=p, adapters=[fake_wm])
        # Never pass app_or_game to WikimediaAdapter
        called_query = fake_wm.lookup.call_args.args[0]
        self.assertEqual(called_query, "Samsung Galaxy S25 Ultra")
        self.assertNotIn("honkai", called_query.lower())
        self.assertTrue(intel["is_software_symptom"])
        self.assertIsNone(intel["internal_notice"])
        self.assertNotIn("Search External Teardowns", [l["label"] for l in intel["external_links"]])

        with patch.object(app_mod, "resolve_device_intel", return_value=intel):
            resp = app_mod.chat(app_mod.ChatRequest(query=q, audience="user"))
        self.assertEqual(resp["device_name"], "Samsung Galaxy S25 Ultra")
        self.assertEqual(resp["display_device_name"], "Samsung Galaxy S25 Ultra")
        self.assertNotIn("Samsung Galaxy (Samsung Galaxy)", resp.get("answer_intro", ""))
        self.assertTrue(resp.get("is_software_symptom"))
        self.assertEqual(resp.get("app_or_game"), "Honkai: Star Rail")
        # Follow-up must NOT call resolve_device_intel and must keep Samsung Galaxy S25 Ultra context
        with patch.object(app_mod, "resolve_device_intel") as mock_resolve:
            fu = app_mod.chat(app_mod.ChatRequest(query="Didn't work — next step", session_id=resp["session_id"], audience="user"))
            mock_resolve.assert_not_called()
        self.assertTrue(fu.get("is_followup"))
        self.assertIsNone(fu.get("device_intel"))
        self.assertEqual(fu.get("device_name"), "Samsung Galaxy S25 Ultra")
        self.assertNotIn("next step", (fu.get("device_name") or "").lower())

    def test_strict_hardware_only_wikimedia_filter_and_sentence_truncation(self):
        self.assertFalse(spec_adapters._is_relevant_wiki_hit("The Next Step (TV series)", "Canadian teen drama mockumentary", "The Next Step is a television series about dancers.", "", "next step"))
        self.assertFalse(spec_adapters._is_relevant_wiki_hit("Honkai: Star Rail", "2023 video game", "Honkai: Star Rail is a gacha role-playing video game.", "Honkai", "Honkai star rail"))
        self.assertFalse(spec_adapters._is_relevant_wiki_hit("Galaxy City", "Municipality", "A city near a river.", "Galaxy", "Galaxy"))
        self.assertFalse(spec_adapters._is_relevant_wiki_hit("Ultra Band", "American rock band", "A rock band featuring alternative vocals.", "Ultra", "Ultra"))
        self.assertTrue(spec_adapters._is_relevant_wiki_hit("Samsung Galaxy S25", "Android smartphone", "The Samsung Galaxy S25 is a line of Android smartphones by Samsung.", "Samsung", "Samsung Galaxy S25 Ultra"))

        long_txt = "The Samsung Galaxy S25 Ultra is a flagship Android smartphone released in 2025. It features a titanium frame and an updated camera system featuring alternative viewing angles across multiple lenses."
        trunc = spec_adapters.truncate_sentence(long_txt, max_len=110)
        self.assertTrue(trunc.endswith("."))
        self.assertNotIn("featuring alternative v", trunc)

    def test_s26_ultra_nubia_z70_and_missing_device_guard(self):
        import app as app_mod

        with patch.object(app_mod, "resolve_device_intel", return_value=None):
            r_s26 = app_mod.chat(app_mod.ChatRequest(query="My honkai star rail is lagging in my Samsung s26 ultra", audience="user"))
            self.assertNotEqual(r_s26.get("mode"), "missing_device")
            self.assertNotEqual(r_s26.get("status"), "clarify")
            self.assertNotIn("which device or brand", (r_s26.get("answer_intro") or "").lower())
            self.assertEqual(r_s26.get("device_name"), "Samsung Galaxy S26 Ultra")
            self.assertEqual(r_s26.get("app_or_game"), "Honkai: Star Rail")
            self.assertGreaterEqual(len(r_s26.get("steps") or []), 3)

            r_zte = app_mod.chat(app_mod.ChatRequest(query="ZTE Nubia Z70 Ultra overheating", audience="user"))
            self.assertNotEqual(r_zte.get("mode"), "missing_device")
            self.assertNotEqual(r_zte.get("status"), "clarify")
            self.assertNotIn("which device or brand", (r_zte.get("answer_intro") or "").lower())
            self.assertEqual(r_zte.get("device_name"), "ZTE Nubia Z70 Ultra")
            self.assertGreaterEqual(len(r_zte.get("steps") or []), 3)

            r_neg = app_mod.chat(app_mod.ChatRequest(query="it is lagging", audience="user"))
            self.assertEqual(r_neg.get("mode"), "missing_device")
            self.assertEqual(r_neg.get("status"), "clarify")
            self.assertIn("which device or brand", (r_neg.get("answer_intro") or "").lower())

    def test_cross_platform_gaming_and_oem_links(self):
        import app as app_mod

        # 1. Windows laptop (ASUS TUF)
        p_tuf = parse_device_query("Honkai Star Rail is lagging on my ASUS TUF laptop")
        self.assertEqual(p_tuf.device_category, "laptop")
        self.assertIn("Windows", p_tuf.os_or_platform)
        ut_tuf = build_universal_tutorial(p_tuf.to_dict(), {"specs": {}, "guides": [], "has_verified_internal_guide": False})
        txt_tuf = " ".join(s["title"] + " " + s["detail"] for s in ut_tuf["steps"]).lower()
        self.assertIn("dgpu", txt_tuf)
        self.assertIn("gpu driver", txt_tuf)
        self.assertNotIn("game booster", txt_tuf)

        # 2. iPad Air (iPadOS) — must NOT hit GT.1 or Microsoft Learn
        p_ipad = parse_device_query("Honkai Star Rail is lagging on my iPad Air")
        self.assertEqual(p_ipad.device_category, "tablet")
        self.assertEqual(p_ipad.os_or_platform, "iPadOS")
        ipad_links = spec_adapters.build_oem_deep_links(brand=p_ipad.brand, query=p_ipad.exact_model, category=p_ipad.device_category, is_pure_software=True, os_or_platform=p_ipad.os_or_platform)
        self.assertTrue(any("support.apple.com" in l["url"] for l in ipad_links))
        self.assertFalse(any("microsoft.com" in l["url"] for l in ipad_links))
        with patch.object(app_mod, "resolve_device_intel", return_value=None):
            r_ipad = app_mod.chat(app_mod.ChatRequest(query="Honkai Star Rail is lagging on my iPad Air", audience="user"))
        self.assertEqual(r_ipad.get("mode"), "universal_tailored")
        txt_ipad = " ".join(s["title"] + " " + s["detail"] for s in r_ipad["steps"]).lower()
        self.assertIn("low power mode", txt_ipad)
        self.assertNotIn("windows", txt_ipad)
        self.assertNotIn("game booster", txt_ipad)
        self.assertNotIn("gt.1", (r_ipad.get("answer_intro") or "").lower())

        # 3. Generic Windows 11 PC — category="pc", os="Windows 11"
        p_pc = parse_device_query("Honkai Star Rail is lagging on my Windows 11 PC")
        self.assertEqual(p_pc.device_category, "pc")
        self.assertEqual(p_pc.os_or_platform, "Windows 11")
        pc_links = spec_adapters.build_oem_deep_links(brand=p_pc.brand, query=p_pc.exact_model, category=p_pc.device_category, is_pure_software=True, os_or_platform=p_pc.os_or_platform)
        self.assertTrue(any("learn.microsoft.com" in l["url"] for l in pc_links))
        ut_pc = build_universal_tutorial(p_pc.to_dict(), {"specs": {}, "guides": [], "has_verified_internal_guide": False})
        txt_pc = " ".join(s["title"] + " " + s["detail"] for s in ut_pc["steps"]).lower()
        self.assertIn("dgpu", txt_pc)
        self.assertIn("render scale", txt_pc)
        self.assertNotIn("game booster", txt_pc)

        # 4. macOS check
        p_mac = parse_device_query("Honkai Star Rail is lagging on my MacBook Pro")
        self.assertEqual(p_mac.os_or_platform, "macOS")
        ut_mac = build_universal_tutorial(p_mac.to_dict(), {"specs": {}, "guides": [], "has_verified_internal_guide": False})
        txt_mac = " ".join(s["title"] + " " + s["detail"] for s in ut_mac["steps"]).lower()
        self.assertIn("activity monitor", txt_mac)
        self.assertNotIn("game booster", txt_mac)


if __name__ == "__main__":
    unittest.main()
