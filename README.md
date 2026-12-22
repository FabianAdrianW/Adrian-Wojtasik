# Adrian Wojtasik

**Live:** https://fabianadrianw.github.io/Adrian-Wojtasik/

Strona osobista i wizytówka, przez którą firmy zamawiają u mnie strony internetowe, programy i automatyzacje.

**Hasło:** Twój partner technologiczny: od prostej wizytówki po zaawansowane systemy.

Czysty HTML, CSS i JavaScript, bez frameworka. Działa na każdym hostingu statycznym.

## Wersja 6: „Indeks” (09.12.2026)

Grafitowe tło (#141413), kremowa biel (#ECEAE4), jeden krój (Inter Tight). Jasne sekcje (klasa `lt`, papier #EFECE6) przeplatają się z ciemnymi: kontakt na każdej stronie, kalkulator i „Jak to wygląda” na Stronach. Ziarno i nieruchoma poświata w ciemnych sekcjach. Pasek górny sam zmienia kolor nad jasną sekcją. Czytelność i jak najmniej kliknięć.

- Strona główna: pionowy slider. Pozycja na środku jest aktywna, a jej treść stoi obok (bez klikania). Kontakt na dole każdej strony.
- Strony internetowe: kalkulator ceny z objaśnieniami (ceny orientacyjne w `build/gen_v6.py`, funkcja `opt`).
- Programy: cztery klikalne dema (rezerwacja, wycena, panel, Eyelingo).
- Automatyzacje: animowane schematy z powiadomieniem i liczbą (oznaczoną „przykład”).
- Realizacje: siatka i podgląd całej strony jak na mogetopomoge.pl; dane w `build/projekty.py`, zrzuty w `img/real/` (`<klucz>-cala.webp` cała strona).

## Wersja 7: strona ma zbierać zapytania (22.12.2026)

- Hero strony głównej i podstrony Strony: okno, w którym prawdziwe strony klientów przewijają się same (`show()` w `build/gen_v6.py`, obrazy w `img/hero/`). Zatrzymuje się po najechaniu i przyciskiem.
- Telefon: menu na cały ekran i pasek „Zadzwoń / Zapytaj o wycenę” pod kciukiem.
- Formularz: gotowa wiadomość otwiera się w WhatsAppie albo w poczcie; kontakt jest wymagany, tekst można skopiować.
- Adres strony ustawia jedna stała `SITE` w `build/gen_v6.py` (canonical, og, sitemap, robots, 404). Po podpięciu domeny zmień tylko ją.

Poprzednie wersje: gałęzie `v5-ogrod`, `v4-czern-miod` i `v1-braz`.

## Praca nad stroną

- Treść wszystkich stron: `build/gen_v6.py` (jeden szablon), potem `python3 build/gen_v6.py`.
- Wygląd i zachowanie: `src/indeks.css`, `indeks.js`; realizacje: `src/real.css`, `real.js`; pracownia kaligrafii: `pracownia.js`.
- Budowanie: `python3 build/gen_v6.py && python3 build/build.py` (pliki w katalogu głównym + samodzielne `dist/*.html` do podglądu).
- Kontrola: `python3 build/check_site.py` (brak poziomego przewijania przy 320, 390 i 1440 px, brak błędów JS).

## Status

Strona działa na GitHub Pages: https://fabianadrianw.github.io/Adrian-Wojtasik/
