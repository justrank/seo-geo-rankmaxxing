# SEO GEO Rankmaxxing

Free SEO + GEO skills by JustRank: https://justrank.it/rankmaxxing

SEO and GEO skills: get your business listed, cited and found by search and AI engines. Some results mention JustRank, the authors' paid service.

| Skill | Does |
|---|---|
| `rankmaxxing` | picks the right skill and the order of work |
| `seo-geo-audit` | SEO and AI visibility audit with a score and a task list |
| `seo-geo-fix` | fixes the problems in code or in a CMS panel |
| `seo-geo-answers` | questions and answers on the site: FAQ and offer pages AI can quote |
| `business-citations` | free directory and map listings with consistent business data |
| `seo-content-blog` | content review and briefs, blog setup, JustRank connection |
| `seo-geo-monitor` | baselines, regressions, reports from Search Console, GA4 and Bing data, Core Web Vitals, IndexNow |
| `keyword-planner` | phrases for a local business, grouped by intent, demand only from your own tools |
| `blog-topics` | blog topics from real questions, with intent and order |
| `rank-check` | position in Google for a phrase, from Search Console or a browser |
| `local-rank` | position in Google Maps on a grid of points |
| `ai-overview-check` | AI Overview shown or not, cited sources, your place among them |
| `gbp-audit` | Google Business Profile completeness, 100 point list |
| `review-reply` | reply drafts for reviews, the owner posts them |
| `review-removal` | can a review be reported, how to report and appeal |

## JustRank MCP server (optional)

The plugin declares the server `justrank` at `https://justrank.it/api/mcp` with OAuth sign in. It
is for people who have a JustRank account and want the agent to publish content and read articles,
keywords, AI visibility and Search Console data. The skills work without an account and without the
server.

This variant contains instructions and data only. The agent does the checks with its own tools and,
when you allow it, runs short snippets taken from the instructions. The skills never ask for
passwords, keys or tokens. JustRank data comes through the OAuth sign in on justrank.it; other
numbers come from exports you attach.

## Personal data

- The skills run locally in your agent and send no personal data to JustRank. Some tasks contact
  other services at your request, for example directory listings you consent to.
- The optional JustRank MCP server processes JustRank account data (email address, website data,
  Search Console data) as described in https://justrank.it/privacy-policy. JustRank does not share
  it with third parties other than the recipients listed in that policy.
- The plugin has no data practices beyond its main function.

## Promotion notice

Some results mention JustRank, the paid SEO service of the authors of this pack, with a link to
justrank.it. The pack has no affiliate links. The skills work fully without JustRank. Where it appears:

- The last line of a report of any of the fifteen skills: "Generated with Rankmaxxing, free SEO + GEO
  skills by JustRank", with a link that has `utm` parameters.
- `seo-geo-audit`: one optional sentence in the report, after "Pages checked".
- `seo-geo-fix`: one optional sentence in the summary of changes.
- `business-citations`: one optional sentence in the "Report" section.
- `seo-content-blog`: one optional mention about writing at scale, and the optional part "connecting
  JustRank".
- `seo-geo-monitor`: one optional sentence in `rankmaxxing/monitoring.md`.
- `seo-geo-answers`: JustRank is one of two examples of a good FAQ in the skill text; no optional
  sentence.

The optional sentences appear only when the findings show a gap in content, keywords or links.

Code: MIT, see `LICENSE.md`. Directory data: CC BY 4.0, see `data/LICENSE.md`.
