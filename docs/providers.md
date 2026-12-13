# AI providers: formats and stores

Checked on 2026-12-13 against vendor documentation and web search. Stores change often, so check the
linked page again before publishing. "Reads skills" means the Agent Skills format (`SKILL.md`)
without conversion. "Free" is the cost of publishing or installing, not of the model subscription.

| Provider | Format and public store | Free | Reads skills | To build |
|---|---|---|---|---|
| ChatGPT, Codex | Plugin directory (skills, MCP apps). Submit a ZIP at platform.openai.com/plugins | No fee found; identity verification and review | Yes. Skill upload is documented for Business, Enterprise, Healthcare and Edu; personal plans unclear | Upload `rankmaxxing-openai.zip` from the release (`openai-directory/`). Skills-only submissions are not accepted (seen 2026-12-13), so the package declares the optional JustRank MCP server. `providers/chatgpt/` for plans without upload |
| ChatGPT custom GPTs, GPT Store | Retired on 2026-12-11, replaced by plugins | - | - | Nothing |
| Gemini app | Skills upload (web, Mac). No public gallery. Personal Gems are removed on 2026-12-17 | Yes | Yes | Nothing |
| Gemini CLI | Extension gallery, indexes public GitHub repositories with the topic `gemini-cli-extension` | Yes | Yes | Done: `gemini-extension.json`; the gallery needs the topic |
| Antigravity (successor of Gemini CLI for individuals) | Plugins from a Git URL, curated marketplace | Yes | Yes | Nothing to install: the Claude plugin is converted. Listing manifest: `.antigravity-plugin/plugin.json` |
| Microsoft 365 Copilot, Copilot Studio | Skill upload in Copilot Studio (preview). Public plugins through Microsoft Marketplace | No fee found; verified publisher in Partner Center | Yes | Plugin package for Marketplace; nothing for upload |
| GitHub Copilot | No own store for skills. `gh skill install OWNER/REPO SKILL` (preview) | Yes | Yes | Nothing |
| Cursor, renamed Grok Build on 2026-11-30 | Marketplace at cursor.com/marketplace/publish, manual review, open source only | Yes | Yes | Done: `.cursor-plugin/`; submit in the form |
| Grok Build (terminal) | github.com/xai-org/plugin-marketplace: pull request with a pinned commit | Yes | Yes, also Claude Code marketplaces | Catalog entry in that repository |
| Grok app | Skill upload not documented | - | Not confirmed | Nothing; `providers/chatgpt/` files work as project files |
| Windsurf (now Devin Desktop) | No store found | Yes | Yes | Nothing |
| Perplexity Computer | Upload of a ZIP or one `.md`, max 20 MB and 100 files. No public store found | Upload is part of the product | Yes | One ZIP per skill |
| Mistral Vibe (formerly Le Chat) | Private or workspace sharing. No public store found | Yes | Yes | Nothing |
| Zed | No own store, uses skills.sh | Yes | Yes | Nothing |
| JetBrains (Junie) | Curated repository github.com/JetBrains/skills | Yes | Yes | Pull request, if they accept third parties (not confirmed) |
| Cline | `.cline/skills/` | Yes | Yes | Nothing |
| Roo Code | Reported as shut down in May 2026 (one source, not confirmed) | - | Yes | Nothing |
| Kiro | Skill import from a public GitHub repository | Yes | Yes | Nothing; root `plugin.json` for a power |
| skills.sh (all agents) | Registry ranked by installs from `npx skills add OWNER/REPO` | Yes | Yes | Nothing |

## Conclusions

- Almost every provider loads the skills as they are, so there is no per-editor rules file and no
  separate GPT or Gem version.
- The one generated package is `providers/chatgpt/` (`python3 tools/build_providers.py`), for chats
  that accept only instructions and files.
- The repository is public, so Git based installs work for everyone.
- Uploading `business-citations` alone needs a copy of `data/` inside its folder in the ZIP. The
  whole pack already contains it.

## Tried locally on 2026-12-13

Run against a local checkout, with nothing published.

| Tool | Command | Result |
|---|---|---|
| GitHub CLI | `gh skill publish --dry-run` | Passes; warns that the skills have no `license` field |
| GitHub CLI | `gh skill install . --from-local --all` | All skills installed |
| Antigravity | `agy plugin install .` | All skills and `data/` installed from the Claude plugin |
| Codex | `codex plugin marketplace add .`, `codex plugin add seo-geo-rankmaxxing@justrank` | Installed and enabled |
| Grok Build | `grok plugin validate .` | Manifest valid |
| Claude Code | `claude plugin validate .` | Passes |
| Antigravity | `agy plugin validate .` | Passes; warns that root `plugin.json` is ignored in favour of `.antigravity-plugin/` |
| Cursor | `validate-template.mjs` from github.com/cursor/plugin-template | Passes |
| Gemini CLI | `gemini extensions validate .` | Passes |

The `providers/chatgpt/` package has not been tried in ChatGPT.

## Sources

- https://developers.openai.com/plugins/deploy/submission
- https://developers.openai.com/plugins/guides/submit-claude-plugin
- https://help.openai.com/en/articles/20001066-skills-in-chatgpt
- https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq
- https://github.com/google-gemini/gemini-cli/blob/main/docs/extensions/releasing.md
- https://antigravity.google/docs/cli/plugins
- https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/publish
- https://cursor.com/docs/reference/plugins
- https://github.com/xai-org/plugin-marketplace
- https://docs.devin.ai/desktop/cascade/skills
- https://skills.sh/docs
