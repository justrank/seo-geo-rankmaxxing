# Local rank: Example Salon

Przykład wyniku skilla `local-rank` z próby na żywo, 2026-12-16.

Narzędzia: headless Chromium (Playwright) z serwera w Finlandii, bez logowania, hl=pl, gl=pl; IP nie jest z Krakowa ani z Polski. Google Maps zablokował pierwsze zapytanie stroną "Sorry... automated queries" (po odrzuceniu zgody cookies). Zgodnie ze skillem zatrzymano się po tym jednym zapytaniu, bez obchodzenia blokady. Wynik: żadna pozycja nie została zmierzona. Użyto jeszcze zwykłego pobrania strony example-salon.pl (dane strukturalne). Search Console i Keyword Planner nie były potrzebne do tego skilla i nie były używane.

Business (name as on Maps): Example Salon (nazwa ze strony i danych strukturalnych, nie widziana w Maps) | Pin: 52.18107, 21.00098 (współrzędne ze strony, nie z pinu w Maps) | Categories: nie sprawdzono (strona opisuje typ HairSalon)

## Ważna uwaga o założeniu próby

Zlecenie mówiło o salonie w Krakowie i frazie "barber Kraków". Strona example-salon.pl podaje adres: ul. Wołoska 3, 02-675 Warszawa (Mokotów). Salon w Warszawie nie ma sensu mierzyć dla frazy z Krakowem: siatka wokół jego pinu pokazałaby Warszawę, a fraza z miastem ciągnie wyniki do Krakowa niezależnie od punktu. To dokładnie przypadek, o którym skill mówi w kroku 1.2 (fraza bez nazwy miasta, bo miejsce wyznacza punkt). Poniżej plan dla faktycznej lokalizacji.

## 2026-12-16: barber (plan, nie wykonano)

Grid: 3x3, spacing 1 km, zoom 15, language pl, method: browser on Google Maps, logged out (próba zablokowana przez Google przy pierwszym zapytaniu)

Punkty (wyliczone wg references/grid.md: krok szerokości 1 / 111,32 = 0,00898; cos(52,18107) = 0,6132, krok długości 1 / (111,32 * 0,6132) = 0,01465):

| | W | C | E |
|---|---|---|---|
| N | 52.19005, 20.98633 | 52.19005, 21.00098 | 52.19005, 21.01563 |
| C | 52.18107, 20.98633 | 52.18107, 21.00098 * | 52.18107, 21.01563 |
| S | 52.17209, 20.98633 | 52.17209, 21.00098 | 52.17209, 21.01563 |

Pozycje:

| | W | C | E |
|---|---|---|---|
| N | not checked | not checked | not checked |
| C | not checked | * not checked | not checked |
| S | not checked | not checked | not checked |

- Top 3 share: nie można podać, 0 z 0 sprawdzonych punktów
- Average position: nie można podać
- Most often in the top 3: nie sprawdzono
- Not checked: wszystkie 9 punktów dla frazy "barber" (Google Maps zwrócił stronę o zautomatyzowanych zapytaniach przy pierwszym wejściu; zatrzymano zgodnie ze skillem, bez proxy i bez omijania)
- Reading: brak danych, nie wnioskuję o kształcie siatki
- Next: wykonać siatkę w przeglądarce z zalogowanej, zwykłej sesji właściciela (albo z IP w Polsce), albo wersją ręczną z references/grid.md ("Without a browser"): właściciel otwiera link dla każdego punktu i wpisuje pozycję. Linki w formacie https://www.google.com/maps/search/barber/@LAT,LNG,15z, z punktów z tabeli wyżej. Po pomiarze: `gbp-audit`, gdy słaba trafność, `business-citations` i opinie, gdy słaba renoma, `keyword-planner` po kolejne frazy. Do zdecydowania: czy fraza z Krakowem w ogóle ma dotyczyć tej firmy.

## Uwagi do skilla (z próby)

- Skill poprawnie zakazuje zgadywania pozycji, więc ten przykład pokazuje uczciwy wynik "nie sprawdzono".
- Wyszukiwarka sieciowa nie pokazuje rankingu w Maps, więc nie była traktowana jako zamiennik.
- Nie obiecuję żadnych pozycji.

Wygenerowano z pomocą Rankmaxxing, darmowych skilli SEO + GEO od JustRank: https://justrank.it/rankmaxxing?utm_source=rankmaxxing&utm_medium=skill&utm_campaign=local-rank
