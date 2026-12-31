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

## Wersja 9.3: zdjęcia scen (30.12.2026)

- 10 zdjęć z Google Flow w `img/sceny/`: pięć w sliderze „Pozwól sobie na” i po jednym na podstronach: Strony („Jak to wygląda”), Programy („Ile to kosztuje?”), Automatyzacje i SEO (pierwszy ekran), Cennik („Nie wiesz, czego potrzebujesz?”).
- Nastrój: jasny dzień, uśmiech, zieleń. Bez szarego nieba i ludzi odchodzących tyłem (pierwsza wersja była smutna).
- Obróbkę robi `tools/sceny.py` (rozmiary, stonowane barwy, prawdziwa strona Bramy Oleśnickiej w telefonie). W kodzie: `scene()` w `build/gen_v6.py`.
- Zasady: nigdy jako tło pod tekstem, nikt nie patrzy w obiektyw, bez podpisów sugerujących prawdziwych klientów, bez żółtego (miód jest dla przycisków), bez światła z okna. W Realizacjach i „O mnie” tylko prawdziwe zdjęcia.
- Na telefonie niższym niż 660 px zdjęcie w Automatyzacjach i SEO się chowa, żeby pierwszy ekran się mieścił.

## Slider na telefonie (30.12.2026)

- Telefon: zwykłe przewijanie przeglądarki, bez przejmowania palca, `scroll-snap` i przypiętej sceny (próbowane 30.12.2026, na iPhonie blokowało przewijanie).
- Treść jest widoczna od razu. Bez animacji pojawiania się na całej stronie.

## Menu na dole telefonu i branże w Automatyzacjach (31.12.2026)

- Pasek `.dock`: „Zadzwoń”, „Menu”, „Wycena”. Na pierwszym ekranie, przy kaflach i przy formularzu zostaje samo „Menu”, w Cenniku kółko obok rachunku. W górnym pasku na telefonie nie ma już menu.
- Menu wysuwa się z dołu. Zamyka je przycisk, tło, przeciągnięcie w dół i Esc.
- Przy kaflach „Pozwól sobie na” górny pasek znika, a jego miejsce zajmuje tytuł grupy.
- Automatyzacje: 7 branż po 3 przykłady, treść w `build/branze.py`. Link do branży: `automatyzacje.html#branza-salon`. Przycisk „Zapytaj o te trzy” wpisuje branżę do formularza.
- Wiadomości w przykładach są podpisane „przykład”. Nie piszemy o wdrożeniach u klientów, dopóki ich nie ma.

## Kafle „Pozwól sobie na” na telefonie (31.12.2026)

- Pięć pozycji to kafle (`.stos`), które nakładają się przy przewijaniu. Robi to samo CSS `position:sticky`, więc przewija przeglądarka, bez przejmowania palca.
- Gdy kafel nie mieści się na ekranie (bardzo duża czcionka, telefon w poziomie), skrypt dodaje klasę `luz` i zostaje zwykła lista.
- W tej sekcji dolny pasek się chowa. Zdjęcia kafli pobierają się zaraz po starcie strony.

## Kolor akcji i tytuły (30.12.2026)

Biblia kolorów: `docs/KOLORY.md`.

- `--cta` (miód) ma tylko główna akcja, najwyżej jeden taki przycisk na ekranie. Pasek górny i dolny są czarne, akcje poboczne to jasna karta z obrysem (`.ghost`).
- Tytuł grupy w sliderze: waga 700. Każdy slider ma tytuł.

## Wersja 9.2: jasne „Zawsze w cenie”, nowe ceny, ścieżka „nie wiem” (30.12.2026)

- Ceny (netto, wyjściowe, do uzgodnienia): wizytówka 2 500, firmowa 4 500 i sklep 7 000 (oba z 5 podstronami), kolejna podstrona 200, rezerwacje, panel, wersja obcojęzyczna i kalkulator po 500, logo 750, opieka 150 albo 300 miesięcznie. Brand book jest zawsze w cenie (`BB`).
- `#nie-wiem`: sekcja dla osób, które nie wiedzą, czego potrzebują. Przycisk wpisuje do formularza gotowe pytania. W kalkulatorze przy podstronach jest „Nie wiem, doradź mi”.

## Wersja 9.1: cennik na jednym ekranie (30.12.2026)

