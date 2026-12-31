"""v6.3: generuje wszystkie strony (src/*.html).
Strona główna: pionowy slider z podglądem treści obok. Podstrony: przewijane sekcje bez okienek.
Realizacje: siatka i podgląd całej strony jak na mogetopomoge.pl (dane w build/projekty.py).
Uruchom: python3 build/gen_v6.py && python3 build/build.py"""
import os, sys
from html import escape
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.chdir(os.path.join(HERE, ".."))
from projekty import P, STATUS, LIVE
from branze import BRANZE, LISTA, KROKI

# Adres strony: po podpięciu domeny zmień tylko tę linijkę (canonical, og, sitemap, robots)
SITE = "https://fabianadrianw.github.io/Adrian-Wojtasik/"
WA = "https://wa.me/48791632675"
TEL, TELH, MAIL = "791 632 675", "tel:+48791632675", "eyeamadrian@gmail.com"
ARR = '<i aria-hidden="true">→</i>'
SVG_ARROW = '<svg class="svg-i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
SVG_EXT = '<svg class="svg-i" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'
NAV = [("strony.html", "Strony"), ("aplikacje.html", "Programy"), ("automatyzacje.html", "Automatyzacje"), ("widocznosc.html", "SEO i GEO"), ("realizacje.html", "Realizacje"), ("cennik.html", "Cennik")]

def head(title, desc, cur="", css=("indeks.css",), ld="", url=None, robots=""):
    here = cur or ("index.html" if url is None else "")
    url = SITE + (cur if url is None else url)
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{t}</a>' for h, t in NAV)
    links = "".join(f'\n<link rel="stylesheet" href="{c}">' for c in css)
    big = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == here else ""}>{t}</a>' for h, t in [("index.html", "Start")] + NAV + [("index.html#o-mnie", "O mnie")])
    return f'''<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}img/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="pl_PL"><meta property="og:type" content="website"><meta property="og:site_name" content="Adrian Wojtasik"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{url}">{robots}
<meta name="theme-color" content="#e9e4da">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="preload" href="fonts/inter-tight-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>{links}{ld}
</head>
<body>
<a class="skip" href="#main">Przejdź do treści</a>
<header class="top lt" id="top-bar">
  <a class="wm" href="index.html#top">Adrian Wojtasik</a>
  <nav aria-label="Główna">{nav}</nav>
  <a class="top-tel" href="{TELH}">{TEL}</a>
  <a class="cta-s" href="#kontakt">Zapytaj o wycenę</a>
</header>
<div class="menu" id="menu" hidden><div class="menu-s" role="dialog" aria-modal="true" aria-label="Menu"><i class="menu-u" aria-hidden="true"></i>
  <nav aria-label="Menu na telefonie">{big}</nav>
</div></div>
<main id="main">'''

CLIP = {"brama": ("Brama Oleśnicka", "brama-olesnicka"), "alan": ("Alan", "alan"), "eyelingo": ("Eyelingo", "eyelingo"),
 "qmala": ("Qmala", "qmala"), "eskander": ("Eskander", "eskander"), "tattoo": ("NASZA Tattoo", "nasza-tattoo")}
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path class="pa" d="M9 6v12M15 6v12"/><path class="pl" d="M8 5.5v13l10.5-6.5z"/></svg>'
def show(keys):
    """Ekran w hero: nagrania prawdziwych stron klientów, jedno po drugim (img/clip, tools/rec.py; zachowanie w indeks.js)."""
    fr = "".join(f'<a class="sh{" on" if i == 0 else ""}" href="realizacje.html#{CLIP[k][1]}" data-k="{k}"{"" if i == 0 else " tabindex=\"-1\" aria-hidden=\"true\""}>'
      f'<img {"src" if i == 0 else "data-src"}="img/clip/{k}.webp" {"srcset" if i == 0 else "data-srcset"}="img/clip/{k}-s.webp 720w, img/clip/{k}.webp 1440w" sizes="(max-width:760px) 88vw, 52vw" '
      f'alt="Strona {escape(CLIP[k][0])}" width="1440" height="900"{" fetchpriority=\"high\"" if i == 0 else ""} decoding="async"></a>' for i, k in enumerate(keys))
    names = "".join(f'<button type="button"{" aria-current=\"true\"" if i == 0 else ""}>{CLIP[k][0]}</button>' for i, k in enumerate(keys)) if len(keys) > 1 else ""
    return (f'<div class="show" data-show><div class="show-w">{fr}</div>'
      f'<div class="show-n" role="group" aria-label="Realizacje na ekranie">{names}<button type="button" class="show-p" aria-pressed="false" aria-label="Zatrzymaj film">{PLAY}</button></div></div>')
PHONES = [("eskander", "Eskander", "eskander"), ("brama", "Brama Oleśnicka", "brama-olesnicka"), ("tattoo", "NASZA Tattoo Shop", "nasza-tattoo")]
def phones():
    return '<div class="phones">' + "".join(f'<a class="ph-{i}" href="realizacje.html#{sl}"><img src="img/clip/{k}-tel.webp" alt="{t} na telefonie" width="600" height="1298" decoding="async"{" fetchpriority=\"high\"" if i == 1 else ""}></a>' for i, (k, t, sl) in enumerate(PHONES)) + '</div>'

def hero(h1, lead=None, cta=("#kontakt", "Zapytaj o wycenę"), alt=None, visual="", me=True):
    """Jeden układ na wszystkich podstronach: jasne tło, tekst po lewej na środku wysokości, obraz po prawej."""
    ln = "".join(f'<span class="ln"><span>{t}</span></span> ' for t in h1)
    second = f'<a class="btn ghost" href="{alt[0]}">{alt[1]}</a>' if alt else ""
    who = '<p class="me"><img src="img/adrian.webp" alt="" width="400" height="400"><span><b>Adrian Wojtasik</b>Odpisuję zwykle tego samego dnia</span></p>' if me else ""
    return f'''
<section class="hero lt{'' if visual else ' solo'}" id="top">
  <div class="hero-t">
    <h1>{ln.strip()}</h1>
    <p class="lead">{lead}</p>
    <div class="acts"><a class="btn" href="{cta[0]}">{cta[1]} {ARR}</a>{second}</div>
    {who}
  </div>
  {f'<div class="hero-v">{visual}</div>' if visual else ""}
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
  <div class="sec-h"><h2>Napisz, co chcesz mieć z głowy.</h2><p class="sec-sub">Odpowiem z wyceną, zwykle tego samego dnia.</p></div>
  <div class="contact">
   <div class="ch-list">
    <img class="face" src="img/adrian.webp" alt="Adrian Wojtasik" width="160" height="160" loading="lazy">
    <a class="bignum" href="{TELH}">{TEL}</a>
    <a href="mailto:{MAIL}">{MAIL}</a>
    <button class="copy" type="button" data-copy="{MAIL}">Kopiuj e-mail</button>
    <a href="{WA}" rel="noopener">WhatsApp</a>
   </div>
   <form id="form" novalidate>
    <label>Jak masz na imię?<input name="imie" autocomplete="given-name" required></label>
    <label>Telefon albo e-mail<input name="kontakt" autocomplete="tel" required></label>
    <label class="full">W czym mam pomóc?<textarea name="wiadomosc" id="f-msg" rows="3" placeholder="Np. mam restaurację i gubię rezerwacje z telefonu"></textarea></label>
    <div class="full sends"><button class="btn" type="submit" value="wa">Wyślij przez WhatsApp {ARR}</button><button class="btn ghost" type="submit" value="mail">Wyślij e-mailem</button></div>
    <p class="fnote" role="status" aria-live="polite">Otworzy się gotowa wiadomość, wystarczy ją wysłać.</p>
    <button class="copy fcopy" type="button" hidden>Skopiuj wiadomość</button>
   </form>
  </div>
</section>'''

