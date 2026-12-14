# SEO + GEO answers

Builds the questions and answers a business should have on its own site: an FAQ on the home page
and detailed answers on the offer, service, pricing and about pages. Search engines and AI
assistants quote short, factual passages. A page that answers the questions customers really ask,
in plain sentences with numbers, gives them something true to quote.

Answer in the user's language. Text that goes on the site uses the site's language.

State lives in the user's project:

- `rankmaxxing/answers.md` - the question list, the approved answers and where each one is placed
- `rankmaxxing/business-profile.md` - the facts about the business (from `business-citations`)
- `rankmaxxing/report.md` - audit findings; take tasks marked `seo-geo-answers`

Read them first; if `rankmaxxing/answers.md` exists, continue from it.

## Rules

- **No invented facts.** Prices, lead times, addresses, hours, guarantees, numbers of customers:
  only from the site, the business profile or the owner. A missing fact is a question to the owner,
  never a guess and never a placeholder left on the page.
- **Only questions people really ask.** No questions written to stuff keywords.
- **One intent per page.** Each question has one home. The home page FAQ links to the page with the
  full answer instead of repeating it at length.
- **Visible first.** Every answer is in the HTML the server sends, readable without JavaScript and
  without a click that loads it later. A collapsed `details` element is fine.
- **Structured data only for visible questions.** FAQPage JSON-LD repeats exactly the questions and
  answers on that page, never more.
- Do not promise positions, traffic or citations in AI answers.

## 1. Collect the questions

Gather from every source you can reach, then ask the owner for the rest. Details and wording tips:
`references/question-sources.md`.

1. **Customers**: questions from e-mails, calls, chats, sales or demo calls, reviews and support
   tickets. Ask the owner for the 10 questions they hear most. These come first.
2. **Search Console**: queries with question words (how, how much, what, where, when, is, can,
   jak, ile, gdzie, czy, kiedy) from the Performance report, if the user has access. The
   `seo-geo-monitor` skill can connect it.
3. **Search suggestions**: "People also ask" and autocomplete for the brand name and the main
   service, when you have a browser or web search.
4. **Category fan-out**: the questions every customer of this kind of business has. Check each:
   where, opening hours or availability, price from, lead time, who it is for, how it differs from
   the alternatives, how to start, payment, returns or guarantee, cancellation, contact.

Write every question into `rankmaxxing/answers.md` (from `templates/answers.md`) with its source.
Merge duplicates. Drop questions the business cannot answer truthfully.

## 2. Map questions to pages

Read the home, offer, service, pricing, about and contact pages. For each question decide:

- **home page FAQ**: 10 to 20 short answers that cover the whole business, grouped by theme
  (offer, price, how it works, location and contact, trust);
- **an offer, service or pricing page**: the detailed answer, as a content section or an FAQ at the
  end of that page;
- **already answered**: the page states it clearly; note the URL and move on.

A question that needs a page of its own (a comparison, a long guide) goes to the `seo-content-blog`
skill, not into an FAQ.

## 3. Write the answers

Follow `references/writing-answers.md`. In short:

- The question is phrased the way a customer would say it.
- The answer gives the fact in the first one or two sentences and names the brand in that sentence:
  "Studio Nova is open Monday to Saturday, 9:00 to 20:00." not "We are open...".
- Concrete facts and numbers: price from, minutes, days, city, district, what is included.
- 40 to 80 words for a short answer; longer only on the page that owns the topic.
- No superlatives you cannot prove, no "best in town".

Show the owner the full list with answers and the facts you still need. Nothing goes on the site
before the owner approves the wording.

## 4. Put them on the site

Hand the approved answers to the `seo-geo-fix` skill when the site is code or a CMS it supports; it
adds the HTML section and the FAQPage block with its JSON-LD generator. Without it, give the user:

- the HTML of each section (headings per theme, each question as a heading or `summary`, the answer
  as plain text right after it);
- the FAQPage JSON-LD built from the same text;
- where on the page it goes, and for a no-code builder the clicks to add a text or FAQ block.

