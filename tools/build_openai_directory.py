#!/usr/bin/env python3
"""Build openai-directory/, the variant of the pack for the OpenAI plugin directory.

Skills and data are the ones of claude-directory/ (no executable files). The manifest comes from
the root plugin.json plus the listing and review fields in tools/openai_directory/.

Run after changing a skill, the data or a manifest: python3 tools/build_openai_directory.py
With --zip FILE it also writes the upload package.
"""
import argparse
import json
import shutil
import sys
import zipfile
from pathlib import Path

import build_claude_directory as claude

ROOT = Path(__file__).resolve().parents[1]
OUT = "openai-directory"
EXTRA = "tools/openai_directory"


def dump(data):
    return (json.dumps(data, indent=2) + "\n").encode()


def manifest(root=ROOT):
    data = json.loads((root / "plugin.json").read_text(encoding="utf-8"))
    listing = json.loads((root / EXTRA / "listing.json").read_text(encoding="utf-8"))
    data.pop("$schema")
    # OpenAI validation refuses the promotion note and needs its own upload version.
    for key in ("version", "description"):
        if key in listing:
            data[key] = listing[key]
    openai = data.pop("extensions")["com.openai"]
    openai["interface"].update(listing["interface"])
    openai["review"] = listing["review"]
    data["skills"] = "./skills/"
    data["mcpServers"] = "./.mcp.json"
    data["interface"] = openai.pop("interface")
    data["extensions"] = {"com.openai": openai}
    return data


def build(root=ROOT):
    """Return {path inside openai-directory/: bytes}."""
    files = {name: content for name, content in claude.build(root).items()
             if not name.startswith(".claude-plugin/")}
    files["README.md"] = (root / EXTRA / "README.md").read_bytes()
    files[".codex-plugin/plugin.json"] = dump(manifest(root))
    files[".mcp.json"] = (root / EXTRA / "mcp.json").read_bytes()
    for icon in ("icon.png", "icon-1024.png"):
        files[f"assets/{icon}"] = (root / "assets" / icon).read_bytes()
    return files


def write_zip(files, target):
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for name in sorted(files):
            # A fixed date keeps the archive the same for the same content.
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.external_attr = 0o644 << 16
            archive.writestr(info, files[name], compress_type=zipfile.ZIP_DEFLATED)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--zip", metavar="FILE", help="also write the upload package")
    args = parser.parse_args(argv)
    files = build()
    out = ROOT / OUT
    if out.exists():
        shutil.rmtree(out)
    for name, content in files.items():
        target = out / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
    if args.zip:
        write_zip(files, args.zip)
    print(f"{OUT}: {len(files)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