def foot(js=()):
    scripts = "".join(f'\n<script src="{j}" defer></script>' for j in ("indeks.js",) + tuple(js))
    # Do uzupełnienia przez Adriana: NIP, forma działalności, polityka prywatności
    pages = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    return f'''
</main>
<div class="dock" id="dock"><a class="btn ghost" href="{TELH}">Zadzwoń</a><button class="btn mb" id="mbtn" type="button" aria-expanded="false" aria-controls="menu"><i aria-hidden="true"></i><span>Menu</span></button><a class="btn" href="#kontakt">Wycena</a></div>
<footer class="foot">
  <p class="sig">Twój partner technologiczny: od prostej wizytówki po zaawansowane systemy.</p>
  <nav class="fl" aria-label="Podstrony">{pages}</nav>
  <div class="fl"><a href="{TELH}">{TEL}</a><a href="mailto:{MAIL}">{MAIL}</a><a href="https://www.linkedin.com/in/adrian-wojtasik-224a4741a/" rel="noopener">LinkedIn</a><a href="https://github.com/FabianAdrianW" rel="noopener">GitHub</a><a href="pracownia.html">Pracownia kaligrafii</a></div>
  <p class="fine">Adrian Fabian Wojtasik · Nadolice Wielkie · © 2026</p>
  <p class="fine tm">Google, Google Analytics, Search Console i Mapy Google to znaki towarowe Google LLC.</p>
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
 ("Publikacja", "Podłączam domenę i Google, sprawdzam na telefonach."),
 ("Opieka", "Zostaję. Za rok poprawia ta sama osoba.")]
STEPS_HTML = '<ol class="steps">' + "".join(f"<li><b>{a}</b><p>{b}</p></li>" for a, b in STEPS) + "</ol>"
PRICES = [("Strona wizytówka", "od 2 500 zł", "projekt, teksty, SEO i GEO, publikacja"),
 ("Strona firmowa", "od 4 500 zł", "do 5 podstron, formularze"),
 ("Sklep internetowy", "od 7 000 zł", "5 podstron, koszyk, płatności BLIK i kartą"),
 ("Brand book", "w cenie strony", "kolory, kroje pisma i styl marki"),
 ("Programy i automatyzacje", "wycena", "po rozmowie, zależnie od zakresu"),
 ("Widoczność: SEO i GEO", "w cenie strony", "hasła, dane firmy, Profil Firmy, statystyki"),
 ("Opieka", "od 150 zł / mies.", "zmiany, aktualizacje, kopie")]

# schemat automatyzacji: kropka biegnie, węzły się zapalają, na końcu powiadomienie
def flow(nodes, toast):
    n = "".join(f'<span class="fn">{x}</span>' + ('<i class="fl"><b></b></i>' if k < len(nodes) - 1 else "") for k, x in enumerate(nodes))
    return f'<div class="flow" data-flow><div class="fr">{n}</div><div class="toast"><b>{toast[0]}</b><span>{toast[1]}</span></div></div>'

# ---------------- widoczność w Google: karty we własnym stylu strony ----------------
# Zasada: nazwy narzędzi tylko zwykłym tekstem. Bez logo Google i bez słów „partner Google” (wymagają zgody Google).
# Liczby w kartach są oznaczone jako przykład. Wyjątek: LH to prawdziwy pomiar tej strony, aktualizuj razem z datą.
LH = [("Wydajność", 100), ("Dostępność", 100), ("SEO", 100)]
LH_DATE = "30.12.2026"
def gcard(title, body, tag="przykład"):
    return f'<div class="gc"><p class="gc-h"><span>{title}</span><small>{tag}</small></p>{body}</div>'
def bars(rows):
    return '<ul class="gc-bars">' + "".join(f'<li style="--w:{v}%"><span>{a}</span><b>{v}%</b></li>' for a, v in rows) + "</ul>"
G_MAP = ('<svg class="gc-map" viewBox="0 0 560 150" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="M-10 112C90 96 150 132 250 104S430 40 570 58M120-10C132 50 176 90 170 160M330-10C322 40 372 90 392 160M-10 42C80 34 190 58 300 30S470 8 570 0"/>'
         '<g><circle cx="282" cy="72" r="26"/><circle cx="282" cy="72" r="8"/></g></svg>')
G_PROFIL = gcard("Twoja firma", G_MAP + '<p class="gc-st"><b>Otwarte</b> do 18:00, 5 min od Ciebie</p><ul class="pv-chips"><li>Zadzwoń</li><li>Wyznacz trasę</li><li>Strona</li></ul>')
G_ANALYTICS = gcard("Skąd przyszli klienci", bars([("Wyszukiwarka", 48), ("Mapy", 27), ("Instagram", 16), ("Z polecenia", 9)]))
G_SEARCH = gcard("Co wpisują w Google", '<table class="gc-t"><thead><tr><th scope="col">Hasło</th><th scope="col">Wejścia</th><th scope="col">Pozycja</th></tr></thead><tbody>'
  + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in [("kwiaciarnia oława", 64, 2), ("bukiet ślubny oława", 31, 4), ("kwiaty z dostawą", 12, 9)]) + "</tbody></table>")
G_SPEED = gcard("Wynik na telefonie", '<ul class="gc-r">' + "".join(f'<li><svg viewBox="0 0 80 80" aria-hidden="true"><circle cx="40" cy="40" r="35"/><circle cx="40" cy="40" r="35" pathLength="100" stroke-dasharray="{v} 100"/></svg><b>{v}</b><span>{a}</span></li>' for a, v in LH) + "</ul>", f"PageSpeed Insights, {LH_DATE}")
PSI = "https://pagespeed.web.dev/analysis?url=" + (SITE + "widocznosc.html").replace(":", "%3A").replace("/", "%2F") + "&amp;form_factor=mobile"
def gp(big, card, txt): return f'<p class="pv-big">{big}</p>{card}<p class="pv-txt">{txt.replace(" i ", " i&nbsp;")}</p>'
G_SEO = gcard("Google · kwiaciarnia oława", '<div class="gc-s"><small>twojafirma.pl</small><b>Kwiaciarnia w Oławie: bukiety i dostawa tego samego dnia</b><p>Bukiety na zamówienie, wiązanki ślubne i dostawa w Oławie. Zadzwoń lub zamów na stronie.</p></div><div class="gc-s cien" aria-hidden="true"><i></i><i></i></div>')
G_GEO = gcard("Rozmowa z asystentem AI", '<p class="gc-q">Kto zrobi bukiet ślubny w Oławie?</p><p class="gc-a">Bukiety ślubne na zamówienie robi <b>Twoja firma</b>. Termin warto zarezerwować miesiąc wcześniej. <span>Źródło: twojafirma.pl</span></p>')
G_POZ = gcard("Pozycja na „kwiaciarnia oława”", '<svg class="gc-l" viewBox="0 0 560 150" role="img" aria-label="Przykładowy wykres: pozycja rośnie z 18 na 3 w pół roku"><path class="s" d="M20 20H540M20 75H540M20 130H540"/><path class="l" d="M20 126C70 124 90 112 124 108S190 96 228 84s70-6 104-24 70-18 104-26 60-8 104-10"/><circle cx="540" cy="24" r="7"/></svg><p class="gc-m"><span>lipiec: 18</span><b>grudzień: 3</b></p>')
SEO = [
 ("seo", "Pozycjonowanie (SEO)", None, gp("Google rozumie, co robisz, gdzie i dla kogo.", G_SEO,
   "Dobieram hasła, układam podstrony i poprawiam tytuły, teksty oraz technikę strony.")),
 ("geo", "Odpowiedzi AI (GEO)", None, gp("Klient pyta ChatGPT albo Gemini, a AI ma skąd wziąć Twoją firmę.", G_GEO,
   "Piszę konkretne odpowiedzi na pytania klientów i oznaczam dane firmy tak, żeby AI mogło je zacytować.")),
 ("kontrola", "Kontrola pozycji", None, gp("Co miesiąc wiesz, co się zmieniło i co robię dalej.", G_POZ,
   "Sprawdzam pozycje, wejścia i odpowiedzi AI. Pierwszego miejsca nie obiecuję, bo o nim decyduje Google.")),
]
GOOGLE = [
 ("g-profil", "Profil Firmy", None, gp("Klient szuka w okolicy i od razu ma Twój telefon, godziny i dojazd.", G_PROFIL,
   "Zakładam albo porządkuję Profil Firmy w Google i łączę go ze stroną.")),
 ("g-opinie", "Opinie Google", None, gp("Od podziękowania do okna opinii jedno dotknięcie.", flow(["Wizyta", "Link lub kod QR", "Opinia"], ("SMS · następnego dnia", "Dziękujemy za wizytę. Tu możesz zostawić opinię.")),
   "Przygotowuję link i kod QR na ladę, wizytówkę albo do SMS-a. Opinie od klientów pokazuję też na stronie.")),
 ("g-analytics", "Google Analytics", None, gp("Widzisz, skąd przychodzą klienci i co klikają.", G_ANALYTICS,
   "Podłączam Analytics razem ze zgodą na cookies i ustawiam pomiar telefonów i formularzy.")),
 ("g-search", "Search Console", None, gp("Wiesz, czego ludzie szukają, zanim do Ciebie trafią.", G_SEARCH,
   "Zgłaszam stronę do Google, sprawdzam błędy i podpowiadam, jakiej podstrony brakuje.")),
 ("g-szybkosc", "Szybkość", None, gp("Strona otwiera się szybko, także na telefonie.", G_SPEED,
   "Mierzę ją przed oddaniem w PageSpeed Insights, darmowym narzędziu Google.") + f'<a class="more" href="{PSI}" rel="noopener">Sprawdź ten wynik {ARR}</a>'),
]

# ---------------- strona główna: slider + podgląd ----------------
BY = {p["key"]: p for p in P}
def thumbs(keys):   # miniatury 640 px (-t): pełne obrazy przycinały przewijanie
    return '<div class="pv-thumbs">' + "".join(f'<a href="realizacje.html#{BY[k]["slug"]}"><img src="img/real/{k}-t.webp" alt="{escape(BY[k]["short"])}" loading="lazy" width="640" height="400"><span>{escape(BY[k]["short"])}</span></a>' for k in keys) + "</div>"

# Kolejność sprzedaży: uczucie, potem problem („Dziś”), potem rozwiązanie („Ze mną”). Bez obietnic liczby klientów.
# Zdjęcia scen: img/sceny/ (tools/sceny.py). Podpisu nie mają, bo to ilustracje, a nie zdjęcia klientów.
def scene(k, alt, w=1280, h=720, sizes="(max-width:760px) 90vw, 608px", cls="pv-img sc", load='loading="lazy" decoding="async"'):
    return f'<img class="{cls}" src="img/sceny/{k}.webp" srcset="img/sceny/{k}-s.webp 800w, img/sceny/{k}.webp {w}w" sizes="{sizes}" alt="{alt}" width="{w}" height="{h}" {load}>'
def hero_scene(k, alt, card):   # zdjęcie w pierwszym ekranie z kartą na dole
    return '<div class="scena-h">' + scene(k, alt, 1440, 1080, "(max-width:760px) 92vw, 52vw", "sc", 'fetchpriority="high"') + card + '</div>'
def feel(k, alt, big, today, me, href, more):
    return (scene(k, alt, cls='pv-img sc up' if k == 'kwiaciarka' else 'pv-img sc') + f'<p class="pv-big">{big}</p><dl class="ba"><div><dt>Dziś</dt><dd>{today}</dd></div><div><dt>Ze mną</dt><dd>{me}</dd></div></dl>'
            f'<a class="more" href="{href}">{more} {ARR}</a>')
FEEL = [
 ("f-spokoj", "spokój", None, feel("kwiaciarka", "Uśmiechnięta kwiaciarka układa bukiet, a telefon leży odłożony na stole",
   "Sprawy internetu masz z głowy.",
   "Coś przestało działać na stronie i nie wiesz, do kogo zadzwonić.", "Dzwonisz do mnie. W opiece od 150 zł miesięcznie robię aktualizacje, kopie i drobne zmiany.", "cennik.html#k-opieka", "Sprawdź opiekę")),
 ("f-pewnosc", "pewność", None, feel("sklep", "Właścicielka sklepu z ceramiką podaje klientowi miskę, oboje się śmieją",
   "Wiesz, że łatwo Cię znaleźć.",
   "Telefon milczy, a ludzie z okolicy trafiają do konkurencji.", "Strona i Profil Firmy w Google pomagają Cię znaleźć, a do telefonu jest jedno dotknięcie.", "strony.html", "Zobacz strony")),
 ("f-kontrola", "kontrolę", None, feel("studio", "Właściciel firmy z uśmiechem patrzy w laptop w jasnym, nowoczesnym studiu",
   "Wiesz, co działa, i przestajesz zgadywać.",
   "Płacisz za ulotki i reklamy, ale nie wiesz, co przyniosło klienta.", "W prostych statystykach widzisz, skąd przyszły telefony i zapytania.", "widocznosc.html#g-analytics", "Zobacz, co mierzę")),
 ("f-wieczor", "wolny wieczór", None, feel("rodzina", "Rodzice grają z dziećmi w piłkę w ogrodzie",
   "Zamykasz firmę i naprawdę kończysz pracę.",
   "Po godzinach odpisujesz, umawiasz terminy i przepisujesz dane.", "Rezerwacje, przypomnienia i faktury wysyłają się same.", "automatyzacje.html", "Zobacz automatyzacje")),
 ("f-duma", "dumę", None, feel("duma", "Właściciel restauracji pokazuje na telefonie stronę Bramy Oleśnickiej",
   "Podajesz adres strony i nie musisz się tłumaczyć.",
   "Mówisz klientom, że strona jest stara i niedługo ją poprawisz.", "Dostajesz stronę zaprojektowaną od zera, która pokazuje, jak dobrze pracujesz.", "realizacje.html", "Zobacz realizacje")),
]
HOME = [
 ("strony", "Strony internetowe", "strony.html",
  '<img class="pv-img" src="img/real/tattoo.webp" alt="Strona studia NASZA Tattoo Shop" width="1440" height="900" loading="lazy">'
  '<p class="pv-big">Pierwsze wrażenie, na które pracujesz. Wizytówki, strony firmowe i sklepy.</p>'
  '<dl class="pv-dl"><div><dt>Cena</dt><dd>od 2 500 zł netto</dd></div><div><dt>Czas</dt><dd>zwykle 2–4 tygodnie</dd></div><div><dt>W cenie</dt><dd>brand book, teksty, SEO i GEO</dd></div></dl>'
  f'<a class="more" href="cennik.html#kalkulator">Policz cenę w kalkulatorze {ARR}</a>'),
 ("programy", "Aplikacje i programy", "aplikacje.html",
  '<img class="pv-img" src="img/real/eyelingo.webp" alt="Aplikacja Eyelingo" width="1440" height="900" loading="lazy">'
  '<p class="pv-big">Nic nie ginie na karteczkach, bo wszystko jest w jednym miejscu.</p>'
  '<ul class="pv-chips"><li>Rezerwacje</li><li>Wyceny online</li><li>Panel pracownika</li><li>Sklep</li></ul>'
  f'<a class="more" href="aplikacje.html">Zobacz dema na żywo {ARR}</a>'),
 ("automatyzacje", "Automatyzacje", "automatyzacje.html",
  '<p class="pv-big">Odzyskujesz czas, który dziś zabiera przepisywanie i przypominanie.</p>'
  + flow(["Formularz", "Kalendarz", "SMS"], ("SMS · 18:00", "Przypominamy o wizycie jutro o 10:00.")) +
  '<p class="pv-txt">Klient sam rezerwuje termin, a dzień przed wizytą dostaje przypomnienie.</p>'
  f'<a class="more" href="automatyzacje.html">Zobacz, jak to działa {ARR}</a>'),
 ("google", "Widoczność w Google i AI", "widocznosc.html",
  '<p class="pv-big">Klienci Cię znajdują, a Ty wiesz skąd.</p>' + G_SEO +
  '<ul class="pv-chips"><li>SEO</li><li>GEO, czyli odpowiedzi AI</li><li>Profil Firmy w Google</li><li>Kontrola pozycji</li></ul>'
  f'<a class="more" href="widocznosc.html">Zobacz, co robię {ARR}</a>'),
 ("realizacje", "Realizacje", "realizacje.html",
  f'<p class="pv-big">Zobacz, jak może wyglądać Twoja firma. {len(P)} projektów: restauracje, fotograf, elektrycy, weterynarz, studio tatuażu.</p>' + thumbs(["brama", "alan", "qmala", "eskander"]) +
  f'<a class="more" href="realizacje.html">Wszystkie realizacje {ARR}</a>'),
 ("jak-pracuje", "Jak pracuję", None,
  '<p class="pv-big">Od początku wiesz, co dalej i ile to kosztuje.</p>' +
  '<ol class="pv-steps more-s">' + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in STEPS) + "</ol>"),
 ("ceny", "Ceny", None,
  '<p class="pv-big">To ceny wyjściowe. Kwotę ustalamy razem przed startem i nie rośnie, dopóki nie zmieniamy zakresu.</p><ul class="pv-prices">' + "".join(f"<li><span>{a}</span><b>{b}</b></li>" for a, b, _ in PRICES) + "</ul>"
  f'<a class="more" href="cennik.html#kalkulator">Dokładniej w kalkulatorze {ARR}</a>'),
]
def wheel(items, cls="", titles=(), gaps=()):
    """Jedna ciągła scena na stronę. Dwa slidery pod rząd dawały pustą drogę i szarpnięcie na styku,
    dlatego grupy łączymy w jeden. titles=[(tekst, od, do)] gasną same, gaps=[nr pozycji] to przerwa przed grupą."""
    hs = "".join(f'\n <h2 class="w-h" data-from="{a}" data-to="{b}">{t}</h2>' for t, a, b in titles)
    def li(i, t, h):
        tag = f'<a class="w-t" href="{h}">{t}</a>' if h else f'<button class="w-t" type="button">{t}</button>'
        return f'\n  <li class="w-item" id="{i}"{f" data-href=\"{h}\"" if h else ""}>{tag}</li>'
    lis = "".join(li(i, t, h) for i, t, h, _ in items)
    # telefon: nagłówek i treść jedno pod drugim (.pv-g, .pv-t); na komputerze te nagłówki są ukryte
    box = lambda its: "".join(f'\n  <div class="pv" data-for="{i}"><h3 class="pv-t">{t}</h3>{c}</div>' for i, t, _, c in its)
    pv = "".join(f'\n  <div class="w-g{" stos" if "f-wheel" in cls and a == 0 else ""}"><h2 class="pv-g" data-from="{a}" data-to="{b}">{t}</h2>{box(items[a:b + 1])}\n  </div>' for t, a, b in titles) or box(items)
    return f'''
