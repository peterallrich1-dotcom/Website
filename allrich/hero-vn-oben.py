"""Vorher/Nachher-Regler nach oben in den Hero (05.12.2026).
Links: solide, aber austauschbare Makler-Website (Mockup), rechts: Velaro mit automatisch laufendem Film (MP4).
Der Showcase (Reiter + Laptop/Handy) ersetzt die Kachel-Ansicht im Bereich „Arbeiten“.
Aufruf: python3 allrich/hero-vn-oben.py && python3 allrich/build-root.py
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).parent.parent
S = "/allrich/showcase/"
T = {
    "de": dict(old="Gute Website", new="Mit Allrich", range="Vergleich: gute Website und Allrich-Website",
               hint="Regler ziehen: links eine solide Makler-Website, rechts Velaro, gebaut von mir."),
    "en": dict(old="Good website", new="With Allrich", range="Compare a good website with an Allrich website",
               hint="Drag the slider: on the left a solid estate agent website, on the right Velaro, built by me."),
}
CSS = """
/* Vorher/Nachher oben (05.12.2026) */
.hba{max-width:1080px;margin:clamp(30px,5vw,50px) auto 0;padding:0 var(--gut)}
.hba .ba{box-shadow:0 60px 120px -40px rgba(0,0,0,.9),0 0 80px -20px rgba(61,123,255,.35)}
.ba video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;pointer-events:none}
.hba .hint{margin:14px 0 0;text-align:center;color:var(--mute);font-size:14px}
#arbeiten .show{padding:0;margin-top:clamp(30px,4vw,48px)}
"""


def ba(t):
    return f"""<div class="hba">
    <div class="ba" id="ba">
      <video autoplay muted loop playsinline preload="auto" poster="{S}velaro-film.webp" aria-label="Velaro"><source src="{S}velaro-film.mp4" type="video/mp4"></video>
      <div class="old"><img src="{S}vorher.webp" alt="{t['old']}" width="1280" height="800" fetchpriority="high"></div>
      <span class="tag l">{t['old']}</span><span class="tag r">{t['new']}</span>
      <span class="line"></span><span class="knob" aria-hidden="true">⇆</span>
      <input type="range" min="0" max="100" value="50" aria-label="{t['range']}">
    </div>
    <p class="hint">{t['hint']}</p>
  </div><!--/hcards-->"""


def run(path, lang):
    t = T[lang]
    s = path.read_text()
    m = re.search(r'<div class="show" id="show">.*?</div><!--/hcards-->', s, re.S)
    assert m, path
    show = m.group(0).replace("<!--/hcards-->", "<!--/show-->")
    s = s[:m.start()] + ba(t) + s[m.end():]
    s, n = re.subn(r'\n<section class="sec vn" id="vorher-nachher".*?</section>\n', "\n", s, count=1, flags=re.S)
    assert n == 1, "vn " + str(path)
    a = s.index('<section class="sec" id="arbeiten"')
    b = s.index('<div class="bento">', a)
    e = s.index("\n  </div>\n</section>", b)
    s = s[:b] + show + s[e:]
    if "/* Vorher/Nachher oben" not in s:
        s = s.replace("</style>", CSS + "</style>", 1)
    path.write_text(s)
    print("ok:", path)


run(ROOT / "allrich/index.html", "de")
run(ROOT / "en/index.html", "en")
