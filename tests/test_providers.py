import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import build_providers

REBUILD = "run: python3 tools/build_providers.py"


class ProviderBuildTest(unittest.TestCase):
    def test_provider_builds_match_skills(self):
        files = build_providers.build(ROOT)
        on_disk = {p.relative_to(ROOT).as_posix() for p in (ROOT / "providers").rglob("*") if p.is_file()}
        self.assertEqual(on_disk, set(files), REBUILD)
        for name, content in files.items():
            self.assertEqual((ROOT / name).read_text(encoding="utf-8"), content, f"{name}: {REBUILD}")
        plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        for name in ("providers/chatgpt/instructions.md", "providers/chatgpt/README.md"):
            self.assertIn(plugin["description"], files[name])
            self.assertIn(plugin["version"], files[name])
        for skill in (ROOT / "skills").glob("*/SKILL.md"):
            self.assertIn(f"providers/chatgpt/knowledge/{skill.parent.name}.md", files)
        self.assertLessEqual(len(files["providers/chatgpt/instructions.md"]), build_providers.MAX_INSTRUCTIONS)


if __name__ == "__main__":
    unittest.main()