<section class="wheel {cls}" aria-label="{titles[0][0] if titles else "Spis treści"}" data-gaps="{",".join(map(str, gaps))}">
 <div class="stage">{hs}
 <ol class="w-list">{lis}
 </ol>
 <div class="w-pv">{pv}
 </div>
 </div>
</section>'''

LD = '\n<script type="application/ld+json">{"@context":"https://schema.org","@type":"ProfessionalService","name":"Adrian Wojtasik","url":"' + SITE + '","image":"' + SITE + 'img/og.jpg","priceRange":"od 2500 zł","slogan":"Twój partner technologiczny: od prostej wizytówki po zaawansowane systemy.","description":"Strony internetowe, programy i automatyzacje dla firm.","telephone":"+48791632675","email":"eyeamadrian@gmail.com","areaServed":["Oława","Oleśnica","Wrocław","PL"],"founder":{"@type":"Person","name":"Adrian Fabian Wojtasik","sameAs":["https://www.linkedin.com/in/adrian-wojtasik-224a4741a/","https://github.com/FabianAdrianW"]},"address":{"@type":"PostalAddress","addressLocality":"Nadolice Wielkie","addressRegion":"dolnośląskie","addressCountry":"PL"}}</script>'
TECH = ["HTML", "CSS", "JavaScript", "Google Analytics", "Search Console", "PageSpeed Insights", "Cloudflare", "GitHub", "Make", "n8n"]
TECH_HTML = '\n<section class="tech lt" aria-labelledby="h-tech"><h2 id="h-tech">Narzędzia, z którymi pracuję</h2><ul>' + "".join(f"<li>{t}</li>" for t in TECH) + "</ul></section>"
# Prawdziwe opinie klientów: (treść, imię i firma, link do opinii). Sekcja pokazuje się dopiero, gdy lista nie jest pusta.
OPINIE = []
OPINIE_HTML = "" if not OPINIE else '\n<section class="sec lt" id="opinie"><div class="sec-h"><h2>Co mówią klienci.</h2></div><ul class="ops">' + "".join(f'<li><p>{a}</p><b>{b}</b><a href="{c}" rel="noopener">Opinia z Google</a></li>' for a, b, c in OPINIE) + "</ul></section>"
ABOUT = f'''
<section class="about lt" id="o-mnie">
  <div class="about-p"><img src="img/adrian-biurko-m.webp" srcset="img/adrian-biurko-s.webp 800w, img/adrian-biurko-m.webp 1400w, img/adrian-biurko.webp 2420w" sizes="(max-width:760px) 130vw, 62vw" alt="Adrian Wojtasik przy biurku z laptopem" width="2420" height="1570" loading="lazy" decoding="async"></div>
  <div class="about-t">
    <h2>Cześć, jestem Adrian.</h2>
    <p class="about-l">Studiuję psychologię i informatykę, a wcześniej prowadziłem własną firmę. Wiem, że strona ma przynosić telefony i zapytania, więc zaczynam od pytań o Twoich klientów.</p>
    <p>Pracuję na miejscu w Oławie, Oleśnicy i Wrocławiu, zdalnie w całej Polsce. Od pierwszej rozmowy do publikacji rozmawiasz ze mną.</p>
    <div class="acts"><a class="btn" href="{TELH}">Zadzwoń: {TEL}</a><a class="btn ghost" href="realizacje.html">Zobacz realizacje</a></div>
  </div>
