"""Hero-Karten als endloses Laufband (05.12.2026): 6 Beispiele + 4 Leistungen, DE und EN.
Aufruf: python3 allrich/hero-laufband.py && python3 allrich/build-root.py
Erneut ausführbar: ersetzt jeweils den Block <div class="hcards"...> ... </div><!--/hcards-->.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).parent.parent

# (typ, link, bild oder Schlagwort, Titel, Zeile)
CARDS = {
    "de": [
        ("img", "/velaro/", "/allrich/img-velaro.jpg", "Immobilienmakler", "Durch die Villa fliegen."),
        ("svc", "#preis", "KI-Chat", "Ihr KI-Assistent", "Beantwortet Kundenfragen rund um die Uhr."),
        ("img", "/ardena/", "/allrich/img-ardena.jpg", "Architektur &amp; Bau", "Ein Haus entsteht beim Scrollen."),
        ("img", "/holm-hain/", "/allrich/img-holm.jpg", "Handwerk", "Die Werkstatt im Film."),
        ("svc", "#preis", "Google", "Google-Check", "Damit Kunden Sie finden."),
        ("img", "/autovermietung/", "/allrich/img-noctis.jpg", "Autovermietung", "Die Flotte im Rampenlicht."),
        ("img", "/cafe/", "/allrich/img-milla.jpg", "Café &amp; Gastronomie", "Lust auf den ersten Besuch."),
        ("svc", "#preis", "Selbst ändern", "Eigene Verwaltung", "Angebote und Fotos am Handy pflegen."),
        ("img", "/jet/", "/allrich/img-jet.jpg", "Premium-Service", "Luxus, der sofort wirkt."),
        ("svc", "#preis", "Pflege", "Hosting &amp; Pflege", "Ich kümmere mich nach dem Start."),
    ],
    "en": [
        ("img", "/velaro/", "/allrich/img-velaro.jpg", "Estate agents", "Fly through the villa."),
        ("svc", "#preis", "AI chat", "Your AI assistant", "Answers customer questions around the clock."),
        ("img", "/ardena/", "/allrich/img-ardena.jpg", "Architecture &amp; building", "A house takes shape as you scroll."),
        ("img", "/holm-hain/", "/allrich/img-holm.jpg", "Trades", "The workshop on film."),
        ("svc", "#preis", "Google", "Google check", "So customers can find you."),
        ("img", "/autovermietung/", "/allrich/img-noctis.jpg", "Car rental", "The fleet in the spotlight."),
        ("img", "/cafe/", "/allrich/img-milla.jpg", "Café &amp; restaurant", "Makes people want to visit."),
        ("svc", "#preis", "Edit it", "Your own admin", "Update offers and photos on your phone."),
        ("img", "/jet/", "/allrich/img-jet.jpg", "Premium service", "Luxury at first glance."),
        ("svc", "#preis", "Care", "Hosting &amp; care", "I look after it after launch."),
    ],
}

CSS = """
/* Laufband (05.12.2026) */
.hcards{display:block;overflow:hidden;padding:10px 0 30px;margin-left:0;margin-right:0;-webkit-mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent);mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}
.htrack{display:flex;gap:18px;width:max-content;animation:hrun 70s linear infinite}
.hcards:hover .htrack,.hcards.hold .htrack{animation-play-state:paused}
@keyframes hrun{to{transform:translateX(calc(-50% - 9px))}}
.hcards .hcard,.hcards .hcard:nth-child(n){flex:0 0 clamp(220px,26vw,330px);transform:none;position:static}
.hcards .hcard:nth-child(odd){transform:rotate(-1.5deg)}
.hcards .hcard:nth-child(even){transform:rotate(1.5deg) translateY(10px)}
.hcards .hcard:hover{transform:translateY(-6px) rotate(0)}
.hcard.svc .vis{aspect-ratio:4/3;display:flex;align-items:flex-end;padding:20px;background:radial-gradient(120% 120% at 100% 0%,#3d7bff 0%,#1d3fa8 45%,#0f1a3a 100%);font-family:var(--f-h);font-size:clamp(40px,4vw,56px);line-height:.95;text-transform:uppercase;color:#fff;letter-spacing:.01em}
.hcard.svc:nth-of-type(4n) .vis{background:radial-gradient(120% 120% at 0% 0%,#7d5cff 0%,#3a2a8f 50%,#141029 100%)}
@media (prefers-reduced-motion:reduce){.htrack{animation:none}.hcards{overflow-x:auto}}
"""


def card(t, aria_hidden=False):
    typ, href, src, title, line = t
    tab = ' tabindex="-1"' if aria_hidden else ""
    if typ == "img":
        vis = f'<img src="{src}" alt="{"" if aria_hidden else title}" width="800" height="600" loading="lazy">'
        cls = "hcard"
    else:
        vis = f'<span class="vis" aria-hidden="true">{src}</span>'
        cls = "hcard svc"
    return f'<a class="{cls}" href="{href}"{tab}>{vis}<span><b>{title}</b><i>{line}</i></span></a>'


def block(lang):
    a = "".join("\n      " + card(c).replace(' loading="lazy"', '' if i < 4 else ' loading="lazy"') for i, c in enumerate(CARDS[lang]))
    b = "".join("\n      " + card(c, True) for c in CARDS[lang])
    return (f'<div class="hcards" id="hcards">\n    <div class="htrack">{a}'
            f'\n      <span style="display:contents" aria-hidden="true">{b}\n      </span>\n    </div>\n  </div><!--/hcards-->')


JS = """<script>(function(){var h=document.getElementById('hcards');if(!h)return;var t;h.addEventListener('touchstart',function(){h.classList.add('hold');clearTimeout(t)},{passive:true});h.addEventListener('touchend',function(){t=setTimeout(function(){h.classList.remove('hold')},2500)},{passive:true});})();</script>
"""


def run(path, lang):
    s = path.read_text()
    pat = r'<div class="hcards"[^>]*>.*?</div><!--/hcards-->' if "<!--/hcards-->" in s else r'<div class="hcards">.*?\n  </div>'
    s, n = re.subn(pat, lambda m: block(lang), s, count=1, flags=re.S)
    assert n == 1, path
    if "/* Laufband" not in s:
        s = s.replace("</style>", CSS + "</style>", 1)
        s = s.replace("</body>", JS + "</body>", 1)
    path.write_text(s)
    print("Laufband:", path)


run(ROOT / "allrich/index.html", "de")
run(ROOT / "en/index.html", "en")
