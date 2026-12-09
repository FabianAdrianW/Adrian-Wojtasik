"""v6 „Indeks”: generuje wszystkie strony (src/*.html) z jednego szablonu.
Uruchom: python3 build/gen_v6.py && python3 build/build.py"""
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

TEL, TELH, MAIL = "791 632 675", "tel:+48791632675", "eyeamadrian@gmail.com"
ARR = '<i aria-hidden="true">→</i>'

def head(title, desc, og="img/shots/eskander.webp", ld=""):
    return f'''<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{og}"><meta property="og:locale" content="pl_PL"><meta property="og:type" content="website">
<meta name="theme-color" content="#0a0a0a">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="indeks.css">{ld}
</head>
<body>
<a class="skip" href="#main">Przejdź do treści</a>
<header class="top" id="top-bar">
  <a class="wm" href="index.html#top">Adrian Wojtasik</a>
  <nav aria-label="Główna"><a href="strony.html">Strony</a><a href="aplikacje.html">Programy</a><a href="automatyzacje.html">Automatyzacje</a><a href="realizacje.html">Realizacje</a></nav>
  <a class="cta-s" href="#kontakt">Zapytaj o wycenę</a>
</header>
<main id="main">'''

def hero(kick, h1, lead=None, page=False):
    ln = "".join(f'<span class="ln{" dim" if i == len(h1) - 1 else ""}"><span>{t}</span></span> ' for i, t in enumerate(h1))
    lead = f'<p class="lead">{lead}</p>' if lead else ""
    return f'''
<section class="hero{' sub' if page else ''}" id="top">
  <p class="kick"><span>{kick}</span><span>Adrian Wojtasik</span></p>
  <h1>{ln.strip()}</h1>
  <div class="hero-b">
    {lead or '<p class="facts"><span><b>od 2 500 zł</b> netto za wizytówkę</span><span><b>1 dzień</b> na odpowiedź</span><span><b>1 osoba</b> od rozmowy do publikacji</span></p>'}
    <div class="acts"><a class="btn" href="#kontakt">Zapytaj o wycenę {ARR}</a><a class="tel" href="{TELH}">{TEL}</a></div>
  </div>
</section>'''

def row(rid, title, body):
    return f'''
  <li class="w-item" id="{rid}"><button class="w-t" type="button" aria-haspopup="dialog">{title}</button>
   <div class="w-src" hidden>{body}
   </div></li>'''

def link(href, title, ext=False):
    rel = ' rel="noopener"' if ext else ""
    return f'''
  <li class="w-item lnk"><a class="w-t" href="{href}"{rel}>{title}</a></li>'''

def rows(*items):
    return '\n<section class="wheel" aria-label="Spis treści">\n <div class="stage">\n <ol class="w-list">' + "".join(items) + '\n </ol>\n </div>\n</section>'

def big(t): return f'\n    <p class="big">{t}</p>'
def more(href, t): return f'\n    <a class="more" href="{href}">{t} {ARR}</a>'
def cols(*ps): return '\n    <div class="cols">' + "".join(f"<p>{p}</p>" for p in ps) + "</div>"
def dl(*kv): return '\n    <ul class="dl">' + "".join(f"<li><span>{k}</span>{v}</li>" for k, v in kv) + "</ul>"
def cols_dl(p, *kv): return '\n    <div class="cols">' + f"<p>{p}</p>" + dl(*kv) + "</div>"

