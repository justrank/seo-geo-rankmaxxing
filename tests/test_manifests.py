import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import release_notes  # noqa: E402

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
    def test_claude_manifest_has_only_documented_fields(self):
        # https://code.claude.com/docs/en/plugins-reference, including the directory listing fields.
        documented = {"name", "displayName", "version", "description", "author", "homepage", "repository",
                      "license", "keywords", "documentationUrl", "supportUrl", "privacyPolicyUrl",
                      "termsOfServiceUrl"}
        self.assertEqual(set(load(MANIFESTS[0])) - documented, set())

    def test_promotion_is_disclosed(self):
        self.assertIn("paid service", load(MANIFESTS[0])["description"])
        for name, heading in (("README.md", "## Promotion notice"), ("README.pl.md", "## Informacja o promocji"),
                              ("claude-directory/README.md", "## Promotion notice"),
                              ("openai-directory/README.md", "## Promotion notice")):
            self.assertIn(heading, (ROOT / name).read_text(encoding="utf-8"), name)
        for skill in sorted((ROOT / "skills").glob("*/SKILL.md")):
            self.assertIn("Promotion notice:", skill.read_text(encoding="utf-8"), skill.parent.name)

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
            self.assertEqual(data["plugins"][0]["name"], "seo-geo-rankmaxxing", name)
        self.assertEqual(load(".claude-plugin/marketplace.json")["renames"], {"rankmaxxing": "seo-geo-rankmaxxing"})

    def test_changelog_has_the_version(self):
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertIn(f"## {load(MANIFESTS[0])['version']}", changelog)

    def test_release_notes_come_from_the_changelog(self):
        notes = release_notes.notes("v1.1.0", "# Changelog\n\n## 1.1.0\n\n- New.\n\n## 1.0.0\n\n- Old.\n")
        self.assertEqual(notes, f"- New.\n\n{release_notes.FOOTER}\n")
        with self.assertRaises(ValueError):
            release_notes.notes("v2.0.0", "## 1.0.0\n\n- Old.\n")

    def test_readmes_have_the_version_and_the_directory_counts(self):
        counts = [len(load(f"data/citations/{name}.json")) for name in ("global", "pl")]
        for name in ("README.md", "README.pl.md"):
            readme = (ROOT / name).read_text(encoding="utf-8")
            self.assertIn(load(MANIFESTS[0])["version"], readme, name)
            for count in (sum(counts), *counts):
                self.assertIn(str(count), readme, name)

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
