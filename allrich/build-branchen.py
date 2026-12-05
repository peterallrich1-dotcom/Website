"""Erzeugt die Branchen-Landingpages und die Partnerseite (indexierbar, in sitemap.xml).

Aufruf: python3 allrich/build-branchen.py
Seiten: /website-immobilienmakler/, /website-architekten/, /website-autohaus/,
        /website-handwerker/, /partner/
Inhalte nur hier ändern, dann neu erzeugen.
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).parent.parent
SITE = "https://allrich-webdesign.com"
TEL = "+491712269877"
TEL_TXT = "0171 226 98 77"
WA = ("https://wa.me/491712269877?text=Hallo%20Herr%20Allrich%2C%20ich%20komme%20von%20Ihrer%20"
      "Website%20allrich-webdesign.com%20und%20interessiere%20mich%20f%C3%BCr%20eine%20Website.")

CSS = """
@font-face{font-family:"Anton";font-weight:400;font-display:swap;src:url(/allrich/fonts/anton-latin-400-normal.woff2) format("woff2")}
@font-face{font-family:"Manrope";font-weight:400;font-display:swap;src:url(/allrich/fonts/manrope-latin-400-normal.woff2) format("woff2")}
@font-face{font-family:"Manrope";font-weight:500;font-display:swap;src:url(/allrich/fonts/manrope-latin-500-normal.woff2) format("woff2")}
@font-face{font-family:"Manrope";font-weight:600;font-display:swap;src:url(/allrich/fonts/manrope-latin-600-normal.woff2) format("woff2")}
:root{--black:#0a0a0b;--black-2:#141518;--black-3:#1d1f23;--white:#f5f4f1;--paper:#efede8;--blue:#3d7bff;--blue-d:#2456d6;--mute:#9a9ea6;--mute-d:#5c6068;--line:rgba(245,244,241,.12);--line-d:rgba(10,10,11,.12);--f-h:"Anton","Impact","Arial Narrow",sans-serif;--f-b:"Manrope",system-ui,-apple-system,"Segoe UI",sans-serif;--gut:clamp(18px,4.5vw,48px);--max:1180px}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--black);color:var(--white);font-family:var(--f-b);font-size:16px;line-height:1.6;-webkit-font-smoothing:antialiased}
a{color:inherit}img{max-width:100%;display:block}
.wrap{max-width:var(--max);margin:0 auto;padding:0 var(--gut)}
.hdr{position:sticky;top:0;z-index:10;background:rgba(10,10,11,.82);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
.hdr .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;height:68px}
.logo{font-family:var(--f-h);font-size:22px;letter-spacing:.04em;text-transform:uppercase;line-height:1;display:flex;align-items:center;gap:10px;text-decoration:none}
.logo i{width:10px;height:10px;border-radius:50%;background:var(--blue);box-shadow:0 0 14px var(--blue)}
.logo small{font-family:var(--f-b);font-size:11px;font-weight:500;letter-spacing:.2em;color:var(--mute);margin-left:2px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:50px;padding:0 24px;border-radius:999px;font-size:15px;font-weight:600;border:1.5px solid transparent;text-decoration:none;transition:background .2s,border-color .2s}
.btn.blue{background:var(--blue);color:#fff}.btn.blue:hover{background:var(--blue-d)}
.btn.ghost{border-color:rgba(245,244,241,.35)}.btn.ghost:hover{border-color:var(--white)}
.light .btn.ghost{border-color:rgba(10,10,11,.3);color:var(--black)}
.hdr .btn{min-height:42px;padding:0 18px;font-size:14px}
.kicker{display:inline-block;font-size:12px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--blue);margin:0 0 18px}
.h{font-family:var(--f-h);font-weight:400;text-transform:uppercase;line-height:.95;letter-spacing:.005em;margin:0}
.h em{font-style:normal;color:var(--blue)}
h1.h{font-size:clamp(44px,8vw,104px)}
h2.h{font-size:clamp(34px,5vw,64px);margin-bottom:22px}
.hero{padding:clamp(56px,9vw,120px) 0 clamp(48px,7vw,90px)}
.lead{max-width:56ch;color:var(--mute);font-size:clamp(17px,1.5vw,20px);font-weight:500;margin:26px 0 34px}
.btns{display:flex;flex-wrap:wrap;gap:12px}
.sec{padding:clamp(64px,9vw,120px) 0}
.light{background:var(--paper);color:var(--black)}
.light .mute{color:var(--mute-d)}
.mute{color:var(--mute)}
.grid{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(250px,1fr))}
.card{background:var(--black-2);border:1px solid var(--line);border-radius:18px;padding:26px}
.light .card{background:#fff;border-color:var(--line-d)}
.card h3{font-size:19px;margin:0 0 8px;line-height:1.3}
.card p{margin:0;color:var(--mute);font-size:15.5px}
.light .card p{color:var(--mute-d)}
.num{font-family:var(--f-h);font-size:40px;color:var(--blue);line-height:1;margin-bottom:12px}
.demo{display:grid;gap:28px;align-items:center;grid-template-columns:1fr}
@media(min-width:860px){.demo{grid-template-columns:1.15fr 1fr}}
.demo img{border-radius:18px;border:1px solid var(--line);width:100%;height:auto;aspect-ratio:16/10;object-fit:cover}
.price{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));margin-top:10px}
.price .card .p{font-family:var(--f-h);font-size:46px;line-height:1;margin:6px 0 10px;color:var(--black)}
.price .card.b{border:2px solid var(--blue)}
details{border-top:1px solid var(--line-d);padding:18px 0}
details:last-of-type{border-bottom:1px solid var(--line-d)}
summary{cursor:pointer;font-weight:600;font-size:17px;list-style:none}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";float:right;color:var(--blue);font-size:22px;line-height:1}
details[open] summary::after{content:"−"}
details p{margin:12px 0 0;color:var(--mute-d);max-width:70ch}
.cta{text-align:left}
.ftr{border-top:1px solid var(--line);padding:36px 0 46px;font-size:14px;color:var(--mute)}
.ftr .wrap{display:flex;flex-wrap:wrap;gap:18px 32px;justify-content:space-between}
.ftr nav{display:flex;flex-wrap:wrap;gap:8px 20px}
.ftr a{text-decoration:none}.ftr a:hover{color:var(--white)}
ul.check{list-style:none;padding:0;margin:0;display:grid;gap:12px}
ul.check li{padding-left:30px;position:relative}
ul.check li::before{content:"";position:absolute;left:0;top:.5em;width:12px;height:12px;border-radius:50%;background:var(--blue)}
a:focus-visible,summary:focus-visible{outline:2px solid var(--blue);outline-offset:3px}
@media(max-width:560px){.hdr .btn{display:none}}
"""

BRANCHEN_NAV = [
    ("website-immobilienmakler", "Immobilienmakler"),
    ("website-architekten", "Architekten & Bauträger"),
    ("website-autohaus", "Autohäuser & Vermietung"),
    ("website-handwerker", "Handwerk"),
    ("partner", "Partner werden"),
]

PAGES = [
    {
        "slug": "website-immobilienmakler",
        "title": "Website für Immobilienmakler mit Scroll-Film | ALLRICH",
        "desc": "Websites für Immobilienmakler: Ihr Objekt als Film, der beim Scrollen durch das Haus fliegt. Für Handy optimiert, bei Google auffindbar. Kostenloser Entwurf, ab 990 €.",
        "kicker": "Webdesign für Immobilienmakler",
        "h1": "Website für <em>Immobilien&shy;makler</em>",
        "lead": "Eigentümer entscheiden sich für den Makler, dessen Auftritt nach Qualität aussieht. Ich baue Ihre Website so, dass Ihre Objekte nicht als Fotoliste erscheinen, sondern als Film, der beim Scrollen durch das Haus führt.",
        "pains_h": "Woran Makler-Websites <em>scheitern</em>",
        "pains": [
            ("Objekte als Liste", "Kleine Vorschaubilder in einer Tabelle wirken austauschbar, egal wie gut das Objekt ist."),
            ("Nicht fürs Handy", "Die meisten Interessenten sehen Ihre Seite zuerst auf dem Smartphone. Ist sie dort umständlich, sind sie weg."),
            ("Kein Grund für Eigentümer", "Verkäufer vergleichen Makler online. Ohne starken Auftritt bekommen andere den Alleinauftrag."),
        ],
        "get_h": "Was Ihre Seite <em>kann</em>",
        "get": [
            "Scroll-Film oben: ein Flug durch eine Villa oder Ihr Objekt, aus Ihrem Material oder als KI-Film",
            "Objektseiten mit Galerie, Kennzahlen, Lage und Grundriss statt einer Tabelle",
            "Bereich für Eigentümer: Bewertung anfragen, Ablauf des Verkaufs, Ihr Versprechen",
            "Auf Wunsch ein Rechner für Kaufnebenkosten oder Marktwert-Einschätzung",
            "Google-Grundoptimierung für Ihre Stadt und Ihre Region",
        ],
        "demo": ("/velaro/", "/allrich/img-velaro.jpg", "Beispielseite Velaro", "Velaro ist eine von mir gebaute Beispielseite für einen Luxusmakler: Drohnenflug durch eine Villa beim Scrollen, Exposé mit Etagen-Grundrissen, Wertrechner und Kontaktformular."),
        "faq": [
            ("Brauche ich eigene Videos?", "Nein. Der Film kann aus Ihren Objektfotos oder als KI-Film entstehen. Haben Sie Drohnenaufnahmen, nutze ich die."),
            ("Kann ich Objekte selbst einpflegen?", "Ja, auf Wunsch mit einer eigenen Verwaltung (390 € einmalig, mit Jahres-Hosting). Alternativ übernehme ich das im Rahmen der Pflege."),
            ("Funktioniert das neben ImmoScout?", "Ja. Die Portale bringen Anfragen zu einzelnen Objekten, Ihre Website überzeugt Eigentümer, Ihnen den Auftrag zu geben."),
            ("Wie lange dauert es?", "Den Entwurf sehen Sie meist innerhalb weniger Tage. Die fertige Seite hängt davon ab, wie schnell Texte und Bilder da sind."),
        ],
    },
    {
        "slug": "website-architekten",
        "title": "Website für Architekten und Bauträger mit Scroll-Film | ALLRICH",
        "desc": "Websites für Architekturbüros und Bauträger: Ihre Projekte als Film, vom Grundstück bis zur Übergabe. Für Handy optimiert, bei Google auffindbar. Kostenloser Entwurf, ab 990 €.",
        "kicker": "Webdesign für Architekten & Bauträger",
        "h1": "Website für <em>Architekten</em> und Bauträger",
        "lead": "Ihre Arbeit ist räumlich, die meisten Architektur-Websites sind es nicht. Ich zeige Ihre Projekte als Film, der beim Scrollen entsteht: vom Grundstück über den Rohbau bis zum fertigen Haus.",
        "pains_h": "Was Bauherren <em>vermissen</em>",
        "pains": [
            ("Projekte ohne Geschichte", "Ein paar Fotos zeigen das Ergebnis, aber nicht, wie Sie planen und bauen. Genau das wollen Bauherren verstehen."),
            ("Veraltete Technik", "Feste Breiten, kleine Bilder, kein Handy-Layout: Der Auftritt wirkt älter als Ihre Architektur."),
            ("Kein klarer Ablauf", "Wer bauen will, fragt sich: Was kostet das, wie lange dauert es, was passiert wann? Steht das nirgends, ruft er woanders an."),
        ],
        "get_h": "Was Ihre Seite <em>kann</em>",
        "get": [
            "Scroll-Film „Haus entsteht“: aus Ihren Visualisierungen, Baustellenfotos oder als KI-Film",
            "Projektseiten mit Galerie, Klickpunkten im Bild und Grundriss",
            "Bautagebuch-Regler: ein Projekt vom ersten Spatenstich bis zur Übergabe",
            "Ablauf und Kostenrahmen verständlich erklärt, auf Wunsch mit Kostenrechner",
            "Google-Grundoptimierung für Ihre Stadt und Ihre Leistungen",
        ],
        "demo": ("/ardena/", "/allrich/img-ardena.jpg", "Beispielseite Ardena", "Ardena ist eine von mir gebaute Beispielseite für ein Architektur- und Bauunternehmen: Ein Haus entsteht beim Scrollen, dazu Bautagebuch, Haus erkunden mit Klickpunkten, Kostenrechner und Ablauf."),
        "faq": [
            ("Kann ich meine Renderings verwenden?", "Ja, gerade die eignen sich gut. Aus Visualisierungen und Baustellenfotos entsteht der Film."),
            ("Passt das zu einem kleinen Büro?", "Ja. Viele Kunden sind Ein- bis Fünf-Personen-Büros. Der Umfang richtet sich nach Ihren Projekten, nicht nach Ihrer Größe."),
            ("Wer schreibt die Texte?", "Im Paket Premium schreibe ich alle Texte. Bei Start formuliere ich aus Ihren Stichpunkten."),
            ("Was kostet die Pflege danach?", "Optional 49 € im Monat oder 490 € im Jahr, mit Hosting, Domain, SSL und bis zu einer Stunde Änderungen pro Monat."),
        ],
    },
    {
        "slug": "website-autohaus",
        "title": "Website für Autohäuser, Sportwagenhändler und Autovermietung | ALLRICH",
        "desc": "Websites für Sportwagen-, Oldtimer- und Premium-Autohändler sowie Autovermietungen: Fahrzeuge als Film, Bestand mit Filtern, eigene Verwaltung. Kostenloser Entwurf, ab 990 €.",
        "kicker": "Webdesign für Autohäuser & Vermietung",
        "h1": "Website für <em>Autohäuser</em> und Vermietung",
        "lead": "Wer einen Sportwagen, Oldtimer oder Premium-Wagen sucht, kauft zuerst mit den Augen. Ich baue Ihre Seite so, dass Ihre Fahrzeuge im Film beim Scrollen in Szene gesetzt werden, und Ihr Bestand sich wie ein Showroom anfühlt.",
        "pains_h": "Was Kunden <em>abschreckt</em>",
        "pains": [
            ("Nur ein Link zu mobile.de", "Ihr eigener Auftritt sollte zeigen, warum man bei Ihnen kauft oder mietet, nicht nur, was Sie haben."),
            ("Bestand schwer zu durchsuchen", "Ohne Filter, Galerie und klare Preise springen Interessenten ab, besonders auf dem Handy."),
            ("Wirkt nicht hochwertig", "Bei Fahrzeugen ab 50.000 € erwarten Kunden einen Auftritt auf dem Niveau des Autos."),
        ],
        "get_h": "Was Ihre Seite <em>kann</em>",
        "get": [
            "Scroll-Film oben mit Ihren Fahrzeugen, aus Ihren Fotos oder als KI-Film",
            "Bestand mit Filtern, Sortierung, Merkliste und Detailansicht mit Galerie",
            "Eigene Verwaltung: Fahrzeuge, Fotos und Preise selbst pflegen (390 € einmalig, mit Jahres-Hosting)",
            "Für Vermieter: Fahrzeugflotte, Preise pro Tag, Anfrage per Formular oder WhatsApp",
            "Ankauf und Kommission mit eigenem Formular",
        ],
        "demo": ("/autovermietung/", "/allrich/img-noctis.jpg", "Beispielseite Noctis", "Noctis ist eine von mir gebaute Beispielseite für eine Luxus-Autovermietung: Film beim Scrollen, Flotte mit Galerie, Preise und Anfrage."),
        "faq": [
            ("Kann ich den Bestand selbst ändern?", "Ja, mit der eigenen Verwaltung pflegen Sie Fahrzeuge, Fotos und Preise selbst, auch vom Handy."),
            ("Wird mein mobile.de-Bestand übernommen?", "Ich übernehme Ihren aktuellen Bestand beim Start. Eine automatische Kopplung ist auf Anfrage möglich."),
            ("Eignet sich das auch für Oldtimer?", "Ja. Gerade bei Oldtimern und Youngtimern zählen Geschichte und Details, dafür gibt es Detailseiten mit Galerie und Daten."),
            ("Was kostet das?", "Start 990 €, Premium 1.490 € (bis 31.12.2026: 1.390 €). Die Verwaltung kommt mit 390 € einmalig dazu."),
        ],
    },
    {
        "slug": "website-handwerker",
        "title": "Website für Handwerker mit Scroll-Film | ALLRICH",
        "desc": "Websites für Maler, Tischler, Elektriker, Garten- und Landschaftsbauer: Ihre Arbeit als Film, Vorher-Nachher-Regler, für Handy optimiert und bei Google auffindbar. Kostenloser Entwurf, ab 990 €.",
        "kicker": "Webdesign für Handwerksbetriebe",
        "h1": "Website für <em>Handwerker</em>",
        "lead": "Kunden wollen sehen, was Sie können, bevor sie anrufen. Ich baue Ihre Website so, dass Ihre Arbeit im Film beim Scrollen entsteht: die Wand, die Farbe bekommt, die Küche, die montiert wird, der Garten, der wächst.",
        "pains_h": "Warum Anfragen <em>ausbleiben</em>",
        "pains": [
            ("Seite von vor zehn Jahren", "Baukasten-Optik und Platzhaltertexte lassen auch gute Betriebe unprofessionell wirken."),
            ("Bei Google nicht zu finden", "Ohne Ort und Leistung im Seitentitel landen Sie hinter der Konkurrenz aus dem Nachbarort."),
            ("Keine Bilder Ihrer Arbeit", "Ein Vorher-Nachher sagt mehr als jede Leistungsliste."),
        ],
        "get_h": "Was Ihre Seite <em>kann</em>",
        "get": [
            "Scroll-Film oben mit Ihrem Handwerk, aus Ihren Fotos oder als KI-Film",
            "Vorher-Nachher-Regler für Ihre Projekte",
            "Leistungen klar erklärt, mit Einsatzgebiet und Anfahrt",
            "Anfrage per Formular, Anruf oder WhatsApp mit einem Tipp auf dem Handy",
            "Google-Grundoptimierung für Ihre Stadt und Ihre Leistungen",
        ],
        "demo": ("/beispiel-maler/", "/allrich/img-holm.jpg", "Beispielseiten Handwerk", "Farbkontor (Malerbetrieb) und Holm & Hain (Tischlerei) sind von mir gebaute Beispielseiten: Drohnenflug zur Baustelle oder in die Werkstatt, Arbeit im Detail, Leistungen und Anfrage."),
        "demo2": ("/holm-hain/", "Tischlerei ansehen"),
        "faq": [
            ("Ich habe kaum Fotos. Geht das trotzdem?", "Ja. Der Film kann als KI-Film entstehen, deutlich als Beispiel gekennzeichnet, bis Sie eigene Bilder haben."),
            ("Muss ich mich um Technik kümmern?", "Nein. Hosting, Domain, SSL, Updates und kleine Änderungen übernehme ich auf Wunsch für 49 € im Monat."),
            ("Bekomme ich Impressum und Datenschutz?", "Die Seiten sind im Paket enthalten. Die rechtlichen Angaben kommen von Ihnen, ich setze sie ein."),
            ("Was kostet es?", "Start 990 € einmalig, Premium 1.490 € (bis 31.12.2026: 1.390 €). Den Entwurf sehen Sie vorher kostenlos."),
        ],
    },
]

PARTNER = {
    "slug": "partner",
    "title": "Partner werden: 10 % Provision für jede vermittelte Website | ALLRICH",
    "desc": "Sie kennen Betriebe, die eine neue Website brauchen? Empfehlen Sie Allrich Webdesign und erhalten Sie 10 % vom Auftragswert, ohne Vertrag und ohne Aufwand.",
}


def esc(s):
    return html.escape(s, quote=True)


def head(title, desc, slug, schema):
    url = f"{SITE}/{slug}/"
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0a0a0b">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/allrich/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="Allrich Webdesign">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/allrich/og-image.jpg">
<link rel="preload" href="/allrich/fonts/anton-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>
<body>
<header class="hdr"><div class="wrap">
<a class="logo" href="/" aria-label="Allrich Webdesign, zur Startseite"><i></i>Allrich<small>Webdesign</small></a>
<a class="btn blue" href="/#kontakt">Kostenlosen Entwurf anfragen</a>
</div></header>
<main>
"""


