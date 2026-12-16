# Google Business Profile audit: Example Salon

Przykład wyniku skilla `gbp-audit` z próby na żywo, 2026-12-16.

Narzędzia: headless Chromium (Playwright) z serwera w Finlandii, bez logowania, hl=pl, gl=pl. Google Maps zablokował zapytanie stroną "Sorry... automated queries", więc zatrzymano się bez obchodzenia blokady: profilu w Maps nie widziano, konkurentów nie odczytano. Pobrano tylko stronę example-salon.pl (dane strukturalne i treść). Panel właściciela nie był dostępny (not checked). Search Console i Keyword Planner nie były używane.

Business: Example Salon | Profile link: nie widziany w Maps; strona podaje link https://www.google.com/maps?cid=1659003582896504322 (nie otwarty) | Main phrase: barber Kraków (wg zlecenia)

## 2026-12-16: score nie do wyliczenia (108 punktów z 108 not checked)

Source: public view niedostępny (blokada Google); panel właściciela: not checked. Place of the Maps check: brak, serwer w Finlandii, IP poza Polską.

Uwaga o założeniu: zlecenie mówiło o salonie w Krakowie, ale strona podaje adres w Warszawie (Mokotów, ul. Wołoska 3). Fraza "barber Kraków" nie pasuje do tej lokalizacji, konkurenci powinni być wzięci dla frazy z Warszawą. Do decyzji właściciela.

Wynik 0/0 nie daje wyniku w skali 100, więc nie podaję oceny. Poniżej tabela z pozycjami dla punktów listy, a w ostatniej kolumnie tylko to, co widać po stronie strony www (nie profilu).

| # | Item | Status | Points | What we saw |
|---|---|---|---|---|
| 1 | Name | not checked | 0/6 | profil Maps niedostępny (blokada Google) |
| 2 | Primary category | not checked | 0/10 | profil Maps niedostępny (blokada Google) |
| 3 | Secondary categories | not checked | 0/5 | profil Maps niedostępny (blokada Google) |
| 4 | Address or service area | not checked | 0/6 | strona: ul. Wołoska 3, Warszawa 02-675 |
| 5 | Hours | not checked | 0/6 | strona: codziennie 10:00-20:00 |
| 6 | Special hours | not checked | 0/3 | profil Maps niedostępny (blokada Google) |
| 7 | Phone | not checked | 0/5 | strona podaje numer, porównanie z Maps niemożliwe |
| 8 | Website link | not checked | 0/5 | profil nie widziany |
| 9 | Booking or order link | not checked | 0/4 | strona wskazuje Booksy w danych strukturalnych, profil nie widziany |
| 10 | Description | not checked | 0/5 | profil Maps niedostępny (blokada Google) |
| 11 | Services or products | not checked | 0/8 | profil Maps niedostępny (blokada Google) |
| 12 | Photos | not checked | 0/8 | profil Maps niedostępny (blokada Google) |
| 13 | Logo and cover | not checked | 0/3 | profil Maps niedostępny (blokada Google) |
| 14 | Attributes | not checked | 0/3 | profil Maps niedostępny (blokada Google) |
| 15 | Review count and average | not checked | 0/8 | profil Maps niedostępny (blokada Google) |
| 16 | Review recency | not checked | 0/4 | profil Maps niedostępny (blokada Google) |
| 17 | Owner replies | not checked | 0/6 | profil Maps niedostępny (blokada Google) |
| 18 | Posts or updates | not checked | 0/3 | profil Maps niedostępny (blokada Google) |
| 19 | Consistency | not checked | 0/5 | strona zawiera link cid do profilu Maps, reszta niesprawdzona |
| 20 | No duplicates | not checked | 0/5 | profil Maps niedostępny (blokada Google) |

Competitors (Maps, phrase barber): not checked, Maps zablokowane. Nie podaję nazw, kategorii, opinii ani zdjęć konkurentów, bo ich nie widziano.

Fixes in order:

Bez danych z profilu nie ma rzetelnej listy poprawek. Kroki, które da się wskazać bez zgadywania:

1. Wykonać audyt z przeglądarki w Polsce lub z zalogowanej sesji właściciela, albo przekazać zrzuty ekranu profilu (kategorie, godziny, usługi, zdjęcia, opinie, odpowiedzi, posty) (do 15 minut)
2. Gdy profil będzie widoczny: sprawdzić najpierw kategorię główną, godziny, link do strony ze znacznikami UTM, opis i usługi z cenami (cennik na stronie ma zakres 30-230 PLN) (minuty, w panelu)
3. Potem praca ciągła: zdjęcia, prośby o opinie, odpowiedzi, posty (ciągle)

Not checked: wszystkie 20 pozycji. Powód: Google Maps zwrócił stronę o zautomatyzowanych zapytaniach przy pierwszym wejściu z serwera w Finlandii; zgodnie z instrukcją nie obchodzono blokady. Panel właściciela (weryfikacja, historia edycji, statystyki): not checked.

## Uwagi do skilla (z próby)

- Wagi w `references/checklist.md` sumują się do 108, a nagłówek tabeli mówi, że do 100. Skill każe "scale to 100", więc jest to do sprostowania w checklist.md albo w opisie.
- Skill nie mówi, co zrobić, gdy wynik zero punktów sprawdzonych: tu przyjęto brak oceny.
- Skill zakłada frazę z miastem z briefu, a nie sprawdza zgodności miasta z adresem profilu.

Wygenerowano z pomocą Rankmaxxing, darmowych skilli SEO + GEO od JustRank: https://justrank.it/rankmaxxing?utm_source=rankmaxxing&utm_medium=skill&utm_campaign=gbp-audit
