#!/usr/bin/env python3
"""Build citations.json, the release asset with every directory list in one file.

Usage: python3 tools/build_release.py [output path]
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def build(root=ROOT):
    plugin = json.loads((root / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    entries = []
    for path in sorted((root / "data" / "citations").glob("*.json")):
        entries += json.loads(path.read_text(encoding="utf-8"))
    return {
        "version": plugin["version"],
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "licence": "CC-BY-4.0",
        "attribution": "Business directories list by JustRank",
        "metadata": {
            "license": "CC BY 4.0",
            "attribution": "Business directories list by JustRank",
            "url": "https://justrank.it/rankmaxxing",
        },
        "entries": entries,
    }


if __name__ == "__main__":
    output = Path(sys.argv[1] if len(sys.argv) > 1 else "citations.json")
    bundle = build()
    output.write_text(json.dumps(bundle, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{output}: version {bundle['version']}, {len(bundle['entries'])} entries")
