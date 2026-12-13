import contextlib
import datetime
import io
import json
import os
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "seo-geo-monitor" / "scripts"
STUB = ROOT / "tests" / "fixtures" / "seo-geo-monitor" / "page_audit_stub.py"
sys.path.insert(0, str(SCRIPTS))

import baseline  # noqa: E402
import bing  # noqa: E402
import crux  # noqa: E402
import gsc  # noqa: E402
import indexnow  # noqa: E402

URL = "https://example.com/"


def page(**changes):
    state = {
        "status": 200, "final_status": 200, "final_url": URL, "x_robots_tag": "",
        "title": "Title", "meta_description": "Description", "h1": ["Heading"],
        "canonical": URL, "robots_meta": None, "hreflang": [], "js_only": False,
        "jsonld_types": ["Organization"],
    }
    state.update(changes)
    return state


def diff(before, after):
    return baseline.diff_snapshots({"pages": {URL: before}}, {"pages": {URL: after}})


class DiffTest(unittest.TestCase):
    def severities(self, **changes):
        return {c["field"]: c["severity"] for c in diff(page(), page(**changes))}

    def test_diff_noindex_is_high(self):
        for changes in ({"robots_meta": "noindex, follow"}, {"x_robots_tag": "googlebot: noindex"},
                        {"robots_meta": "NONE"}):
            with self.subTest(changes=changes):
                self.assertEqual(self.severities(**changes), {"noindex": "high"})

    def test_robots_meta_without_noindex_is_ignored(self):
        self.assertEqual(self.severities(robots_meta="index, max-image-preview:none"), {})

    def test_diff_title_change_is_medium(self):
        self.assertEqual(self.severities(title="Other"), {"title": "medium"})
        self.assertEqual(self.severities(h1=["Other"]), {"h1": "medium"})
        self.assertEqual(self.severities(meta_description=None), {"meta_description": "medium"})

    def test_diff_lost_signals_are_high(self):
        self.assertEqual(self.severities(canonical=None), {"canonical": "high"})
        self.assertEqual(self.severities(jsonld_types=[]), {"jsonld_types": "high"})

    def test_diff_error_status_is_the_only_change(self):
        broken = {"status": 500, "final_status": 500, "final_url": URL}
        changes = diff(page(), broken)
        self.assertEqual([(c["field"], c["severity"]) for c in changes], [("status", "high")])

    def test_diff_unreachable_page_is_high(self):
        changes = diff(page(), {"status": None, "error": "timed out"})
        self.assertEqual([(c["field"], c["severity"]) for c in changes], [("status", "high")])

    def test_diff_web_vitals_rating(self):
        before = page(cwv={"lcp_ms": 2000, "inp_ms": 150, "cls": 0.05})
        after = page(cwv={"lcp_ms": 2400, "inp_ms": 350, "cls": 0.05})
        changes = diff(before, after)
        self.assertEqual([(c["field"], c["severity"]) for c in changes], [("inp_ms", "medium")])

    def test_diff_no_changes_empty(self):
        self.assertEqual(diff(page(), page()), [])


class Handler(BaseHTTPRequestHandler):
    html = ""

    def do_GET(self):
        if self.path == "/old":
            self.send_response(301)
            self.send_header("Location", "/")
            self.end_headers()
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(self.html.encode("utf-8"))

    def log_message(self, *args):
        pass


