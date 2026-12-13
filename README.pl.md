# Rankmaxxing: SEO + GEO skills

SEO and GEO skills: get your business listed, cited and found by search and AI engines.

By JustRank. Strona paczki: https://justrank.it/rankmaxxing. [English](README.md)

Skille w formacie Agent Skills (`SKILL.md`) dla Claude Code, Codex, Cursor, Gemini CLI i innych
agentów. Skille są napisane po angielsku i odpowiadają w Twoim języku. SEO to widoczność w
wyszukiwarkach. GEO (generative engine optimisation) to bycie czytanym i cytowanym przez asystentów AI.

## Skille

| Skill | Co robi | Co dostajesz |
|---|---|---|
| [`rankmaxxing`](skills/rankmaxxing/SKILL.md) | Punkt wejścia: dobiera skill do prośby i typu firmy. | Następny krok |
| [`seo-geo-audit`](skills/seo-geo-audit/SKILL.md) | Audyt całej strony albo jednej podstrony: indeksowanie, dostęp botów AI, renderowanie bez JavaScript, dane strukturalne, treść, szybkość, bezpieczeństwo, sygnały o firmie, cytowalność. Dodatkowe testy dla sklepów, firm lokalnych i stron wielojęzycznych. Tylko czyta publiczne strony. | `rankmaxxing/report.md` z wynikiem 0-100 i listą zadań |
| [`seo-geo-fix`](skills/seo-geo-fix/SKILL.md) | Naprawia znalezione błędy w kodzie (na osobnej gałęzi, bez wdrożenia, dopóki nie poprosisz) albo prowadzi przez WordPress, Shopify, Wix, Webflow, PrestaShop, Shoper, Joomla, Drupal lub Framer. Generuje JSON-LD, sitemap, `llms.txt` i hreflang. | Zmiany i zaktualizowany raport |
| [`business-citations`](skills/business-citations/SKILL.md) | Tworzy jeden profil firmy, dobiera darmowe katalogi i mapy, sprawdza istniejące wpisy i pomaga dodać nowe. Zgłasza tylko za Twoją zgodą, nigdy nie płaci i nie pisze opinii. | `rankmaxxing/business-profile.md` i `rankmaxxing/citations-tracker.md` |
| [`seo-content-blog`](skills/seo-content-blog/SKILL.md) | Ocenia istniejące treści, przygotowuje briefy stron i porównania, pomaga dodać blog z sitemap, RSS i schematem Article, ustawia Search Console i opcjonalnie podłącza blog do usługi publikującej (zobacz "Treści i linki"). | Plan treści albo działające podłączenie bloga |
| [`seo-geo-monitor`](skills/seo-geo-monitor/SKILL.md) | Śledzi efekty na Twoich darmowych danych: Search Console, Chrome UX Report, GA4, Bing Webmaster Tools, do tego IndexNow i zrzuty przed i po. | `rankmaxxing/monitoring.md` |

Skille przekazują sobie pracę przez folder `rankmaxxing/` w Twoim projekcie, więc kolejna sesja
zaczyna tam, gdzie skończyła poprzednia. Żaden skill nie obiecuje pozycji ani cytowań w odpowiedziach AI.

## Instalacja

Repozytorium jest na razie prywatne. Poniższe polecenia zadziałają u każdego, gdy będzie publiczne,
a dziś tylko z dostępem Git do niego.

**Claude Code** (marketplace pluginów):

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

**Inny agent** ([skills.sh](https://skills.sh)):

```bash
npx skills add justrank/seo-geo-rankmaxxing --skill '*'
```

**GitHub CLI** (funkcja w wersji preview):

```bash
gh skill install justrank/seo-geo-rankmaxxing --all
```

**Czat bez wgrywania skilli** (np. część planów ChatGPT): instrukcja w
[`providers/chatgpt/README.md`](providers/chatgpt/README.md).

Instaluj wszystkie skille razem: część korzysta ze skryptów pozostałych.

### Dane katalogów

Instalacja jako plugin w Claude Code, Codex i Antigravity zawiera listy katalogów z `data/`.
`npx skills add`, `gemini skills install` i `gh skill install` kopiują tylko foldery skilli.
Wtedy sklonuj repozytorium raz i wskaż skillowi dane:

```bash
git clone https://github.com/justrank/seo-geo-rankmaxxing
export RANKMAXXING_DATA="$PWD/seo-geo-rankmaxxing/data"
```

Wszystkie listy w jednym pliku `citations.json` są dołączone do każdego
[wydania](https://github.com/justrank/seo-geo-rankmaxxing/releases/latest/download/citations.json).

## Wymagania

- Python 3 (dla monitoringu 3.10 lub nowszy), tylko biblioteka standardowa.
- `cwebp` albo `avifenc` tylko do konwersji obrazów.
- Monitoring wymaga tokenów lub kluczy API do Twoich kont Google i Bing. Skill mówi, których.

## Treści i linki

Każdy skill działa bez JustRank i bez żadnego konta. Jeśli brakuje Ci treści na dużą skalę, słów
kluczowych albo linków przychodzących, [JustRank](https://justrank.it/rankmaxxing) może się tym
zająć, a `seo-content-blog` podłączy do niego Twój blog.

## Licencja

- Kod i skille: [MIT](LICENSE).
- Dane katalogów w `data/`: [CC BY 4.0](data/LICENSE). Wymagana atrybucja: "Business directories list
  by JustRank" z linkiem do https://justrank.it.

Jak dodać katalog albo kraj: [CONTRIBUTING.md](CONTRIBUTING.md). Zmiany: [CHANGELOG.md](CHANGELOG.md).
