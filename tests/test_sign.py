import json
import sys
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "seo-content-blog" / "scripts"))

import send_test  # noqa: E402
import sign  # noqa: E402

VECTORS = json.loads(
    (ROOT / "tests" / "fixtures" / "seo-content-blog" / "hmac-vectors.json").read_text(encoding="utf-8")
)


class Handler(BaseHTTPRequestHandler):
    """Answers every request with the canned response set on the server."""

    def do_POST(self):
        self.rfile.read(int(self.headers.get("Content-Length", 0)))
        status, content_type, body = self.server.answer
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        if 300 <= status < 400:
            self.send_header("Location", "/elsewhere")
        self.end_headers()
        self.wfile.write(body)

    do_GET = do_POST

    def log_message(self, *args):
        pass


class SignTest(unittest.TestCase):
    def test_signature_matches_justrank_vectors(self):
        for case in VECTORS["cases"]:
            with self.subTest(case["name"]):
                headers = sign.headers(
                    VECTORS["secret"],
                    case["body"].encode("utf-8"),
                    method=case["method"],
                    path=case["path"],
                    timestamp=case["timestamp"],
                    nonce=case["nonce"],
                )
                self.assertEqual(case["signature"], headers["X-Signature"])
                self.assertEqual("v1", headers["X-Signature-Version"])
                self.assertEqual(str(case["timestamp"]), headers["X-Timestamp"])
                self.assertEqual(case["nonce"], headers["X-Nonce"])

    def test_path_is_signed_without_host_and_query(self):
        self.assertEqual("/articles", sign.path_of("https://hooks.example.com/articles?token=1"))
        self.assertEqual("/", sign.path_of("https://hooks.example.com"))


class SendTestTest(unittest.TestCase):
    def setUp(self):
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.server.server_port}/articles"

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()

    def check(self, event, status, body, content_type="application/json", **options):
        self.server.answer = (status, content_type, body)
        return send_test.check_event(self.url, "secret", event, **options)

    def test_send_test_ids_are_uuid_v4(self):
        import uuid

        for event in ("article.publish", "article.update", "article.delete"):
            body = send_test.envelope(event)
            ids = [body["site"]["id"], send_test.TEST_ARTICLE_ID]
            ids += [body["target"]["id"]] if event == "article.delete" else []
            for value in ids:
                self.assertEqual(str(uuid.UUID(value)), value)
                self.assertEqual(uuid.UUID(value).version, 4)

    def test_send_test_rejects_html_response(self):
        for content_type, body in (
            ("text/html; charset=utf-8", b"OK"),
            ("text/plain", b"  <!DOCTYPE html><title>Home</title>"),
            ("text/plain", b"<html lang=en></html>"),
        ):
            with self.subTest(body=body):
                result = self.check("article.publish", 200, body, content_type)
                self.assertFalse(result.ok)
                self.assertIn("HTML", result.message)

    def test_connection_test_requires_publish_and_update(self):
        good = b'{"ok": true, "supports": ["article.publish", "article.update"]}'
        self.assertTrue(self.check("connection.test", 200, good).ok)
        for body in (b"", b"OK", b'{"supports": []}', b'{"supports": ["article.publish"]}'):
            with self.subTest(body=body):
                self.assertFalse(self.check("connection.test", 200, body).ok)

    def test_publish_reads_the_identifier_and_warns_without_url(self):
        result = self.check("article.publish", 201, b'{"data": {"id": 8821}}')
        self.assertTrue(result.ok)
        self.assertEqual("8821", result.remote_id)
        self.assertTrue(any("url" in warning for warning in result.warnings))

    def test_delete_needs_the_deleted_flag_or_a_gone_status(self):
        for status, body, ok in (
            (200, b'{"deleted": true}', True),
            (404, b"", True),
            (410, b"", True),
            (200, b"", False),
            (200, b'{"deleted": "true"}', False),
            (500, b"", False),
        ):
            with self.subTest(status=status, body=body):
                self.assertEqual(ok, self.check("article.delete", status, body).ok)

    def test_redirect_is_a_failure(self):
        self.assertFalse(self.check("article.publish", 302, b"").ok)

    def test_plain_http_is_refused_outside_this_machine(self):
        result = send_test.check_event("http://example.com/articles", "secret", "connection.test")
        self.assertFalse(result.ok)
        self.assertIn("https", result.message)


if __name__ == "__main__":
    unittest.main()
