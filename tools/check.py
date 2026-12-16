#!/usr/bin/env python3
"""Repository checks: typography, skill frontmatter, directory data and forbidden terms.

Forbidden terms come from the FORBIDDEN_TERMS environment variable, one per line, plus a short
built-in list kept in ROT13 so the terms themselves never appear in the repository.
"""
import codecs
import datetime
import json
import os
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BANNED_DASHES = {"\u2013": "en dash", "\u2014": "em dash"}
MAX_DESCRIPTION = 1024
BUILTIN_TERMS = [codecs.decode(term, "rot13") for term in ("qngnsbefrb",)]


def read_text(path):
    """Return the file content, or None for binary files."""
    try:
        return Path(path).read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return None


def check_dashes(path):
    errors = []
    for number, line in enumerate((read_text(path) or "").splitlines(), 1):
        for char, label in BANNED_DASHES.items():
            if char in line:
                errors.append(f"{path}:{number}: {label}, use a hyphen")
    return errors


def parse_frontmatter(text):
    """Parse the flat `key: value` frontmatter used by SKILL.md files."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    fields, key = {}, None
    for line in lines[1:]:
        if line.strip() == "---":
            return {name: " ".join(parts).strip() for name, parts in fields.items()}
        match = re.match(r"([A-Za-z_-]+):\s*(.*)$", line)
        if match:
            key, value = match.group(1), match.group(2).strip()
            if value in (">", "|", ">-", "|-"):
                value = ""
            elif len(value) > 1 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            fields[key] = [value] if value else []
        elif key and line[:1].isspace():
            fields[key].append(line.strip())
    return None


def check_frontmatter(skill_md):
    skill_md = Path(skill_md)
    fields = parse_frontmatter(read_text(skill_md) or "")
    if fields is None:
        return [f"{skill_md}: missing frontmatter"]
    errors = []
    directory = skill_md.resolve().parent.name
    if fields.get("name") != directory:
        errors.append(f"{skill_md}: name must equal the directory name '{directory}'")
    description = fields.get("description", "")
    if not description:
        errors.append(f"{skill_md}: description is required")
    elif len(description) > MAX_DESCRIPTION:
        errors.append(f"{skill_md}: description is longer than {MAX_DESCRIPTION} characters")
    return errors


def find_terms(text, terms):
    """Yield the index of every term found as a whole word, ignoring case."""
    for index, term in enumerate(terms, 1):
        if re.search(rf"(?<![^\W\d_]){re.escape(term)}(?![^\W\d_])", text, re.IGNORECASE):
            yield index


def check_forbidden(path, terms):
    # Errors name the term by position, so that logs never repeat the term itself.
    errors = []
    for number, line in enumerate((read_text(path) or "").splitlines(), 1):
        for index in find_terms(line, terms):
            errors.append(f"{path}:{number}: forbidden term #{index}")
    return errors


def repo_files(root=ROOT):
    """Tracked files plus untracked files that are not ignored."""
    output = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=root, check=True, capture_output=True,
    ).stdout.decode("utf-8")
    return [root / name for name in output.split("\0") if name and (root / name).is_file()]


def slug_city(name):
    """Lowercase ASCII slug of a city name, spaces replaced with hyphens."""
    lowered = name.strip().lower().replace("\u0142", "l")
    decomposed = unicodedata.normalize("NFKD", lowered)
    ascii_only = "".join(c for c in decomposed if not unicodedata.combining(c))
    return re.sub(r"\s+", "-", ascii_only)


def load_schema(root=ROOT):
    return json.loads((root / "data" / "schema.json").read_text(encoding="utf-8"))


def is_date(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return False
    try:
        datetime.date.fromisoformat(value)
    except ValueError:
        return False
    return True


def validate_entry(entry, cities, schema=None):
    """Return a list of problems with one directory entry."""
    schema = schema or load_schema()
    if not isinstance(entry, dict):
        return ["entry is not an object"]
    fields = schema["required"]
    errors = [f"missing field '{f}'" for f in fields if f not in entry]
    errors += [f"unknown field '{f}'" for f in entry if f not in fields]
    if errors:
        return errors
    props = schema["properties"]
    for field in ("name", "notes"):
        if not isinstance(entry[field], str) or not entry[field].strip():
            errors.append(f"'{field}' must be a non-empty string")
        elif len(entry[field]) > props[field].get("maxLength", 200):
            errors.append(f"'{field}' is too long")
    for field in ("url", "add_url"):
        if not re.fullmatch(props[field]["pattern"], str(entry[field])):
            errors.append(f"'{field}' must be an http(s) URL")
    if not re.fullmatch(props["country"]["pattern"], str(entry["country"])):
        errors.append("'country' must be an ISO 3166 alpha-2 code or 'global'")
    scope = str(entry["scope"])
    if scope.startswith("local:"):
        if scope[len("local:"):] not in cities:
            errors.append(f"unknown city in scope '{scope}'")
    elif scope not in ("global", "national", "industry"):
        errors.append(f"unknown scope '{scope}'")
    for field in ("industries", "business_types", "human_steps"):
        values = entry[field]
        allowed = props[field]["items"]["enum"]
        if not isinstance(values, list):
            errors.append(f"'{field}' must be a list")
            continue
        errors += [f"unknown value '{v}' in '{field}'" for v in values if v not in allowed]
        if not values and field != "human_steps":
            errors.append(f"'{field}' must not be empty")
    for field in ("geo_value", "method"):
        if entry[field] not in props[field]["enum"]:
            errors.append(f"unknown {field} '{entry[field]}'")
    if entry["free"] is not True:
        errors.append("'free' must be true")
    if entry["last_verified"] is not None and not is_date(entry["last_verified"]):
        errors.append("'last_verified' must be YYYY-MM-DD or null")
    return errors


def check_data(root=ROOT):
    files = sorted((root / "data" / "citations").glob("*.json"))
    if not files:
        return []
    schema = load_schema(root)
    cities = {c["slug"] for c in json.loads((root / "data" / "cities-pl.json").read_text(encoding="utf-8"))}
    errors = []
    for path in files:
        relative = path.relative_to(root)
        try:
            entries = json.loads(path.read_text(encoding="utf-8"))
        except ValueError as error:
            errors.append(f"{relative}: invalid JSON: {error}")
            continue
        if not isinstance(entries, list):
            errors.append(f"{relative}: top level must be a list")
            continue
        seen = set()
        for number, entry in enumerate(entries):
            label = f"{relative}[{number}]"
            errors += [f"{label}: {problem}" for problem in validate_entry(entry, cities, schema)]
            url = entry.get("url") if isinstance(entry, dict) else None
            if url in seen:
                errors.append(f"{label}: duplicate url")
            seen.add(url)
    return errors


def run(root=ROOT, terms=()):
    errors = []
    for path in repo_files(root):
        relative = path.relative_to(root)
        errors += check_dashes(path)
        errors += check_forbidden(path, terms)
        errors += [f"{relative}: forbidden term #{index} in file path"
                   for index in find_terms(str(relative), terms)]
        if path.name == "SKILL.md":
            errors += check_frontmatter(path)
    errors += check_data(root)
    return errors


def forbidden_terms(env_value):
    """Built-in terms first (stable #N), then the ones from the environment, without repeats."""
    terms = list(BUILTIN_TERMS)
    for term in env_value.splitlines():
        term = term.strip()
        if term and term.lower() not in (t.lower() for t in terms):
            terms.append(term)
    return terms


def main():
    env_value = os.environ.get("FORBIDDEN_TERMS", "")
    if not env_value.strip():
        print("warning: FORBIDDEN_TERMS is empty, only the built-in terms are checked", file=sys.stderr)
    terms = forbidden_terms(env_value)
    errors = run(terms=terms)
    for error in errors:
        print(error.replace(f"{ROOT}{os.sep}", ""), file=sys.stderr)
    print(f"check: {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
