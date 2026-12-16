import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import check  # noqa: E402


class CheckTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)

    def write(self, name, text):
        path = self.tmp / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def test_dashes_detected(self):
        path = self.write("a.md", "one \u2013 two\nthree \u2014 four\nfive - six\n")
        self.assertEqual(len(check.check_dashes(path)), 2)

    def test_frontmatter_name_matches_dir(self):
        good = self.write("my-skill/SKILL.md", "---\nname: my-skill\ndescription: Does a thing.\n---\n")
        bad = self.write("other/SKILL.md", "---\nname: my-skill\ndescription: Does a thing.\n---\n")
        self.assertEqual(check.check_frontmatter(good), [])
        self.assertEqual(len(check.check_frontmatter(bad)), 1)

    def test_frontmatter_requires_short_description(self):
        missing = self.write("a/SKILL.md", "---\nname: a\n---\n")
        long = self.write("b/SKILL.md", "---\nname: b\ndescription: >\n  " + "x" * 1025 + "\n---\n")
        none = self.write("c/SKILL.md", "no frontmatter\n")
        for path in (missing, long, none):
            self.assertTrue(check.check_frontmatter(path), path)

    def test_forbidden_terms_case_insensitive(self):
        path = self.write("a.md", "Made by SecretCo.\n")
        errors = check.check_forbidden(path, ["secretco"])
        self.assertEqual(len(errors), 1)
        self.assertNotIn("secretco", errors[0].lower())

    def test_forbidden_terms_match_whole_words(self):
        path = self.write("a.md", "Secretcoville is a town. See secretco.pl\n")
        errors = check.check_forbidden(path, ["secretco"])
        self.assertEqual(len(errors), 1)

    def test_builtin_terms_always_checked(self):
        builtin = check.BUILTIN_TERMS[0]
        path = self.write("a.md", f"Data from {builtin.upper()} API.\n")
        for env_value in ("", "secretco\n", builtin + "\n"):
            terms = check.forbidden_terms(env_value)
            self.assertEqual(terms.count(builtin), 1)
            self.assertEqual(len(check.check_forbidden(path, terms)), 1)


if __name__ == "__main__":
    unittest.main()
