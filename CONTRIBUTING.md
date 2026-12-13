# Contributing

Corrections to the directory lists are the most useful contribution: dead links, moved forms,
services that stopped being free.

## Add or correct a directory

Entries live in `data/citations/`: `global.json` for services used in every country, and one file
per country named by its ISO code in lowercase (`pl.json`). Every field of
[`data/schema.json`](data/schema.json) is required and no other field is allowed.

```json
{
  "name": "Example Directory",
  "url": "https://example.com/",
  "add_url": "https://example.com/add",
  "country": "PL",
  "scope": "national",
  "industries": ["general"],
  "business_types": ["local-service"],
  "geo_value": "medium",
  "method": "form",
  "human_steps": ["email-confirm"],
  "free": true,
  "notes": "General business directory.",
  "last_verified": null
}
```

- Only services where a basic listing is free.
- `scope`: `global`, `national`, `industry` or `local:<city slug>`.
- `geo_value`: how likely search engines and AI assistants read it (`high`, `medium`, `low`).
- `last_verified`: the date (`YYYY-MM-DD`) you opened the add page and saw it work, otherwise `null`.
- One entry per `url` in a file.
- No paid links, link farms or services that forbid business listings.

## Add a country

1. Create `data/citations/<code>.json`, for example `de.json`, with `"country": "DE"` entries.
2. The `--country` option of `business-citations` picks it up; no code change is needed.
3. City directories (`local:<slug>`) are supported only for cities listed in `data/cities-pl.json`.
   For other countries open an issue first.

## Skills

A skill is `skills/<name>/SKILL.md` with `name` (equal to the folder) and `description` in the
frontmatter, plus optional `references/`, `scripts/` and `templates/`. Scripts use the Python 3
standard library only. After any change in `skills/` or `.claude-plugin/plugin.json` run
`python3 tools/build_providers.py` and commit `providers/`.

## Checks

```bash
python3 -m unittest discover tests
python3 tools/check.py
```

Use a plain hyphen; long dashes fail the check.

## Releases

Set the version in `.claude-plugin/plugin.json`, add it to `CHANGELOG.md`, rebuild `providers/`,
update the version and date at the top of both READMEs, then push the tag `v<version>`.
The release workflow attaches `citations.json` and takes the release notes from `CHANGELOG.md`.

By contributing you agree that code is released under MIT and data under CC BY 4.0.
