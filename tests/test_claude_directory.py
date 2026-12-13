import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import build_claude_directory as builder  # noqa: E402

OUT = ROOT / builder.OUT
ALLOWED = {".md", ".txt", ".json", ".yaml", ".yml", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}
IMAGES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}
FORBIDDEN = {
    "script file name": r"\b[\w-]+\.(py|sh)\b",
    "file run by a command": r"\b(python3?|php|node|bash|sh)\s+(-\w+\s+\S+\s+)*[\w./<>-]+\.(py|sh|php|js|mjs|ts)\b",
    "script folder": r"\bscripts/",
    "environment variable": r"\$\{?[A-Z][A-Z0-9_]{2,}",
    "environment read": r"getenv|process\.env|os\.environ|import\.meta\.env|\benv\(|\bexport [A-Z_]+=",
    "secret taken from the machine": r"secret storage|config\('services\.|justrankSecret|production environment",
    "stored login read": r"print-access-token|application-default",
    "download and run": r"git clone|\b(curl|wget)\b[^\n]*\|\s*(sudo\s+)?(ba|z)?sh\b|\biex\b|\bnpx\b",
    "shebang": r"(?m)^#!",
}


def files():
    return {path.relative_to(OUT).as_posix(): path for path in OUT.rglob("*") if not path.is_dir()}


class ClaudeDirectory(unittest.TestCase):
    def test_is_up_to_date(self):
        built = builder.build()
        committed = {name: path.read_bytes() for name, path in files().items()}
        stale = sorted(name for name in set(built) | set(committed) if built.get(name) != committed.get(name))
        self.assertEqual(stale, [], "run python3 tools/build_claude_directory.py")

    def test_scripts_are_still_described(self):
        recorded = (ROOT / builder.SCRIPT_HASHES).read_text(encoding="utf-8")
        self.assertEqual(
            builder.script_hashes(), json.loads(recorded),
            "a script changed: update its description in tools/claude_directory/, then run "
            "python3 tools/build_claude_directory.py --accept-scripts")

    def test_only_allowed_files(self):
        for name, path in files().items():
            with self.subTest(name):
                self.assertIn(path.suffix, ALLOWED)
                self.assertFalse(path.is_symlink())
        manifests = sorted(name for name in files() if name.startswith(".claude-plugin/"))
        self.assertEqual(manifests, [".claude-plugin/icon.png", ".claude-plugin/plugin.json"])
        self.assertNotIn("plugin.json", files())

    def test_no_forbidden_patterns(self):
        for name, path in files().items():
            if path.suffix in IMAGES:
                continue
            content = path.read_text(encoding="utf-8")
            for label, pattern in FORBIDDEN.items():
                found = re.search(pattern, content)
                with self.subTest(name, rule=label):
                    self.assertIsNone(found, found and found.group(0))

    def test_every_code_fence_is_closed(self):
        for name, path in files().items():
            if path.suffix == ".md":
                fences = re.findall(r"(?m)^\s*```", path.read_text(encoding="utf-8"))
                with self.subTest(name):
                    self.assertEqual(len(fences) % 2, 0)

    def test_text_files_are_small(self):
        size = sum(path.stat().st_size for path in files().values() if path.suffix not in IMAGES)
        self.assertLess(size, 500 * 1024)

    def test_skills_match(self):
        names = lambda base: sorted(path.parent.name for path in base.glob("*/SKILL.md"))
        self.assertEqual(names(OUT / "skills"), names(ROOT / "skills"))


if __name__ == "__main__":
    unittest.main()