def footer(slug):
    links = "".join(
        f'<a href="/{s}/"{" aria-current=\"page\"" if s == slug else ""}>{esc(n)}</a>' for s, n in BRANCHEN_NAV
    )
    return f"""</main>
<footer class="ftr"><div class="wrap">
<div><a class="logo" href="/"><i></i>Allrich<small>Webdesign</small></a><div style="margin-top:14px">© 2026 Allrich Webdesign · Potsdam · <a href="tel:{TEL}">{TEL_TXT}</a></div></div>
<nav aria-label="Branchen">{links}</nav>
<nav aria-label="Rechtliches"><a href="/allrich/impressum.html">Impressum</a><a href="/allrich/datenschutz.html">Datenschutz</a></nav>
</div></footer>
<script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "26d7010577e84ed5a8bb366f4ad75dd1"}}'></script>
</body>
</html>
"""


def cta_block(h="Kostenloser <em>Entwurf</em>", text=None):
    text = text or ("Sie sehen Ihre neue Website, bevor Sie etwas bezahlen. Schreiben Sie mir kurz, "
                    "welche Firma es ist, ich melde mich innerhalb eines Werktags.")
    return f"""<section class="sec"><div class="wrap cta">
<p class="kicker">Nächster Schritt</p>
<h2 class="h">{h}</h2>
<p class="lead">{esc(text)}</p>
<div class="btns">
<a class="btn blue" href="/#kontakt">Kostenlosen Entwurf anfragen</a>
<a class="btn ghost" href="{WA}" rel="noopener">WhatsApp</a>
<a class="btn ghost" href="tel:{TEL}">{TEL_TXT}</a>
</div>
</div></section>
"""


