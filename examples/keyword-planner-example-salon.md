# Plan fraz: Example Salon

Przykład wyniku skilla `keyword-planner` z próby na żywo, 2026-12-16.

Narzędzia: użyte Search Console (domena example-salon.pl, odczyt przez narzędzie OS, okno 30 dni 2026-11-17..2026-12-16, nie 3 miesiące), podpowiedzi wyszukiwarki (hl=pl, gl=pl, serwer w Finlandii, więc lokalizacja IP to nie Warszawa), strona serwisu (mapa strony, tytuły, cennik). Niedostępne: Keyword Planner (dostępne konto Google Ads należy do innej firmy, nie do Example Salon, a Keyword Planner nie jest dostępny przez zapytania do konta), Google Trends i wyniki wyszukiwania (mapa, "Podobne pytania", konkurencja) nie sprawdzone.

Uwaga do zlecenia: zlecenie mówiło o Krakowie, ale strona i Search Console pokazują salon w Warszawie, na Mokotowie (ul. Wołoska 3). Plan jest dla Warszawy, bo tak wynika z danych.

Site: example-salon.pl | Business: barbershop premium (strzyżenie 140 zł, broda od 110 zł, brzytwa, repigmentacja od 80 zł) | Place: Warszawa Mokotów, klienci przychodzą do salonu | Language: pl | Date: 2026-12-16

Sources used: Search Console 30 dni, podpowiedzi wyszukiwarki, strona serwisu. Sources not used: Keyword Planner (brak dostępu do konta tej firmy), Google Trends, wyniki wyszukiwania i konkurencja (brak sprawdzenia, zdalny serwer bez przeglądarki z lokalizacją Warszawa).

Demand values: liczba z Search Console to wyświetlenia i kliknięcia w 30 dni (nie wolumen wyszukiwań) i pozycja średnia. `unknown` = brak liczby, jest tylko dowód istnienia frazy.

## Groups

| # | Group (main phrase) | Variants | Intent | Demand (source) | Evidence | Page | Priority (reason) |
|---|---|---|---|---|---|---|---|
| 1 | barber mokotów | barber shop mokotów, barber westfield mokotów, barber warszawa mokotów | local | 104 wyświetleń, 28 kliknięć, poz. 4,4 (GSC 30 dni) | GSC, autocomplete | / | high (główna usługa i dzielnica, już widoczni) |
| 2 | fryzjer męski mokotów | dobry fryzjer męski warszawa mokotów, fryzjer męski mokotów esterka | local | unknown (brak w GSC; w podpowiedziach) | autocomplete | /fryzjer-meski-mokotow/ | high (usługa główna, strona istnieje) |
| 3 | barber warszawa | warszawa barber, barbershop warszawa, barber warszawa cena | local | 90 wyświetleń, poz. 12,3; warszawa barber 5, poz. 18,6; barbershop warszawa 9, poz. 27,2 (GSC 30 dni) | GSC, autocomplete | / | medium (szeroka fraza, poz. 12 do 27, trudniejsza niż dzielnica) |
| 4 | example salon (marka) | example-salon, barber lab, example salon mokotów | brand | 183 + 30 + 97 + 32 wyświetleń, poz. 1,1 do 10,6 (GSC 30 dni) | GSC | / | medium (marka; "barber lab" poz. 10,6, 4% CTR: brak dopasowania nazwy) |
| 5 | barber cybernetyki | (okolica Służewca, Domaniewska) | local | 18 wyświetleń, 17 kliknięć, poz. 18,1 (GSC 30 dni) | GSC, FAQ strony | / lub /fryzjer-meski-mokotow/ | medium (mało, ale prawie każde wyświetlenie to wizyta; dojazd z biurowców) |
| 6 | strzyżenie brody warszawa | trymowanie brody mokotów, strzyżenie brody i wąsów | transactional | unknown (podpowiedź tylko powtarza frazę) | autocomplete, strona | /trymowanie-brody-mokotow/ | high (usługa od 110 zł, strona istnieje) |
| 7 | golenie brzytwą warszawa | golenie brody brzytwą | transactional | unknown | strona, owner | /golenie-brzytwa-warszawa/ | medium (usługa w ofercie, popyt nieznany) |
| 8 | repigmentacja włosów i brody | stonowanie siwych włosów, siwa broda | transactional | unknown (artykuł o siwych włosach: 1420 wyświetleń, poz. 10,4, GSC) | strona, GSC | /repigmentacja-wlosow-warszawa/ | medium (usługa niszowa, artykuł jest bliski pierwszej strony) |
| 9 | barber warszawa cena | ile kosztuje barber w warszawie, cennik barber | commercial | unknown | autocomplete | / (sekcja cennik) | medium (cena 140 zł premium, ludzie ją sprawdzają) |
| 10 | jak ułożyć włosy krótkie | jak ułożyć włosy krótkie (literówki), efekt mokrych włosów | informational | 1137 wyświetleń, 193 kliknięcia, poz. 6,8 (GSC 30 dni, bez literówek) | GSC | blog (`blog-topics`) | medium (duży ruch, ale bez zamiaru wizyty) |
| 11 | fryzury męskie po 60 | fryzury dla dojrzałych panów | informational | 75 i 71 wyświetleń, poz. 3,1 i 5,4 (GSC 30 dni) | GSC | blog (`blog-topics`) | medium |

