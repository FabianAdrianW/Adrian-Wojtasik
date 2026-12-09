"""v6.3: generuje wszystkie strony (src/*.html).
Strona główna: pionowy slider z podglądem treści obok. Podstrony: przewijane sekcje bez okienek.
Realizacje: siatka i podgląd całej strony jak na mogetopomoge.pl (dane w build/projekty.py).
Uruchom: python3 build/gen_v6.py && python3 build/build.py"""
import os, sys
from html import escape
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.chdir(os.path.join(HERE, ".."))
from projekty import P, STATUS, LIVE

TEL, TELH, MAIL = "791 632 675", "tel:+48791632675", "eyeamadrian@gmail.com"
ARR = '<i aria-hidden="true">→</i>'
SVG_ARROW = '<svg class="svg-i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
SVG_EXT = '<svg class="svg-i" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'
NAV = [("strony.html", "Strony"), ("aplikacje.html", "Programy"), ("automatyzacje.html", "Automatyzacje"), ("realizacje.html", "Realizacje")]

def head(title, desc, og="img/real/amflowers.webp", cur="", css=("indeks.css",), ld=""):
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{t}</a>' for h, t in NAV)
    links = "".join(f'\n<link rel="stylesheet" href="{c}">' for c in css)
    return f'''<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{og}"><meta property="og:locale" content="pl_PL"><meta property="og:type" content="website">
<meta name="theme-color" content="#141413">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">{links}{ld}
</head>
<body>
<a class="skip" href="#main">Przejdź do treści</a>
<header class="top" id="top-bar">
  <a class="wm" href="index.html#top">Adrian Wojtasik</a>
  <nav aria-label="Główna">{nav}</nav>
  <a class="cta-s" href="#kontakt">Zapytaj o wycenę</a>
</header>
<main id="main">'''

def hero(kick, h1, lead=None, cta=("#kontakt", "Zapytaj o wycenę"), sub=True):
    ln = "".join(f'<span class="ln{" dim" if i == len(h1) - 1 else ""}"><span>{t}</span></span> ' for i, t in enumerate(h1))
    left = f'<p class="lead">{lead}</p>' if lead else '<p class="facts"><span><b>od 2 500 zł</b> netto za wizytówkę</span><span><b>1 dzień</b> na odpowiedź</span><span><b>1 osoba</b> od rozmowy do publikacji</span></p>'
    return f'''
<section class="hero{' sub' if sub else ''}" id="top">
  <p class="kick"><span>{kick}</span><span>Adrian Wojtasik</span></p>
  <h1>{ln.strip()}</h1>
  <div class="hero-b">
    {left}
    <div class="acts"><a class="btn" href="{cta[0]}">{cta[1]} {ARR}</a><a class="tel" href="{TELH}">{TEL}</a></div>
  </div>
</section>'''

def sec(sid, h2, sub, body, cls=""):
    s = f'<p class="sec-sub">{sub}</p>' if sub else ""
    return f'''
<section class="sec {cls}" id="{sid}">
  <div class="sec-h"><h2>{h2}</h2>{s}</div>
  {body}
</section>'''

CONTACT = f'''
<section class="sec contact-sec lt" id="kontakt">
  <div class="sec-h"><h2>Opisz, czego potrzebujesz.</h2><p class="sec-sub">Odpowiem z wyceną, zwykle tego samego dnia.</p></div>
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
    <label class="full">Co chcesz zbudować? <small>(opcjonalnie)</small><textarea name="wiadomosc" id="f-msg" rows="3" placeholder="Np. strona dla restauracji z rezerwacjami"></textarea></label>
    <button class="btn" type="submit">Wyślij wiadomość {ARR}</button>
    <p class="fnote" role="status" aria-live="polite">Otworzy się Twoja poczta z gotową wiadomością.</p>
   </form>
  </div>
</section>'''

def foot(js=()):
    scripts = "".join(f'\n<script src="{j}" defer></script>' for j in ("indeks.js",) + tuple(js))
    return f'''
</main>
<footer class="foot">
  <p class="sig">Twój partner technologiczny: od prostej wizytówki po zaawansowane systemy.</p>
  <div class="fl"><a href="{TELH}">{TEL}</a><a href="mailto:{MAIL}">{MAIL}</a><a href="https://www.linkedin.com/in/adrian-wojtasik-224a4741a/" rel="noopener">LinkedIn</a><a href="https://github.com/FabianAdrianW" rel="noopener">GitHub</a><a href="pracownia.html">Pracownia kaligrafii</a></div>
  <!-- TODO: NIP, forma działalności, polityka prywatności -->
  <p class="fine">Adrian Fabian Wojtasik · Nadolice Wielkie · © 2026</p>
</footer>{scripts}
</body>
</html>
'''