def price_block():
    return """<section class="sec light"><div class="wrap">
<p class="kicker">Preis</p>
<h2 class="h">Fest&shy;preis, <em>vorher</em> klar</h2>
<div class="price">
<div class="card"><h3>Start</h3><div class="p">990 €</div><p>Komplette Website mit Scroll-Film aus Ihrem Material, eigenem Design, Handy-Optimierung, Kontaktformular, Impressum, Datenschutz und Google-Grundoptimierung.</p></div>
<div class="card b"><h3>Premium</h3><div class="p">1.390 €</div><p>Statt 1.490 €, nur bis 31.12.2026. Alles aus Start, dazu bis zu drei Filme, eigene Projektseiten, interaktive Extras, Texte aus einer Hand und Google-Profil.</p></div>
<div class="card"><h3>Hosting &amp; Pflege</h3><div class="p">49 €</div><p>Pro Monat, optional (oder 490 € im Jahr). Hosting, Domain, SSL, Updates, Backups und bis zu 1 Stunde Änderungen pro Monat.</p></div>
</div>
<p class="mute" style="margin-top:22px">Kleinunternehmer, keine Umsatzsteuer. Das genaue Angebot erhalten Sie vorab schriftlich.</p>
</div></section>
"""


def steps_block():
    steps = [
        ("Anfrage", "Sie schreiben oder rufen kurz an. Ich schaue mir Ihre bisherige Seite und Ihre Firma an."),
        ("Kostenloser Entwurf", "Sie bekommen einen Entwurf Ihrer neuen Website als Link, ohne Kosten und ohne Verpflichtung."),
        ("Abstimmung", "Wir passen Bilder, Texte und Farben an, bis Sie zufrieden sind."),
        ("Live", "Ich schalte die Seite auf Ihrer Domain frei und kümmere mich auf Wunsch um alles Weitere."),
    ]
    cards = "".join(
        f'<div class="card"><div class="num">{i}</div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>'
        for i, (t, d) in enumerate(steps, 1)
    )
    return f"""<section class="sec"><div class="wrap">
<p class="kicker">Ablauf</p>
<h2 class="h">In vier <em>Schritten</em></h2>
<div class="grid">{cards}</div>
</div></section>
"""


