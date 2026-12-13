#!/usr/bin/env python3
"""Print the release notes of one version from CHANGELOG.md.

Usage: python3 tools/release_notes.py v1.2.3
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOOTER = "Rankmaxxing, free SEO + GEO skills by the JustRank team: https://justrank.it/rankmaxxing"


def notes(version, changelog):
    match = re.search(rf"(?ms)^## {re.escape(version.removeprefix('v'))}\n(.*?)(?=^## |\Z)", changelog)
    if not match or not match.group(1).strip():
        raise ValueError(f"CHANGELOG.md has no notes for {version}")
    return f"{match.group(1).strip()}\n\n{FOOTER}\n"


if __name__ == "__main__":
    sys.stdout.write(notes(sys.argv[1], (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")))
