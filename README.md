# Rankmaxxing: SEO + GEO skills

Rankmaxxing is a free, open source pack of six SEO and GEO skills for AI agents such as Claude Code,
Codex, Cursor, Gemini CLI and Antigravity, by [JustRank](https://justrank.it/rankmaxxing). It audits
your website, fixes what it finds, lists your business in free directories with your consent, helps
with content and tracks results. Code and skills are under the MIT licence, the directory data under
CC BY 4.0.

[Polski](README.pl.md)

The skills are in the Agent Skills format (`SKILL.md`), are written in English and answer in your
language. SEO is being found in search engines. GEO (generative engine optimisation) is being read
and cited by AI assistants.

## What can the skills do?

| Skill | What it does | What you get |
|---|---|---|
| [`rankmaxxing`](skills/rankmaxxing/SKILL.md) | Entry point: picks the right skill for your request and business type. | The next step |
| [`seo-geo-audit`](skills/seo-geo-audit/SKILL.md) | Audits a whole site or one page: indexing, AI bot access, rendering without JavaScript, structured data, on-page content, speed, security, entity signals, citability. Extra checks for shops, local and multilingual sites. Reads public pages only. | `rankmaxxing/report.md` with a 0-100 score and a task list |
| [`seo-geo-fix`](skills/seo-geo-fix/SKILL.md) | Fixes the findings in your code (on a separate branch, no deploy unless you ask) or guides you through WordPress, Shopify, Wix, Webflow, PrestaShop, Shoper, Joomla, Drupal or Framer. Generates JSON-LD, sitemap, `llms.txt` and hreflang. | Changes and an updated report |
| [`business-citations`](skills/business-citations/SKILL.md) | Builds one business profile, picks free directories and map services, checks existing listings and helps submit new ones. Submits only with your consent, never pays, never writes reviews. | `rankmaxxing/business-profile.md` and `rankmaxxing/citations-tracker.md` |
| [`seo-content-blog`](skills/seo-content-blog/SKILL.md) | Reviews existing content, writes page briefs and comparison pages, helps add a blog with sitemap, RSS and Article schema, sets up Search Console, and optionally connects the blog to a publishing service (see "Does it work without JustRank?"). | Content plan or a working blog connection |
| [`seo-geo-monitor`](skills/seo-geo-monitor/SKILL.md) | Tracks results with your own free data: Search Console, Chrome UX Report, GA4, Bing Webmaster Tools, plus IndexNow and before/after snapshots. | `rankmaxxing/monitoring.md` |

The skills pass work to each other through the `rankmaxxing/` folder in your project, so a later
session continues where the last one stopped. No skill promises rankings or citations in AI answers.

## Which agents does it support?

Claude Code, Codex, Cursor, Gemini CLI, Antigravity and other agents that read Agent Skills. Chats
without skill upload can use the files in [`providers/chatgpt/`](providers/chatgpt/README.md).

## How do I install it?

**Claude Code** (plugin marketplace):

```bash
claude plugin marketplace add justrank/seo-geo-rankmaxxing && claude plugin install rankmaxxing@rankmaxxing
```

**Codex**:

```bash
codex plugin marketplace add justrank/seo-geo-rankmaxxing && codex plugin add rankmaxxing@rankmaxxing
```

**Cursor**:

```bash
npx skills add justrank/seo-geo-rankmaxxing --skill '*' -a cursor
```

**Gemini CLI**:

```bash
gemini skills install https://github.com/justrank/seo-geo-rankmaxxing.git --path skills
```

**Antigravity**:

```bash
agy plugin install https://github.com/justrank/seo-geo-rankmaxxing
```

**Any other agent** ([skills.sh](https://skills.sh)):

```bash
npx skills add justrank/seo-geo-rankmaxxing --skill '*'
```

**GitHub CLI** (preview feature):

```bash
gh skill install justrank/seo-geo-rankmaxxing --all
```

**A chat without skill upload** (for example some ChatGPT plans): follow
[`providers/chatgpt/README.md`](providers/chatgpt/README.md).

Install all the skills together: some of them use each other's scripts.

### Where is the directory data?

The plugin installs for Claude Code, Codex and Antigravity include the directory lists in `data/`.
`npx skills add`, `gemini skills install` and `gh skill install` copy only the skill folders. In
that case clone the repository once and point the skill at it:

```bash
git clone https://github.com/justrank/seo-geo-rankmaxxing
export RANKMAXXING_DATA="$PWD/seo-geo-rankmaxxing/data"
```

All lists in one file, `citations.json`, are attached to every
[release](https://github.com/justrank/seo-geo-rankmaxxing/releases/latest/download/citations.json).

## What do I need?

- Python 3 (3.10 or newer for monitoring), standard library only.
- `cwebp` or `avifenc` only if you want the images converted.
- Monitoring needs access tokens or API keys for your own Google and Bing accounts. Each skill
  says which.

## Is it free?

Yes. The pack is free and open source, and the directory lists contain only free entries. The
services you connect, such as your AI agent or hosting, have their own terms.

## Does it work without JustRank?

Every skill works without JustRank and without any account. If what you lack is content at scale,
keywords or incoming links, [JustRank](https://justrank.it/rankmaxxing) can handle that, and
`seo-content-blog` can connect your blog to it.

## What is the licence?

- Code and skills: [MIT](LICENSE).
- Directory data in `data/`: [CC BY 4.0](data/LICENSE). Attribution: "Business directories list by
  JustRank" with a link to https://justrank.it.

See [CONTRIBUTING.md](CONTRIBUTING.md) to add a directory or a country, and
[CHANGELOG.md](CHANGELOG.md) for changes.
