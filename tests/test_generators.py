import json
import os
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "seo-geo-fix" / "scripts"
NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"


def run(script, *args, env=None):
    return subprocess.run(
        [sys.executable, str(SCRIPTS / script), *map(str, args)],
        capture_output=True, text=True, env=env,
    )


class Generators(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dir = Path(temp.name)

    def write(self, name, data):
        path = self.dir / name
        path.write_text(data if isinstance(data, str) else json.dumps(data), encoding="utf-8")
        return path

    def test_jsonld_localbusiness_has_required(self):
        data = {
            "name": "Example Bakery",
            "url": "https://example.com/",
            "telephone": "+48 600 000 000",
            "address": {"streetAddress": "Main 1", "addressLocality": "Gdansk", "addressCountry": "PL"},
            "sameAs": ["https://www.facebook.com/example"],
        }
        result = run("gen_jsonld.py", "--type", "LocalBusiness", "--input", self.write("b.json", data))
        self.assertEqual(result.returncode, 0, result.stderr)
        block = json.loads(result.stdout)
        self.assertEqual(block["@context"], "https://schema.org")
        self.assertEqual(block["@type"], "LocalBusiness")
        self.assertEqual(block["address"]["@type"], "PostalAddress")
        for key in ("name", "telephone", "url", "sameAs"):
            self.assertEqual(block[key], data[key])

    def test_jsonld_refuses_missing_required(self):
        result = run("gen_jsonld.py", "--type", "LocalBusiness", "--input",
                     self.write("b.json", {"name": "Example"}))
        self.assertEqual(result.returncode, 2)
        self.assertIn("telephone", result.stderr)

    def test_jsonld_every_type_and_script_wrapper(self):
        samples = {
            "Organization": {"name": "A", "url": "https://example.com/"},
            "WebSite": {"name": "A", "url": "https://example.com/"},
            "BreadcrumbList": {"items": [{"name": "Home", "url": "https://example.com/"}]},
            "Article": {"headline": "H", "author": "Jan", "datePublished": "2026-01-02"},
            "FAQPage": {"questions": [{"question": "Q?", "answer": "</script><b>"}]},
            "Product": {"name": "P", "offers": {"price": "10.00", "priceCurrency": "PLN"}},
        }
        for kind, data in samples.items():
            with self.subTest(kind):
                result = run("gen_jsonld.py", "--type", kind, "--input",
                             self.write(f"{kind}.json", data), "--script")
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertTrue(result.stdout.startswith('<script type="application/ld+json">'))
                body = result.stdout.split(">", 1)[1].rsplit("</script>", 1)[0]
                self.assertNotIn("<", body)
                self.assertEqual(json.loads(body)["@type"], kind)

    def test_sitemap_single_file(self):
        urls = self.write("urls.txt", "# comment\n/\n/about?a=1&b=2 2026-01-02\n/\n")
        result = run("gen_sitemap.py", urls, "--base", "https://example.com")
        self.assertEqual(result.returncode, 0, result.stderr)
        root = ET.fromstring(result.stdout.encode("utf-8"))
        self.assertEqual([e.text for e in root.iter(f"{NS}loc")],
                         ["https://example.com/", "https://example.com/about?a=1&b=2"])
        self.assertEqual([e.text for e in root.iter(f"{NS}lastmod")], ["2026-01-02"])

    def test_sitemap_rejects_other_host(self):
        urls = self.write("urls.txt", "https://other.example/\n")
        result = run("gen_sitemap.py", urls, "--base", "https://example.com")
        self.assertEqual(result.returncode, 2)

    def test_sitemap_splits_over_50000(self):
        urls = self.write("urls.txt", "".join(f"/p/{n}\n" for n in range(50001)))
        out = self.dir / "out"
        result = run("gen_sitemap.py", urls, "--base", "https://example.com", "--out", out)
        self.assertEqual(result.returncode, 0, result.stderr)
        index = ET.parse(out / "sitemap.xml").getroot()
        self.assertEqual(index.tag, f"{NS}sitemapindex")
        self.assertEqual([e.text for e in index.iter(f"{NS}loc")],
                         ["https://example.com/sitemap-1.xml", "https://example.com/sitemap-2.xml"])
        counts = [len(ET.parse(out / f"sitemap-{n}.xml").getroot()) for n in (1, 2)]
        self.assertEqual(counts, [50000, 1])

    def test_hreflang_adds_x_default(self):
        data = {"pl-pl": "https://example.com/pl/", "en": "https://example.com/en/"}
        result = run("gen_hreflang.py", self.write("h.json", data))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), [
            '<link rel="alternate" hreflang="pl-PL" href="https://example.com/pl/">',
            '<link rel="alternate" hreflang="en" href="https://example.com/en/">',
            '<link rel="alternate" hreflang="x-default" href="https://example.com/en/">',
        ])

    def test_hreflang_rejects_wrong_region_code(self):
        result = run("gen_hreflang.py", self.write("h.json", {"en-UK": "https://example.com/"}))
        self.assertEqual(result.returncode, 2)
        self.assertIn("en-GB", result.stderr)

    def test_llms_txt_format(self):
        data = {
            "name": "Example",
            "description": "Fresh bread in Gdansk.",
            "pages": [
                {"url": "/old", "title": "Archive", "section": "Optional"},
                {"url": "/menu", "title": "Menu", "description": "Breads and prices", "section": "Offer"},
                {"url": "https://example.com/contact", "title": "Contact [main]"},
            ],
        }
        result = run("gen_llms_txt.py", "--site", "https://example.com", "--pages",
                     self.write("p.json", data))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, (
            "# Example\n\n"
            "> Fresh bread in Gdansk.\n\n"
            "## Offer\n\n"
            "- [Menu](https://example.com/menu): Breads and prices\n\n"
            "## Pages\n\n"
            "- [Contact (main)](https://example.com/contact)\n\n"
            "## Optional\n\n"
            "- [Archive](https://example.com/old)\n"
        ))

    def test_images_missing_tool_exit_3(self):
        (self.dir / "a.png").write_bytes(b"x" * 100)
        result = run("images.py", self.dir, "--to", "webp", env={"PATH": str(self.dir / "none")})
        self.assertEqual(result.returncode, 3)
        self.assertIn("cwebp", result.stderr)
        self.assertIn("install", result.stderr)

    @unittest.skipIf(os.name != "posix", "needs a shell script as a fake encoder")
    def test_images_converts_and_keeps_originals(self):
        tools = self.dir / "bin"
        tools.mkdir()
        fake = tools / "cwebp"
        # Fake encoder: writes a small file to the path given after -o.
        fake.write_text('#!/bin/sh\nwhile [ "$1" != "-o" ]; do shift; done\nprintf x > "$2"\n')
        fake.chmod(0o755)
        images = self.dir / "img"
        images.mkdir()
        for name in ("a.png", "a.jpg", "b.JPEG"):
            (images / name).write_bytes(b"x" * 100)
        result = run("images.py", images, "--to", "webp", env={"PATH": str(tools)})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(sorted(p.name for p in images.iterdir()),
                         ["a.jpg", "a.jpg.webp", "a.png", "a.png.webp", "b.JPEG", "b.webp"])
        self.assertEqual(len(json.loads(result.stdout)["converted"]), 3)


if __name__ == "__main__":
    unittest.main()