WORKS = [
 ("eskander", "Eskander", "Weterynarz, Miłoszyce", "https://fabianadrianw.github.io/eskander_vet/",
  "Strona przychodni weterynaryjnej: usługi, godziny i dojazd w jednym miejscu. Po zamknięciu sama przechodzi w tryb nocny i pokazuje numer dyżurny."),
 ("polfinans", "Polfinans", "Ubezpieczenia, Wrocław", "https://gppolfinans.pl",
  "Strona rodzinnej multiagencji z 30-letnim stażem. Prowadzi przez sytuacje z życia: dom, samochód, firma, podróż, a przy szkodzie osobną ścieżką krok po kroku."),
 ("brama", "Brama Oleśnicka", "Restauracja, Oleśnica", "https://fabianadrianw.github.io/Brama-ole-nicka/",
  "Restauracja z kuchnią domową i kartą dań wygodną na telefonie. Na wejściu strona otwiera się jak brama: rysuje się łuk, a skrzydła rozjeżdżają na boki."),
 ("malgorzata", "Kwiaciarnia Małgorzata", "Kwiaciarnia ze sklepem, Oława", "https://fabianadrianw.github.io/Malgorzata_tests/",
  "Kwiaciarnia ze sklepem: koszyk i zamówienie w 3 krokach. Suwak z kurtyną przenosi do nowej marki premium AM Flowers."),
 ("pho", "Phở Việt", "Restauracja, Oława", "https://fabianadrianw.github.io/pho_viet/",
  "Restauracja azjatycka: godziny otwarcia na żywo, karta dań z cenami i zamówienie na wynos jednym dotknięciem."),
 ("qmala", "qmala.pl", "Elektrycy od 1978, Wrocław", "https://qmala.pl",
  "Strona rodzinnej firmy elektrycznej, która działa od 1978 roku."),
 ("mogetopomoge", "mogetopomoge.pl", "Program pro bono", "https://mogetopomoge.pl",
  "Mój program pro bono: raz w miesiącu jedna firma albo organizacja dostaje stronę za darmo."),
 ("eyelingo", "Eyelingo", "Mój produkt", "https://www.eyelingo.app",
  "Aplikacja do nauki słówek mimochodem: fiszki pojawiają się podczas pracy przy komputerze, w 14 językach."),
]

def works_list():
    li = "".join(f'<li><a href="{u}" rel="noopener" data-shot="img/shots/{k}.webp"><b class="g">{n}</b><span>{w}</span><img class="th" src="img/shots/{k}.webp" alt="" loading="lazy" width="800" height="500"></a></li>' for k, n, w, u, _ in WORKS)
    return f'\n    <ul class="works">{li}</ul>'

PRICES = '''
    <ul class="prices">
     <li><span>Strona wizytówka</span><b>od 2 500 zł</b><small>netto, jednorazowo. Projekt, teksty, zdjęcia, SEO lokalne, publikacja.</small></li>
     <li><span>Strona firmowa lub sklep</span><b>wycena</b><small>po rozmowie. Podstrony, sklep, płatności, rezerwacje.</small></li>
     <li><span>Programy i automatyzacje</span><b>wycena</b><small>po rozmowie. Zależy od tego, ile ręcznej pracy chcesz oddać.</small></li>
     <li><span>Opieka</span><b>abonament</b><small>miesięcznie. Zmiany, aktualizacje, małe ulepszenia.</small></li>
    </ul>'''

STEPS = [("Rozmowa", "Telefon albo spotkanie w regionie. Pytam o klientów, godziny pracy i to, co dziś zabiera Ci czas."),
 ("Research", "Czytam opinie o Twojej firmie, oglądam miejsce i sprawdzam konkurencję w okolicy."),
 ("Jeden pomysł", "Z tego, czym firma się różni, wybieram jedną cechę strony, którą klienci zapamiętają."),
 ("Projekt", "Pokazuję wygląd, zanim powstanie kod. Poprawiamy go razem i ustalamy stałą cenę."),
 ("Budowa", "Koduję od zera. Dostajesz link do wersji roboczej i widzisz postępy na bieżąco."),
 ("Publikacja", "Podpinam domenę, zgłaszam stronę do Google i sprawdzam ją na telefonach."),
 ("Opieka", "Po publikacji zostaję. Za rok stronę poprawia ta sama osoba.")]
PROCESS = big("Siedem kroków, jedna osoba. Wiesz, co dostaniesz i ile to kosztuje, zanim zaczniemy.") + \
    '\n    <ol class="steps">' + "".join(f"<li><b>{a}</b><p>{b}</p></li>" for a, b in STEPS) + "</ol>" + \
    '\n    <p class="note">Zmiany w trakcie są normalne. Cena zmienia się tylko wtedy, gdy zmienia się zakres, i zawsze ustalamy to wcześniej.</p>'

ABOUT = big("Adrian Wojtasik. Najpierw rozumiem, potem buduję.") + cols(
 "Studiuję psychologię i informatykę (projektowanie systemów inteligentnych). Psychologia mówi mi, dlaczego klient dzwoni albo zamyka stronę. Informatyka pozwala to zbudować.",
 "Wcześniej prowadziłem własną firmę, więc wiem, ile kosztuje czas właściciela. Pracuję z Nadolic Wielkich, na miejscu w Oławie, Oleśnicy i Wrocławiu, zdalnie w całej Polsce.")

