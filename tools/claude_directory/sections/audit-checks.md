## Running the checks

Do the checks with your own tools. `references/running-checks.md` says exactly what each check
reads and how to judge the result. When a tool of yours cannot show headers or raw HTML, offer a
short snippet from that file and run it only if the user allows it.

| Check | Gives |
|---|---|
| fetch check | status, redirects, headers, block detection, per user agent |
| robots check | robots.txt verdict per search and AI bot, sitemaps, content signals |
| sitemap check | sitemap URLs, non-200 and redirecting ones in a sample |
| page audit | title, headings, canonical, robots meta, hreflang, images, links, contact, accessibility |
| structured data check | JSON-LD blocks and their errors |
| speed check | Core Web Vitals from PageSpeed Insights |

