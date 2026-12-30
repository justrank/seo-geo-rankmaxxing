#!/usr/bin/env python3
"""Build openai-directory/, the variant of the pack for the OpenAI plugin directory.

Skills and data are the ones of claude-directory/ (no executable files). The manifest comes from
the root plugin.json plus the listing and review fields in tools/openai_directory/.

OpenAI does not allow a plugin to collect keys, tokens or other login data. EDITS changes the texts
that ask for them, and the files in tools/openai_directory/skills/ replace whole references.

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

EDITS = {
    "seo-geo-monitor/SKILL.md": [
        claude.text("structured data or changed titles. Use when the user asks to\n  monitor",
                    "structured data or changed titles. Reads Search Console through the JustRank sign-in or from\n"
                    "  the owner's exports. Use when the user asks to monitor"),
        claude.text("get a monthly SEO report, connect Search Console, or", "get a monthly SEO report, or"),
        claude.text("- The user's own accounts and keys only. Keys never go into files in\n"
                    "  the repository, never into the report, never echoed back.",
                    "- The user's own data only. Never ask for login data: the user signs in on the provider's page."),
        claude.section("## 2. Connect access", "monitor-access"),
        claude.text("The requests for Search Console, Chrome UX Report and Bing are in\n"
                    "`references/running-monitoring.md`, part \"Performance data\".\n\n",
                    "Where each number comes from: `references/running-monitoring.md`, parts \"Performance data\" and\n"
                    "\"Core Web Vitals\".\n"),
        claude.text("the two requests in [references/ga4.md]", "the two reports in [references/ga4.md]"),
        claude.text(" Access tokens for Google expire after about an hour, so a scheduled job\n"
                    "needs its own credentials; the baseline runs without any.",
                    " The baseline needs no account."),
    ],
    "seo-geo-audit/references/running-checks.md": [
        claude.text("No key is needed; `&key=YOUR_API_KEY` raises the quota when the user has one. Use",
                    "No account is needed. Use"),
    ],
    "ai-overview-check/SKILL.md": [
        claude.text("skill reads it (`performance --generative-ai`);", "skill reads it;"),
    ],
    "seo-content-blog/references/blog-module.md": [
        claude.text("- The secret: `YOUR_API_KEY` in the examples, the value the user gives for this connection, at\n"
                    "  least 32 random bytes. Never commit the real one.",
                    "- The signing secret: `RECEIVER_SECRET` in the examples, at least 32 random bytes. The user makes\n"
                    "  it and types it into the server settings and the JustRank panel. Never ask for it."),
        claude.text("'YOUR_API_KEY'", "RECEIVER_SECRET"),
    ],
    "seo-content-blog/references/testing-receiver.md": [
        claude.text("`YOUR_API_KEY` below stands for the secret the user\n"
                    "chose for the connection. For local tests use a throwaway secret. Never print the real one.",
                    "Test locally with the throwaway secret below,\n"
                    "never with the real one, and do not ask the user for it. The live address is tested by the user\n"
                    "with **Test and connect** in the JustRank panel."),
        claude.text('"YOUR_API_KEY"', '"throwaway-secret-for-local-tests"'),
    ],
    "seo-content-blog/references/rest-receiver-v1.md": [
        claude.text("$secret = 'YOUR_API_KEY';   // the value the user gives for this connection",
                    "$secret = RECEIVER_SECRET;   // a constant the user defines on the server"),
    ],
}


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
    for relative in EDITS:
        name = f"skills/{relative}"
        files[name] = claude.transform(relative, files[name].decode(), root, EDITS, EXTRA).encode()
    own = root / EXTRA / "skills"
    for path in sorted(own.rglob("*.md")):
        files[f"skills/{path.relative_to(own).as_posix()}"] = path.read_bytes()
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