CONTACT = row("kontakt", "Kontakt", big("Opisz, czego potrzebujesz. Odpowiem z wyceną, zwykle tego samego dnia.") + f'''
    <div class="contact">
     <div class="ch-list">
      <a class="bignum" href="{TELH}">{TEL}</a>
      <a href="mailto:{MAIL}">{MAIL}</a>
      <button class="copy" type="button" data-copy="{MAIL}">Kopiuj e-mail</button>
      <a href="https://wa.me/48791632675" rel="noopener">WhatsApp</a>
     </div>
     <form id="form" novalidate>
      <label>Jak masz na imię?<input name="imie" autocomplete="given-name" required></label>
      <label>Telefon albo e-mail<input name="kontakt" autocomplete="email"></label>
      <label class="full">Co chcesz zbudować? <small>(opcjonalnie)</small><textarea name="wiadomosc" rows="3" placeholder="Np. strona dla restauracji z rezerwacjami"></textarea></label>
      <button class="btn" type="submit">Wyślij wiadomość {ARR}</button>
      <p class="fnote" id="form-status" role="status" aria-live="polite">Otworzy się Twoja poczta z gotową wiadomością.</p>
     </form>
    </div>''')

FOOT = f'''
</main>
<footer class="foot">
  <p class="sig">Twój partner technologiczny: od prostej wizytówki po zaawansowane systemy.</p>
  <div class="fl"><a href="{TELH}">{TEL}</a><a href="mailto:{MAIL}">{MAIL}</a><a href="https://www.linkedin.com/in/adrian-wojtasik-224a4741a/" rel="noopener">LinkedIn</a><a href="https://github.com/FabianAdrianW" rel="noopener">GitHub</a><a href="pracownia.html">Pracownia kaligrafii</a></div>
  <!-- TODO: NIP, forma działalności, polityka prywatności -->
  <p class="fine">Adrian Fabian Wojtasik · Nadolice Wielkie · © 2026</p>
</footer>
<div class="sheet" id="sheet" role="dialog" aria-modal="true" aria-labelledby="sheet-t" hidden>
  <div class="sh-top"><p class="sh-t" id="sheet-t"></p><button class="sh-x" type="button">Zamknij</button></div>
  <div class="sh-in" id="sheet-in"></div>
</div>
<div class="shot" id="shot" aria-hidden="true"><img alt=""></div>
<script src="indeks.js" defer></script>{{EXTRA_JS}}
</body>
</html>
'''

SERVICES = {"strony": "Strony internetowe", "aplikacje": "Aplikacje i programy", "automatyzacje": "Automatyzacje"}
def others(cur): return "".join(link(f"{k}.html", v) for k, v in SERVICES.items() if k != cur)

def page(name, html, extra_js=""):
    open(f"src/{name}.html", "w", encoding="utf-8").write(html + FOOT.replace("{EXTRA_JS}", extra_js))

LD = '\n<link rel="canonical" href="https://TODO-domena.pl/">\n<script type="application/ld+json">{"@context":"https://schema.org","@type":"ProfessionalService","name":"Adrian Wojtasik","slogan":"Twój partner technologiczny: od prostej wizytówki po zaawansowane systemy.","description":"Strony internetowe, programy i automatyzacje dla firm.","telephone":"+48791632675","email":"eyeamadrian@gmail.com","areaServed":["Oława","Oleśnica","Wrocław","PL"],"founder":{"@type":"Person","name":"Adrian Fabian Wojtasik","sameAs":["https://www.linkedin.com/in/adrian-wojtasik-224a4741a/","https://github.com/FabianAdrianW"]},"address":{"@type":"PostalAddress","addressLocality":"Nadolice Wielkie","addressRegion":"dolnośląskie","addressCountry":"PL"}}</script>'

