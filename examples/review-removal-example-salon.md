# Example Salon: ocena opinii pod kątem usunięcia (review-removal)

Przykład wyniku skilla `review-removal` z próby na żywo, 2026-12-16.

Narzędzia: Google Maps przez przeglądarkę headless z serwera w Finlandii (bez logowania, bez konta właściciela, więc nie sprawdziłem narzędzia statusu opinii ani nie zgłaszałem niczego), strona zasad Google pobrana zwykłym HTTP, Booksy jako strona publiczna. Google pokazał "unusual traffic" po kilku zapytaniach, więc się zatrzymałem; teksty opinii są skrócone, gwiazdek pojedynczych opinii Google nie odczytałem. Nic nie zgłoszono.

Uwaga: salon to Example Salon Warszawa Mokotów (nie Kraków, jak w zleceniu). Autorów opinii nie podaję.

Business: Example Salon, Warszawa Mokotów | Platform: Google (Mapy), dodatkowo Booksy

Sprawdzenie zasad: otworzyłem aktualną stronę zasad Google Business Profile "Prohibited & restricted content" (support.google.com/business/answer/7400114) i potwierdziłem, że istnieją kategorie: fake engagement, conflict of interest, off-topic (komentarz ogólny, polityczny, "personal rants"), harassment, hate speech, offensive content, profanity, sexually explicit, advertising and solicitation (m.in. telefony i linki w opinii), unclear and repetitive content. Link w `references/policies.md` skilla (answer/4596773) prowadzi dziś do strony "Zgłaszanie nieodpowiednich opinii", nie do listy kategorii, więc właściciel powinien używać linku 7400114. Kategoria "Not helpful" z referencji nazywa się teraz "Unclear and repetitive content".

| Review (author, date, stars) | Quote | Verdict | Category | Evidence | Reported | Status | Appeal |
|---|---|---|---|---|---|---|---|
| Opinia A, ok. 2 mies. temu, gwiazdki nieodczytane | "Włosy po strzyżeniu się wgl nie układają, miejscami mam płaty jakby nie równo było wystrzyżone. Lewa strona kontur wyżej zrobiony niż prawy..." | keep | brak | opis konkretnego efektu usługi, opinia o doświadczeniu; nie łamie zasad | nie zgłaszano | brak | nie dotyczy |
| Opinia B, ok. 1 mies. temu, gwiazdki nieodczytane | "Nic szczególnego, fryzjerka na osiedlu daje podobny efekt i 4 razy taniej..." | keep | brak | krytyka ceny i jakości, ostra, ale to opinia o doświadczeniu; kwota 180 zł nie zgadza się z cennikiem strony (140 zł), co nie jest podstawą do zgłoszenia | nie zgłaszano | brak | nie dotyczy |
| Opinia C, ok. 1 mies. temu, gwiazdki nieodczytane | "Niski poziom usług. Cena 140-160 zł..." | keep (ewentualnie maybe, jeśli właściciel udowodni, że autora nigdy nie było w salonie) | brak pewnej kategorii | krótka, bez szczegółów, ale zgodna z tematem; "not a customer" bez dowodu to słaby powód | nie zgłaszano | brak | nie dotyczy |

Uczciwy wniosek: żadna z trzech widzianych niskich opinii nie łamie zasad. To opinie klientów o ich doświadczeniu, w tym niesprawiedliwie surowe. Zgłoszenie nic by nie dało, a mogłoby źle wyglądać. Właściwa droga to rzeczowa odpowiedź (szkice B i C w `examples/review-reply-example-salon.md`; opinia A ma już odpowiedź właściciela). Wskazówka dla właściciela: Google zaznacza, że opinie "nie są weryfikowane", więc jeśli w grafiku nie ma wizyty autora C, to można zgłosić raz, ale przy braku dowodu spodziewaj się odpowiedzi "no violation". Nic nie jest gwarantowane. Wzorzec serii (wiele opinii w krótkim czasie, to samo brzmienie) nie wystąpił: trzy opinie z różnych tygodni, o różnej treści.

Notes: Booksy (588 opinii, wszystkie widziane z oznaczeniem "Potwierdzony klient", ocena 5,0) nie wymaga działań: platforma pozwala oceniać tylko po wizycie, więc usuwa opinie głównie za nadużycia i dane osobowe.

Reply posted meanwhile: żaden wpis nie został opublikowany; szkice w `examples/review-reply-example-salon.md` (status draft).

## Przykład zmyślony do ilustracji (to NIE jest prawdziwa opinia salonu)

Zmyślona opinia spamowa, żeby pokazać przebieg zgłoszenia, gdyby taka się pojawiła:

| Review (author, date, stars) | Quote | Verdict | Category | Evidence | Reported | Status | Appeal |
|---|---|---|---|---|---|---|---|
| Opinia X (zmyślona), 1 gwiazdka | "Najlepsze kasyno online, bonus 500 zł na https://example.invalid" | report | Advertising and solicitation (link i reklama w opinii), równolegle Off-topic | cytat z opinii: link i reklama niezwiązana z salonem; brak jakiejkolwiek wizyty | data zgłoszenia | pending | po decyzji "no violation": jedno odwołanie z cytatem |

Kroki (z `references/reporting.md`): właściciel zalogowany na konto zarządzające profilem otwiera opinię w Mapach, menu trzech kropek, "Zgłoś opinię", wybiera jedną kategorię. Po kilku dniach sprawdza status w narzędziu zarządzania opiniami. Przy "no policy violation" składa jedno odwołanie z dowodem. Przy serii takich opinii kontaktuje się ze wsparciem Profilu Firmy z datami i zrzutami ekranu. Zapisuje daty każdego kroku. Przy treściach zniesławiających droga prawna (formularz prawny Google, adwokat) i ocena prawna nie należy do tego skilla. Typowo trwa to od kilku dni do kilku tygodni, a oczywisty spam usuwany jest częściej niż pojedyncza ostra opinia klienta.

Wygenerowano z pomocą Rankmaxxing, darmowych skilli SEO + GEO od JustRank: https://justrank.it/rankmaxxing?utm_source=rankmaxxing&utm_medium=skill&utm_campaign=review-removal