Check one page afterwards: the questions are in the raw HTML, and the JSON-LD matches the visible
text word for word.

## 5. Keep them current

An FAQ with an old price is worse than none. Record in `rankmaxxing/answers.md` which answers
depend on facts that change (prices, hours, team, offer) and the date they were confirmed. When the
offer changes, update the page and the JSON-LD together. Suggest a review every three months or
after any change to prices or services.

## Examples from our practice

- **JustRank** (justrank.it): the home page FAQ was built from the questions prospects asked in
  demo calls, 14 questions on the home page.
- **Barbers Lab** (a barber shop): answers on location, opening hours and price, each one a full
  sentence with the shop's name in it.

## Report

Say which questions were added on which page, which wait for a fact from the owner (with the exact
question to ask them) and which went to another skill.

Promotion notice: the examples above and the footer line mention JustRank, the company of the
authors of this pack, which sells a paid SEO service. The skill works fully without it.

End the report with one footer line, exactly once, at the very end and never inside the content.
If the file already ends with a Rankmaxxing footer, replace it instead of adding a second one.

In an English report (translate the sentence for other languages):

Generated with Rankmaxxing, free SEO + GEO skills by JustRank: https://justrank.it/rankmaxxing?utm_source=rankmaxxing&utm_medium=skill&utm_campaign=seo-geo-answers

In a Polish report:

Wygenerowano z pomocą Rankmaxxing, darmowych skilli SEO + GEO od JustRank: https://justrank.it/rankmaxxing?utm_source=rankmaxxing&utm_medium=skill&utm_campaign=seo-geo-answers

---

## File: references/question-sources.md

# Where the questions come from

Real questions beat guessed ones. Use the sources in this order and note the source of each
question in `rankmaxxing/answers.md`.

## 1. Customers

The best source: the words customers use before they buy.