</section>'''
page("index", head("Strony, programy i automatyzacje dla firm | Adrian Wojtasik",
  "Zajmij się firmą, internet zostaw mi. Strony internetowe, programy i automatyzacje dla firm z Oławy, Oleśnicy, Wrocławia i całej Polski.", ld=LD)
 + hero(["Zajmij się firmą.", "Internet", "zostaw mi."], "Robię strony internetowe, programy i automatyzacje dla firm. Masz jedną osobę, jeden numer telefonu i cenę znaną przed startem.", alt=("cennik.html", "Zobacz cennik"), visual=show(("brama", "alan", "eyelingo", "qmala", "eskander", "tattoo")))
 + wheel(FEEL + HOME, "g-wheel f-wheel lt", [("Pozwól sobie na", 0, 4), ("Zostaw mi", 5, 8), ("Sprawdź", 9, 11)], [5, 9]) + OPINIE_HTML + ABOUT + TECH_HTML + CONTACT + foot())

# ---------------- strony + kalkulator ----------------
# Zawsze w cenie strony. Jedno źródło dla Cennika i podstrony Strony. Domena i hosting są poza ceną.
BB = ("Brand book", "Kolory, kroje pisma i styl Twojej marki zebrane w jednym miejscu. Strona, ulotka i Instagram wyglądają potem jak jedna firma.")
INCLUDED = [("Projekt od zera", "bez gotowego szablonu", "M4 20l1-4L16 5l3 3L8 19zM14 7l3 3"),
 ("Wersja na komputer i telefon", "osobno dopracowany układ", "M10 17H3V5h16v3M7 20h4M14 11h6v10h-6zM17 18.5h.01"),
 ("Teksty", "piszę je z rozmowy z Tobą", "M4 6h16M4 11h16M4 16h9"),
 ("Publikacja", "podłączam domenę i sprawdzam całość", "M12 16V4M7 9l5-5 5 5M4 16v4h16v-4"),
 ("Pozycjonowanie (SEO)", "hasła, teksty i technika strony", "M10.5 4a6.5 6.5 0 1 1 0 13 6.5 6.5 0 0 1 0-13zM15.5 15.5L21 21"),
 ("Odpowiedzi AI (GEO)", "dane firmy czytelne dla ChatGPT", "M4 5h16v11h-8l-5 4v-4H4zM9 10.5h.01M12 10.5h.01M15 10.5h.01"),
 ("Profil Firmy i opinie", "porządek w Google, link do opinii", "M12 21c-4-5-6.500-8-6.500-11a6.500 6.500 0 0 1 13 0c0 3-2.500 6-6.500 11zM12 7.500a2.500 2.500 0 1 1 0 5 2.500 2.500 0 0 1 0-5z"),
 ("Statystyki", "Google Analytics i Search Console", "M5 20v-7M12 20V5M19 20v-10")]
OUT = "Domena i hosting są poza ceną. Opłacasz je osobno, a ja pomagam je wybrać i podłączyć."
CHK = '<svg class="svg-i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
def opt(kind, name, key, val, label, price, desc, w=0, checked=False, tag=""):
    nm = f' name="{name}"' if name else ""
    return (f'<label class="opt{" chk" if kind == "checkbox" else ""}"><input type="{kind}"{nm} value="{val}" data-key="{key}"{" data-in5" if tag else ""} data-l="{label}" data-w="{w}"{" checked" if checked else ""}>'
            f'<span class="tk">{CHK}</span><b>{label}</b><em>{price}</em><small>{desc}</small>{f"<mark>{tag}</mark>" if tag else ""}</label>')
def group(i, title, note, body):
    return f'<fieldset class="grp" id="{i}"><legend>{title}</legend>' + (f'<p class="grp-n">{note}</p>' if note else "") + body + '</fieldset>'
BUILD = (
 group("k-rodzaj", "Rodzaj strony", "", '<div class="opts three">'
  + opt("radio","typ","wiz",2500,"Wizytówka","2 500 zł","Jedna strona: kim jesteś, co robisz, jak dojechać.",2,True)
  + opt("radio","typ","firm",4500,"Strona firmowa","4 500 zł","Osobna podstrona dla każdej usługi.",4,tag="5 podstron w cenie")
  + opt("radio","typ","sklep",7000,"Sklep","7 000 zł","Koszyk, BLIK i karta, powiadomienia o zamówieniach.",6,tag="5 podstron w cenie") + '</div>')
 + group("k-podstrony", "Dodatkowe podstrony", '<span id="c-note">200 zł za każdą</span>', '<div class="stp-r"><div class="stp"><button type="button" data-st="-1" aria-label="Odejmij podstronę">−</button><input type="range" id="c-pages" min="0" max="15" value="0" aria-label="Dodatkowe podstrony"><button type="button" data-st="1" aria-label="Dodaj podstronę">+</button><output id="c-pages-o" for="c-pages">0</output></div><label class="opt chk idk"><input type="checkbox" id="c-idk"><span class="tk">' + CHK + '</span><b>Nie wiem, doradź mi</b></label></div>')
 + group("k-dodatki", "Dodatki", "możesz wybrać kilka", '<div class="opts two">'
  + opt("checkbox","","rez",500,"Rezerwacje online","+500 zł","Klient wybiera termin, Ty masz go w kalendarzu.",1)
  + opt("checkbox","","panel",500,"Panel do edycji","+500 zł","Sam zmieniasz ceny, zdjęcia i godziny.",1)
  + opt("checkbox","","en",500,"Wersja obcojęzyczna","+500 zł","Cała strona z przełącznikiem języka.",1)
  + opt("checkbox","","kalk",500,"Kalkulator wyceny","+500 zł","Klient liczy cenę, Ty dostajesz zapytanie.",1)
  + opt("checkbox","","logo",750,"Logo","+750 zł","Znak Twojej firmy, dopasowany do brand booka.",1) + '</div>')
 + group("k-opieka", "Opieka po publikacji", "", '<div class="opts three">'
  + opt("radio","opieka","op0",0,"Bez opieki","0 zł","Poprawki zamawiasz, kiedy potrzebujesz.",0,True)
  + opt("radio","opieka","op1",150,"Podstawowa","150 zł / mies.","Aktualizacje, kopie i drobne zmiany.")
  + opt("radio","opieka","op2",300,"Z rozwojem","300 zł / mies.","Do tego co miesiąc małe ulepszenie.") + '</div>'))
# Mała strona w karcie: każda opcja z kalkulatora dokłada na niej swój element (klasy h-* ustawia indeks.js)
MOCK = """<div class="mk" aria-hidden="true"><i class="mk-s"></i><i class="mk-s"></i><i class="mk-s"></i>
 <div class="mk-w"><div class="mk-n"><i class="mk-l"></i><span class="mk-t"><i></i><i></i><i></i><i></i><i></i></span><span class="mk-en">PL / EN</span><svg class="svg-i mk-k" viewBox="0 0 24 24"><path d="M3 5h3l2.4 10h9.2L20 8H7M10 19.5h.01M17 19.5h.01"/></svg></div>
  <div class="mk-h"><span><i></i><i></i><i class="b"></i></span><i class="im"></i></div>
  <div class="mk-c"><i></i><i></i><i></i></div>
  <div class="mk-m"><span class="m-rez"><b>Rezerwacje</b><u><i></i><i></i><i class="x"></i><i></i><i></i></u></span><span class="m-kalk"><b>Wycena</b><u class="ln"><i></i></u></span></div></div>
 <span class="mk-e"><svg class="svg-i" viewBox="0 0 24 24"><path d="M4 20l1-4L16 5l3 3L8 19l-4 1z"/></svg>Edytuj</span>
 <div class="mk-p"><i class="im"></i><i></i><i></i><i class="b"></i></div>
 <span class="mk-o"><svg class="svg-i" viewBox="0 0 24 24"><path d="M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6zM9 12l2 2 4-4"/></svg>Opieka</span></div>"""
def bill(title):
    return (f'<h3>{title}</h3>{MOCK}<p class="bl-in">{CHK}<a href="#w-cenie">Brand book i {len(INCLUDED)} innych rzeczy</a><b>0 zł</b></p>'
            '<ul class="bl" data-bl></ul>'
            '<p class="c-sum"><span>Razem netto</span><b><span data-sum>2 500</span> zł</b></p>'
            '<p class="bl-t"><span data-weeks>ok. 2 tygodnie</span><span data-month></span></p>'
            f'<a class="btn" data-send href="#kontakt">Wyślij wycenę {ARR}</a>'
            '<p class="bl-n">Cena wyjściowa, do uzgodnienia. Domena i hosting osobno.</p>')
CALC = f"""
<section class="inc lt" id="w-cenie" aria-labelledby="h-inc">
 <h2 id="h-inc">Zawsze w cenie</h2>
 <div class="inc-g">
  <article class="bb"><div class="bb-s" aria-hidden="true"><div class="bk"><i class="bk-p"></i><i class="bk-b"></i><div class="bk-c"><img src="img/real/amflowers.webp" alt="" width="1440" height="900" loading="lazy" decoding="async"><b>Brand book</b></div></div>
    <div class="bb-k pal"><i></i><i></i><i></i><i></i></div><div class="bb-k typ"><b>Aa</b><span>Krój pisma</span></div></div>
   <div class="bb-t"><h3>{BB[0]}</h3><p>{BB[1]}</p><p class="bb-0">{CHK}<b>0 zł</b> przy każdej stronie</p><small>Kolory z marki AM Flowers, kwiaciarni z Oławy.</small></div></article>
  <ul>{"".join(f'<li><span class="iso" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="{d}"/></svg></span><div><b>{a}</b><span>{b}</span></div></li>' for a, b, d in INCLUDED)}</ul>
 </div>
 <p class="inc-n">{OUT}</p>
</section>
<section class="idk-s lt" id="nie-wiem" aria-labelledby="h-idk"><div class="idk-b">
 <div><h2 id="h-idk">Nie wiesz, czego potrzebujesz? Zajmę się tym.</h2>
 <p>Nie musisz znać się na stronach ani wiedzieć, ile podstron wybrać. Napisz zwykłymi słowami, czym się zajmujesz, a resztą zajmę się ja: od pomysłu i tekstów po publikację.</p>
 <a class="btn" data-idk href="#kontakt">Opisz swoją firmę {ARR}</a></div>
 <div class="idk-r">{scene("rozmowa", "Właścicielka firmy opowiada przy kawie, czego potrzebuje", sizes="(max-width:760px) 92vw, 44vw", cls="sc")}<ol><li><b>Piszesz, czego potrzebujesz</b><span>Wystarczą dwa, trzy zdania.</span></li><li><b>Przygotowuję wstępny szkic strony</b><span>Widzisz, jak może wyglądać i co się na niej znajdzie.</span></li><li><b>Ustalamy zakres i cenę</b><span>Dopasowuję propozycję do Twojej firmy i budżetu.</span></li></ol></div></div>
</section>
<form class="bld lt" id="calc" novalidate aria-labelledby="h-calc"><div id="kalkulator"></div>
 <div class="bld-o"><h2 id="h-calc">Złóż swoją stronę</h2><p class="bld-l">To ceny wyjściowe. Wszystko zależy od projektu, a o kwocie zawsze możemy porozmawiać.</p>{BUILD}</div>
 <aside class="bld-c" aria-label="Twoja strona i wycena">{bill("Twoja strona")}</aside>
</form>
<p class="vh" id="c-live" role="status"></p>
<div class="cbar" id="cbar"><button type="button" id="cb-o" aria-haspopup="dialog"><b><span data-sum>2 500</span> zł</b><span id="cb-m">Zobacz, co wybrałeś</span></button><a class="btn" data-send href="#kontakt">Wyślij wycenę {ARR}</a></div>
<dialog class="csh lt" id="csh" aria-label="Twoja strona i wycena"><button type="button" class="csh-x" aria-label="Zamknij"><svg class="svg-i" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button>{bill("Twoja strona")}</dialog>"""

def oferta(key, alt, big, rows):
    return (f'<img class="pv-img" src="img/real/{key}.webp" alt="{alt}" width="1440" height="900" loading="lazy">' if key else "") + f'<p class="pv-big">{big}</p>' + '%s<dl class="pv-dl">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in rows) + "</dl>" + f'<a class="more" href="cennik.html#kalkulator">Policz cenę {ARR}</a>'
STRONY = [
 ("s-wizytowka", "Strona wizytówka", None, oferta("tattoo", "Strona studia NASZA Tattoo Shop", "Jedna strona, na której klient od razu widzi, co robisz i jak zadzwonić.", [("Cena", "od 2 500 zł netto"), ("Czas", "ok. 2 tygodnie")]) % ""),
 ("s-firmowa", "Strona firmowa", None, oferta("qmala", "Strona firmy Qmala", "Osobna podstrona dla każdej usługi, więc łatwiej ją znaleźć w Google.", [("Cena", "od 4 500 zł netto"), ("W cenie", "do 5 podstron, formularze"), ("Czas", "ok. 4 tygodnie")]) % ""),
 ("s-sklep", "Sklep internetowy", None, oferta("", "", "Klient kupuje, a Ty dostajesz gotowe zamówienie.", [("Cena", "od 7 000 zł netto"), ("W cenie", "5 podstron, brand book"), ("Płatności", "BLIK i karta"), ("Czas", "ok. 6 tygodni")]) % flow(["Koszyk", "BLIK lub karta", "Zamówienie"], ("E-mail · teraz", "Nowe zamówienie, opłacone."))),
 ("k-w-cenie", "Zawsze w cenie", None,
   '<ul class="mini"><li class="mini-bb"><b>Brand book</b><span>kolory, kroje pisma i styl Twojej marki</span></li>' + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b, _ in INCLUDED) + f'</ul><p class="mini-n">{OUT}</p>'),
 ("k-jak", "Jak to wygląda", None,
   scene("projekt", "Dwie osoby rysują na papierze układ strony") + '<p class="pv-big">Siedem kroków, jedna osoba.</p><ol class="pv-steps">' + "".join(f"<li>{a}</li>" for a, _ in STEPS) + "</ol>"),

]
page("strony", head("Strony internetowe Oława, Oleśnica, Wrocław | od 2 500 zł",
  "Strony wizytówki, strony firmowe i sklepy dla firm z Oławy, Oleśnicy, Wrocławia i całej Polski. Projekt od zera, wizytówka od 2 500 zł netto.", cur="strony.html")
 + hero(["Strona, która", "Cię reprezentuje."], "Klient sprawdza Cię w telefonie, zanim zadzwoni. Projektuję od zera wizytówki, strony firmowe i sklepy, które prowadzą go prosto do kontaktu.", ("cennik.html#kalkulator", "Policz cenę"), ("realizacje.html", "Zobacz realizacje"), phones())
 + wheel(STRONY, "lt", [("Co dostajesz", 0, 4)]) + CONTACT + foot())

# ---------------- cennik + kalkulator ----------------
page("cennik", head("Cennik stron internetowych i kalkulator | Adrian Wojtasik",
  "Ile kosztuje strona internetowa? Wizytówka od 2 500 zł, strona firmowa od 4 500 zł, sklep od 7 000 zł netto. Policz swoją cenę w kalkulatorze.", cur="cennik.html")
 + hero(["Cenę znasz", "przed startem."], "Wybierz opcje i od razu zobacz, z czego składa się cena. To punkt wyjścia do rozmowy. Kwota, którą ustalimy, nie rośnie, dopóki nie zmieniamy zakresu.", ("#kalkulator", "Policz cenę"), ("#nie-wiem", "Nie wiem, czego potrzebuję"),
   gcard("Cennik", '<ul class="pv-prices">' + "".join(f"<li><span>{a}</span><b>{b}</b></li>" for a, b, _ in PRICES) + "</ul>", "ceny wyjściowe netto"))
 + CALC + CONTACT + foot())

# ---------------- widoczność: SEO, GEO, narzędzia Google ----------------
page("widocznosc", head("Pozycjonowanie SEO i GEO dla firm | Oława, Wrocław",
  "Pozycjonowanie stron w Google (SEO) i widoczność w odpowiedziach AI, jak ChatGPT i Gemini (GEO). Profil Firmy, opinie, statystyki i kontrola pozycji.", cur="widocznosc.html")
 + hero(["Łatwo Cię", "znaleźć."], "Pozycjonuję strony w Google (SEO) i przygotowuję je pod odpowiedzi AI, jak ChatGPT i Gemini (GEO). Potem pilnuję pozycji i pokazuję Ci, co się zmienia.", ("#kontakt", "Zapytaj o wycenę"), ("#seo", "Zobacz, co robię"), hero_scene("ulica", "Para znajduje kwiaciarnię, a kwiaciarka macha do nich z progu", G_SEO))
 + wheel(SEO + GOOGLE, "g-wheel lt", [("Daj się znaleźć", 0, 2), ("Narzędzia Google", 3, 7)], [3]) + CONTACT + foot())

# ---------------- programy: dema ----------------
def split(sid, h2, sub, extra, demo, flip=False):
    return f'''
