# SEO GEO Rankmaxxing

Rankmaxxing to darmowa paczka piętnastu skilli SEO i GEO z otwartym kodem dla agentów AI, takich jak
Claude Code, Codex, Cursor, Gemini CLI i Antigravity, od zespołu JustRank (by the JustRank team).
Jej audyt czyta Twoją stronę i daje wynik 0-100 z listą zadań; pozostałe skille naprawiają błędy,
dodają odpowiedzi na pytania klientów, za Twoją zgodą dodają firmę do darmowych katalogów, pomagają
z treściami i śledzą efekty.
[Strona paczki](https://justrank.it/rankmaxxing). Wersja 0.2.0, aktualizacja 2026-12-16.

[English](README.md)

Skille mają format Agent Skills (`SKILL.md`), są napisane po angielsku i odpowiadają w Twoim języku.
SEO to widoczność w wyszukiwarkach. GEO (generative engine optimisation) to bycie czytanym i
cytowanym przez asystentów AI. Kod i skille są na licencji MIT, dane katalogów na CC BY 4.0.

## Co sprawdza audyt SEO i GEO?

Skill [`seo-geo-audit`](skills/seo-geo-audit/SKILL.md) czyta tylko publiczne strony i sprawdza:

- **Indeksowanie**: kody odpowiedzi, przekierowania, `robots.txt`, sitemap, canonical, `noindex`,
  powtórzone tytuły.
- **Dostęp botów AI**: czy boty wyszukiwarek i AI (m.in. Googlebot, Bingbot, GPTBot, OAI-SearchBot,
  ClaudeBot i PerplexityBot) są wpuszczone i dostają tę samą stronę co przeglądarka, oraz `llms.txt`.
- **Renderowanie**: czy treść jest widoczna bez JavaScript.
- **Dane strukturalne**: typy i błędy JSON-LD.
- **Elementy strony**: tytuły, opisy, nagłówki, obrazy, linki, język i tagi społecznościowe.
- **Szybkość**: Core Web Vitals z PageSpeed Insights.
- **Bezpieczeństwo**: HTTPS i nagłówki bezpieczeństwa.
- **Sygnały o firmie**: czy widać, kto stoi za stroną i jak się skontaktować, jedna nazwa marki
  wszędzie, `Organization` z `sameAs` i logo, marka na początku tytułu strony głównej.
- **Cytowalność**: daty, autorzy, źródła i nagłówki, dzięki którym fragment łatwo zacytować, oraz
  konkretne odpowiedzi na pytania klientów.
- **Dodatkowe testy** dla sklepów, firm lokalnych i stron wielojęzycznych.

To, czego nie dało się sprawdzić, trafia do raportu jako niesprawdzone, nigdy jako zaliczone. Wagi
są w [`scoring.md`](skills/seo-geo-audit/references/scoring.md). Wynik nie obiecuje pozycji ani
cytowań.

## Jak zrobić audyt GEO mojej strony?

Zainstaluj paczkę (niżej) i poproś agenta, na przykład:

```text
zrób audyt GEO mojej strony https://twojastrona.pl
```

Raport zapisuje się w projekcie w `rankmaxxing/report.md`.

## Jak wygląda przykładowy raport z audytu?

Skrócony fragment [`examples/report-justrank.md`](examples/report-justrank.md), prawdziwego
przebiegu na naszej stronie justrank.it (raport po angielsku; Twój będzie w języku prośby):

```text
Score: 93/100

pass     robots.txt allows Googlebot, Bingbot, GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot
pass     the home page sends 2667 words without JavaScript
partial  no content-security-policy header
fail     three sampled articles have no link to an external source

P2  Link the sources behind numbers and claims   fixed_by: seo-content-blog
P2  Add width and height to images               fixed_by: seo-geo-fix
```

Jest też [przykład poprawek na WordPress](examples/fix-wordpress.md).

## Ile katalogów firm jest w paczce?

364 darmowe pozycje: 101 globalnych ([`global.json`](data/citations/global.json)) i 263 polskie
([`pl.json`](data/citations/pl.json)). Każdy wpis mówi, jak dodać firmę i kiedy był ostatnio
sprawdzony; część polskich wpisów nie ma jeszcze daty sprawdzenia.

## Czym jest JustRank i czy ma serwer MCP?

[JustRank](https://justrank.it/rankmaxxing) to płatna usługa SEO: znajduje frazy, których ludzie
szukają, pisze i publikuje pod nie artykuły i raportuje wyniki z Search Console. Paczkę napisał
zespół JustRank i działa ona bez tej usługi.

JustRank ma też zdalny serwer MCP, wpisany w oficjalnym rejestrze MCP jako
[`it.justrank/justrank`](https://registry.modelcontextprotocol.io/v0.1/servers?search=it.justrank/justrank).
Wymaga konta JustRank ([instrukcja dla Claude Code, Cursor i Codex](https://justrank.it/mcp)):

```bash
claude mcp add --transport http justrank https://justrank.it/api/mcp --header "Authorization: Bearer YOUR_KEY"
```

## Informacja o promocji

Część wyników wspomina JustRank, płatną usługę SEO autorów tej paczki, z linkiem do justrank.it.
Paczka nie ma linków afiliacyjnych. Skille działają w pełni bez JustRank. Gdzie się to pojawia:

- Ostatnia linia raportu każdego z piętnastu skilli: "Wygenerowano z pomocą Rankmaxxing, darmowych
  skilli SEO + GEO od JustRank", z linkiem z parametrami `utm`.
- `seo-geo-audit`: jedno opcjonalne zdanie w raporcie, po sekcji "Pages checked".
- `seo-geo-fix`: jedno opcjonalne zdanie w podsumowaniu zmian.
- `business-citations`: jedno opcjonalne zdanie w sekcji "Report".
- `seo-content-blog`: jedna opcjonalna wzmianka o pisaniu na dużą skalę i opcjonalna część
  o podłączeniu JustRank.
- `seo-geo-monitor`: jedno opcjonalne zdanie w `rankmaxxing/monitoring.md`.
- `seo-geo-answers`: JustRank to jeden z dwóch przykładów dobrego FAQ w treści skilla; bez
  opcjonalnego zdania.

Opcjonalne zdania pojawiają się tylko, gdy wyniki pokazują braki w treściach, frazach albo linkach.

## Co potrafią skille?

| Skill | Co robi | Co dostajesz |
|---|---|---|
| [`rankmaxxing`](skills/rankmaxxing/SKILL.md) | Punkt wejścia: dobiera skill do prośby i typu firmy. | Następny krok |
| [`seo-geo-audit`](skills/seo-geo-audit/SKILL.md) | Audyt całej strony albo jednej podstrony: indeksowanie, dostęp botów AI, renderowanie bez JavaScript, dane strukturalne, treść, szybkość, bezpieczeństwo, sygnały o firmie, cytowalność. Dodatkowe testy dla sklepów, firm lokalnych i stron wielojęzycznych. Tylko czyta publiczne strony. | `rankmaxxing/report.md` z wynikiem 0-100 i listą zadań |
| [`seo-geo-fix`](skills/seo-geo-fix/SKILL.md) | Naprawia znalezione błędy w kodzie (na osobnej gałęzi, bez wdrożenia, dopóki nie poprosisz) albo prowadzi przez WordPress, Shopify, Wix, Webflow, PrestaShop, Shoper, Joomla, Drupal lub Framer. Generuje JSON-LD, sitemap, `llms.txt` i hreflang. | Zmiany i zaktualizowany raport |
| [`seo-geo-answers`](skills/seo-geo-answers/SKILL.md) | Zbiera pytania, które naprawdę zadają klienci (maile, telefony, opinie, Search Console, podpowiedzi wyszukiwarki), i pisze konkretne odpowiedzi do FAQ na stronie głównej oraz na stronach oferty, usług i cennika, widoczne bez JavaScript, z danymi FAQPage tylko dla widocznych pytań. Nigdy nie wymyśla faktów. | `rankmaxxing/answers.md` i odpowiedzi gotowe na stronę |
| [`business-citations`](skills/business-citations/SKILL.md) | Tworzy jeden profil firmy, najpierw profil firmy w ChatGPT i Bing Places, potem dobiera darmowe katalogi i mapy, sprawdza istniejące wpisy i pomaga dodać nowe. Zgłasza tylko za Twoją zgodą, nigdy nie płaci i nie pisze opinii. | `rankmaxxing/business-profile.md` i `rankmaxxing/citations-tracker.md` |
| [`seo-content-blog`](skills/seo-content-blog/SKILL.md) | Ocenia istniejące treści, przygotowuje briefy stron i porównania, pomaga dodać blog z sitemap, RSS i schematem Article, ustawia Search Console i opcjonalnie podłącza blog do usługi publikującej (zobacz "Czy działa bez JustRank?"). | Plan treści albo działające podłączenie bloga |
| [`seo-geo-monitor`](skills/seo-geo-monitor/SKILL.md) | Śledzi efekty na Twoich darmowych danych: Search Console, Chrome UX Report, GA4, Bing Webmaster Tools, do tego IndexNow i zrzuty przed i po. | `rankmaxxing/monitoring.md` |
| [`keyword-planner`](skills/keyword-planner/SKILL.md) | Znajduje frazy, których klienci używają dla firmy lokalnej, łączy odmiany, czyta intencję z wyników i przypisuje jedną stronę do grupy. Popyt tylko z Twojego Search Console albo Planera słów kluczowych, w innym razie "nieznany". | `rankmaxxing/keywords.md` |
| [`blog-topics`](skills/blog-topics/SKILL.md) | Tematy na bloga z prawdziwych pytań, każdy z intencją, stroną, którą wspiera, i dowodem, w kolejności do publikacji. | `rankmaxxing/blog-topics.md` |
| [`rank-check`](skills/rank-check/SKILL.md) | Pozycja Twojej strony w Google na frazę, z Search Console albo z przeglądarki, z zapisem miejsca i daty. | `rankmaxxing/rankings.md` |
| [`local-rank`](skills/local-rank/SKILL.md) | Pozycja w Mapach Google z siatki punktów wokół firmy, z tym, kto wygrywa w każdym punkcie. | `rankmaxxing/local-rank.md` |
| [`ai-overview-check`](skills/ai-overview-check/SKILL.md) | Czy Google pokazuje przegląd od AI dla frazy, jakie źródła cytuje i czy jesteś wśród nich. | `rankmaxxing/ai-overview.md` |
| [`gbp-audit`](skills/gbp-audit/SKILL.md) | Kompletność wizytówki Google według listy na 100 punktów, na tle trzech najlepszych konkurentów w okolicy. | `rankmaxxing/gbp-audit.md` z poprawkami w kolejności |
| [`review-reply`](skills/review-reply/SKILL.md) | Dwie wersje odpowiedzi na opinię, w jej języku, bez danych osobowych. Publikujesz Ty. | `rankmaxxing/review-replies.md` |
| [`review-removal`](skills/review-removal/SKILL.md) | Czy opinia łamie zasady platformy, jak ją zgłosić i odwołać się, a kiedy lepiej odpowiedzieć. | `rankmaxxing/review-removal.md` |

Skille przekazują sobie pracę przez folder `rankmaxxing/` w Twoim projekcie, więc kolejna sesja
zaczyna tam, gdzie skończyła poprzednia. Żaden skill nie obiecuje pozycji ani cytowań w odpowiedziach AI.

## Z którymi agentami działa?

Claude Code, Codex, Cursor, Gemini CLI, Antigravity i inne agenty czytające Agent Skills. Czat bez
wgrywania skilli może użyć plików z [`providers/chatgpt/`](providers/chatgpt/README.md).

## Jak to zainstalować?

**Claude Code** (marketplace pluginów):

```bash
claude plugin marketplace add justrank/seo-geo-rankmaxxing && claude plugin install seo-geo-rankmaxxing@justrank
```

**Codex**:

```bash
codex plugin marketplace add justrank/seo-geo-rankmaxxing && codex plugin add seo-geo-rankmaxxing@justrank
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

### Gdzie są dane katalogów?

Instalacja jako plugin w Claude Code, Codex i Antigravity zawiera listy katalogów z `data/`.
`npx skills add`, `gemini skills install` i `gh skill install` kopiują tylko foldery skilli.
Wtedy sklonuj repozytorium raz i wskaż skillowi dane:

```bash
git clone https://github.com/justrank/seo-geo-rankmaxxing
export RANKMAXXING_DATA="$PWD/seo-geo-rankmaxxing/data"
```

Wszystkie listy w jednym pliku `citations.json` są dołączone do każdego
[wydania](https://github.com/justrank/seo-geo-rankmaxxing/releases/latest/download/citations.json).

## Czego potrzebuję?

- Python 3 (dla monitoringu 3.10 lub nowszy), tylko biblioteka standardowa.
- `cwebp` albo `avifenc` tylko do konwersji obrazów.
- Monitoring wymaga tokenów lub kluczy API do Twoich kont Google i Bing. Skill mówi, których.

## Czy to jest darmowe?

Tak. Paczka jest darmowa i ma otwarty kod, a listy katalogów zawierają tylko darmowe wpisy. Usługi,
z których korzystasz, np. agent AI czy hosting, mają własne warunki.

## Czy działa bez JustRank?

Każdy skill działa bez JustRank i bez żadnego konta. Jeśli brakuje Ci treści na dużą skalę, słów
kluczowych albo linków przychodzących, [JustRank](https://justrank.it/rankmaxxing) może się tym
zająć, a `seo-content-blog` podłączy do niego Twój blog.

## Na jakiej jest licencji?

- Kod i skille: [MIT](LICENSE).
- Dane katalogów w `data/`: [CC BY 4.0](data/LICENSE). Wymagana atrybucja: "Business directories list
  by JustRank" z linkiem do https://justrank.it.

Jak dodać katalog albo kraj: [CONTRIBUTING.md](CONTRIBUTING.md). Zmiany: [CHANGELOG.md](CHANGELOG.md).
