"""Hero: 6 Beispielseiten als ruhiges, geordnetes Raster statt Laufband (05.12.2026).
Desktop: 3 x 2 Raster. Handy: gerade Reihe zum Wischen, nichts bewegt sich von selbst.
Aufruf: python3 allrich/hero-raster.py && python3 allrich/build-root.py
"""
import pathlib, re
ROOT = pathlib.Path(__file__).parent.parent
CARDS = {
 "de": [("/velaro/","/allrich/img-velaro.jpg","Immobilienmakler","Durch die Villa fliegen."),
        ("/ardena/","/allrich/img-ardena.jpg","Architektur &amp; Bau","Ein Haus entsteht beim Scrollen."),
        ("/autovermietung/","/allrich/img-noctis.jpg","Autovermietung","Die Flotte im Rampenlicht."),
        ("/holm-hain/","/allrich/img-holm.jpg","Handwerk","Die Werkstatt im Film."),
        ("/cafe/","/allrich/img-milla.jpg","Café &amp; Gastronomie","Lust auf den ersten Besuch."),
        ("/jet/","/allrich/img-jet.jpg","Premium-Service","Luxus, der sofort wirkt.")],
 "en": [("/velaro/","/allrich/img-velaro.jpg","Estate agents","Fly through the villa."),
        ("/ardena/","/allrich/img-ardena.jpg","Architecture &amp; building","A house takes shape as you scroll."),
        ("/autovermietung/","/allrich/img-noctis.jpg","Car rental","The fleet in the spotlight."),
        ("/holm-hain/","/allrich/img-holm.jpg","Trades","The workshop on film."),
        ("/cafe/","/allrich/img-milla.jpg","Café &amp; restaurant","Makes people want to visit."),
        ("/jet/","/allrich/img-jet.jpg","Premium service","Luxury at first glance.")],
}
CSS = """
/* Raster (05.12.2026, ersetzt Laufband) */
.hcards.grid6{display:grid;grid-auto-flow:column;grid-auto-columns:min(74vw,300px);gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding-inline:var(--gut);padding:6px var(--gut) 14px;margin:clamp(30px,5vw,50px) 0 0;-webkit-mask-image:none;mask-image:none;scrollbar-width:none}
.hcards.grid6::-webkit-scrollbar{display:none}
.hcards.grid6 .hcard{transform:none!important;scroll-snap-align:start;flex:none}
.hcards.grid6 .hcard img{aspect-ratio:16/10}
.hcards.grid6 .hcard:hover{transform:translateY(-4px)!important}
@media (min-width:900px){.hcards.grid6{grid-auto-flow:row;grid-template-columns:repeat(3,1fr);grid-auto-columns:auto;max-width:1080px;margin-left:auto;margin-right:auto;overflow:visible;padding:6px var(--gut) 10px;gap:18px}}
"""
def block(lang):
    cards = "".join(f'\n    <a class="hcard" href="{u}"><img src="{i}" alt="{n}" width="800" height="500"{"" if k < 3 else " loading=\"lazy\""}><span><b>{n}</b><i>{c}</i></span></a>' for k,(u,i,n,c) in enumerate(CARDS[lang]))
    return f'<div class="hcards grid6" id="hcards">{cards}\n  </div><!--/hcards-->'
def run(path, lang):
    s = path.read_text()
    s, n = re.subn(r'<div class="hcards"[^>]*>.*?</div><!--/hcards-->', lambda m: block(lang), s, count=1, flags=re.S); assert n == 1
    s = re.sub(r'\n/\* Laufband \(05\.12\.2026\) \*/.*?(?=\n/\*|</style>)', '', s, count=1, flags=re.S)
    s = re.sub(r"<script>\(function\(\)\{var h=document.getElementById\('hcards'\).*?</script>\n", '', s, count=1, flags=re.S)
    if "/* Raster (05.12" not in s: s = s.replace("</style>", CSS + "</style>", 1)
    path.write_text(s); print("Raster:", path)
run(ROOT/"allrich/index.html","de"); run(ROOT/"en/index.html","en")