class SnapshotTest(unittest.TestCase):
    def setUp(self):
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        self.base = f"http://127.0.0.1:{self.server.server_port}"
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = tmp.name
        environment = mock.patch.dict(os.environ, {"CRUX_API_KEY": "", "no_proxy": "127.0.0.1"})
        environment.start()
        self.addCleanup(environment.stop)

    def run_main(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = baseline.main([*argv, "--dir", self.dir])
        self.assertEqual(code, 0)
        return json.loads(out.getvalue())

    def test_two_snapshots_of_the_same_day_show_the_regression(self):
        Handler.html = ('<title>Shop</title><link rel="canonical" href="/">'
                        '<script type="application/ld+json">{"@graph":[{"@type":"Organization"}]}</script>')
        self.run_main("snapshot", f"{self.base}/", f"{self.base}/old", "--page-audit", str(STUB))
        Handler.html = '<title>Shop</title><meta name="robots" content="noindex">'
        self.run_main("snapshot", "--page-audit", str(STUB))
        self.assertEqual(len(list(Path(self.dir).glob("*.json"))), 2)
        changes = self.run_main("diff")
        found = {(c["url"], c["field"]) for c in changes if c["severity"] == "high"}
        self.assertIn((f"{self.base}/", "canonical"), found)
        self.assertIn((f"{self.base}/", "jsonld_types"), found)

    def test_redirect_status_is_kept(self):
        state = baseline.page_state(f"{self.base}/old", STUB)
        self.assertEqual((state["status"], state["final_status"]), (301, 200))

    def test_diff_needs_two_snapshots(self):
        baseline.save_snapshot({}, self.dir, datetime.datetime(2026, 1, 1))
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(baseline.main(["diff", "--dir", self.dir]), 2)


class CredentialTest(unittest.TestCase):
    def test_missing_env_exit_3(self):
        cases = {
            "gsc.py": (["sites"], "GSC_ACCESS_TOKEN", "search-console.md"),
            "crux.py": ([URL], "CRUX_API_KEY", "crux.md"),
            "bing.py": (["sites"], "BING_WEBMASTER_API_KEY", "bing-webmaster.md"),
        }
        for script, (args, variable, reference) in cases.items():
            with self.subTest(script=script):
                env = {k: v for k, v in os.environ.items() if k != variable}
                done = subprocess.run([sys.executable, str(SCRIPTS / script), *args],
                                      capture_output=True, text=True, env=env)
                self.assertEqual(done.returncode, 3, done.stderr)
                self.assertIn(variable, done.stderr)
                self.assertTrue((SCRIPTS.parent / "references" / reference).is_file())


class ApiShapeTest(unittest.TestCase):
    def test_gsc_periods_do_not_overlap(self):
        current, previous = gsc.periods(28, today=datetime.date(2026, 3, 31))
        self.assertEqual(current, (datetime.date(2026, 3, 1), datetime.date(2026, 3, 28)))
        self.assertEqual(previous, (datetime.date(2026, 2, 1), datetime.date(2026, 2, 28)))

    def test_gsc_generative_ai_scope(self):
        day = datetime.date(2026, 3, 1)
        self.assertEqual(gsc.query_body(day, day, [], 10, True)["scope"], "generativeAi")
        self.assertNotIn("scope", gsc.query_body(day, day, [], 10))

    def test_crux_history_gaps(self):
        period = {"firstDate": {"year": 2026, "month": 1, "day": 1},
                  "lastDate": {"year": 2026, "month": 1, "day": 28}}
        parsed = crux.parse_history({"record": {"collectionPeriods": [period, period], "metrics": {
            "cumulative_layout_shift": {"percentilesTimeseries": {"p75s": ["0.05", None]}},
            "largest_contentful_paint": {"percentilesTimeseries": {"p75s": [2100, "NaN"]}},
        }}})
        first, second = parsed["periods"]
        self.assertEqual((first["lcp_ms"], first["cls"], first["inp_ms"]), (2100, 0.05, None))
        self.assertEqual((second["lcp_ms"], second["cls"]), (None, None))

    def test_bing_dates(self):
        self.assertEqual(bing.readable([{"__type": "x", "Date": "/Date(1767225600000-0800)/"}]),
                         [{"Date": "2025-12-31"}])

    def test_indexnow_payloads(self):
        urls = [f"https://example.com/{n}" for n in range(10001)]
        bodies = indexnow.payloads("abcdef12", "example.com", urls)
        self.assertEqual([len(b["urlList"]) for b in bodies], [10000, 1])
        with self.assertRaises(ValueError):
            indexnow.payloads("abcdef12", "example.com", ["https://other.example/"])
        with self.assertRaises(ValueError):
            indexnow.payloads("short", "example.com", urls[:1])


if __name__ == "__main__":
    unittest.main()
