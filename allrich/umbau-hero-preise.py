"""Einmal-Umbau 05.12.2026: Scroll-Film oben durch Karten ersetzen, Preise nur noch "ab 990 €".
Aufruf: python3 allrich/umbau-hero-preise.py  (danach python3 allrich/build-root.py)
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).parent.parent

CSS = """
/* Hero mit Karten (ersetzt den Scroll-Film, 05.12.2026) */
.hero.hero2{height:auto;padding:clamp(110px,15vh,150px) 0 clamp(50px,7vw,80px);background:radial-gradient(120% 70% at 50% 0%,#14203d 0%,#0a0a0b 62%);overflow:hidden}
.hero2 .hkick{font-size:12px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:#9fbcff;margin:0 0 14px;text-align:center}
.hero2 h1{font-family:var(--f-b);font-weight:600;font-size:clamp(36px,6vw,76px);line-height:1.03;letter-spacing:-.035em;text-align:center;margin:0 auto 18px;max-width:14ch}
.hero2 h1 em{font-style:normal;color:var(--blue)}
.hero2 .hlead{max-width:46ch;margin:0 auto;text-align:center;color:#b9bdc6;font-size:clamp(16px,1.4vw,19px);line-height:1.55}
.hcards{display:flex;gap:16px;margin:clamp(34px,5vw,56px) 0 0;padding:6px var(--gut) 18px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;-webkit-overflow-scrolling:touch}
.hcards::-webkit-scrollbar{display:none}
.hcard{flex:0 0 min(78vw,400px);scroll-snap-align:center;display:flex;flex-direction:column;border-radius:22px;overflow:hidden;text-decoration:none;color:var(--white);background:var(--black-2);border:1px solid var(--line);box-shadow:0 30px 60px -30px rgba(0,0,0,.8);transition:transform .35s cubic-bezier(.2,.7,.2,1)}
.hcard img{width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;display:block}
.hcard span{display:block;padding:18px 20px 20px}
.hcard b{display:block;font-size:19px;font-weight:600;letter-spacing:-.01em}
.hcard i{display:block;font-style:normal;color:var(--mute);font-size:15px;margin-top:3px}
.hcard:hover{transform:translateY(-6px)}
@media (min-width:900px){
.hcards{justify-content:center;overflow:visible;padding-bottom:30px}
.hcard{flex-basis:340px}
.hcard:nth-child(1){transform:rotate(-5deg) translate(26px,22px)}
.hcard:nth-child(2){position:relative;z-index:2}
.hcard:nth-child(3){transform:rotate(5deg) translate(-26px,22px)}
.hcard:nth-child(1):hover{transform:rotate(-3deg) translate(26px,8px)}
.hcard:nth-child(3):hover{transform:rotate(3deg) translate(-26px,8px)}
}
.hero2 .hbtns{display:flex;flex-wrap:wrap;gap:12px 24px;justify-content:center;align-items:center;margin-top:clamp(26px,4vw,40px)}
.hero2 .hlink{color:var(--white);font-weight:600;font-size:15px;text-underline-offset:5px}
@media (max-width:820px){.hero2 .hbtns .btn{width:100%}}
.prices.one{grid-template-columns:1fr;max-width:680px;margin-left:auto;margin-right:auto}
.prices.one .amt small{margin-left:8px}
"""

T = {
    "de": dict(
        aria="Einleitung",
        kick="Webdesign aus Potsdam · für ganz Deutschland",
        h1="Websites, die <em>bleiben.</em>",
        lead="Eigenes Design, ein Film beim Scrollen, perfekt auf dem Handy. Sie sehen Ihren Entwurf, bevor Sie sich entscheiden.",
        cards=[("/velaro/", "/allrich/img-velaro.jpg", "Immobilienmakler", "Durch die Villa fliegen."),
               ("/ardena/", "/allrich/img-ardena.jpg", "Architektur &amp; Bau", "Ein Haus entsteht beim Scrollen."),
               ("/autovermietung/", "/allrich/img-noctis.jpg", "Autovermietung", "Die Flotte im Rampenlicht.")],
        cta="Kostenlosen Entwurf anfragen", more="Alle Beispiele",
        pr_h='Ihr Festpreis.<br><em>Nach kurzer Anfrage.</em>',
        pr_lead="Jede Website ist anders. Sie schreiben mir kurz, was Sie brauchen, und erhalten ein schriftliches Angebot zum Festpreis. Ohne versteckte Kosten.",
        box=("Komplette Website", "ab 990 €", "einmalig",
             "Der genaue Preis hängt vom Umfang ab. Sie erhalten ihn vorab schriftlich.",
             ["Scroll-Film aus Ihrem Material", "Eigenes Design in Ihren Farben", "Optimiert für Handy, Tablet und Computer",
              "Kontaktformular, Anfahrt, Impressum und Datenschutzseite", "Google-Grundoptimierung inklusive",
              "Abstimmung, bis Sie zufrieden sind",
              "Auf Wunsch: mehrere Filme, Projektseiten, Texte, Google-Profil, Hosting und Pflege"],
             "Angebot anfragen"),
        req="Nur zusammen mit <b>Hosting und Pflege</b> (Jahresvertrag).",
    ),
    "en": dict(
        aria="Introduction",
        kick="Web design from Potsdam · for all of Germany",
        h1="Websites that <em>stay with you.</em>",
        lead="Custom design, a film as you scroll, perfect on mobile. You see your draft before you decide.",
        cards=[("/velaro/", "/allrich/img-velaro.jpg", "Estate agents", "Fly through the villa."),
               ("/ardena/", "/allrich/img-ardena.jpg", "Architecture &amp; building", "A house takes shape as you scroll."),
               ("/autovermietung/", "/allrich/img-noctis.jpg", "Car rental", "The fleet in the spotlight.")],
        cta="Request a free draft", more="All examples",
        pr_h='Your fixed price.<br><em>After a short enquiry.</em>',
        pr_lead="Every website is different. Tell me briefly what you need and you get a written fixed-price quote. No hidden costs.",
        box=("Complete website", "from €990", "one-off",
             "The exact price depends on the scope. You get it in writing beforehand.",
             ["A scroll film from your material", "Custom design in your colours", "Optimised for phone, tablet and computer",
              "Contact form, directions, imprint and privacy page", "Basic Google optimisation included",
              "Revisions until you are happy",
              "On request: several films, project pages, copywriting, Google profile, hosting and care"],
             "Request a quote"),
        req="Only together with <b>hosting and care</b> (annual contract).",
    ),
}


def hero_html(t):
    cards = "".join(
        f'\n    <a class="hcard" href="{u}"><img src="{i}" alt="{n}" width="800" height="600"'
        f'{" fetchpriority=\"high\"" if k == 1 else " loading=\"lazy\""}><span><b>{n}</b><i>{c}</i></span></a>'
        for k, (u, i, n, c) in enumerate(t["cards"]))
    return f"""<section class="hero hero2" id="hero" aria-label="{t['aria']}">
  <div class="wrap">
    <p class="hkick">{t['kick']}</p>
    <h1>{t['h1']}</h1>
    <p class="hlead">{t['lead']}</p>
  </div>
  <div class="hcards">{cards}
  </div>
  <div class="wrap hbtns"><a class="btn blue" href="#kontakt">{t['cta']} <span class="arr">→</span></a><a class="hlink" href="#arbeiten">{t['more']}</a></div>
</section>"""


def price_html(t):
    lbl, amt, small, sub, items, cta = t["box"]
    lis = "".join(f"\n          <li>{x}</li>" for x in items)
    return f"""<div class="prices one">
      <div class="pbox main rv">
        <p class="lbl">{lbl}</p>
        <p class="amt">{amt}<small>{small}</small></p>
        <p class="sub">{sub}</p>
        <ul>{lis}
        </ul>
        <a class="btn blue" href="#kontakt">{cta} <span class="arr">→</span></a>
      </div>
    </div>
    """


def sub1(pat, rep, s, flags=re.S):
    new, n = re.subn(pat, rep, s, count=1, flags=flags)
    assert n == 1, f"Muster nicht gefunden: {pat[:60]}"
    return new


def umbau(path, lang):
    t = T[lang]
    s = path.read_text()
    s = re.sub(r'<link rel="preload" href="[^"]*film/[^"]*"[^>]*>\n', "", s)
    s = sub1(r'<section class="hero" id="hero".*?</section>', lambda m: hero_html(t), s)
    s = sub1(r'/\* hero scroll film.*?size\(\); onScroll\(\); requestAnimationFrame\(tick\);\n', "", s)
    s = s.replace("heroEl.offsetHeight - innerHeight - 40", "heroEl.offsetHeight - 90")
    s = s.replace('$("#hero").offsetHeight - innerHeight', '$("#hero").offsetHeight - 90')
    s = sub1(r'(<section class="sec" id="preis">.*?<h2 class="h h2">).*?(</h2></div>\s*<p class="lead2 rv">).*?(</p>)',
             lambda m: m.group(1) + t["pr_h"] + m.group(2) + t["pr_lead"] + m.group(3), s)
    s = sub1(r'<p class="promo rv" data-promo>.*?(?=<details class="extras)', lambda m: price_html(t), s)
    a = s.index('<details class="extras'); b = s.index("</details>", a)
    ex = s[a:b]
    ex = re.sub(r'\s*<p class="amt">.*?</p>', "", ex)
    ex = re.sub(r'<p class="req">.*?</p>', f'<p class="req">{t["req"]}</p>', ex)
    s = s[:a] + ex + s[b:]
    s = s.replace("</style>", CSS + "</style>", 1)
    path.write_text(s)
    print("umgebaut:", path)


if __name__ == "__main__":
    umbau(ROOT / "allrich/index.html", "de")
    umbau(ROOT / "en/index.html", "en")