<section class="sec lt split{' flip' if flip else ''}" id="{sid}">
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
XL = [('Wydatki firmowe: grudzień 2026', '', '', ''), ('Pozycja', 'Kategoria', 'Data', 'Kwota brutto'), ('Czynsz za biuro', 'Lokal', '01.12', '1 800,00'), ('Biuro rachunkowe', 'Usługi', '03.12', '450,00'), ('Paliwo', 'Transport', '05.12', '612,40'), ('Telefon i internet', 'Media', '08.12', '189,00'), ('Hosting i domena', 'IT', '10.12', '96,00'), ('Materiały biurowe', 'Biuro', '11.12', '143,70'), ('', '', 'Suma', '3 291,10')]
DEMO_EY = ('<div class="dm dm-ey" data-demo="ey"><div class="xl">'
  '<div class="xl-top"><span class="xl-logo">X</span><span>Wydatki_2026.xlsx</span><em>Zapisano</em></div>'
  '<div class="xl-tabs"><b>Narzędzia główne</b><span>Wstawianie</span><span>Formuły</span><span>Dane</span><span>Widok</span></div>'
  '<div class="xl-fx"><span class="xl-ref">D9</span><i>fx</i><span>=SUMA(D3:D8)</span></div>'
  '<table class="xl-grid"><thead><tr><th></th><th>A</th><th>B</th><th>C</th><th>D</th></tr></thead><tbody>' +
  "".join(f'<tr><th>{i+1}</th>' + "".join(f'<td{" class=\"h\"" if i == 1 else (" class=\"n\"" if j >= 2 and c else "")}{" id=\"xl-sel\"" if (i, j) == (8, 3) else ""}>{c}</td>' for j, c in enumerate(r)) + '</tr>' for i, r in enumerate(XL)) +
  '</tbody></table><div class="xl-sheets"><b>Grudzień</b><span>Listopad</span><span>+</span></div></div>'
  '<div class="dm-card" aria-hidden="true"><div class="fc-top"><span>Praca  ·  A2  ·  Hiszpański</span><em>✓ 128 słów</em></div><b>el trabajo</b><span class="fc-tr">praca</span></div></div>')

