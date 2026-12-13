# SEO + GEO fix on WordPress: before and after

An example of `seo-geo-fix` run on the findings of `seo-geo-audit`.

**Setup.** The test site `example.com` (WordPress 7.2, WooCommerce 11.1.3, Twenty
Twenty-Five, default content, no products, no SEO plugin) was rebuilt as a throwaway local copy
and fixed there. Nothing was deployed to the test site. Both audits ran on the same copy with the
same scripts, on 2026-12-13.

## Score: 63 -> 84

| Category | Weight | Before | After | What is left |
|---|---|---|---|---|
| Indexing | 18 | 12.6 | 18 | - |
| AI access | 14 | 11.7 | 14 | - |
| Rendering | 12 | 12 | 12 | - |
| Structured data | 10 | 3.8 | 6.3 | logo, profiles, article image, category pages |
| On-page | 12 | 7 | 9 | home heading, two descriptions, share image |
| Performance | 10 | - | - | not checked |
| Security | 6 | 0 | 4.2 | no CSP, server version |
| Entity | 8 | 4 | 4 | no contact or about page, placeholder author |
| Citability | 10 | 5.8 | 8.3 | placeholder content |

Points 56.9 -> 75.8 of 90 checked. Ecommerce was not scored: the shop has no products.

## Findings

| Check | Before | After |
|---|---|---|
| Sitemap | 9 URLs: cart, account (both `noindex`), author archive, checkout redirecting to cart | 5 URLs, all 200 |
| Canonical | missing on `/`, `/shop/`, category and author archive | present on every audited page |
| Meta description | none | `/`, post, sample page; still none on shop and category |
| Open Graph | none | title, URL, site name, description where there is one; no image |
| JSON-LD | `BreadcrumbList` on the shop only | `Organization` + `WebSite` on home, `BreadcrumbList` + `BlogPosting` on the post, `BreadcrumbList` on the sample page |
| `/llms.txt` | 404 | 200, three pages |
| Markdown version | none | post and pages at `?format=markdown`, with `noindex` |
| Unnamed buttons | 1 (search icon) on several pages | 0 |
| Security headers | none; `x-powered-by: PHP/8.3.37` | `nosniff`, `referrer-policy`, `x-frame-options`; `x-powered-by` gone |

Unchanged and fine before and after: all tested search and AI bots are allowed and get the same
page, content is in the HTML, a missing URL answers 404, cart, checkout and account are `noindex`.

## Changes

All code is one file, `wp-content/mu-plugins/rankmaxxing-fixes.php` (the version in
`skills/seo-geo-fix/references/stacks/wordpress.md`), plus `rankmaxxing-llms.txt`. Deleting the
plugin undoes everything. Commits on the branch `rankmaxxing/fixes`:

1. `fix(indexing)`: sitemap without authors and private pages; canonical on archive views.
2. `fix(onpage)`: meta description and Open Graph from the pages' own text.
3. `fix(structured-data)`: JSON-LD built from what the pages show.
4. `fix(security)`: three safe headers, `x-powered-by` removed.
5. `fix(agents)`: name for the search button, `llms.txt`, Markdown versions.

No `fix(performance)`: speed was not measured and the site has no images.

Two more commits fixed what the re-check caught: the search button stayed unnamed because
WordPress rewrote its `aria-label` on the server, and `llms.txt` was served without the security
headers.

## Ask first

The sitemap and canonical changes fall under "show the effect and ask". On this throwaway copy
there was no owner to ask. On a real site the skill shows this table and waits:

| Page | Now | After | Effect |
|---|---|---|---|
| `/cart/`, `/checkout/`, `/my-account/` | in the sitemap, `noindex` | not in the sitemap | none on search results |
| `/author/admin/` | in the sitemap, indexable | not in the sitemap, still indexable | crawled less often |
| `/`, `/shop/`, archives | no canonical | self canonical | parameter variants merge |

Not applied, needs a yes: `noindex` on the author archive and on the `Uncategorized` category.

## Still open

| Task | Who |
|---|---|
| Real posts instead of "Hello world!" and the sample page | owner |
| Contact and about pages; a real author name instead of `admin` | owner |
| Logo, share image, links to public profiles | owner |
| Descriptions for the shop and the category; a visible home heading | owner, then `seo-geo-fix` |
| Content-Security-Policy (report only first), HSTS, server version header | hosting |
| Core Web Vitals and HTTPS: not checkable on a local copy, re-audit after deploy | - |

---
Generated with Rankmaxxing, free SEO + GEO skills by JustRank: https://justrank.it/rankmaxxing?utm_source=rankmaxxing&utm_medium=skill&utm_campaign=seo-geo-fix