def page(name, html):
    open(f"src/{name}.html", "w", encoding="utf-8").write(html)

STEPS = [("Rozmowa", "Pytam o klientów i o to, co dziś zabiera Ci czas."),
 ("Research", "Czytam opinie, oglądam miejsce i konkurencję."),
 ("Jeden pomysł", "Wybieram jedną rzecz, którą klienci zapamiętają."),
 ("Projekt", "Pokazuję wygląd, zanim powstanie kod. Ustalamy stałą cenę."),
 ("Budowa", "Koduję od zera. Postępy widzisz pod linkiem."),
 ("Publikacja", "Domena, Google, test na telefonach."),
 ("Opieka", "Zostaję. Za rok poprawia ta sama osoba.")]
STEPS_HTML = '<ol class="steps">' + "".join(f"<li><b>{a}</b><p>{b}</p></li>" for a, b in STEPS) + "</ol>"
PRICES = [("Strona wizytówka", "od 2 500 zł", "projekt, teksty, SEO lokalne, publikacja"),
 ("Strona firmowa", "od 4 500 zł", "do 5 podstron, formularze"),
 ("Sklep internetowy", "od 8 000 zł", "koszyk, płatności BLIK i kartą"),
 ("Programy i automatyzacje", "wycena", "po rozmowie, zależnie od zakresu"),
 ("Opieka", "od 150 zł / mies.", "zmiany, aktualizacje, kopie")]

# ---------------- strona główna: slider + podgląd ----------------
BY = {p["key"]: p for p in P}
def thumbs(keys):
    return '<div class="pv-thumbs">' + "".join(f'<a href="realizacje.html#{BY[k]["slug"]}"><img src="img/real/{k}.webp" alt="{escape(BY[k]["short"])}" loading="lazy" width="1440" height="900"><span>{escape(BY[k]["short"])}</span></a>' for k in keys) + "</div>"

HOME = [
 ("strony", "Strony internetowe", "strony.html",
  '<p class="pv-big">Wizytówki, strony firmowe i sklepy. Każda projektowana od zera.</p>'
  '<dl class="pv-dl"><div><dt>Cena</dt><dd>od 2 500 zł netto</dd></div><div><dt>Czas</dt><dd>zwykle 2–4 tygodnie</dd></div><div><dt>W cenie</dt><dd>teksty, SEO lokalne, publikacja</dd></div></dl>'
  f'<a class="more" href="strony.html#kalkulator">Policz cenę w kalkulatorze {ARR}</a>'),
 ("programy", "Aplikacje i programy", "aplikacje.html",
  '<p class="pv-big">Narzędzia szyte pod to, jak naprawdę pracujesz.</p>'
  '<ul class="pv-chips"><li>Rezerwacje</li><li>Wyceny online</li><li>Panel pracownika</li><li>Sklep</li></ul>'
  f'<a class="more" href="aplikacje.html">Zobacz dema na żywo {ARR}</a>'),
 ("automatyzacje", "Automatyzacje", "automatyzacje.html",
  '<p class="pv-big">Powtarzalna praca, która dzieje się sama.</p>'
  '<p class="pv-flow"><span>Formularz</span><i></i><span>Kalendarz</span><i></i><span>SMS</span></p>'
  '<p class="pv-num"><b>ok. 3 h</b> tygodniowo mniej przy telefonie <small>przykład</small></p>'
  f'<a class="more" href="automatyzacje.html">Zobacz, jak to działa {ARR}</a>'),
 ("realizacje", "Realizacje", "realizacje.html",
  f'<p class="pv-big">{len(P)} projektów: kwiaciarnie, restauracje, weterynarz, ubezpieczenia.</p>' + thumbs(["amflowers", "eskander", "polfinans"]) +
  f'<a class="more" href="realizacje.html">Wszystkie realizacje {ARR}</a>'),
 ("jak-pracuje", "Jak pracuję", None,
  '<p class="pv-big">Siedem kroków, jedna osoba. Cenę znasz przed startem.</p>' +
  '<ol class="pv-steps">' + "".join(f"<li>{a}</li>" for a, _ in STEPS) + "</ol>"),
 ("ceny", "Ceny", None,
  '<ul class="pv-prices">' + "".join(f"<li><span>{a}</span><b>{b}</b></li>" for a, b, _ in PRICES) + "</ul>"
  f'<a class="more" href="strony.html#kalkulator">Dokładniej w kalkulatorze {ARR}</a>'),
 ("o-mnie", "O mnie", None,
  '<p class="pv-big">Adrian Wojtasik. Najpierw rozumiem, potem buduję.</p>'
  '<p class="pv-txt">Studiuję psychologię i informatykę, wcześniej prowadziłem własną firmę. Pracuję na miejscu w Oławie, Oleśnicy i Wrocławiu, zdalnie w całej Polsce.</p>'),
 ("kontakt-pv", "Kontakt", "#kontakt",
  f'<a class="pv-tel" href="{TELH}">{TEL}</a><p class="pv-txt"><a href="mailto:{MAIL}">{MAIL}</a></p>'
  f'<a class="more" href="#kontakt">Napisz wiadomość {ARR}</a>'),
]
def wheel(items, cls=""):
    def li(i, t, h):
        tag = f'<a class="w-t" href="{h}">{t}</a>' if h else f'<button class="w-t" type="button">{t}</button>'
        return f'\n  <li class="w-item" id="{i}"{f" data-href=\"{h}\"" if h else ""}>{tag}</li>'
    lis = "".join(li(i, t, h) for i, t, h, _ in items)
    pv = "".join(f'\n  <div class="pv" data-for="{i}">{c}</div>' for i, _, _, c in items)
    return f'''
<section class="wheel {cls}" aria-label="Spis treści">
 <div class="stage">
 <ol class="w-list">{lis}
 </ol>
 <div class="w-pv">{pv}
 </div>
 </div>
</section>'''