## Pages to create

| Proposed address | Groups | Type (service, location, guide) |
|---|---|---|
| (brak) | | Dla grup 1 do 8 istnieją strony; osobna strona dla grupy 5 nie ma dowodu popytu (18 wyświetleń) |

## Pages to change

| Page | Groups | Change (title, heading, section) |
|---|---|---|
| / | 1, 3, 4, 5, 9 | Tytuł ma już "Barber Shop Warszawa Mokotów". Dodać w tekście zapis "Example Salon" w pełnej formie (fraza "barber lab" ma poz. 10,6), akapit o dojeździe ze Służewca, cennik z cenami przy usługach |
| /fryzjer-meski-mokotow/ | 2 | Tytuł "Fryzjer męski Warszawa Mokotów": dodać słowo "barber" w nagłówku H1 lub pierwszym akapicie |
| /trymowanie-brody-mokotow/ | 6 | Dodać wariant "strzyżenie brody" w nagłówku (obecnie tylko "trymowanie") |

## Dropped

- gentlemen barber, legacy barber (marki konkurencji z podpowiedzi): cudze marki
- barber warszawa wola, bielany, bemowo, włochy: inne dzielnice, salon jest na Mokotowie
- barber warszawa praca: inny zamiar (praca), jest strona /kariera/
- tani fryzjer męski mokotów: salon jest premium (140 zł), fraza przyciąga złą grupę
- fryzura ronaldo (1143 wyświetleń, 2 kliknięcia): nie usługa, ruch bez wizyt
- najlepsza sól morska do włosów rossmann (117 wyświetleń): produkt cudzego sklepu

## Raport

Grup: 11 (8 lokalnych i usługowych, 1 cenowa, 2 informacyjne do `blog-topics`). Top 5: (1) barber mokotów na stronie głównej, (2) fryzjer męski mokotów na /fryzjer-meski-mokotow/, (6) strzyżenie brody na /trymowanie-brody-mokotow/, (3) barber warszawa na stronie głównej, (4) marka na stronie głównej. Popyt jest znany tylko dla fraz, na które strona już się wyświetla (Search Console, 30 dni, to nie wolumen); dla grup 2, 6, 7, 8, 9 jest nieznany. Aby go uzupełnić: założyć konto Keyword Planner dla Example Salon (bez reklam), wkleić po jednej frazie z grupy, wpisać zakresy do tego pliku. Search Console warto zbierać dłużej niż 30 dni. Przekaż grupy 10 i 11 do `blog-topics`, zmiany stron do `seo-geo-fix`, a dla grup 1 do 3 zaproponuj `rank-check`. Nic nie obiecuje pozycji ani ruchu.

Wygenerowano z pomocą Rankmaxxing, darmowych skilli SEO + GEO od JustRank: https://justrank.it/rankmaxxing?utm_source=rankmaxxing&utm_medium=skill&utm_campaign=keyword-planner
