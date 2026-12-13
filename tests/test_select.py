import contextlib
import importlib.util
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check  # noqa: E402
# `select` is also a stdlib module, so the script is loaded by path and stays off sys.path.

spec = importlib.util.spec_from_file_location(
    "citations_select", ROOT / "skills" / "business-citations" / "scripts" / "select.py")
citations = importlib.util.module_from_spec(spec)
spec.loader.exec_module(citations)


def entry(name, scope="national", country="PL", industries=("general",),
          business_types=("local-service",), geo_value="medium", human_steps=(),
          last_verified="2026-01-01"):
    return {
        "name": name, "url": f"https://{name}.example/", "add_url": f"https://{name}.example/add",
        "country": country, "scope": scope, "industries": list(industries),
        "business_types": list(business_types), "geo_value": geo_value, "method": "form",
        "human_steps": list(human_steps), "free": True, "notes": "Test entry.",
        "last_verified": last_verified,
    }


class SelectTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.data = Path(temp.name)
        (self.data / "citations").mkdir()
        self.write("global", [
            entry("world", scope="global", country="global", business_types=("saas",)),
            entry("world-beauty", scope="industry", country="global", industries=("beauty",)),
        ])
        self.write("pl", [
            entry("nation"),
            entry("nation-legal", industries=("legal",)),
            entry("nation-shop", business_types=("ecommerce",)),
            entry("krakow-local", scope="local:krakow"),
            entry("gdansk-local", scope="local:gdansk"),
            entry("beauty", scope="industry", industries=("beauty",)),
            entry("auto", scope="industry", industries=("automotive",)),
        ])

    def write(self, name, entries):
        path = self.data / "citations" / f"{name}.json"
        path.write_text(json.dumps(entries), encoding="utf-8")

    def run_cli(self, *extra):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = citations.main(["--data", str(self.data), "--country", "pl", *extra])
        self.assertEqual(code, 0)
        return json.loads(output.getvalue())

    def names(self, result):
        return [item["name"] for item in result]

    def test_city_variants_match(self):
        for city in ("Kraków", "krakow", "KRAKOW", "  KRAKÓW "):
            with self.subTest(city=city):
                local = [i for i in self.run_cli("--city", city) if i["layer"] == "local"]
                self.assertEqual(self.names(local), ["krakow-local"])

    def test_slug_matches_repository_checker(self):
        cities = json.loads((ROOT / "data" / "cities-pl.json").read_text(encoding="utf-8"))
        for city in cities:
            self.assertEqual(citations.slug_city(city["name"]), check.slug_city(city["name"]))

    def test_global_layer_always_present(self):
        for extra in ((), ("--industry", "legal", "--type", "ecommerce"), ("--limit", "1")):
            with self.subTest(extra=extra):
                layers = {i["name"]: i["layer"] for i in self.run_cli(*extra)}
                self.assertEqual(layers["world"], "global")

    def test_industry_filter(self):
        result = self.run_cli("--industry", "beauty")
        self.assertEqual(sorted(self.names(result)),
                         ["beauty", "nation", "nation-shop", "world", "world-beauty"])
        self.assertTrue(all(item["reason"] for item in result))

    def test_type_filter(self):
        names = self.names(self.run_cli("--type", "local-service"))
        self.assertIn("nation", names)
        self.assertNotIn("nation-shop", names)

    def test_sort_order(self):
        self.write("pl", [
            entry("low", geo_value="low"),
            entry("high-unverified", geo_value="high", last_verified=None),
            entry("high-two-steps", geo_value="high", human_steps=("captcha", "sms")),
            entry("high-easy", geo_value="high"),
            entry("medium", geo_value="medium"),
        ])
        self.write("global", [])
        self.assertEqual(self.names(self.run_cli()),
                         ["high-easy", "high-unverified", "high-two-steps", "medium", "low"])

    def test_other_city_excluded(self):
        self.assertNotIn("gdansk-local", self.names(self.run_cli("--city", "Kraków")))
        self.assertNotIn("krakow-local", self.names(self.run_cli()))

    def test_limit_keeps_the_best(self):
        self.assertEqual(len(self.run_cli("--limit", "3")), 3)

    def test_country_without_a_file_gives_the_global_layer(self):
        output, errors = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(errors):
            citations.main(["--data", str(self.data), "--country", "de"])
        self.assertEqual(self.names(json.loads(output.getvalue())), ["world"])
        self.assertIn("de", errors.getvalue())

    def test_repository_data_is_found_without_a_flag(self):
        self.assertEqual(citations.find_data(None), ROOT / "data")


if __name__ == "__main__":
    unittest.main()