LD = '\n<link rel="canonical" href="https://TODO-domena.pl/">\n<script type="application/ld+json">{"@context":"https://schema.org","@type":"ProfessionalService","name":"Adrian Wojtasik","slogan":"Twój partner technologiczny: od prostej wizytówki po zaawansowane systemy.","description":"Strony internetowe, programy i automatyzacje dla firm.","telephone":"+48791632675","email":"eyeamadrian@gmail.com","areaServed":["Oława","Oleśnica","Wrocław","PL"],"founder":{"@type":"Person","name":"Adrian Fabian Wojtasik","sameAs":["https://www.linkedin.com/in/adrian-wojtasik-224a4741a/","https://github.com/FabianAdrianW"]},"address":{"@type":"PostalAddress","addressLocality":"Nadolice Wielkie","addressRegion":"dolnośląskie","addressCountry":"PL"}}</script>'
page("index", head("Strony, programy i automatyzacje dla firm | Adrian Wojtasik",
  "Strony internetowe, programy i automatyzacje dla firm z Oławy, Oleśnicy, Wrocławia i całej Polski. Strona wizytówka od 2 500 zł netto.", ld=LD)
 + hero("Partner technologiczny", ["Strony, programy", "i automatyzacje", "dla Twojej firmy."], sub=False)
 + wheel(HOME) + CONTACT + foot())

# ---------------- strony + kalkulator ----------------
def opt(kind, name, val, label, price, desc, w=0, checked=False):
    nm = f' name="{name}"' if name else ""
    return (f'<label class="opt{" chk" if kind == "checkbox" else ""}"><input type="{kind}"{nm} value="{val}" data-l="{label}" data-w="{w}"{" checked" if checked else ""}>'
            f'<span><b>{label}</b><em>{price}</em><small>{desc}</small></span></label>')
