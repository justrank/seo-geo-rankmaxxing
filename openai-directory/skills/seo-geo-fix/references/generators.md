# Generators

Build these from facts the user or the site gave you. Never invent a value.

## JSON-LD

`"@context": "https://schema.org"` and an `@type` (a more specific subtype is fine).

| Type | Required facts |
|---|---|
| Organization | `name`, `url` |
| LocalBusiness | `name`, `address`, `telephone`, `url` |
| WebSite | `name`, `url` |
| BreadcrumbList | items with `name` and `url` |
| Article | `headline`, `author`, `datePublished` |
| FAQPage | questions with `question` and `answer` |
| Product | `name`, `offers` with `price` and `priceCurrency` |

Nest addresses as `PostalAddress`, coordinates as `GeoCoordinates`, authors as `Person`, publishers
as `Organization`, brands as `Brand`. `aggregateRating` only with `ratingValue` and `reviewCount`
or `ratingCount`, and only for ratings the page shows. Inside an HTML script tag write every `<`
as `<`.

## Sitemap

`urlset` with namespace `http://www.sitemaps.org/schemas/sitemap/0.9`. Absolute URLs on the site's
own host, no `#` fragments, no duplicates, XML escaped. `lastmod` (YYYY-MM-DD) only when the date
of the last real change is known. Above 50,000 URLs split into several files and add a sitemap
index that lists them.

## llms.txt

```text
# Site name

> One or two true sentences about the site.

## Pages

- [Title](https://example.com/page): short note

## Optional

- [Title](https://example.com/less-important)
```

The description line is required. `Optional` goes last. Use absolute URLs, one line per entry, and
round brackets instead of square ones inside titles and notes.

## hreflang

One `<link rel="alternate" hreflang="..." href="...">` per language version, with absolute URLs.
Codes are language, optionally script and region (`pl`, `pt-BR`, `zh-Hant-TW`); `en-UK` is wrong,
use `en-GB`. Add `x-default`: the one the user names, else the English version, else the first.
Every version carries the same full set, including itself.

## Images

Convert PNG and JPEG to WebP (quality 80) or AVIF (quality 60) with an image tool that is already
installed; ask before installing one. Write copies and never overwrite originals. Skip `.git`,
`node_modules` and `vendor`. If two files share a name stem, keep the old extension in the new name.
Discard a copy that is not smaller than the original.
