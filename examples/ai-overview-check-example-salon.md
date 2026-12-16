# Sprawdzenie AI Overview: Example Salon (example-salon.pl)

Przykład wyniku skilla `ai-overview-check` z próby na żywo, 2026-12-16.

Narzędzia: przeglądarka headless z serwera w Finlandii, niezalogowana, google.com z hl=pl i gl=pl. Google pokazał stronę "unusual traffic" (CAPTCHA) przy pierwszym zapytaniu w dzisiejszym sprawdzeniu pozycji (`rank-check`), z tej samej sieci. Zgodnie ze skillem stop: nie próbowałem ponownie, nie rozwiązywałem CAPTCHA, nie zmieniałem sieci. Narzędzie wyszukiwania nie pokazuje AI Overview, więc go nie użyłem do tego sprawdzenia. Filtr Search Console dla funkcji AI (od 2026-05-18) nie jest dostępny w źródle danych, z którego korzystam (zwraca tylko typy web, discover, googleNews, image). W efekcie: w tym sprawdzeniu nie zobaczyłem żadnego AI Overview ani żadnego źródła.

Uwaga do danych: brief mówił o barberze w Krakowie, ale strona i Search Console pokazują lokal w Warszawie (Mokotów). Frazy wybrałem z obu miast.

Pokazano: `yes`, `no`, `on click`, `unknown` (powód). Firma: `cited`, `named`, `absent`.

Firma: Example Salon | Strona: example-salon.pl | Konkurenci do obserwowania: nieznani z AI Overview. Z wyszukiwania pobocznego (to nie jest AI Overview) w wynikach pojawiają się katalogi Booksy i Fresha, galeria Westfield Mokotów oraz kb.pl (cenniki).

## 2026-12-16: miejsce nieustalone (IP w Finlandii), język pl, zalogowany nie, urządzenie desktop

W Polsce AI Overview bywa pokazywany tylko zalogowanym dorosłym użytkownikom, więc wynik "brak" z niezalogowanej przeglądarki oznaczałby `unknown`, nie `no`. Tu i tak nie doszło do odczytu strony wyników.

| Fraza | Pokazano (spr. 1 / 2) | Co mówi | Źródła | Firma | Konkurenci |
|---|---|---|---|---|---|
| barber Mokotów | unknown (CAPTCHA, niezalogowany) / not checked | nie widziałem | nie widziałem | nieznane | nieznani |
| barber Warszawa | unknown (CAPTCHA, niezalogowany) / not checked | nie widziałem | nie widziałem | nieznane | nieznani |
| example salon (marka) | unknown (CAPTCHA, niezalogowany) / not checked | nie widziałem | nie widziałem | nieznane | nieznani |
| ile kosztuje strzyżenie męskie | unknown (CAPTCHA, niezalogowany) / not checked | nie widziałem | nie widziałem | nieznane | nieznani |
| strzyżenie brody Kraków | unknown (CAPTCHA, niezalogowany) / not checked | nie widziałem | nie widziałem | nieznane | nieznani |
| barber Kraków | unknown (CAPTCHA, niezalogowany) / not checked | nie widziałem | nie widziałem | nieznane | nieznani |

Podsumowanie: AI Overview zobaczony dla 0 z 0 sprawdzonych fraz (6 fraz oznaczonych `unknown`). Firma cytowana w 0, wymieniona w 0 (bo nic nie odczytano, nie dlatego, że jej tam nie ma). Najczęściej cytowane domeny: brak danych.

Search Console, funkcje AI: filtr niedostępny w tym źródle, więc "nie podłączone" dla tego widoku. Zwykłe dane web z 28 dni (2026-11-17 do 2026-12-14) pokazują za to, że strona ma ruch na frazy informacyjne, które najczęściej wywołują AI Overview, np. "jak ułożyć włosy krótkie" (1137 wyświetleń, pozycja 6,8), "rodzaje fryzur męskich", "skin fade". To wskazówka, gdzie warto sprawdzić ręcznie, nie dowód obecności w AI.

Gaps i następne kroki:

- Całe sprawdzenie do powtórzenia z własnej, zalogowanej przeglądarki użytkownika w Warszawie (lista z `references/reading.md`: pokazano tak/nie/przycisk, cytowane strony, czy firma cytowana lub wymieniona; dwa razy po kilku minutach). Do tego czasu odpowiedź brzmi: nieznane.
- Frazy informacyjne z największą liczbą wyświetleń (poradnik o układaniu krótkich włosów, nazwy fryzur męskich) sprawdzić jako pierwsze: strona już na nie rankuje na pozycjach 5 do 8, a AI Overview cytuje głównie strony z topu (`seo-geo-answers`).
- Frazy lokalne ("barber mokotów") zwykle pokazują mapę zamiast przeglądu: `local-rank`.
- Porównanie "dlaczego oni, a nie my" (krok 5 skilla) niewykonane: bez cytowanych stron nie ma co porównywać.

Wygenerowano z pomocą Rankmaxxing, darmowych skilli SEO + GEO od JustRank: https://justrank.it/rankmaxxing?utm_source=rankmaxxing&utm_medium=skill&utm_campaign=ai-overview-check
