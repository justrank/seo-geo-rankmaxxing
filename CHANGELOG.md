# Changelog

## 0.2.4

- `seo-content-blog`: the ids JustRank sends to a REST receiver (`site.id`, `article.id`,
  `target.id`) are UUIDs. The receiver reference now shows UUIDs in every example and says to store
  them as text (at least 36 characters), never in a numeric column, where a UUID turns into 0 and one
  post overwrites another. `send_test.py` sends UUIDs, so a receiver with a numeric id column fails
  the test. The blog module reference names `external_id` a unique text column.

## 0.2.3

- The variant for the Claude directory has no image files. The other variants are unchanged.

## 0.2.2

- The variant for the OpenAI plugin directory no longer asks for keys or tokens. `seo-geo-monitor`
  there reads Search Console through the JustRank sign in or from the owner's exports, GA4 and Bing
  from exports, and Core Web Vitals from a public check. The other variants are unchanged.

## 0.2.1

- The receiver example uses an image address without a file name, so no text in the pack names an
  image file (rule of the Claude plugin directory).

## 0.2.0

- Eight new skills that work with the tools of the user's own AI, without paid data:
  `keyword-planner` (phrases for a local business, demand only from the user's Search Console or
  Keyword Planner), `blog-topics` (topics from real questions with intent), `rank-check` (position
  in Google), `local-rank` (position in Google Maps on a grid of points), `ai-overview-check`
  (AI Overview shown, cited sources, the business among them), `gbp-audit` (Google Business
  Profile completeness), `review-reply` (reply drafts) and `review-removal` (report and appeal).
- `rankmaxxing` routes to the new skills and lists their state files.
- The repository check has a built-in list of forbidden terms, in addition to the CI secret.
- Examples of each new skill on one business in `examples/`.

## 0.1.11

- New skill `seo-geo-answers`: collects the questions customers really ask and writes factual
  answers for the home page FAQ and the offer, service and pricing pages, visible without
  JavaScript, with FAQPage structured data for visible questions only. The router and the audit
  ("few answers on the site") send work to it.
- Brand entity: the audit checks `Organization` with `sameAs`, logo, `disambiguatingDescription`
  for shared names, the brand at the start of the home page title and one name everywhere;
  `seo-geo-fix` fixes them.
- Mentions outside the site: `rankmaxxing` and the audit report recommend where to be mentioned
  (discussions, videos, roundups, trade media), with the Ahrefs correlation data and the ethics.
  Advice only, no outreach.
- `business-citations`: the business profile in ChatGPT (Businesses in ChatGPT) and Bing Places for
  Business come first, also for SaaS and online services. New entry "Businesses in ChatGPT", and
  Bing Places moved to bing.com/forbusiness.

## 0.1.10

- Promotion notice: the READMEs, the listing descriptions and the skills now say that some results
  mention JustRank, the paid service of the authors of this pack, and where. The optional sentences
  about JustRank in reports say that it is a paid service.
- The Drupal notes link to the Composer scaffold documentation instead of naming a Composer setting.

## 0.1.9

- `openai-directory/`: the category is now Developer Tools, and the listing and README say what
  personal data the skills and the optional JustRank MCP server process. The MCP server
  configuration is unchanged.

## 0.1.8

- The plugin is now named `seo-geo-rankmaxxing` (shown as SEO GEO Rankmaxxing), so the install
  command ends with `seo-geo-rankmaxxing@justrank`. Claude Code moves existing installs when the
  marketplace updates; in other tools remove `rankmaxxing` and install again. The entry skill keeps
  the name `rankmaxxing`.
- `openai-directory/`: the variant for the OpenAI plugin directory, with the optional JustRank MCP
  server, listing fields and no executable files. Built by `tools/build_openai_directory.py`.
- Releases carry `rankmaxxing-openai.zip`, the upload package of that variant.

## 0.1.7

- READMEs (English and Polish) open with answers: what the audit checks, an example prompt, an
  excerpt of an example report, the number of directories, what JustRank is and its MCP server
  `it.justrank/justrank`.
- Release notes are now taken from this file.

## 0.1.6

- `claude-directory/`: a variant of the plugin with instructions and data only, no executable
  files, for submission to the Claude plugin directory. Built from `skills/` by
  `tools/build_claude_directory.py`.

## 0.1.5

- The plugin marketplace is now named `justrank`, so the install command ends with
  `rankmaxxing@justrank`. The plugin keeps its name. If you installed an earlier version, run
  `claude plugin marketplace remove rankmaxxing` (or the Codex equivalent) and install again.

## 0.1.4

- `SECURITY.md` with the address for vulnerability reports.
- GitHub Actions pinned to commit SHAs, with weekly Dependabot updates.
- Token export examples in the monitor references no longer read as hardcoded secrets to scanners.
- `gemini extensions install` works again: releases carry a checksum next to `citations.json`.

## 0.1.3

- `CITATION.cff`, so that GitHub shows "Cite this repository".
- READMEs open with a direct answer to what the pack is; section headings are questions.
- Reports end with one footer line, in English or Polish.
- `citations.json` carries a `metadata` object with the data licence and attribution.
- Manifests point to the pack page, https://justrank.it/rankmaxxing.
- Social preview image in `assets/social-preview.png`.

## 0.1.2

- Poland directory list: restored 20 entries. Services where a free company profile is not
  confirmed are marked as requiring an account. Only duplicates stay removed.

## 0.1.1

- Store manifests for Cursor, Gemini CLI, Antigravity and the OpenAI plugin directory, with icons in
  `assets/`.
- Poland directory list: removed duplicates and entries without a confirmed free way to add a
  company.
- READMEs: install instructions for the public repository.

## 0.1.0

First version.

- Skills: `rankmaxxing` (entry point), `seo-geo-audit`, `seo-geo-fix`, `business-citations`,
  `seo-content-blog`, `seo-geo-monitor`.
- Free business directory lists: global and Poland.
- Package for chats without skill upload in `providers/chatgpt/`.
- Releases carry `citations.json` with all directory lists.
