# Running the monitoring

## Baseline

For each address, without following the first redirect blindly, record:

- `status` (of the address itself), `final_status`, `final_url`, `x_robots_tag`;
- when the final status is 200: `title`, `meta_description`, `h1`, `canonical`, `robots_meta`,
  `hreflang`, `js_only`, `word_count` (same rules as the page audit of `seo-geo-audit`) and
  `jsonld_types`, the sorted list of every `@type` in the JSON-LD blocks;
- when field data exists (see "Core Web Vitals" below): `cwv` with `lcp_ms`, `inp_ms`, `cls` for phones.

Save `rankmaxxing/baseline/YYYY-MM-DD.json` as `{"taken_at": ISO time, "pages": {url: fields}}`.
Never overwrite an earlier snapshot: add the time to the name when the day already has one. A later
run without a list of addresses uses the addresses of the latest snapshot.

Comparing two snapshots:

| Change | Severity |
|---|---|
| status or final status no longer 200 | high (back to 200: low) |
| new `noindex` (meta robots or header, `none` counts) | high (removed: low) |
| canonical removed | high (changed or added: medium) |
| a JSON-LD type removed | high (only added: low) |
| content now visible only with JavaScript | high (fixed: low) |
| title, H1, meta description, hreflang or final address changed | medium |
| a Core Web Vital rating got worse | medium (better: low) |
| a page of the older snapshot is missing | low |

When either side is not 200, compare only the status. Ratings, good up to and poor above:
LCP 2500 and 4000 ms, INP 200 and 500 ms, CLS 0.1 and 0.25.

## Performance data

Use only the sources the user has. Search Console comes from the `justrank` server (`get_traffic`)
or from an export, GA4 and Bing from exports or from numbers the user reads out: each guide in this
folder says which report to open. Write down the period and the source next to every number.

Compare the last 28 complete days with the 28 before. With exports of two periods, match the rows
by query or by page and list the biggest losses and gains in clicks first, then in impressions.

## Core Web Vitals

```text
https://pagespeedonline.googleapis.com/pagespeedonline/v5/runPagespeed?url=PAGE_URL&strategy=mobile&category=performance
```

Read `loadingExperience.metrics` (this page) or `originLoadingExperience.metrics` (whole site):
the `percentile` of `LARGEST_CONTENTFUL_PAINT_MS`, `INTERACTION_TO_NEXT_PAINT` and
`CUMULATIVE_LAYOUT_SHIFT_SCORE` (divide by 100). On HTTP 429 mark it "not checked" and offer the
browser check from `crux.md`.