def prog(sid, title, sub, xs, demo):
    return (sid, title, None, f'<p class="pv-big">{sub}</p>{demo}' + ticks(xs).replace('class="ticks"', 'class="ticks sm"'))
PROG = [
 prog("rezerwacje", "Rezerwacje online", "Klient sam wybiera wolny termin. Ty nie przerywasz pracy, żeby odebrać.", ["potwierdzenie i przypomnienie SMS", "podgląd dnia dla Ciebie"], DEMO_REZ),
 prog("wyceny", "Wycena na stronie", "Klient przesuwa suwak i widzi cenę. Ty dostajesz konkretne zapytanie.", ["Twoje stawki i zasady", "zapytanie z danymi na maila"], DEMO_WYC),
 prog("panel", "Panel dla zespołu", "Każdy widzi swoje zadania na dziś. Ty widzisz całość.", ["działa na telefonie w terenie", "historia: kto, co i kiedy"], DEMO_PAN),
 prog("eyelingo", "Przykład: Eyelingo", "Moja aplikacja do nauki języków. Fiszki pojawiają się w tle Twojej pracy, a nauka odbywa się ambientowo.", ["14 języków, od A1 do C2", '<a href="https://www.eyelingo.app" rel="noopener">eyelingo.app ↗</a>'], DEMO_EY),
 ("cena-programy", "Ile to kosztuje?", "#kontakt", scene("zespol", "Dwoje pracowników serwisu rowerowego patrzy z uśmiechem na tablet") + f'<p class="pv-big">Programy wyceniam po rozmowie, bo każdy robi co innego.</p><p class="pv-txt">Cenę znasz przed startem i nie rośnie, dopóki nie zmienia się zakres.</p><a class="more" href="#kontakt">Opisz, czego potrzebujesz {ARR}</a>'),
]
page("aplikacje", head("Aplikacje i programy dla firm | Adrian Wojtasik",
  "Programy szyte pod Twoją firmę: rezerwacje, wyceny online, panele dla pracowników. Działają w przeglądarce i na telefonie.", cur="aplikacje.html")
 + hero(["Wszystko masz", "pod kontrolą."], "Rezerwacje, wyceny i zadania w jednym programie, w przeglądarce i na telefonie. Niżej są cztery dema, które możesz kliknąć.", ("#rezerwacje", "Zobacz dema"), ("#kontakt", "Zapytaj o wycenę"), show(("eyelingo",)))
 + wheel(PROG, "dm-wheel lt", [("Programy dla firm", 0, len(PROG) - 1)]) + CONTACT + foot())