CALC = f'''
  <form class="calc" id="calc" novalidate>
   <div class="calc-in">
    <fieldset><legend>Rodzaj strony</legend>
     {opt("radio","typ",2500,"Strona wizytówka","2 500 zł","Jedna strona z kilkoma sekcjami: kim jesteś, co robisz, jak dojechać.",2,True)}
     {opt("radio","typ",4500,"Strona firmowa","4 500 zł","Do 5 podstron, np. osobna dla każdej usługi. Lepsza widoczność w Google.",4)}
     {opt("radio","typ",8000,"Sklep internetowy","8 000 zł","Koszyk, płatność BLIK i kartą, powiadomienia o zamówieniach.",6)}
    </fieldset>
    <fieldset><legend>Dodatkowe podstrony <output id="c-pages-o">0</output></legend>
     <input type="range" id="c-pages" min="0" max="15" value="0" aria-label="Dodatkowe podstrony">
     <small class="hint-s">400 zł za każdą. Przydaje się, gdy masz dużo usług albo chcesz pisać aktualności.</small>
    </fieldset>
    <fieldset><legend>Dodatki</legend>
     {opt("checkbox","",1500,"Rezerwacje online","+1 500 zł","Klient sam wybiera termin, a Ty dostajesz go w kalendarzu.",1)}
     {opt("checkbox","",1200,"Panel do edycji treści","+1 200 zł","Sam zmieniasz ceny, zdjęcia i godziny, bez pisania do mnie.",1)}
     {opt("checkbox","",1200,"Wersja angielska","+1 200 zł","Cała strona po angielsku, z przełącznikiem języka.",1)}
     {opt("checkbox","",900,"Kalkulator wyceny","+900 zł","Taki jak ten. Klient liczy cenę, a Ty dostajesz gotowe zapytanie.",1)}
     {opt("checkbox","",1500,"Logo i brand book","+1 500 zł","Znak, kolory i kroje pisma, spójne na stronie i w social mediach.",1)}
    </fieldset>
    <fieldset><legend>Opieka po publikacji</legend>
     {opt("radio","opieka",0,"Bez opieki","0 zł","Poprawki zamawiasz, kiedy potrzebujesz.",0,True)}
     {opt("radio","opieka",150,"Opieka podstawowa","150 zł / mies.","Aktualizacje, kopie zapasowe i drobne zmiany.")}
     {opt("radio","opieka",300,"Opieka z rozwojem","300 zł / mies.","Do tego co miesiąc jedno małe ulepszenie strony.")}
    </fieldset>
   </div>
   <aside class="calc-out" aria-live="polite">
    <p class="co-l">Szacunkowa cena</p>
    <p class="co-p"><span id="c-total">2 500</span> zł <small>netto</small></p>
    <p class="co-m" id="c-month"></p>
    <ul class="co-list" id="c-list"></ul>
    <p class="co-t">Czas realizacji: <b id="c-weeks">ok. 2 tygodnie</b></p>
    <a class="btn" id="c-send" href="#kontakt">Wyślij mi tę wycenę {ARR}</a>
    <p class="co-n">Cena orientacyjna. Dokładną kwotę podaję po rozmowie i nie zmienia się, dopóki nie zmienia się zakres.</p>
   </aside>
  </form>'''
INCL = [("Projekt od zera", "Bez szablonu. Wygląd wynika z Twojej firmy."),
 ("Jeden pomysł", "Coś, co klienci zapamiętają, np. tryb nocny."),
 ("Wygodna na telefonie", "Numer i przyciski zawsze pod kciukiem."),
 ("Teksty", "Piszę je na podstawie rozmowy i opinii."),
 ("SEO lokalne", "Miejscowości, Mapy Google, dane dla wyszukiwarek."),
 ("Publikacja", "Domena, hosting i zgłoszenie do Google.")]
INCL_HTML = '<ul class="cells">' + "".join(f"<li><b>{a}</b><p>{b}</p></li>" for a, b in INCL) + "</ul>"
def tiles_teaser(keys):
    return '<ul class="grid teaser">' + "".join(f'<li><a class="tile" href="realizacje.html#{BY[k]["slug"]}"><div class="tile-img"><img src="img/real/{k}.webp" alt="{escape(BY[k]["alt"])}" loading="lazy" width="1440" height="900"></div><div class="tile-cap"><b>{escape(BY[k]["short"])}</b><span>{BY[k]["kind"]} · {BY[k]["place"]}</span></div></a></li>' for k in keys) + "</ul>"

page("strony", head("Strony internetowe dla firm: kalkulator cen | Adrian Wojtasik",
  "Strony wizytówki, strony firmowe i sklepy dla firm z Oławy, Oleśnicy, Wrocławia i całej Polski. Policz cenę w kalkulatorze: wizytówka od 2 500 zł netto.", "img/real/brama.webp", cur="strony.html", css=("indeks.css", "real.css"))
 + hero("Strony internetowe", ["Strona, którą", "klienci", "zapamiętają."], "Wizytówki, strony firmowe i sklepy. Policz cenę w kalkulatorze, zanim do mnie napiszesz.", ("#kalkulator", "Policz cenę"))
 + sec("kalkulator", "Policz cenę strony.", "Zaznacz, czego potrzebujesz. Cena liczy się od razu.", CALC, "lt")
 + sec("w-cenie", "W każdej cenie.", "Niezależnie od rodzaju strony.", INCL_HTML)
 + sec("jak-pracuje", "Jak to wygląda.", "Siedem kroków, jedna osoba.", STEPS_HTML, "lt")
 + sec("przyklady", "Przykłady.", None, tiles_teaser(["brama", "eskander", "strelicja"]) + f'<a class="more" href="realizacje.html">Wszystkie realizacje {ARR}</a>')
 + CONTACT + foot())