- `cennik.html`: slider zastąpiony układem „opcje po lewej, karta po prawej”. Karta stoi obok i pokazuje małą stronę (`MOCK`), do której dokładają się wybory, oraz rachunek pozycja po pozycji z „x” do cofnięcia. Na telefonie rachunek wysuwa się z dolnego paska.
- `INCLUDED` w `build/gen_v6.py` to jedyna lista „Zawsze w cenie” (Cennik i Strony). SEO, GEO, Profil Firmy i statystyki są w cenie strony. Domena i hosting są poza ceną (`OUT`).
- Realizacje: „Otwórz stronę” to miodowy przycisk, „Czytaj więcej” ma obrys, „Przewiń” naprawdę przewija.

## Wersja 9.0: cennik, SEO i GEO (30.12.2026)

- Nowe podstrony: `cennik.html` (kalkulator, podsumowanie) i `widocznosc.html` (SEO, GEO, kontrola pozycji, narzędzia Google). Stare linki ze `strony.html#...` przekierowuje `indeks.js`.
- `wheel()`: `titles` to tytuły grup, `gaps` to przerwa między grupami.
- Realizacje: tło ściemnia się raz (`#scena`, `.noc`), bez twardej krawędzi.
- Opinie: dopisz prawdziwe do listy `OPINIE` w `build/gen_v6.py`, sekcja na głównej pojawi się sama.
- `LH` to pomiar podstrony `widocznosc.html`.

## Wersja 8.4: najpierw uczucie, potem rozwiązanie (29.12.2026)

- Kolejność na każdej stronie: uczucie w nagłówku, zaraz pod nim konkret (co robię), potem problem i rozwiązanie, na końcu cena i kontakt.
- Strona główna: slider „Pozwól sobie na” (`FEEL` w `build/gen_v6.py`): po prawej „Dziś” (problem) i „Ze mną” (rozwiązanie).
- Nie obiecujemy liczby klientów ani wzrostu sprzedaży, dopóki nie ma na to danych od klientów.

## Wersja 8.3: widoczność w Google (29.12.2026)

- Strony: drugi slider „Widoczność w Google” (Profil Firmy, Opinie, Analytics, Search Console, Szybkość), lista `GOOGLE` w `build/gen_v6.py`. Na głównej jedna pozycja, która tam prowadzi.
- Nazwy narzędzi zwykłym tekstem. Logo Google i słowa „partner Google” wymagają zgody Google, więc ich nie używamy.
- Liczby w kartach są podpisane „przykład”. Wyjątek: `LH` to prawdziwy pomiar podstrony Strony w PageSpeed Insights (telefon); po większej zmianie zmierz ponownie i zmień wynik razem z datą.
- Linki do pozycji slidera (np. `index.html#programy`) nie ucinają już treści (`overflow:clip`).

## Wersja 8: jasno i otwarcie (22.12.2026)

- Zasada kolorów: tam, gdzie klient czyta i decyduje, jest jasne, gładkie tło (motyw światła z okna usunięty 29.12.2026). Ciemno robi się tylko w Realizacjach i w stopce, żeby prace świeciły.
- Jeden układ pierwszego ekranu na wszystkich podstronach (`hero()` w `build/gen_v6.py`): tekst po lewej na środku wysokości, obraz po prawej.
- Ekran na stronie głównej pokazuje nagrania prawdziwych stron (`img/clip/`, nagrywa je `tools/rec.py`, zrzuty robi `tools/full.py`). Te same nagrania lecą w Realizacjach.
- „O mnie” to osobna sekcja z Adrianem przy biurku. `tools/portret.py` zmienia kolor ściany na tło strony, postać zostaje bez retuszu.
- Kolejność realizacji i oznaczenie słabszych: `ORDER` i `WEAK` na końcu `build/projekty.py`. Słabsze są zawsze na końcu i nigdy na stronie głównej.
- Źródła zrzutów: qmala.pl to repo `Qmala-website` (nie `qmala_v2`), naszatattooshop.pl to `tattoo_website`.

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
- Kontrola: `python3 build/check_site.py` (brak poziomego przewijania przy 320, 390 i 1440 px, brak błędów JS, przewijanie w dół nie cofa strony i dochodzi do końca). Ruch sliderów: jedna scena na stronę (`wheel()` łączy grupy), przewijanie wybiera pozycję, a treść płynie do niej krzywą bez przekroczenia celu (`frame()` w `indeks.js`). Nie dodawaj CSS `scroll-snap`: przy sliderach cofał stronę podczas przewijania.

## Status

Strona działa na GitHub Pages: https://fabianadrianw.github.io/Adrian-Wojtasik/
