# Sprawdzenie pozycji: Example Salon (example-salon.pl)

Przykład wyniku skilla `rank-check` z próby na żywo, 2026-12-16.

Narzędzia: Search Console (dane z historii OS, domena example-salon.pl, 28 dni 2026-11-17 do 2026-12-14) - zadziałało. Przeglądarka headless z serwera w Finlandii, niezalogowana, google.com z hl=pl i gl=pl - Google pokazał stronę "unusual traffic" (CAPTCHA) już przy pierwszym zapytaniu, więc stop, żadnego obchodzenia; z przeglądarki nie ma żadnej pozycji. Narzędzie wyszukiwania (nie Google, tylko kontrola poboczna) - użyte dla trzech fraz z briefu. Brak pliku `rankmaxxing/keywords.md`, więc frazy pochodzą z briefu i z danych Search Console.

Uwaga do danych: brief mówił o barberze w Krakowie, ale strona i Search Console pokazują lokal w Warszawie (Mokotów, wejście od ul. Kurtyki, obok Westfield Mokotów). Frazy krakowskie sprawdziłem, jak zlecono, ale to nie jest rynek tej firmy.

Metody: `search-console` (średnia, 28 dni), `browser` (jedna strona wyników), `search-tool` (to nie Google).

## 2026-12-16

Frazy z Search Console (wszystkie miejsca razem, urządzenia razem, 28 dni; pozycja to średnia ważona wyświetleniami, nie pozycja w jednym wyszukiwaniu):

| Fraza | Pozycja | Adres, który się wyświetla | Metoda | Miejsce | Język | Urządzenie | Pola nad wynikiem | Domeny wyżej | Zmiana |
|---|---|---|---|---|---|---|---|---|---|
| example salon (marka) | 3,6 (183 wyśw., 22 kliknięć) | nieznany (zapytanie x strona niedostępne) | search-console | wszystkie (głównie PL) | pl | wszystkie | nieznane | nieznane | pierwsze sprawdzenie |
| example salon mokotów | 1,1 (32 wyśw., 10 kliknięć) | nieznany | search-console | wszystkie | pl | wszystkie | nieznane | nieznane | pierwsze sprawdzenie |
| barber mokotów | 4,4 (104 wyśw., 28 kliknięć) | nieznany | search-console | wszystkie | pl | wszystkie | nieznane | nieznane | pierwsze sprawdzenie |
| barber warszawa | 12,3 (90 wyśw., 25 kliknięć) | nieznany | search-console | wszystkie | pl | wszystkie | nieznane | nieznane | pierwsze sprawdzenie |
| fryzjer męski mokotów | 13,7 (18 wyśw., 0 kliknięć) | nieznany | search-console | wszystkie | pl | wszystkie | nieznane | nieznane | pierwsze sprawdzenie |
| strzyżenie brody warszawa | 14,7 (14 wyśw.) | nieznany | search-console | wszystkie | pl | wszystkie | nieznane | nieznane | pierwsze sprawdzenie |
| barbershop warszawa | 27,2 (9 wyśw.) | nieznany | search-console | wszystkie | pl | wszystkie | nieznane | nieznane | pierwsze sprawdzenie |
| strzyżenie brody (bez miasta) | 22,6 (73 wyśw., 0 kliknięć) | nieznany | search-console | wszystkie | pl | wszystkie | nieznane | nieznane | pierwsze sprawdzenie |

Frazy z briefu (Kraków):

| Fraza | Pozycja | Metoda | Uwagi |
|---|---|---|---|
| barber Kraków | not checked | browser | CAPTCHA Google. W Search Console brak tej frazy w pobranych wierszach (od 4 wyświetleń w górę): za mało wyświetleń, to nie znaczy "nie rankuje" |
| fryzjer męski Kraków | not checked | browser | to samo; w Search Console brak |
| strzyżenie brody Kraków | not checked | browser | to samo; w Search Console brak |
| barber Kraków (narzędzie wyszukiwania) | nie znaleziono w 10 wynikach narzędzia | search-tool | to nie jest pozycja w Google; w wynikach głównie Booksy, Fresha, kb.pl |
| strzyżenie brody Kraków (narzędzie wyszukiwania) | nie znaleziono w 6 wynikach narzędzia | search-tool | j.w. |
| barber Mokotów Warszawa (narzędzie wyszukiwania) | nie znaleziono w 8 wynikach narzędzia | search-tool | j.w.; w wynikach Fresha, Westfield, Booksy |

Strony, które zbierają ruch (Search Console, 28 dni, średnia pozycja strony): `/` (173 kliknięcia, pozycja 7,0), a poza stroną główną wpisy z bazy wiedzy, np. poradnik o układaniu krótkich włosów (397 kliknięć, 7,1). Ruch z bazy wiedzy to frazy informacyjne, nie lokalne.

Czego nie sprawdziłem:

- Pozycje w Google z przeglądarki dla wszystkich fraz: CAPTCHA przy pierwszym zapytaniu, miejsce IP Finlandia (nie Kraków, nie Warszawa), urządzenie desktop, niezalogowany.
- Adresu, który rankuje na daną frazę, pól nad wynikiem (reklamy, mapa) i domen wyżej: Search Console w tym źródle nie daje zapytania razem ze stroną.
- Zmiany względem poprzedniego bloku: nie było poprzedniego bloku.

Następne kroki:

- Frazy 4 do 20 są blisko: "barber warszawa" (12,3), "fryzjer męski mokotów" (13,7), "strzyżenie brody warszawa" (14,7). Jedna strona usługowa na grupę (`keyword-planner`), potem `seo-geo-fix`.
- Przy frazach lokalnych ("barber mokotów", "barber warszawa") liczy się też mapa: `local-rank`.
- Sprawdzić z własnej przeglądarki użytkownika (Warszawa, telefon, niezalogowany) frazy "barber mokotów" i "barber warszawa"; wtedy dopisać blok `browser`.
- Ustalić z właścicielem, czy Kraków jest planowanym rynkiem; dziś strona nie ma tam wyświetleń.

Wygenerowano z pomocą Rankmaxxing, darmowych skilli SEO + GEO od JustRank: https://justrank.it/rankmaxxing?utm_source=rankmaxxing&utm_medium=skill&utm_campaign=rank-check