# ---------------- programy: dema ----------------
def split(sid, h2, sub, extra, demo, flip=False):
    return f'''
<section class="sec split{' flip' if flip else ''}" id="{sid}">
  <div class="split-t"><h2>{h2}</h2><p class="sec-sub">{sub}</p>{extra}</div>
  <div class="split-d">{demo}</div>
</section>'''
def ticks(xs): return '<ul class="ticks">' + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"

DAYS = ["Pn 15", "Wt 16", "Śr 17", "Cz 18", "Pt 19"]
HOURS = ["9:00", "10:30", "12:00", "14:00", "15:30", "17:00"]
DEMO_REZ = ('<div class="dm dm-rez" data-demo="rez"><p class="dm-h">Wybierz termin</p><div class="dm-days">' +
  "".join(f'<button type="button"{" class=\"on\"" if i == 1 else ""}>{d}</button>' for i, d in enumerate(DAYS)) + '</div><div class="dm-hours">' +
  "".join(f'<button type="button"{" disabled" if h in ("10:30", "15:30") else ""}>{h}</button>' for h in HOURS) +
  '</div><p class="dm-ok" aria-live="polite">Kliknij wolną godzinę.</p></div>')
DEMO_WYC = ('<div class="dm dm-wyc" data-demo="wyc"><p class="dm-h">Wycena: malowanie mieszkania</p>'
  '<label class="dm-row"><span>Metraż ścian</span><output>120 m²</output><input type="range" min="20" max="400" step="10" value="120"></label>'
  '<label class="dm-chk"><input type="checkbox" data-k="mat" checked> z materiałem</label><label class="dm-chk"><input type="checkbox" data-k="gl"> z gładzią</label>'
  '<p class="dm-price">Szacunkowo <b>3 360 zł</b></p><p class="dm-s">Do Ciebie trafia gotowe zapytanie z tymi danymi.</p></div>')
TASKS = ["Oddzwonić do p. Nowak", "Zamówić materiał na wtorek", "Wysłać fakturę 12/2026", "Zdjęcia z realizacji"]
DEMO_PAN = ('<div class="dm dm-pan" data-demo="pan"><p class="dm-h">Dzisiaj · Marek <span class="dm-prog">1 / 4</span></p><ul>' +
  "".join(f'<li><label><input type="checkbox"{" checked" if i == 0 else ""}><span>{t}</span></label></li>' for i, t in enumerate(TASKS)) + '</ul><div class="dm-bar"><i></i></div></div>')
XL = [('Raport sprzedaży: IV kwartał 2026', '', '', ''), ('Klient', 'Miasto', 'Zamówienia', 'Wartość netto'), ('Kwiaciarnia Strelicja', 'Oława', '14', '8 420,00'), ('Phở Việt', 'Oława', '9', '5 130,00'), ('Brama Oleśnicka', 'Oleśnica', '11', '6 975,00'), ('Eskander', 'Miłoszyce', '6', '3 240,00'), ('Polfinans', 'Wrocław', '8', '4 880,00'), ('qmala.pl', 'Wrocław', '5', '2 950,00'), ('', '', 'Suma', '31 595,00')]
DEMO_EY = ('<div class="dm dm-ey" data-demo="ey"><div class="xl">'
  '<div class="xl-top"><span class="xl-logo">X</span><span>Sprzedaz_Q4.xlsx</span><em>Zapisano</em></div>'
  '<div class="xl-tabs"><b>Narzędzia główne</b><span>Wstawianie</span><span>Formuły</span><span>Dane</span><span>Widok</span></div>'
  '<div class="xl-fx"><span class="xl-ref">D9</span><i>fx</i><span>=SUMA(D3:D8)</span></div>'
  '<table class="xl-grid"><thead><tr><th></th><th>A</th><th>B</th><th>C</th><th>D</th></tr></thead><tbody>' +
  "".join(f'<tr><th>{i+1}</th>' + "".join(f'<td{" class=\"h\"" if i == 1 else (" class=\"n\"" if j >= 2 and c else "")}{" id=\"xl-sel\"" if (i, j) == (8, 3) else ""}>{c}</td>' for j, c in enumerate(r)) + '</tr>' for i, r in enumerate(XL)) +
  '</tbody></table><div class="xl-sheets"><b>Q4 2026</b><span>Klienci</span><span>+</span></div></div>'
  '<div class="dm-card"><b>querer</b><span>chcieć</span></div></div>')

