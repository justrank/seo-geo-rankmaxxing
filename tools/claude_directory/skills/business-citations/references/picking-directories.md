# Picking directories

Data: `data/citations/global.json` and `data/citations/<country code>.json` (lowercase), in the
plugin's root folder, two levels above this skill's folder. Each entry has `name`, `url`,
`add_url`, `country`, `scope`, `industries`, `business_types`, `geo_value`, `human_steps`,
`notes` and `last_verified`.

Inputs: country (two letters, required), industry, city and business type (`local-service`,
`ecommerce`, `b2b`, `saas`, `hospitality`), all optional. If the industry is not used by any entry,
show the user the industries that are.

City slug, used in `local:<slug>`: lowercase, the Polish l with stroke becomes `l`, accents are
removed, spaces become hyphens. So Kraków, krakow and KRAKOW all give `krakow`.

Which entries fit:

1. `scope` `global`: always. When the business type is not in `business_types`, keep the entry and
   say it is not typical for this type.
2. All other entries need the business type in `business_types` (when a type is known) and
   `country` equal to the business country or `global`.
3. `scope` `industry`: `industries` contains the business industry.
4. `scope` `national`: `industries` contains `general`, `business` or the business industry.
5. `scope` `local:<slug>`: the same industry rule and the slug of the business city.

Order: `geo_value` high, medium, low; then fewer `human_steps`; then entries with `last_verified`
before those without; then name. For an entry without `last_verified`, say that the add page needs
confirming first. A limit on the number of results never drops global entries.

Label each result with its layer: global, national, local or industry.

Instead of filtering by hand you may run this, if the user allows it:

```python
import json
import unicodedata

DATA = "PATH_TO_PLUGIN/data/citations"
country, industry, city, business_type = "pl", "beauty", "Kraków", "local-service"


def slug(name):
    text = unicodedata.normalize("NFKD", name.strip().lower().replace("ł", "l"))
    return "-".join("".join(c for c in text if not unicodedata.combining(c)).split())


entries = []
for code in ("global", country):
    with open(f"{DATA}/{code}.json", encoding="utf-8") as handle:
        entries += json.load(handle)

rank = {"high": 0, "medium": 1, "low": 2}
entries.sort(key=lambda e: (rank[e["geo_value"]], len(e["human_steps"]),
                            e["last_verified"] is None, e["name"].lower()))
for e in entries:
    scope, tags = e["scope"], set(e["industries"])
    if scope != "global":
        if business_type and business_type not in e["business_types"]:
            continue
        if e["country"] not in (country.upper(), "global"):
            continue
        if scope == "industry" and industry not in tags:
            continue
        if scope != "industry" and not tags & {"general", "business", industry}:
            continue
        if scope.startswith("local:") and scope != f"local:{slug(city)}":
            continue
    print(scope, e["geo_value"], e["name"], e["add_url"])
```

A country without its own file has global entries only: drop its code from the loop and say so.
