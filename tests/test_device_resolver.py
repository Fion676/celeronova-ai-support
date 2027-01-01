"""Unit tests for v8.5 commercial-safe $0 resolver, merging, User-Agent, and TTL cache."""

from __future__ import annotations

import os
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


class TestCommercialSafeResolver(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self._old_db = ttl_cache.CACHE_DB_PATH
        ttl_cache.CACHE_DB_PATH = Path(self._tmp.name) / "cache.db"
        ttl_cache._MEM.clear()

    def tearDown(self):
        ttl_cache.CACHE_DB_PATH = self._old_db
        ttl_cache._MEM.clear()
        self._tmp.cleanup()

    def test_no_paid_or_nc_adapters_exist(self):
        for sym in ("IFixitAdapter", "TechSpecsAdapter", "MobileAPIAdapter", "is_commercial_mode"):
            self.assertFalse(hasattr(spec_adapters, sym), f"{sym} should be removed")

    def test_wikimedia_user_agent_has_reachable_contact(self):
        self.assertIn("CeleronovaAISupport/1.0", spec_adapters.USER_AGENT)
        self.assertIn("https://github.com/Fion676", spec_adapters.USER_AGENT)

    def test_repair_wiki_cc_by_3_and_extracts(self):
        def fake_rw(url, **kw):
            if "list=search" in url:
                return {"query": {"search": [{"title": "Samsung Galaxy S24", "snippet": "<b>Display</b> flex"}]}}
            return {"query": {"pages": {"1": {"extract": "Check battery B2B before pulling CtC flex."}}}}

        with patch.object(spec_adapters, "_http_get_json", side_effect=fake_rw):
            rec = spec_adapters.RepairWikiAdapter().lookup("Samsung Galaxy S24")
        self.assertIsNotNone(rec)
        self.assertEqual(rec.license, "CC BY 3.0")
        self.assertEqual(rec.source_name, "Repair.wiki")
        self.assertIn("Repair.wiki & contributors", rec.attribution_required)
        self.assertIn("battery B2B", rec.data["summary"])

    def test_resolver_merges_repair_wiki_and_wikimedia_image(self):
        rw_rec = spec_adapters.VerifiedRecord(
            source_name="Repair.wiki",
            source_url="https://repair.wiki/w/Samsung_Galaxy_S24",
            license="CC BY 3.0",
            verified=True,
            image_url=None,
            external_links=[{"label": "Read on Repair.wiki", "url": "https://repair.wiki/w/Samsung_Galaxy_S24"}],
            data={"title": "Samsung Galaxy S24", "summary": "Display flex fault notes."},
        )
        wm_rec = spec_adapters.VerifiedRecord(
            source_name="Wikipedia + Wikidata",
            source_url="https://en.wikipedia.org/wiki/Samsung_Galaxy_S24",
            license="CC BY-SA 4.0",
            verified=True,
            image_url="https://upload.wikimedia.org/s24.jpg",
            external_links=[{"label": "Wikipedia Overview", "url": "https://en.wikipedia.org/wiki/Samsung_Galaxy_S24"}],
            data={"title": "Samsung Galaxy S24", "summary": "Flagship phone."},
        )
        a1 = MagicMock()
        a1.lookup.return_value = rw_rec
        a2 = MagicMock()
        a2.lookup.return_value = wm_rec

        intel = device_resolver.resolve_device_intel("Galaxy S24", brand="Samsung", category="phone", adapters=[a1, a2])
        self.assertEqual(a1.lookup.call_count, 1)
        self.assertEqual(a2.lookup.call_count, 1)
        self.assertEqual(intel["image_url"], "https://upload.wikimedia.org/s24.jpg")
        self.assertTrue(intel["has_verified_internal_guide"])
        self.assertIsNone(intel["internal_notice"])
        self.assertEqual(len(intel["guides"]), 1)
        self.assertEqual(len(intel["sources"]), 2)
        ext_urls = [l["url"] for l in intel["external_links"]]
        self.assertTrue(any("ifixit.com/Search?query=" in u for u in ext_urls))
        self.assertTrue(any("samsung.com/in/support/self-repair/" in u for u in ext_urls))

    def test_missing_internal_guide_emits_exact_notice(self):
        intel = device_resolver.resolve_device_intel("Galaxy S25 Ultra", brand="Samsung", category="phone", adapters=[])
        self.assertFalse(intel["has_verified_internal_guide"])
        self.assertEqual(
            intel["internal_notice"],
            "No verified internal schematic on file — open the official OEM manual or external teardown search below.",
        )
        labels = [l["label"] for l in intel["external_links"]]
        self.assertIn("Search External Teardowns", labels)

    def test_eprel_skips_silently_without_key(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertIsNone(spec_adapters.EPRELAdapter().lookup("LG Washer", category="washer"))

    def test_join_brand_query_deduplicates(self):
        self.assertEqual(spec_adapters.join_brand_query("Samsung", "Samsung Galaxy S25 Ultra"), "Samsung Galaxy S25 Ultra")
        self.assertEqual(spec_adapters.join_brand_query("Samsung", "Galaxy S25 Ultra"), "Samsung Galaxy S25 Ultra")
        self.assertEqual(spec_adapters.join_brand_query("Apple", "iPhone 16 Pro"), "Apple iPhone 16 Pro")

    def test_resolver_cache_hit_skips_adapters(self):
        adapter = MagicMock()
        adapter.lookup.return_value = None
        device_resolver.resolve_device_intel("ASUS TUF A15", adapters=[adapter])
        device_resolver.resolve_device_intel("asus   tuf a15", adapters=[adapter])
        self.assertEqual(adapter.lookup.call_count, 1)


if __name__ == "__main__":
    unittest.main()