def prog(sid, title, sub, xs, demo):
    return (sid, title, None, f'<p class="pv-big">{sub}</p>{demo}' + ticks(xs).replace('class="ticks"', 'class="ticks sm"'))
PROG = [
 prog("rezerwacje", "Rezerwacje online", "Klient sam wybiera wolny termin. Ty nie przerywasz pracy, żeby odebrać.", ["potwierdzenie i przypomnienie SMS", "podgląd dnia dla Ciebie"], DEMO_REZ),
 prog("wyceny", "Wycena na stronie", "Klient przesuwa suwak i widzi cenę. Ty dostajesz konkretne zapytanie.", ["Twoje stawki i zasady", "zapytanie z danymi na maila"], DEMO_WYC),
 prog("panel", "Panel dla zespołu", "Każdy widzi swoje zadania na dziś. Ty widzisz całość.", ["działa na telefonie w terenie", "historia: kto, co i kiedy"], DEMO_PAN),
 prog("eyelingo", "Przykład: Eyelingo", "Moja aplikacja do nauki języków. Fiszki pojawiają się w tle Twojej pracy, a nauka odbywa się ambientowo.", ["14 języków, od A1 do C2", '<a href="https://www.eyelingo.app" rel="noopener">eyelingo.app ↗</a>'], DEMO_EY),
 ("cena-programy", "Ile to kosztuje?", "#kontakt", f'<p class="pv-big">Programy wyceniam po rozmowie, bo każdy robi co innego.</p><p class="pv-txt">Cenę znasz przed startem i nie rośnie, dopóki nie zmienia się zakres.</p><a class="more" href="#kontakt">Opisz, czego potrzebujesz {ARR}</a>'),
]
page("aplikacje", head("Aplikacje i programy dla firm | Adrian Wojtasik",
  "Programy szyte pod Twoją firmę: rezerwacje, wyceny online, panele dla pracowników. Działają w przeglądarce i na telefonie.", "img/real/eyelingo-phone.webp", cur="aplikacje.html")
 + hero("Aplikacje i programy", ["Program, który", "pasuje do", "Twojej pracy."], "Zamiast arkusza i karteczek jedno narzędzie w przeglądarce i na telefonie. Każde demo obok listy działa, możesz je kliknąć.", ("#rezerwacje", "Zobacz dema"))
 + wheel(PROG, "dm-wheel") + CONTACT + foot())

# ---------------- automatyzacje: schematy ----------------
def flow(nodes, toast):
    n = "".join(f'<span class="fn">{x}</span>' + ('<i class="fl"><b></b></i>' if k < len(nodes) - 1 else "") for k, x in enumerate(nodes))
    return f'<div class="flow" data-flow><div class="fr">{n}</div><div class="toast"><b>{toast[0]}</b><span>{toast[1]}</span></div></div>'
def num(n, t): return f'<p class="num"><b>{n}</b> {t} <small>przykład</small></p>'
TOOLS = ["Gmail", "Kalendarz Google", "Arkusze Google", "SMS", "Fakturownia", "inFakt", "Messenger", "WhatsApp", "formularze na stronie", "Make", "n8n"]
page("automatyzacje", head("Automatyzacje dla firm | Adrian Wojtasik",
  "Automatyzacje, które robią powtarzalną pracę za Ciebie: rezerwacje, faktury, raporty i prośby o opinie.", "img/real/phoviet.webp", cur="automatyzacje.html")
 + hero("Automatyzacje", ["Praca, która", "dzieje się", "sama."], "Każdą automatyzację zaczynam od pytania: co robisz ręcznie więcej niż raz w tygodniu?", ("#rezerwacje", "Zobacz przykłady"))
 + split("rezerwacje", "Rezerwacje same trafiają do kalendarza.", "Zapytanie ze strony staje się terminem, a klient dostaje przypomnienie dzień wcześniej.", num("ok. 3 h", "tygodniowo mniej przy telefonie"), flow(["Formularz", "Kalendarz", "SMS"], ("SMS · 18:00", "Przypominamy o wizycie jutro o 10:00.")))
 + split("faktury", "Zamówienie od razu z fakturą.", "Nic nie przepisujesz. Klient dostaje fakturę, zanim spakujesz paczkę.", num("0 min", "przepisywania danych"), flow(["Zamówienie", "Faktura", "E-mail"], ("E-mail · teraz", "Faktura FV/12/2026 w załączniku.")), True)
 + split("raport", "Raport, który pisze się sam.", "W piątek rano dostajesz podsumowanie tygodnia w jednej wiadomości.", num("1 wiadomość", "zamiast pięciu arkuszy"), flow(["Zamówienia", "Zestawienie", "Piątek 7:00"], ("Raport tygodnia", "23 zamówienia · 9 zapytań · 4 terminy")))
 + split("opinie", "Więcej opinii w Google.", "Dzień po wizycie klient dostaje krótką prośbę z bezpośrednim linkiem.", num("2–3×", "więcej opinii w miesiącu"), flow(["Wizyta", "Następny dzień", "Prośba o opinię"], ("SMS · wtorek", "Dziękujemy za wizytę! Zostaw opinię w Google.")), True)
 + sec("narzedzia", "Z czym łączę.", "Działa na Twoich kontach, a dane zostają na serwerach w UE. Każdą automatyzację możesz w każdej chwili wyłączyć.", '<ul class="chips-l">' + "".join(f"<li>{t}</li>" for t in TOOLS) + "</ul>")
 + CONTACT + foot())

