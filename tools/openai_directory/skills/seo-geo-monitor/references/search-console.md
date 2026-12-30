# Search Console data

Free. The user needs to be an owner or user of the property. No property yet: open
https://search.google.com/search-console, add a **Domain** property and put the TXT record it shows
into the DNS of the domain. Data starts collecting from verification.

## With a JustRank account

The user connects Google in the JustRank panel, on Google's own consent page. The plugin's
`justrank` server (sign in on justrank.it) then answers:

- `get_traffic`: clicks and impressions by day, the last 28 days against the 28 before, the best
  articles, and `ai_answers` (AI Overviews and AI Mode).

When it says that Search Console is not connected, tell the user where to connect it (the
`panel_url` of the answer) or use an export.

## Without an account: an export

Ask the user to do this in their own browser and attach the file:

1. Performance, Search results. Date: Compare, last 28 days to previous period.
2. Export, download as CSV or spreadsheet. It has the queries, pages, countries, devices and days.
3. For AI Overviews and AI Mode: the same report with the filter for generative AI features, when
   the property shows it. Available from 2026-05-18, without position.
4. For one address: paste it into URL inspection and copy the result (indexed or not, the canonical
   Google chose, the last crawl).
5. Sitemaps: the status and the number of discovered pages.

## Reading the numbers

- Data is usually 2 to 3 days late and dates are in Pacific Time.
- An export has at most 1000 rows per table, so the rows do not add up to the total.
- Rare queries are hidden for privacy.