# ---------- strona główna ----------
page("index", head("Strony, programy i automatyzacje dla firm | Adrian Wojtasik",
  "Strony internetowe, programy i automatyzacje dla firm z Oławy, Oleśnicy, Wrocławia i całej Polski. Strona wizytówka od 2 500 zł netto.", ld=LD)
 + hero("Partner technologiczny", ["Strony, programy", "i automatyzacje", "dla Twojej firmy."])
 + rows(
  row("strony", "Strony internetowe", big("Wizytówki, strony firmowe i sklepy. Każda projektowana od zera, wygodna na telefonie.") +
      cols_dl("Zaczynam od Twoich klientów: czego szukają, o co pytają przez telefon, co chwalą w opiniach. Z tego powstaje układ strony i teksty. Szablonu nie używam.",
              ("Zawiera", "projekt, teksty, zdjęcia, SEO lokalne, publikację"), ("Czas", "zwykle 2–4 tygodnie"), ("Cena", "od 2 500 zł netto")) + more("strony.html", "Więcej o stronach")),
  row("programy", "Aplikacje i programy", big("Rezerwacje, wyceny, ewidencja i panele, szyte pod to, jak naprawdę pracujesz.") +
      cols_dl("Gotowe programy każą firmie dopasować się do nich. Ja robię odwrotnie: najpierw patrzę, jak wygląda Twój dzień, potem buduję narzędzie, które go skraca. Działa w przeglądarce i na telefonie.",
              ("Przykład", "Eyelingo, moja aplikacja do nauki języków"), ("Dla kogo", "Ty i Twoi pracownicy"), ("Cena", "wycena po rozmowie")) + more("aplikacje.html", "Więcej o programach")),
  row("automatyzacje", "Automatyzacje", big("Powtarzalna praca, która dzieje się sama, kiedy Ty zamykasz firmę.") + '''
    <ul class="flows">
     <li><span class="ch">Formularz → Kalendarz → SMS</span><b>Rezerwacje bez telefonu.</b> Klient wybiera termin, wizyta trafia do kalendarza, dzień wcześniej dostaje przypomnienie.</li>
     <li><span class="ch">Zamówienie → Faktura → Mail</span><b>Zamówienia bez przepisywania.</b> Zamówienie ze sklepu od razu tworzy fakturę i wiadomość dla klienta.</li>
     <li><span class="ch">Dane → Zestawienie → Piątek</span><b>Raport, który pisze się sam.</b> W piątek rano masz w skrzynce podsumowanie tygodnia.</li>
    </ul>''' + more("automatyzacje.html", "Zobacz, co da się zautomatyzować")),
  row("realizacje", "Realizacje", big("Każda firma dostała jeden własny pomysł, którego nie ma nikt inny.") + works_list() + more("realizacje.html", "Wszystkie realizacje z opisami")),
  row("jak-pracuje", "Jak pracuję", PROCESS),
  row("ceny", "Ceny", PRICES),
  row("o-mnie", "O mnie", ABOUT),
  CONTACT))

