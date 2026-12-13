import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFESTS = (
    ".claude-plugin/plugin.json",
    "plugin.json",
    ".antigravity-plugin/plugin.json",
    ".cursor-plugin/plugin.json",
    "gemini-extension.json",
)


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


class ManifestTest(unittest.TestCase):
    def test_manifests_agree(self):
        base = load(MANIFESTS[0])
        for name in MANIFESTS[1:]:
            data = load(name)
            for key in ("name", "version", "description"):
                self.assertEqual(data[key], base[key], f"{name}: {key}")

    def test_marketplaces_are_named_after_the_publisher(self):
        for name in (".claude-plugin/marketplace.json", ".cursor-plugin/marketplace.json"):
            data = load(name)
            self.assertEqual(data["name"], "justrank", name)
            self.assertEqual(data["plugins"][0]["name"], "rankmaxxing", name)

    def test_changelog_has_the_version(self):
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertIn(f"## {load(MANIFESTS[0])['version']}", changelog)

    def test_homepage_is_the_pack_page(self):
        page = "https://justrank.it/rankmaxxing"
        for name in MANIFESTS:
            self.assertEqual(load(name)["homepage"], page, name)
        self.assertEqual(load("plugin.json")["extensions"]["com.openai"]["interface"]["websiteURL"], page)

    def test_citation_file_has_the_version(self):
        citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        self.assertIn(f'version: "{load(MANIFESTS[0])["version"]}"', citation)

    def test_icons_exist_with_the_declared_size(self):
        interface = load("plugin.json")["extensions"]["com.openai"]["interface"]
        icons = {
            interface["composerIcon"]: 512,
            interface["logo"]: 1024,
            load(".antigravity-plugin/plugin.json")["logo"]: 512,
            load(".cursor-plugin/plugin.json")["logo"]: 512,
        }
        for path, size in icons.items():
            head = (ROOT / path).read_bytes()[:24]
            self.assertEqual(head[:8], b"\x89PNG\r\n\x1a\n", path)
            width, height = int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")
            self.assertEqual((width, height), (size, size), path)


if __name__ == "__main__":
    unittest.main()
