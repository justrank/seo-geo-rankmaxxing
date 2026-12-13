# Running the monitoring

## Baseline

For each address, without following the first redirect blindly, record:

- `status` (of the address itself), `final_status`, `final_url`, `x_robots_tag`;
- when the final status is 200: `title`, `meta_description`, `h1`, `canonical`, `robots_meta`,
  `hreflang`, `js_only`, `word_count` (same rules as the page audit of `seo-geo-audit`) and
  `jsonld_types`, the sorted list of every `@type` in the JSON-LD blocks;
- with a Chrome UX Report key: `cwv` with `lcp_ms`, `inp_ms`, `cls` for phones.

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

Use only the sources the user connected. `YOUR_ACCESS_TOKEN` and `YOUR_API_KEY` are the values the
user gave you. Do not print them or URLs that contain them.

### Search Console

Base address `https://www.googleapis.com/webmasters/v3`, header
`Authorization: Bearer YOUR_ACCESS_TOKEN`. The property is `sc-domain:example.com` or the exact
address listed by `GET /sites`, URL encoded in the path.

- `POST /sites/<property>/searchAnalytics/query` with `startDate`, `endDate`, `rowLimit` and
  optional `dimensions` (`["page"]`, `["query"]`). Data is about 3 days late: compare the last 28
  complete days with the 28 before.
- For AI Overviews and AI Mode only, repeat the query with the search type `generativeAi`.
- `GET /sites/<property>/sitemaps` lists sitemaps.
- Inspect one address: `POST https://searchconsole.googleapis.com/v1/urlInspection/index:inspect`
  with `{"inspectionUrl": "...", "siteUrl": "..."}`.

### Chrome UX Report

`POST https://chromeuxreport.googleapis.com/v1/records:queryRecord?key=YOUR_API_KEY` with
`{"origin": "https://example.com"}` or `{"url": "..."}`, optionally `"formFactor": "PHONE"`. For
the weekly history use `records:queryHistoryRecord`. HTTP 404 means not enough data.

### Bing Webmaster Tools

`GET https://ssl.bing.com/webmaster/api.svc/json/METHOD?apikey=YOUR_API_KEY&siteUrl=SITE`, where
METHOD is `GetUserSites` (no `siteUrl`), `GetRankAndTrafficStats`, `GetQueryStats`,
`GetPageStats`, `GetCrawlStats`, `GetFeeds` or `GetUrlSubmissionQuota`. Dates come as
`/Date(milliseconds)/`.