# ---------- usługi ----------
SVC = {
"strony": dict(
  title="Strony internetowe dla firm: Oława, Oleśnica, Wrocław | Adrian Wojtasik",
  desc="Strony wizytówki, strony firmowe i sklepy dla firm z Oławy, Oleśnicy, Wrocławia i całej Polski. Projekt od zera, od 2 500 zł netto.",
  h1=["Strona, którą", "klienci", "zapamiętają."], og="brama",
  lead="Wizytówki, strony firmowe i sklepy. Projektuję od zera, wokół jednej rzeczy, która wyróżnia Twoją firmę.",
  items=[("Projekt od zera", "Wygląd wynika z Twojej firmy, nie z gotowego motywu.", "Zaczynam od tego, czym się różnisz: miejsca, ludzi, sposobu pracy. Kolory, kroje i układ dobieram do tego, a nie do modnego szablonu."),
         ("Jeden pomysł", "Coś, co klienci zapamiętają.", "Przychodnia, która w nocy sama pokazuje numer dyżurny. Restauracja, która otwiera się jak brama. Każda strona dostaje jeden taki element."),
         ("Telefon na pierwszym planie", "Większość klientów wejdzie z telefonu.", "Numer i najważniejsze przyciski są zawsze pod kciukiem. Stronę sprawdzam na prawdziwych telefonach, nie tylko w przeglądarce."),
         ("Teksty i zdjęcia", "Nie musisz niczego pisać sam.", "Teksty piszę na podstawie rozmowy i opinii klientów. Zdjęcia przygotowuję z Twoich materiałów, a grafiki z AI zawsze oznaczam."),
         ("Google i SEO lokalne", "Żeby znaleźli Cię ludzie z okolicy.", "Nazwy miejscowości, wizytówka w Mapach Google, dane strukturalne dla wyszukiwarek i szybkie ładowanie."),
         ("Publikacja i opieka", "Domena, hosting, a potem zmiany.", "Podpinam domenę, publikuję stronę i zostaję. W abonamencie poprawiam drobiazgi i dodaję małe ulepszenia.")],
  extra=("ceny", "Ceny", PRICES)),
"aplikacje": dict(
  title="Aplikacje i programy dla firm | Adrian Wojtasik",
  desc="Programy szyte pod Twoją firmę: rezerwacje, wyceny, ewidencja i panele. Działają w przeglądarce i na telefonie.",
  h1=["Program, który", "pasuje do", "Twojej pracy."], og="eyelingo",
  lead="Rezerwacje, wyceny, ewidencja, panele dla pracowników. Zamiast arkusza i karteczek jedno narzędzie w przeglądarce i na telefonie.",
  items=[("Rezerwacje i terminy", "Klient sam wybiera termin.", "Kalendarz z wolnymi godzinami na stronie, potwierdzenie dla klienta i podgląd dnia dla Ciebie. Bez odbierania telefonu w trakcie pracy."),
         ("Wyceny i kalkulatory", "Klient liczy cenę na stronie.", "Kilka pytań, wynik od razu, a do Ciebie trafia gotowe zapytanie z wszystkimi danymi."),
         ("Ewidencja i magazyn", "Stan, historia, wydruki.", "Koniec z przepisywaniem z kartki do arkusza. Każdy wpis ma datę i autora, a zestawienia robią się same."),
         ("Panel dla pracowników", "Każdy widzi swoje zadania.", "Grafik, zlecenia i notatki w jednym miejscu. Ty widzisz całość, pracownik tylko to, co go dotyczy."),
         ("Sklep z koszykiem", "Zamówienia, płatności, odbiór.", "Sklep szyty pod Twój asortyment: koszyk, płatności online, odbiór osobisty lub dostawa."),
         ("Działa wszędzie", "Bez instalowania.", "W przeglądarce, na telefonie i tablecie. Przykład: Eyelingo, moja aplikacja do nauki języków.")],
  extra=None),
"automatyzacje": dict(
  title="Automatyzacje dla firm | Adrian Wojtasik",
  desc="Automatyzacje, które robią powtarzalną pracę za Ciebie: zgłoszenia, wiadomości, faktury i zestawienia.",
  h1=["Praca, która", "dzieje się", "sama."], og="pho",
  lead="Zgłoszenia, wiadomości, faktury i zestawienia, które same trafiają tam, gdzie trzeba. Każdą zaczynam od pytania: co robisz ręcznie więcej niż raz w tygodniu?",
  items=[("Formularz → kalendarz → SMS", "Rezerwacje bez telefonu.", "Zapytanie ze strony od razu staje się terminem w kalendarzu, a dzień wcześniej klient dostaje przypomnienie SMS."),
         ("Zamówienie → faktura → mail", "Nic nie przepisujesz.", "Zamówienie ze sklepu tworzy fakturę i wiadomość dla klienta. Ty tylko pakujesz."),
         ("Zestawienie na piątek", "Tydzień w jednej wiadomości.", "W piątek rano dostajesz zamówienia, zapytania i terminy z całego tygodnia."),
         ("Odpowiedzi na pytania", "Klient nie czeka.", "Godziny otwarcia, cennik, dojazd: odpowiedź przychodzi od razu, także w nocy."),
         ("Opinie po wizycie", "Więcej opinii w Google.", "Dzień po wizycie klient dostaje krótką prośbę o opinię z bezpośrednim linkiem."),
         ("Twoje dane u Ciebie", "Na Twoich kontach, w UE.", "Automatyzacje działają na Twoich kontach i serwerach w Unii Europejskiej. Wszystko możesz w każdej chwili wyłączyć.")],
  extra=None),
}
for slug, p in SVC.items():
    items = [row(f"{slug}-{i}", a, big(b) + cols(c)) for i, (a, b, c) in enumerate(p["items"], 1)]
    if p["extra"]: items.append(row(*p["extra"]))
    items += [row("jak-pracuje", "Jak pracuję", PROCESS)]
    page(slug, head(p["title"], p["desc"], f"img/shots/{p['og']}.webp")
         + hero(SERVICES[slug], p["h1"], p["lead"], page=True)
         + rows(*items, others(slug), link("realizacje.html", "Realizacje"), CONTACT))