def build_page(p):
    slug = p["slug"]
    url = f"{SITE}/{slug}/"
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Service",
                "name": p["kicker"],
                "serviceType": "Webdesign",
                "url": url,
                "description": p["desc"],
                "areaServed": {"@type": "Country", "name": "Deutschland"},
                "provider": {"@type": "ProfessionalService", "name": "Allrich Webdesign",
                             "url": SITE + "/", "telephone": TEL},
                "offers": [
                    {"@type": "Offer", "name": "Start", "price": "990", "priceCurrency": "EUR"},
                    {"@type": "Offer", "name": "Premium", "price": "1490", "priceCurrency": "EUR"},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in p["faq"]
                ],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Allrich Webdesign", "item": SITE + "/"},
                    {"@type": "ListItem", "position": 2, "name": p["kicker"], "item": url},
                ],
            },
        ],
    }
    out = [head(p["title"], p["desc"], slug, schema)]
    out.append(f"""<section class="hero"><div class="wrap">
<p class="kicker">{esc(p["kicker"])}</p>
<h1 class="h">{p["h1"]}</h1>
<p class="lead">{esc(p["lead"])}</p>
<div class="btns"><a class="btn blue" href="/#kontakt">Kostenlosen Entwurf anfragen</a><a class="btn ghost" href="{p["demo"][0]}">Beispiel ansehen</a></div>
</div></section>
""")
    pains = "".join(f'<div class="card"><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for t, d in p["pains"])
    out.append(f"""<section class="sec light"><div class="wrap">
<p class="kicker">Das Problem</p>
<h2 class="h">{p["pains_h"]}</h2>
<div class="grid">{pains}</div>
</div></section>
""")
    get = "".join(f"<li>{esc(g)}</li>" for g in p["get"])
    durl, dimg, dalt, dtext = p["demo"]
    extra = ""
    if "demo2" in p:
        extra = f'<a class="btn ghost" href="{p["demo2"][0]}">{esc(p["demo2"][1])}</a>'
    out.append(f"""<section class="sec"><div class="wrap">
<p class="kicker">Die Lösung</p>
<h2 class="h">{p["get_h"]}</h2>
<ul class="check">{get}</ul>
<div class="demo" style="margin-top:56px">
<a href="{durl}"><img src="{dimg}" alt="{esc(dalt)}" loading="lazy" width="1200" height="750"></a>
<div><p class="kicker">Beispiel</p><p class="lead" style="margin:0 0 24px">{esc(dtext)}</p>
<div class="btns"><a class="btn blue" href="{durl}">Beispiel ansehen</a>{extra}</div></div>
</div>
</div></section>
""")
    out.append(price_block())
    out.append(steps_block())
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in p["faq"])
    out.append(f"""<section class="sec light"><div class="wrap">
<p class="kicker">Fragen</p>
<h2 class="h">Häufige <em>Fragen</em></h2>
{faq}
</div></section>
""")
    out.append(cta_block())
    out.append(footer(slug))
    return "".join(out)


