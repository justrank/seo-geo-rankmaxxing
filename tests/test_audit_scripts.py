"""Tests for the seo-geo-audit scripts. Everything runs against a local HTTP server."""
import json
import subprocess
import sys
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "seo-geo-audit" / "scripts"
FIXTURES = ROOT / "tests" / "fixtures" / "audit"
sys.path.insert(0, str(SCRIPTS))

import page_audit  # noqa: E402
import pagespeed  # noqa: E402
import robots_ai  # noqa: E402

PAGE = (FIXTURES / "page.html").read_bytes()
JS_ONLY = (FIXTURES / "js-only.html").read_bytes()

ROBOTS = b"""User-agent: *
Disallow: /private
Content-Signal: search=yes, ai-train=no

User-agent: GPTBot
Disallow: /

User-agent: PerplexityBot
Disallow: /*.pdf$
Allow: /

Sitemap: {base}/sitemap.xml
"""


def urlset(*locations):
    items = "".join(f"<url><loc>{loc}</loc></url>" for loc in locations)
    return f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{items}</urlset>'.encode()


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, status, body=b"", headers=None):
        self.send_response(status)
        headers = {"Content-Type": "text/html; charset=utf-8", **(headers or {})}
        for name, value in headers.items():
            self.send_header(name, value)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        base = f"http://127.0.0.1:{self.server.server_port}"
        if self.path == "/":
            self.reply(200, PAGE, {"X-Robots-Tag": "noarchive"})
        elif self.path == "/app":
            self.reply(200, JS_ONLY)
        elif self.path == "/waf":
            self.reply(403, b"<title>Just a moment...</title>",
                       {"Server": "cloudflare", "cf-mitigated": "challenge"})
        elif self.path == "/plain-403":
            self.reply(403, b"<h1>Forbidden</h1>", {"Server": "nginx"})
        elif self.path == "/old":
            self.reply(301, headers={"Location": "/"})
        elif self.path == "/robots.txt":
            self.reply(200, ROBOTS.replace(b"{base}", base.encode()), {"Content-Type": "text/plain"})
        elif self.path == "/sitemap.xml":
            index = ('<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                     f"<sitemap><loc>{base}/sitemap-a.xml</loc></sitemap>"
                     f"<sitemap><loc>{base}/sitemap-missing.xml</loc></sitemap>"
                     "</sitemapindex>").encode()
            self.reply(200, index, {"Content-Type": "application/xml"})
        elif self.path == "/sitemap-a.xml":
            self.reply(200, urlset(f"{base}/", f"{base}/app", f"{base}/old"),
                       {"Content-Type": "application/xml"})
        else:
            self.reply(404, b"not found")


class AuditScriptsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.base = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def run_script(self, name, *args):
        result = subprocess.run([sys.executable, str(SCRIPTS / name), *args],
                                capture_output=True, text=True, timeout=60)
        return result.returncode, json.loads(result.stdout)

    def test_fetch_detects_waf_challenge(self):
        code, data = self.run_script("fetch.py", f"{self.base}/waf", "--as", "gptbot")
        self.assertEqual(code, 0)
        self.assertTrue(data["blocked"])
        self.assertEqual(data["status"], 403)
        self.assertIn("403", data["block_reason"])
        self.assertIn("cloudflare", data["block_reason"])

    def test_fetch_plain_error_is_not_a_waf_block(self):
        _, data = self.run_script("fetch.py", f"{self.base}/plain-403")
        self.assertFalse(data["blocked"])
        self.assertIsNone(data["block_reason"])

    def test_fetch_follows_redirects(self):
        _, data = self.run_script("fetch.py", f"{self.base}/old")
        self.assertEqual(data["final_url"], f"{self.base}/")
        self.assertEqual([hop["status"] for hop in data["redirects"]], [301])
        self.assertFalse(data["blocked"])
        self.assertGreater(data["text_len"], 100)

    def test_fetch_unreachable_host(self):
        code, data = self.run_script("fetch.py", "http://127.0.0.1:1/")
        self.assertEqual(code, 1)
        self.assertIn("error", data)

    def test_blocked_page_is_not_judged_as_empty(self):
        for name in ("page_audit.py", "structured_data.py"):
            with self.subTest(script=name):
                code, data = self.run_script(name, f"{self.base}/waf")
                self.assertEqual(code, 2)
                self.assertTrue(data["blocked"])
                self.assertIn("403", data["block_reason"])
                for key in ("h1", "word_count", "js_only", "blocks"):
                    self.assertNotIn(key, data)

    def test_error_page_is_not_judged(self):
        code, data = self.run_script("page_audit.py", f"{self.base}/nope")
        self.assertEqual(code, 2)
        self.assertEqual(data["status"], 404)
        self.assertNotIn("h1", data)

    def test_page_audit_js_only(self):
        _, data = self.run_script("page_audit.py", f"{self.base}/app")
        self.assertTrue(data["js_only"])
        self.assertIsNone(data["h1"])
        self.assertIsNone(data["headings"])
        self.assertIn("without JavaScript", data["notes"][0])

    def test_page_audit_reads_a_page(self):
        code, data = self.run_script("page_audit.py", f"{self.base}/")
        self.assertEqual(code, 0)
        self.assertFalse(data["js_only"])
        self.assertEqual(data["title"], "Example Bakery in Springfield")
        self.assertEqual(data["h1"], ["Example Bakery"])
        self.assertEqual(data["canonical"], f"{self.base}/bakery")
        self.assertEqual(data["robots_meta"], "index, follow")
        self.assertEqual(data["x_robots_tag"], "noarchive")
        self.assertEqual([item["lang"] for item in data["hreflang"]], ["en", "pl"])
        self.assertEqual(data["images_without_alt"], [f"{self.base}/bread.jpg"])
        self.assertEqual(data["internal_links"],
                         [f"{self.base}/", f"{self.base}/contact", f"{self.base}/cart"])
        self.assertEqual(data["agent_readiness"]["unnamed_links"], 1)
        self.assertEqual(data["agent_readiness"]["unlabelled_fields"], 1)
        self.assertEqual(data["contact"]["phones"], ["+48123456789"])

    def test_page_audit_reads_a_file(self):
        data = page_audit.audit_html(PAGE.decode(), None)
        self.assertEqual(data["canonical"], "/bakery")
        code, from_file = self.run_script("page_audit.py", str(FIXTURES / "page.html"))
        self.assertEqual(code, 0)
        self.assertEqual(from_file["title"], data["title"])

    def test_robots_ai_disallow_gptbot(self):
        _, data = self.run_script("robots_ai.py", f"{self.base}/")
        self.assertEqual(data["bots"]["GPTBot"], "disallowed")
        self.assertEqual(data["bots"]["ClaudeBot"], "allowed")
        self.assertEqual(data["sitemaps"], [f"{self.base}/sitemap.xml"])
        self.assertEqual(data["content_signals"], {"search": "yes", "ai-train": "no"})

    def test_robots_rules_longest_match_and_wildcards(self):
        groups = robots_ai.parse(ROBOTS.decode())["groups"]
        self.assertFalse(robots_ai.allowed(groups, "Bingbot", "/private/page"))
        self.assertTrue(robots_ai.allowed(groups, "PerplexityBot", "/private/page"))
        self.assertFalse(robots_ai.allowed(groups, "PerplexityBot", "/a/file.pdf"))
        self.assertTrue(robots_ai.allowed(groups, "PerplexityBot", "/a/file.pdf?x=1"))

    def test_structured_data_invalid_json(self):
        code, data = self.run_script("structured_data.py", f"{self.base}/")
        self.assertEqual(code, 0)
        self.assertEqual(len(data), 3)
        self.assertEqual(data[0]["types"], ["Bakery"])
        self.assertEqual(data[0]["errors"], [])
        self.assertIn("invalid JSON", data[1]["errors"][0])
        self.assertEqual(data[2]["types"], ["BreadcrumbList", "Article", "NewsArticle"])

    def test_sitemap_index_followed(self):
        code, data = self.run_script("sitemap.py", f"{self.base}/", "--check", "10")
        self.assertEqual(code, 0)
        self.assertTrue(data["found"])
        self.assertEqual(data["total"], 3)
        self.assertEqual(data["urls"], [f"{self.base}/", f"{self.base}/app", f"{self.base}/old"])
        errors = " | ".join(data["errors"])
        self.assertIn("sitemap-missing.xml: HTTP 404", errors)
        self.assertIn("/old: redirects", errors)

    def test_sitemap_rejects_doctype(self):
        import sitemap

        with self.assertRaises(ValueError):
            sitemap.parse(b'<!DOCTYPE x [<!ENTITY a "a">]><urlset/>')

    def test_pagespeed_prefers_field_data(self):
        payload = {
            "loadingExperience": {"metrics": {
                "LARGEST_CONTENTFUL_PAINT_MS": {"percentile": 2100},
                "INTERACTION_TO_NEXT_PAINT": {"percentile": 180},
                "CUMULATIVE_LAYOUT_SHIFT_SCORE": {"percentile": 5},
            }},
            "lighthouseResult": {"categories": {"performance": {"score": 0.91}}},
        }
        result = pagespeed.summarise(payload)
        self.assertEqual((result["lcp_ms"], result["inp_ms"], result["cls"]), (2100, 180, 0.05))
        self.assertTrue(result["field_data"])
        self.assertEqual(result["performance_score"], 91)

    def test_pagespeed_lab_fallback_has_no_inp(self):
        payload = {"lighthouseResult": {"audits": {
            "largest-contentful-paint": {"numericValue": 3312.4},
            "cumulative-layout-shift": {"numericValue": 0.1234},
        }}}
        result = pagespeed.summarise(payload)
        self.assertEqual((result["lcp_ms"], result["inp_ms"], result["cls"]), (3312, None, 0.123))
        self.assertFalse(result["field_data"])


if __name__ == "__main__":
    unittest.main()
