# Static HTML

Find out if the `.html` files are the source or a generator's output. Edit the source, never the
build folder.

- **Head** of every page: unique `<title>`, meta description, canonical (absolute), Open Graph,
  `<html lang>`, viewport.
- **robots.txt, sitemap.xml, llms.txt**: files in the web root. write them as described in `../generators.md`; take `lastmod` from real file history.
- **JSON-LD**: paste the generated script tag before `</head>`.
- **hreflang**: one set of tags per page group; the same tags on every version.
- **Markdown versions**: `page.md` next to `page.html`, linked with
  `<link rel="alternate" type="text/markdown" href="page.md">`.
- **Redirects** (with a yes) and **headers**: the host's configuration file or panel
  (`.htaccess`, server config, `_redirects`, `_headers` or similar). Check which one the host reads.
- **Images**: make WebP copies, then `<picture>` or changed `src`, with `width` and `height`.

Verify by serving the folder with any local static server and reading the pages.