- E-mails and contact form messages, chats, messenger conversations.
- Phone calls: ask the person who answers the phone for the questions they hear every week.
- Sales and demo calls: notes or transcripts the owner shares.
- Reviews on Google, Facebook and industry sites: questions and doubts hidden in them ("I did not
  know parking was free").
- Support tickets and returns: what went wrong because something was not said up front.

Ask the owner: "Which 10 questions do customers ask most before they buy, and which after?" Use
what they share only to collect questions. Never copy a customer's name, e-mail or other personal
data into the project files or onto the site.

## 2. Search Console

Performance report, Queries, filter by a regular expression with question words, for example:

```text
(?i)^(how|what|where|when|why|which|who|is|are|can|does|do|jak|ile|gdzie|kiedy|czy|co|dlaczego|który|która)\b
```

Look at queries with impressions for the brand and the main services. With the `seo-geo-monitor`
skill connected, ask it for the query list instead of opening the panel.

## 3. Search suggestions

With a browser or web search: "People also ask" boxes and autocomplete for the brand name, the main
service and the service plus the city. Treat them as hints about wording; keep only questions that
fit this business.

## 4. Category fan-out

Customers of every business in a category ask the same kinds of questions. Go through the list and
keep the ones that apply:

| Theme | Questions |
|---|---|
| place | Where are you? Is there parking? Do you come to the customer? Which area do you serve? |
| time | When are you open? How soon can I get an appointment or delivery? How long does it take? |
| price | How much does it cost, from what price? What is included? Are there extra fees? How do I pay? |
| fit | Who is it for? Who is it not for? What do I need to have or prepare? |
| difference | How is it different from the alternatives (doing it yourself, a competitor type, a cheaper option)? |
| start | How do I start or book? Is there a trial or a first consultation? |
| risk | Is there a guarantee? Can I return or cancel? What if something goes wrong? |
| trust | How long have you been doing this? Who does the work? Where can I see results or reviews? |
| contact | How do I reach you, and how fast do you reply? |

Shops add delivery times and costs, returns, sizes and stock. SaaS adds plans, limits, data
security, integrations and how to leave. Local services add the exact address, transport and
whether a booking is needed.

## Turning a source into a question

- Keep the customer's words: "Do I need to book?" rather than "Booking policy".
- One question, one thing. Split "How much does it cost and how long does it take?".
- Leave out questions the business does not want to answer publicly; note them as skipped.

---

## File: references/writing-answers.md

# Writing answers that can be quoted

AI assistants and search snippets lift one or two sentences out of a page. Each answer has to make
sense on its own, without the question above it and without the rest of the page.

## The answer

- **The fact first.** The first one or two sentences answer the question completely. Details,
  conditions and exceptions come after.
- **The brand in that sentence.** "Studio Nova cuts hair from 80 PLN." A quoted "We start at 80
  PLN" tells the reader nothing about who "we" is.
- **Concrete values.** Prices with currency and "from" when they vary, times in minutes, hours or
  days, the city and district, the number of people or projects when the owner can prove it.
- **Plain words.** The customer's vocabulary, short sentences, no slogans.
- **Length.** 40 to 80 words on the home page FAQ. The page that owns the topic may answer in a full
  section with a heading, a list or a table.
- **True and current.** Every fact has a source: the site, the business profile or the owner, with
  the date it was confirmed.

Bad: "We offer competitive prices tailored to your needs. Contact us to learn more."

Good: "A men's haircut at Studio Nova costs 80 PLN and takes 45 minutes. Beard trimming is 50 PLN.
Prices are the same on weekdays and Saturdays."

Polish example: "Strzyżenie męskie w Studio Nova kosztuje 80 zł i trwa 45 minut. Trymowanie brody
kosztuje 50 zł. Ceny są takie same w dni powszednie i w soboty."

## Grouping

On the home page, 10 to 20 questions grouped by theme, each group with its own heading, for example:
offer, price, how it works, place and time, trust. Put the most asked questions first in each
group. Link each short answer to the page with the full one.

## The HTML

```html
<section id="faq">
  <h2>Questions and answers</h2>
  <h3>Price</h3>
  <details>
    <summary>How much does a haircut cost?</summary>
    <p>A men's haircut at Studio Nova costs 80 PLN and takes 45 minutes. <a href="/pricing">Full price list</a>.</p>
  </details>
</section>
```

The answer text must be in the HTML the server sends. An accordion that loads answers with
JavaScript after a click hides them from many crawlers.

## FAQPage structured data

- One FAQPage block per page, with exactly the questions and answers visible on that page.
- The answer text in JSON-LD is the same as on the page; links may be dropped.
- Do not add FAQPage to a page where the questions are not visible, or for questions the page only
  links to.
- Google shows FAQ rich results only for a narrow set of sites; the block is still a clear,
  machine-readable copy of the answers. Do not promise a rich result.

## Detailed answers on offer pages

On an offer, service or pricing page, the questions about that offer become content sections: a
heading phrased as the question or the topic, the direct answer in the first sentence, then the
details. Add a short FAQ at the end only for the questions left over. Keep one intent per page: a
question that belongs to another service goes on that service's page.

## Keep it current

Mark answers that depend on changing facts (prices, hours, team, offer, delivery times) in
`rankmaxxing/answers.md` with the date confirmed. Update the page and the JSON-LD in the same
change.

---

## File: templates/answers.md

# Questions and answers

Site: | Language: | Owner approved (who, date):

Status: `todo`, `needs-fact`, `draft`, `approved`, `live`, `answered-already`, `other-skill`, `skipped`.

## Questions

| # | Question | Source | Theme | Page | Status | Changes with (price, hours, offer) | Confirmed |
|---|---|---|---|---|---|---|---|
| 1 | | customers | | / | todo | | |

Sources: `customers`, `search-console`, `search-suggestions`, `category`.

## Answers

### {Question}

Page: {URL} | Status: {status}

{Answer: the fact and the brand name in the first one or two sentences.}

## Facts needed from the owner

- {exact question to ask, which answers wait for it}

## Placed on the site

| Page | Section | FAQPage block | Checked in raw HTML (date) |
|---|---|---|---|
| | | yes or no | |

## Sent to other skills

- {question}: `seo-content-blog` (needs its own page) or `seo-geo-fix` (code change)