# ---------------- realizacje: jak na mogetopomoge.pl ----------------
def status(p): return f'<span class="st{" on" if p["status"] == LIVE else ""}">{STATUS[p["status"]]}</span>'
def img(k, alt, sizes):
    return (f'<img src="img/real/{k}.webp" srcset="img/real/{k}.webp 1440w, img/real/{k}@2x.webp 2880w" sizes="{sizes}" '
            f'alt="{escape(alt)}" width="1440" height="900" loading="lazy" decoding="async">')
def tile_img(p):
    if p.get("ey"):
        return ('<div class="tile-img ey"><img class="ey-logo" src="img/real/eyelingo-logo.webp" alt="Eyelingo" width="900" height="209" loading="lazy">'
                '<div class="ph"><img src="img/real/eyelingo-phone.webp" alt="" width="828" height="1280" loading="lazy"></div></div>')
    return f'<div class="tile-img">{img(p.get("swap") or p["key"], p["alt"], "(min-width:1181px) 31vw, (min-width:641px) 47vw, 92vw")}<span class="tile-panel">{p["tri"][2]}{SVG_ARROW}</span></div>'
def tile(p):
    dot = f'<i class="dot-st{" on" if p["status"] == LIVE else ""}" aria-hidden="true"></i>'
    return (f'<a class="tile" href="#{p["slug"]}" data-case="{p["slug"]}">{tile_img(p)}'
            f'<div class="tile-cap"><b>{escape(p["short"])}</b><span>{dot}{p["kind"]} · {p["place"]}</span></div></a>')
def ext_links(p):
    out = []
    for label, url in p["links"]:
        txt = f"Zobacz {label}" if p["status"] == LIVE else (f"Podgląd: {label}" if len(p["links"]) > 1 else "Podgląd roboczy")
        out.append(f'<a class="tl ext" href="{url}" target="_blank" rel="noopener">{txt}{SVG_EXT}</a>')
    return "".join(out)
def win(k, label, hidden=False):
    return (f'<div class="win-view" id="w-{k}" tabindex="0" role="region" aria-label="Cała strona {escape(label)}, przewijana"{" hidden" if hidden else ""}>'
            f'<img src="img/real/{k}-cala.webp" alt="Cała strona {escape(label)}, od nagłówka do stopki" width="1200" loading="lazy" decoding="async"></div>')
