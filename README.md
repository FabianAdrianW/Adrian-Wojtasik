# Adrian Wojtasik

Strona osobista i wizytówka, przez którą firmy zamawiają u mnie strony internetowe, programy i automatyzacje.

**Hasło:** Twój partner technologiczny: od prostej wizytówki po zaawansowane systemy.

Czysty HTML, CSS i JavaScript, bez frameworka. Działa na każdym hostingu statycznym.

## Wersja 6: „Indeks” (09.12.2026)

Czarne tło, białe napisy, jeden krój (Inter Tight). Mało formy, dużo treści: każda strona to krótki hero na jeden ekran i lista pozycji, które rozwijają się po kliknięciu. Klikalne napisy są w spoczynku mniejsze i rosną po najechaniu albo gdy są na środku ekranu. Jedyne obrazy to zrzuty realizacji (`img/shots/`).

Strony: `index.html`, `strony.html`, `aplikacje.html`, `automatyzacje.html`, `realizacje.html`, `pracownia.html`.

Poprzednie wersje: gałęzie `v5-ogrod`, `v4-czern-miod` i `v1-braz`.

## Praca nad stroną

- Treść wszystkich stron: `build/gen_v6.py` (jeden szablon; pozycje to pionowy slider, treść otwiera się w pełnoekranowej karcie), potem `python3 build/gen_v6.py`.
- Wygląd i zachowanie: `src/indeks.css`, `indeks.js`; pracownia kaligrafii: `pracownia.js`.
- Budowanie: `python3 build/build.py` (pliki w katalogu głównym + samodzielne `dist/*.html` do podglądu).
- Kontrola: `python3 build/check_site.py` (brak poziomego przewijania przy 320, 390 i 1440 px, brak błędów JS).

## Do uzupełnienia

Zdjęcia scen w 2K, domena (canonical `TODO-domena.pl`), ceny poza wizytówką, NIP i polityka prywatności, zgody klientów na pokazanie realizacji, opinie.
