import json
import sys
import unittest
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import build_release  # noqa: E402
import check  # noqa: E402

CITIES = {"krakow", "zielona-gora"}


def entry(**overrides):
    base = {
        "name": "Example Directory",
        "url": "https://example.com/",
        "add_url": "https://example.com/add",
        "country": "PL",
        "scope": "national",
        "industries": ["general"],
        "business_types": ["local-service"],
        "geo_value": "medium",
        "method": "form",
        "human_steps": ["email-confirm"],
        "free": True,
        "notes": "General business directory.",
        "last_verified": "2026-01-31",
    }
    base.update(overrides)
    return base


class ValidateEntryTest(unittest.TestCase):
    def test_valid_entry_passes(self):
        self.assertEqual(check.validate_entry(entry(), CITIES), [])
        self.assertEqual(check.validate_entry(entry(scope="local:krakow", last_verified=None), CITIES), [])

    def test_paid_entry_rejected(self):
        self.assertTrue(check.validate_entry(entry(free=False), CITIES))

    def test_unknown_city_rejected(self):
        self.assertTrue(check.validate_entry(entry(scope="local:atlantyda"), CITIES))

    def test_bad_values_rejected(self):
        bad = [
            {"industries": ["nonsense"]},
            {"industries": []},
            {"business_types": ["shop"]},
            {"geo_value": "huge"},
            {"method": "email"},
            {"human_steps": ["passport"]},
            {"notes": "x" * 201},
            {"last_verified": "31.01.2026"},
            {"last_verified": "2026-02-31"},
            {"url": "example.com"},
            {"country": "Poland"},
        ]
        for overrides in bad:
            with self.subTest(overrides=overrides):
                self.assertTrue(check.validate_entry(entry(**overrides), CITIES))

    def test_missing_and_extra_fields_rejected(self):
        missing = entry()
        del missing["notes"]
        self.assertTrue(check.validate_entry(missing, CITIES))
        self.assertTrue(check.validate_entry(entry(owner="x"), CITIES))


class SlugCityTest(unittest.TestCase):
    def test_slug_city(self):
        cases = {
            "Kraków": "krakow",
            "krakow": "krakow",
            "KRAKOW": "krakow",
            "Zielona Góra": "zielona-gora",
            "Łódź": "lodz",
        }
        for name, slug in cases.items():
            with self.subTest(name=name):
                self.assertEqual(check.slug_city(name), slug)


class DataFilesTest(unittest.TestCase):
    def test_all_data_files_valid(self):
        files = sorted((ROOT / "data" / "citations").glob("*.json"))
        self.assertTrue(files)
        self.assertEqual(check.check_data(ROOT), [])

    def test_city_slugs_match_names(self):
        cities = json.loads((ROOT / "data" / "cities-pl.json").read_text(encoding="utf-8"))
        for city in cities:
            self.assertEqual(city["slug"], check.slug_city(city["name"]))

    def test_release_bundle_shape(self):
        bundle = build_release.build(ROOT)
        self.assertEqual(list(bundle), ["version", "generated_at", "licence", "attribution", "metadata", "entries"])
        plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(bundle["version"], plugin["version"])
        self.assertEqual(bundle["licence"], "CC-BY-4.0")
        self.assertEqual(bundle["attribution"], "Business directories list by JustRank")
        self.assertEqual(bundle["metadata"], {
            "license": "CC BY 4.0",
            "attribution": "Business directories list by JustRank",
            "url": "https://justrank.it/rankmaxxing",
        })
        self.assertIsNotNone(datetime.fromisoformat(bundle["generated_at"]).tzinfo)
        files = (ROOT / "data" / "citations").glob("*.json")
        total = sum(len(json.loads(path.read_text(encoding="utf-8"))) for path in files)
        self.assertEqual(len(bundle["entries"]), total)


if __name__ == "__main__":
    unittest.main()
