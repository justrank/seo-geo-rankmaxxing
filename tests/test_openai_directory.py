import io
import json
import re
import sys
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import build_openai_directory as builder  # noqa: E402
from test_claude_directory import FORBIDDEN, IMAGES  # noqa: E402

OUT = ROOT / builder.OUT


def files():
    return {path.relative_to(OUT).as_posix(): path for path in OUT.rglob("*") if not path.is_dir()}


def load(name):
    return json.loads((OUT / name).read_text(encoding="utf-8"))


class OpenAIDirectory(unittest.TestCase):
    def test_is_up_to_date(self):
        built = builder.build()
        committed = {name: path.read_bytes() for name, path in files().items()}
        stale = sorted(name for name in set(built) | set(committed) if built.get(name) != committed.get(name))
        self.assertEqual(stale, [], "run python3 tools/build_openai_directory.py")

    def test_zip_has_the_manifest_at_its_root(self):
        buffer = io.BytesIO()
        builder.write_zip(builder.build(), buffer)
        names = zipfile.ZipFile(buffer).namelist()
        self.assertIn(".codex-plugin/plugin.json", names)
        self.assertIn(".mcp.json", names)
        self.assertIn("skills/rankmaxxing/SKILL.md", names)

    def test_no_scripts_and_no_hooks(self):
        for name, path in files().items():
            with self.subTest(name):
                self.assertIn(path.suffix, {".md", ".json", ".png"})
                self.assertNotIn("hooks", name)
                if path.suffix not in IMAGES:
                    content = path.read_text(encoding="utf-8")
                    for label, pattern in FORBIDDEN.items():
                        self.assertIsNone(re.search(pattern, content), label)

    def test_no_skill_asks_for_login_data(self):
        for name, path in files().items():
            if path.suffix != ".md" or not name.startswith("skills/"):
                continue
            content = path.read_text(encoding="utf-8")
            with self.subTest(name):
                self.assertNotRegex(content, r"YOUR_(API_KEY|ACCESS_TOKEN)|Authorization: Bearer|apikey=|[?&]key=")
                if "seo-geo-monitor" in name:
                    self.assertNotRegex(content, r"(?i)access token|api key|oauth client|\bcredentials\b")

    def test_listing_fits_the_directory_limits(self):
        manifest = load(".codex-plugin/plugin.json")
        interface = manifest["interface"]
        self.assertEqual(manifest["name"], "seo-geo-rankmaxxing")
        self.assertEqual(interface["displayName"], "SEO GEO Rankmaxxing")
        self.assertEqual(interface["category"], "Business & Operations")
        self.assertIn("Personal data:", interface["longDescription"])
        for key, limit in (("displayName", 30), ("shortDescription", 30), ("longDescription", 4000)):
            self.assertLessEqual(len(interface[key]), limit, key)
        for key in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
            self.assertTrue(interface[key].startswith("https://"), key)
        self.assertLessEqual(len(interface["defaultPrompt"]), 3)
        for key in ("composerIcon", "logo"):
            self.assertIn(interface[key].removeprefix("./"), files())
        cases = manifest["extensions"]["com.openai"]["review"]["test_cases"]
        self.assertEqual((len(cases["positive"]), len(cases["negative"])), (5, 3))

    def test_mcp_server(self):
        servers = load(load(".codex-plugin/plugin.json")["mcpServers"])["mcpServers"]
        self.assertEqual(list(servers), ["justrank"])
        self.assertEqual(servers["justrank"]["url"], "https://justrank.it/api/mcp")


if __name__ == "__main__":
    unittest.main()