def case(p):
    if p.get("ey"):
        view = ('<div class="ey-cover"><div><img class="ey-logo" src="img/real/eyelingo-logo.webp" alt="Eyelingo, see the progress" width="900" height="209" loading="lazy">'
                '<p>Nauka języków w tle Twojej pracy. 14 języków, od A1 do C2.</p></div>'
                '<div class="phone"><img src="img/real/eyelingo-phone.webp" alt="Fiszka w aplikacji Eyelingo: querer, chcieć" width="828" height="1280" loading="lazy"></div></div>')
    else:
        keys = [("amflowers", "AM Flowers"), ("malgorzata", "Kwiaciarnia Małgorzata")] if p.get("duo") else [(p["key"], p["short"])]
        tabs = ""
        if len(keys) > 1:
            tabs = '<div class="tabs" role="tablist">' + "".join(f'<button type="button" role="tab" aria-selected="{"true" if j == 0 else "false"}" aria-controls="w-{k}">{escape(l)}</button>' for j, (k, l) in enumerate(keys)) + '</div>'
        view = tabs + f'<div class="win"><span class="hint glass" aria-hidden="true">Przewiń{SVG_ARROW}</span>' + "".join(win(k, l, j > 0) for j, (k, l) in enumerate(keys)) + '</div>'
    tri = "".join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in zip(("Wyzwanie", "Rozwiązanie", "Wyróżnik"), p["tri"]))
    kv = "".join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in p["kv"])
    decs = "".join(f'<li><b>{escape(t)}.</b> {x}</li>' for t, x in p["dec"])
    s = p["slug"]
    links = ext_links(p) or '<span class="tl muted">Podgląd po publikacji</span>'
    return (f'\n<article class="cs-item" id="{s}" data-slug="{s}" data-meta="{escape(p["short"])}" data-bg="img/real/{"eyelingo-phone" if p.get("ey") else (p.get("swap") or p["key"])}.webp" hidden aria-labelledby="h-{s}">'
            f'<div class="cs-view">{view}</div>'
            f'<div class="cs-side glass"><div style="display:grid;gap:10px"><div class="meta">{status(p)}<span>{p["kind"]} · {p["place"]}</span></div><h2 id="h-{s}">{escape(p["name"])}</h2></div>'
            f'<dl class="tri">{tri}</dl><div class="cs-links">{links}</div>'
            f'<button class="more-btn" type="button" aria-expanded="false" aria-controls="m-{s}">Czytaj więcej{SVG_ARROW}</button>'
            f'<div class="cs-more" id="m-{s}"><div>'
            f'<div class="blk"><h3>Punkt wyjścia</h3><p>{p["start"]}</p></div>'
            f'<div class="blk"><h3>Co zrobiłem</h3><p>{p["did"]}</p></div>'
            f'<div class="blk"><h3>Decyzje</h3><ul>{decs}</ul></div>'
            f'<dl class="kv">{kv}</dl></div></div></div></article>')

def rprev(p):
    tri = "".join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in zip(("Wyzwanie", "Rozwiązanie", "Wyróżnik"), p["tri"]))
    return (f'<a class="tile pv-tile" href="#{p["slug"]}" data-case="{p["slug"]}">{tile_img(p)}</a>'
            f'<p class="pv-meta">{status(p)}<span>{p["kind"]} · {p["place"]}</span></p>'
            f'<dl class="pv-dl pv-tri">{tri}</dl>'
            f'<a class="more" href="#{p["slug"]}" data-case="{p["slug"]}">Zobacz całą stronę {ARR}</a>')
RW = [("r-" + p["slug"], escape(p["short"]), None, rprev(p)) for p in P]
REAL = f'''
<section class="r-hero" id="top">
  <h1>Realizacje<sup>{len(P)}</sup></h1>
  <p class="lead">Każdy projekt od pomysłu do gotowej strony, z podglądem całej strony.</p>
</section>
''' + wheel(RW, "rl-wheel") + f'''
<div class="r-end"><p>Następna może być Twoja firma.</p><a class="btn" href="#kontakt">Opisz pomysł {ARR}</a></div>
<dialog class="cs" id="cs" aria-label="Realizacja">
  <div class="cs-bg" aria-hidden="true"><img alt=""><img alt=""></div>
  <div class="cs-bar glass">
    <span class="cs-n" id="csN"></span><span class="cs-name" id="csMeta"></span>
    <button class="rbtn prev" type="button" id="csPrev" aria-label="Poprzednia realizacja">{SVG_ARROW}</button>
    <button class="rbtn" type="button" id="csNext" aria-label="Następna realizacja">{SVG_ARROW}</button>
    <button class="cs-x" type="button" id="csX" aria-label="Zamknij"><svg class="svg-i" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
  </div>
  <div class="cs-items">{"".join(case(p) for p in P)}
  </div>
</dialog>'''
page("realizacje", head("Realizacje: strony dla firm z Oławy, Oleśnicy i Wrocławia | Adrian Wojtasik",
  "Kwiaciarnie, restauracje, studio tatuażu, weterynarz, ubezpieczenia. Każdy projekt opisany od pomysłu do gotowej strony, z podglądem całej strony.", "img/real/amflowers.webp", cur="realizacje.html", css=("indeks.css", "real.css"))
 + REAL + CONTACT + foot(("real.js",)))

# ---------------- pracownia ----------------
PRAC = open(os.path.join(HERE, "pracownia_body.html"), encoding="utf-8").read()
page("pracownia", head("Pracownia kaligrafii | Adrian Wojtasik",
  "Wpisz słowo po polsku, a sztuczna inteligencja dobierze znaki kanji i narysuje je pędzlem, kreska po kresce.", "img/real/eyelingo-phone.webp")
 + PRAC + CONTACT + foot(("pracownia.js",)))
print("ok")
