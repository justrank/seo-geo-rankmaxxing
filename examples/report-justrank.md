# SEO + GEO audit: justrank.it

Date: 2026-12-13 | Mode: whole site, with International | Business type: SaaS (pricing plans, sign up, docs)

This is an example of the `seo-geo-audit` output, from a live run on public pages.

## Score: 93/100

The site is open to search and AI bots, sends its content as HTML and has solid structured data.
The clearest gaps: the sampled blog articles cite no external sources, and images miss size
attributes. Performance was not checked, so it is left out of the score.

| Category | Weight | Score | Verdict |
|---|---|---|---|
| Indexing | 18 | 16.7 | good, one double redirect |
| AI access | 14 | 14 | all tested bots get the same page |
| Rendering | 12 | 12 | content is in the HTML |
| Structured data | 10 | 10 | no errors on sampled pages |
| On-page | 12 | 9.3 | long titles, image attributes |
| Performance | 10 | - | not checked |
| Security | 6 | 5.3 | no Content-Security-Policy |
| Entity | 8 | 8 | clear and consistent on the site |
| Citability | 10 | 7.5 | no external sources in articles |
| International | 10 | 10 | pl, en and x-default correct |

Points 92.8 of 100 checked.

## Findings

### Indexing

- pass: `https://justrank.it/` answers 200; a missing URL answers 404.
- pass: `http://justrank.it/` and `https://www.justrank.it/` redirect with one 301.
- partial: `http://www.justrank.it/` takes two hops (to `https://www.`, then to `https://justrank.it/`).
- pass: `robots.txt` answers 200 and blocks only `/dashboard`, `/admin`, `/horizon`, `/telescope`, `/api/`.
- pass: `sitemap.xml` is listed in robots.txt; all 150 URLs answer 200 without redirects.
- pass: sampled pages have self referencing canonicals and no `noindex`; no repeated titles.

### AI access

- pass: robots.txt allows Googlebot, Bingbot, Applebot, GPTBot, OAI-SearchBot, ChatGPT-User,
  ClaudeBot, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User, Google-Extended,
  Applebot-Extended and CCBot.
- pass: requests presenting themselves as browser, Googlebot, Bingbot, GPTBot, OAI-SearchBot,
  ClaudeBot and PerplexityBot all get 200 and the same text (17049 characters). The requests came
  from one test address, not from the bots' own networks.
- pass: `/llms.txt` answers 200 as plain text.
- note: robots.txt states no `Content-Signal`. This is optional and not scored.

### Rendering

- pass: the home page sends 2667 words without JavaScript.

### Structured data

- pass: home has `Organization` (with 6 `sameAs` profiles), `WebSite`, `VideoObject`,
  `SoftwareApplication` and `FAQPage`, without errors.
- pass: sampled articles have `BlogPosting` with author and both dates, plus `BreadcrumbList`.

### On-page

- pass: one `h1` on each sampled page, matching `lang`, Open Graph and viewport tags present, no
  image without an `alt` attribute.
- partial: titles over 60 characters: `/cennik` (62), `/darmowy-audyt-seo` (69),
  `/pozycjonowanie-w-ai` (70), `/mcp` (72).
- partial: descriptions of `/mcp` (198) and `/pozycjonowanie-w-ai` (178) are likely cut off;
  `/kontakt` (54) is short.
- partial: images without `width` and `height`: 6 of 40 on the home page, 12 of 12 on `/blog`,
  5 of 5 on each of two sampled articles. Layout shift was not measured.
- partial: 11 of 40 home page images are not WebP, AVIF or SVG. None of the home page images checked
  is over 200 KB.

### Security

- pass: HTTPS with `strict-transport-security`, no mixed content found.
- pass: `x-content-type-options`, `x-frame-options` and `referrer-policy` are set.
- partial: no `content-security-policy` header.

### Entity

- pass: contact and about pages exist; the phone number on `/kontakt` matches the structured data.
- pass: articles name the organisation as author.

### Citability

- pass: sampled articles show publish and update dates and have a table of contents built from
  question headings.
- fail: three sampled articles have no link to an external source in the article body.
- pass: page landmarks present; no unnamed links, buttons or unlabelled fields on sampled pages.
- partial: no Markdown version (`Accept: text/markdown` returns HTML).

### International

- pass: Polish and English versions have their own URLs, list each other and `x-default`, and are
  their own canonicals.

## Tasks

| # | Priority | Task | Pages | fixed_by |
|---|---|---|---|---|
| 1 | P2 | Link the sources behind numbers and claims | blog articles | seo-content-blog |
| 2 | P2 | Add `width` and `height` to images | `/`, `/blog`, article template | seo-geo-fix |
| 3 | P3 | Shorten titles to about 60 characters | `/cennik`, `/darmowy-audyt-seo`, `/pozycjonowanie-w-ai`, `/mcp` | seo-geo-fix |
| 4 | P3 | Rewrite descriptions to about 70-160 characters | `/mcp`, `/pozycjonowanie-w-ai`, `/kontakt` | seo-geo-fix |
| 5 | P3 | Serve remaining raster images as WebP or AVIF | `/` | seo-geo-fix |
| 6 | P3 | Add a Content-Security-Policy, report only first | all | seo-geo-fix |
| 7 | P3 | Redirect `http://www.` straight to `https://justrank.it/` | CDN or server | owner |
| 8 | P3 | Offer a Markdown version of content pages | articles, offer pages | seo-geo-fix |

## Not checked

- Core Web Vitals: PageSpeed Insights answered HTTP 429 (no API key, quota used up).
- Business profile, directories and reviews outside the site.
- Orphan pages: only a sample of pages was crawled.
- Whether the firewall treats the real bot networks the same way (needs server or CDN logs).

## Pages checked

`https://justrank.it/`, `/en`, `/en/cennik`, `/cennik`, `/o-nas`, `/kontakt`, `/blog`, `/blog/wszystkie`,
`/darmowy-audyt-seo`, `/mcp`, `/pozycjonowanie-w-ai`,
`/blog/czym-jest-geo-i-jak-laczy-sie-z-seo-prosty-poradnik`,
`/blog/indeksowanie-stron-jak-sprawdzic-i-przyspieszyc-w-google`,
`/blog/pozycjonowanie-stron-cena-widelki-za-skuteczne-seo` (external links only).

---
Generated with Rankmaxxing, free SEO + GEO skills by JustRank: https://justrank.it/rankmaxxing?utm_source=rankmaxxing&utm_medium=skill&utm_campaign=seo-geo-audit