# ---------------- automatyzacje: schematy ----------------
def num(n, t): return f'<p class="num"><b>{n}</b> {t}</p>'
TOOLS = ["Gmail", "Kalendarz Google", "Arkusze Google", "SMS", "Fakturownia", "inFakt", "Messenger", "WhatsApp", "formularze na stronie", "Make", "n8n"]
def branza(k, b):
    i, name, ico, zd, rows, (kan, msg) = b
    li = "".join(f'<li><h4>{t}</h4><p class="br-d"><span>Dziś</span>{d}</p><p class="br-m"><span>Samo</span>{m}</p></li>' for t, d, m in rows)
    return (f'<div class="br-p{" on" if k == 0 else ""}" id="branza-{i}" role="tabpanel" aria-labelledby="bt-{i}"><h3>{zd}</h3><ul class="br-l">{li}</ul>'
            f'<div class="br-f"><p class="br-msg"><b>{kan} <em>przykład</em></b>{msg}</p><a class="btn" href="#kontakt" data-br="Prowadzę: {name}. Interesują mnie: {", ".join(r[0][0].lower() + r[0][1:] for r in rows)}.">Zapytaj o te trzy {ARR}</a></div></div>')
BRANZE_HTML = ('''
<section class="sec br lt" id="branze">
  <div class="sec-h"><h2>Wybierz swoją branżę.</h2></div>
  <div class="br-g"><div class="br-t" role="tablist" aria-label="Branże">''' + "".join(f'<button type="button" role="tab" id="bt-{b[0]}" aria-controls="branza-{b[0]}" aria-selected="{"true" if k == 0 else "false"}"><svg class="svg-i" viewBox="0 0 24 24" aria-hidden="true"><path d="{b[2]}"/></svg>{b[1]}</button>' for k, b in enumerate(BRANZE))
 + '</div><div class="br-ps">' + "".join(branza(k, b) for k, b in enumerate(BRANZE)) + f'</div>'
 + f'<div class="br-n"><button type="button" data-d="-1" aria-label="Poprzednia branża">{SVG_ARROW}</button><button type="button" data-d="1"><span>Następna: <b></b></span>{SVG_ARROW}</button></div></div>\n</section>')
page("automatyzacje", head("Automatyzacje dla firm | Adrian Wojtasik",
  "Automatyzacje dla restauracji, salonu, serwisu, sklepu, gabinetu, fotografa i biura. Zobacz, co robisz dziś ręcznie i co może robić się samo.", cur="automatyzacje.html")
 + hero(["Po pracy", "masz wolne."], "Automatyzacje przepisują dane, wysyłają przypomnienia i faktury. Zaczynam od pytania: co robisz ręcznie więcej niż raz w tygodniu?", ("#branze", "Zobacz przykłady"), ("#kontakt", "Zapytaj o wycenę"), hero_scene("powrot", "Właściciel pracowni kończy dzień, a córka biegnie do niego z otwartymi ramionami", flow(["Zapytanie", "Arkusz", "E-mail"], ("E-mail · teraz", "Nowe zapytanie: strona dla restauracji, z rezerwacjami."))))
 + BRANZE_HTML
 + sec("lista", "Co jeszcze może robić się samo.", "Jeśli czegoś tu nie ma, opisz to własnymi słowami.", '<div class="al">' + "".join(f'<div><h3>{t}</h3><ul>{"".join(f"<li>{x}</li>" for x in l)}</ul></div>' for t, l in LISTA) + '</div>', "lt al-s")
 + sec("jak", "Zaczynamy od jednej rzeczy.", "", '<ol class="ak">' + "".join(f"<li><b>{a}</b><p>{b}</p></li>" for a, b in KROKI) + '</ol><p class="ak-t">Łączę między innymi:</p><ul class="chips-l">' + "".join(f"<li>{t}</li>" for t in TOOLS) + "</ul>", "lt ak-s")
 + CONTACT + foot())