def build_partner():
    p = PARTNER
    slug = p["slug"]
    url = f"{SITE}/{slug}/"
    faq = [
        ("Brauche ich einen Vertrag oder ein Gewerbe?", "Nein. Eine kurze Nachricht genügt. Ob Sie die Provision versteuern müssen, klären Sie bitte mit Ihrem Steuerberater."),
        ("Wann bekomme ich das Geld?", "Innerhalb von 7 Tagen, nachdem der Kunde die Website vollständig bezahlt hat, per Überweisung oder PayPal."),
        ("Wie hoch ist die Provision genau?", "10 % vom Preis der Website: 99 € bei Start (990 €), 139 € bei Premium (1.390 €), 149 € bei Premium zum regulären Preis. Größere Projekte entsprechend."),
        ("Was, wenn der Betrieb nichts kauft?", "Dann entstehen Ihnen keine Kosten und dem Betrieb auch nicht. Der Entwurf ist kostenlos."),
        ("Wie lange gilt meine Empfehlung?", "Kauft der Betrieb innerhalb von 6 Monaten nach Ihrer Empfehlung, erhalten Sie die Provision."),
    ]
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebPage", "name": p["title"], "url": url, "description": p["desc"]},
            {"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
        ],
    }
    wa_partner = ("https://wa.me/491712269877?text=Hallo%20Herr%20Allrich%2C%20ich%20m%C3%B6chte%20"
                  "einen%20Betrieb%20f%C3%BCr%20eine%20Website%20empfehlen%3A%20")
    mail = ("mailto:peter.allrich1@gmail.com?subject=Empfehlung%20f%C3%BCr%20eine%20Website&body="
            "Firma%3A%20%0AAnsprechpartner%3A%20%0ATelefon%20oder%20E-Mail%3A%20%0AIhr%20Name%3A%20%0A"
            "Darf%20ich%20Sie%20als%20Empfehler%20nennen%3F%20(ja%2Fnein)%3A%20")
    who = [
        ("Fotografen &amp; Videografen", "Ihre Kunden brauchen einen Ort, an dem Ihre Bilder wirken."),
        ("Steuerberater &amp; Unternehmensberater", "Gründer und Betriebe fragen Sie, wer ihre Website macht."),
        ("Druckereien &amp; Werbetechnik", "Wer Flyer und Schilder bestellt, braucht oft auch eine neue Seite."),
        ("IT-Dienstleister", "Sie richten Rechner und Netzwerke ein, die Website gehört nicht zu Ihrem Geschäft."),
        ("Home-Stager &amp; Immobilienfotografen", "Sie arbeiten täglich mit Maklern, deren Seiten veraltet sind."),
        ("Kunden &amp; Bekannte", "Sie kennen einen Betrieb mit veralteter Website? Das reicht."),
    ]
    whoc = "".join(f'<div class="card"><h3>{t}</h3><p>{esc(d)}</p></div>' for t, d in who)
    steps = [
        ("Betrieb nennen", "Schicken Sie mir Name und Kontakt des Betriebs per WhatsApp oder E-Mail. Oder geben Sie dem Betrieb meine Nummer und Ihren Namen."),
        ("Ich kümmere mich", "Ich melde mich beim Betrieb, baue einen kostenlosen Entwurf und übernehme die gesamte Abstimmung."),
        ("Sie erhalten 10 %", "Kommt der Auftrag zustande, überweise ich Ihnen 10 % vom Auftragswert, sobald der Kunde bezahlt hat."),
    ]
    stepc = "".join(f'<div class="card"><div class="num">{i}</div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>'
                    for i, (t, d) in enumerate(steps, 1))
    faqh = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)
    out = [head(p["title"], p["desc"], slug, schema)]
    out.append(f"""<section class="hero"><div class="wrap">
<p class="kicker">Partnerprogramm</p>
<h1 class="h">Empfehlen und <em>10 %</em> erhalten</h1>
<p class="lead">Sie kennen einen Betrieb, dessen Website nicht mehr zeitgemäß ist? Nennen Sie mir den Kontakt. Kommt ein Auftrag zustande, erhalten Sie 10 % vom Auftragswert. Ohne Vertrag, ohne Verkaufsgespräch, ohne Risiko.</p>
<div class="btns"><a class="btn blue" href="{wa_partner}" rel="noopener">Betrieb per WhatsApp empfehlen</a><a class="btn ghost" href="{mail}">Per E-Mail empfehlen</a></div>
</div></section>
<section class="sec light"><div class="wrap">
<p class="kicker">So funktioniert es</p>
<h2 class="h">Drei <em>Schritte</em></h2>
<div class="grid">{stepc}</div>
<p class="mute" style="margin-top:24px">Beispiel: Ein Malerbetrieb bucht das Paket Start für 990 €. Sie erhalten 99 €. Bei Premium (1.390 €) sind es 139 €.</p>
</div></section>
<section class="sec"><div class="wrap">
<p class="kicker">Für wen</p>
<h2 class="h">Wer <em>empfiehlt</em></h2>
<div class="grid">{whoc}</div>
</div></section>
<section class="sec light"><div class="wrap">
<p class="kicker">Was der Betrieb bekommt</p>
<h2 class="h">Darum lohnt sich die <em>Empfehlung</em></h2>
<ul class="check">
<li>Kostenloser Entwurf vorab, ohne Verpflichtung</li>
<li>Website mit Scroll-Film, perfekt auf dem Handy, bei Google auffindbar</li>
<li>Festpreis ab 990 €, das genaue Angebot vorab schriftlich</li>
<li>Ein fester Ansprechpartner von der Idee bis zur Pflege</li>
</ul>
<div class="btns" style="margin-top:30px"><a class="btn ghost" href="/">Beispiele auf der Startseite</a><a class="btn ghost" href="/website-handwerker/">Für Handwerker</a><a class="btn ghost" href="/website-immobilienmakler/">Für Makler</a></div>
</div></section>
<section class="sec light" style="padding-top:0"><div class="wrap">
<p class="kicker">Fragen</p>
<h2 class="h">Häufige <em>Fragen</em></h2>
{faqh}
</div></section>
""")
    out.append(cta_block("Jetzt <em>empfehlen</em>",
                         "Eine Nachricht mit Firmenname und Kontakt genügt. Ich bestätige den Eingang und halte Sie auf dem Laufenden."))
    out.append(footer(slug))
    return "".join(out)


def main():
    for p in PAGES:
        d = ROOT / p["slug"]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(build_page(p))
        print("geschrieben:", d / "index.html")
    d = ROOT / PARTNER["slug"]
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(build_partner())
    print("geschrieben:", d / "index.html")


if __name__ == "__main__":
    main()