# ---------- realizacje ----------
page("realizacje", head("Realizacje: strony dla firm z Oławy, Oleśnicy i Wrocławia | Adrian Wojtasik",
  "Realizacje: Eskander, Polfinans, Brama Oleśnicka, Kwiaciarnia Małgorzata i inne. Każda firma dostała jeden własny pomysł.", "img/shots/brama.webp")
 + hero("Realizacje", ["Strony, które", "pracują w", "prawdziwych firmach."], "Każda strona powstała dla konkretnej firmy i działa u niej do dziś.", page=True)
 + rows(*[row(k, n, f'''
    <div class="case"><a class="cimg" href="{u}" rel="noopener"><img src="img/shots/{k}.webp" alt="Strona {n}" loading="lazy" width="800" height="500"></a>
     <div><p class="big">{w}</p><p class="cdesc">{d}</p><a class="more" href="{u}" rel="noopener">Zobacz stronę <i aria-hidden="true">↗</i></a></div></div>''') for k, n, w, u, d in WORKS],
        others(""), CONTACT))

# ---------- pracownia ----------
PRAC = '''
<section class="hero sub prac" id="top">
  <p class="kick"><span>Pracownia kaligrafii</span><span>Adrian Wojtasik</span></p>
  <div class="prac-g">
   <div class="prac-l">
    <h1><span class="ln"><span>Napisz słowo.</span></span> <span class="ln dim"><span>Narysuję je pędzlem.</span></span></h1>
    <p class="lead">Wpisz po polsku słowo albo krótką frazę (do pięciu słów). Model AI dobierze znaki kanji, a pędzel narysuje je w prawdziwej kolejności kresek.</p>
    <form class="pform" id="pform" autocomplete="off" novalidate>
      <label class="sr" for="pin">Słowo lub fraza po polsku</label>
      <input id="pin" name="t" type="text" maxlength="60" placeholder="np. spokój, odwaga, nowy początek" enterkeyhint="go">
      <button class="btn" type="submit" id="pgo">Pisz <i aria-hidden="true">→</i></button>
    </form>
    <div class="chips" id="chips" role="group" aria-label="Gotowe hasła">
      <button type="button" data-k="道" data-r="michi" data-m="droga, ścieżka, sposób">droga</button>
      <button type="button" data-k="風" data-r="kaze" data-m="wiatr">wiatr</button>
      <button type="button" data-k="勇気" data-r="yūki" data-m="odwaga">odwaga</button>
      <button type="button" data-k="平穏" data-r="heion" data-m="spokój, pokój ducha">spokój</button>
      <button type="button" data-k="初心" data-r="shoshin" data-m="umysł początkującego, początek">początek</button>
      <button type="button" data-k="絆" data-r="kizuna" data-m="więź, więzy między ludźmi">więź</button>
    </div>
   </div>
   <div class="prac-r">
    <figure class="washi" id="washi">
      <svg id="pcanvas" viewBox="0 0 109 109" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Znaki kanji pisane pędzlem"><defs><filter id="rough" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".06" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.6"/></filter></defs><g id="pg" filter="url(#rough)"></g></svg>
      <figcaption class="pmeta"><span id="pread">Wybierz hasło albo wpisz własne</span><p id="pmean">Tutaj pojawi się znaczenie znaków.</p></figcaption>
    </figure>
    <div class="pact"><button class="btn ghost" type="button" id="replay" disabled>Powtórz</button><button class="btn" type="button" id="dl" disabled>Pobierz PNG</button></div>
    <p class="pstat" id="pstat" role="status" aria-live="polite"></p>
   </div>
  </div>
  <p class="fine">Znaki dobiera model AI. Nie wpisuj danych osobowych. Kolejność kresek: <a href="https://kanjivg.tagaini.net/" rel="noopener">KanjiVG</a> (CC BY-SA 3.0).</p>
</section>'''
page("pracownia", head("Pracownia kaligrafii | Adrian Wojtasik",
  "Wpisz słowo po polsku, a sztuczna inteligencja dobierze znaki kanji i narysuje je pędzlem, kreska po kresce.", "img/shots/eyelingo.webp")
 + PRAC + rows(others(""), link("realizacje.html", "Realizacje"), CONTACT), '\n<script src="pracownia.js" defer></script>')
print("ok")