# ---------------- realizacje: jak na mogetopomoge.pl ----------------
def status(p): return f'<span class="st{" on" if p["status"] == LIVE else ""}">{STATUS[p["status"]]}</span>'
def img(k, alt, sizes):
    return (f'<img src="img/real/{k}.webp" srcset="img/real/{k}.webp 1440w, img/real/{k}@2x.webp 2880w" sizes="{sizes}" '
            f'alt="{escape(alt)}" width="1440" height="900" loading="lazy" decoding="async">')
def tile_img(p):
    k = p.get("swap") or p["key"]
    clip = f'<video muted playsinline loop preload="none" data-clip="{k}" aria-hidden="true" tabindex="-1"></video>' if k in CLIP else ""
    return f'<div class="tile-img">{img(k, p["alt"], "(min-width:761px) 46vw, 92vw")}{clip}<span class="tile-panel">{p["tri"][2]}{SVG_ARROW}</span></div>'
def tile(p):
    dot = f'<i class="dot-st{" on" if p["status"] == LIVE else ""}" aria-hidden="true"></i>'
    return (f'<a class="tile" href="#{p["slug"]}" data-case="{p["slug"]}">{tile_img(p)}'
            f'<div class="tile-cap"><b>{escape(p["short"])}</b><span>{dot}{p["kind"]} · {p["place"]}</span></div></a>')
def ext_links(p):
    # pierwsza strona to główna akcja (miód), kolejna jest obok jako drugi poziom; etap prac mówi już status nad nazwą
    many = len(p["links"]) > 1
    return "".join(f'<a class="btn{" ghost" if k else ""} ext" href="{url}" target="_blank" rel="noopener">{label if many else "Otwórz stronę"}{SVG_EXT}</a>' for k, (label, url) in enumerate(p["links"]))
import json
CALA = json.load(open("img/real/cala.json"))   # wymiary pełnych stron, zapisuje je tools/gora.py
def win(k, label, hidden=False):
    return (f'<div class="win-view" id="w-{k}" tabindex="0" role="region" aria-label="Cała strona {escape(label)}, przewijana" style="--g:url(img/real/{k}-gora.webp);--gs:url(img/real/{k}-gora-s.webp)"{" hidden" if hidden else ""}>'
            f'<img src="img/real/{k}-cala.webp" alt="Cała strona {escape(label)}, od nagłówka do stopki" width="{CALA[k][0]}" height="{CALA[k][1]}" loading="lazy" decoding="async"></div>')
def case(p):
    keys = [("amflowers", "AM Flowers"), ("malgorzata", "Kwiaciarnia Małgorzata")] if p.get("duo") else [(p["key"], p["short"])]
    tabs = ""
    if len(keys) > 1:
        tabs = '<div class="tabs" role="tablist">' + "".join(f'<button type="button" role="tab" aria-selected="{"true" if j == 0 else "false"}" aria-controls="w-{k}">{escape(l)}</button>' for j, (k, l) in enumerate(keys)) + '</div>'
    view = tabs + f'<div class="win"><button class="hint glass" type="button" tabindex="-1" aria-hidden="true">Przewiń{SVG_ARROW}</button>' + "".join(win(k, l, j > 0) for j, (k, l) in enumerate(keys)) + '</div>'
    tri = "".join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in zip(("Wyzwanie", "Rozwiązanie", "Wyróżnik"), p["tri"]))
    kv = "".join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in p["kv"])
    decs = "".join(f'<li><b>{escape(t)}.</b> {x}</li>' for t, x in p["dec"])
    s = p["slug"]
    links = ext_links(p) or '<span class="tl muted">Podgląd po publikacji</span>'
    return (f'\n<article class="cs-item" id="{s}" data-slug="{s}" data-meta="{escape(p["short"])}" data-bg="img/real/{p.get("swap") or p["key"]}.webp" hidden aria-labelledby="h-{s}">'
            f'<div class="cs-view">{view}</div>'
            f'<div class="cs-side glass"><div style="display:grid;gap:10px"><div class="meta">{status(p)}<span>{p["kind"]} · {p["place"]}</span></div><h2 id="h-{s}">{escape(p["name"])}</h2></div>'
            f'<dl class="tri">{tri}</dl><div class="cs-links">{links}<button class="btn ghost more-btn" type="button" aria-expanded="false" aria-controls="m-{s}">Czytaj więcej{SVG_ARROW}</button></div>'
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
<div class="r-scena lt" id="scena"><div class="r-noc" aria-hidden="true"></div>
<section class="r-hero" id="top">
  <h1><span class="ln"><span>Realizacje</span></span></h1>
  <p class="lead">Restauracje, fotograf, elektrycy, weterynarz, studio tatuażu. Przy każdej możesz obejrzeć całą stronę i przeczytać, skąd wziął się pomysł.</p>
</section>
''' + wheel(RW, "rl-wheel", [("Realizacje", 0, len(RW) - 1)]) + f'''
<div class="r-end"><p>Następna może być Twoja firma.</p><a class="btn" href="#kontakt">Opisz pomysł {ARR}</a></div>
</div>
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
page("realizacje", head("Strony dla firm z Oławy i Wrocławia | Adrian Wojtasik",
  "Kwiaciarnie, restauracje, studio tatuażu, weterynarz, ubezpieczenia. Każdy projekt opisany od pomysłu do gotowej strony, z podglądem całej strony.", cur="realizacje.html", css=("indeks.css", "real.css"))
 + REAL + CONTACT + foot(("real.js",)))

# ---------------- pracownia ----------------
PRAC = open(os.path.join(HERE, "pracownia_body.html"), encoding="utf-8").read()
page("pracownia", head("Pracownia kaligrafii | Adrian Wojtasik",
  "Wpisz słowo po polsku, a sztuczna inteligencja dobierze znaki kanji i narysuje je pędzlem, kreska po kresce.", url="pracownia.html")
 + PRAC + CONTACT + foot(("pracownia.js",)))
# ---------------- 404, sitemap, robots ----------------
page("404", head("Nie ma takiej strony | Adrian Wojtasik", "Ten adres nie prowadzi do żadnej strony.", url="", robots='\n<meta name="robots" content="noindex">\n<base href="' + SITE + '">')
 + hero(["Tej strony", "tu nie ma."], "Adres mógł się zmienić. Realizacje i cennik znajdziesz w menu.", ("index.html", "Strona główna"), ("realizacje.html", "Realizacje"), me=False) + foot())
import datetime
D = datetime.date.today().isoformat()
open("sitemap.xml", "w", encoding="utf-8").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
  f"  <url><loc>{SITE}{u}</loc><lastmod>{D}</lastmod></url>\n" for u in ("", "strony.html", "aplikacje.html", "automatyzacje.html", "widocznosc.html", "realizacje.html", "cennik.html", "pracownia.html")) + "</urlset>\n")
open("robots.txt", "w", encoding="utf-8").write(f"User-agent: *\nDisallow: /src/\nDisallow: /brand/\nDisallow: /docs/\n\nSitemap: {SITE}sitemap.xml\n")
print("ok")
