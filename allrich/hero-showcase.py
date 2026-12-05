"""Hero als interaktiver Showcase + Vorher/Nachher-Regler (05.12.2026).
Ersetzt das Karten-Raster oben. Laptop-Fenster + Handy zeigen echte Screenshots der Beispielseiten,
wechseln automatisch (pausiert bei Hover), Reiter zum Anklicken, leichte 3D-Neigung mit der Maus.
Darunter ein Vorher/Nachher-Regler. Nur transform/opacity-Animationen (ruckelfrei).
Aufruf: python3 allrich/hero-showcase.py && python3 allrich/build-root.py
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).parent.parent
S = "/allrich/showcase/"
ITEMS = ["velaro", "ardena", "autovermietung", "holm-hain", "cafe", "jet"]
T = {
    "de": dict(tabs=["Immobilien", "Architektur", "Autovermietung", "Handwerk", "Café", "Premium"],
               live="Live ansehen", tablist="Beispielseiten",
               vk="Vorher / Nachher", vh='Ziehen Sie <em>den Regler.</em>',
               vl="Links eine typische Firmen-Website, wie es sie tausendfach gibt. Rechts eine Seite, wie ich sie baue. Der Unterschied entscheidet, ob ein Kunde anruft oder weiterklickt.",
               old="Typisch heute", new="So baue ich", range="Vorher/Nachher vergleichen"),
    "en": dict(tabs=["Real estate", "Architecture", "Car rental", "Trades", "Café", "Premium"],
               live="View live", tablist="Example sites",
               vk="Before / after", vh='Drag <em>the slider.</em>',
               vl="On the left, a typical company website like thousands of others. On the right, a site the way I build it. The difference decides whether a customer calls or clicks away.",
               old="Typical today", new="How I build it", range="Compare before and after"),
}

CSS = """
/* Showcase (05.12.2026) */
.show{max-width:1080px;margin:clamp(30px,5vw,50px) auto 0;padding:0 var(--gut)}
.stabs{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-bottom:22px}
.stab{position:relative;overflow:hidden;border:1px solid var(--line);background:rgba(255,255,255,.03);color:#c9ccd3;font:600 13.5px/1 var(--f-b);padding:11px 16px;border-radius:999px;cursor:pointer;transition:color .25s,border-color .25s,background .25s}
.stab:hover{color:#fff;border-color:rgba(245,244,241,.3)}
.stab[aria-selected=true]{color:#fff;border-color:rgba(61,123,255,.7);background:rgba(61,123,255,.14)}
.stab i{position:absolute;left:0;bottom:0;height:2px;width:100%;background:var(--blue);transform:scaleX(0);transform-origin:left}
.stage{position:relative;perspective:1600px}
.tilt{position:relative;transform-style:preserve-3d;will-change:transform;transition:transform .2s ease-out}
.browser{border-radius:14px;overflow:hidden;background:#0f1013;border:1px solid rgba(255,255,255,.1);box-shadow:0 60px 120px -40px rgba(0,0,0,.9),0 0 0 1px rgba(0,0,0,.4),0 0 80px -20px rgba(61,123,255,.35)}
.bbar{display:flex;align-items:center;gap:7px;height:34px;padding:0 14px;background:#17181c;border-bottom:1px solid rgba(255,255,255,.06)}
.bbar b{width:10px;height:10px;border-radius:50%;background:#3a3c42}
.bbar>span{margin-left:12px;flex:1;max-width:340px;height:20px;border-radius:6px;background:#0f1013;color:#8b9099;font:500 11.5px/20px var(--f-b);padding:0 10px;overflow:hidden;white-space:nowrap}
.scr{position:relative;aspect-ratio:16/10;background:#0b0c0e}
.scr img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transform:scale(1.035);transition:opacity .8s ease,transform 5.5s ease-out}
.scr img.on{opacity:1;transform:scale(1)}
.phone{position:absolute;right:-3%;bottom:-9%;width:21%;border-radius:30px;padding:7px;background:#1a1b1f;border:1px solid rgba(255,255,255,.12);box-shadow:0 40px 80px -20px rgba(0,0,0,.85);transform:translateZ(60px)}
.phone .scr{aspect-ratio:390/844;border-radius:23px;overflow:hidden}
.bbar .slive{margin-left:auto;color:#fff;font:600 12px/1 var(--f-b);text-decoration:none;padding:6px 11px;border-radius:999px;background:var(--blue);white-space:nowrap}
.bbar .slive span{display:inline;margin:0;background:none;padding:0;max-width:none;height:auto;color:inherit;font:inherit}
.bbar .slive:hover{background:var(--blue-d)}
@media (max-width:700px){.phone{display:none}.stabs{flex-wrap:nowrap;overflow-x:auto;justify-content:flex-start;scrollbar-width:none;margin:0 calc(var(--gut)*-1) 16px;padding:0 var(--gut)}.stabs::-webkit-scrollbar{display:none}.stab{flex:none}.bbar{height:26px}.bbar>span{display:none}}
/* Vorher/Nachher */
.vn .intro{margin-bottom:clamp(30px,4vw,48px)}
.ba{position:relative;aspect-ratio:16/10;border-radius:16px;overflow:hidden;border:1px solid var(--line);box-shadow:0 40px 90px -40px rgba(0,0,0,.9);--p:50%;user-select:none;touch-action:pan-y}
.ba img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;pointer-events:none}
.ba .old{position:absolute;inset:0;clip-path:inset(0 calc(100% - var(--p)) 0 0)}
.ba .line{position:absolute;top:0;bottom:0;left:var(--p);width:2px;margin-left:-1px;background:#fff;box-shadow:0 0 18px rgba(61,123,255,.9);pointer-events:none}
.ba .knob{position:absolute;top:50%;left:var(--p);width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:#fff;color:#0a0a0b;display:flex;align-items:center;justify-content:center;font:700 15px/1 var(--f-b);box-shadow:0 8px 30px rgba(0,0,0,.5);pointer-events:none}
.ba input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;margin:0}
.ba .tag{position:absolute;top:14px;padding:6px 12px;border-radius:999px;font:600 12px/1 var(--f-b);letter-spacing:.06em;text-transform:uppercase;background:rgba(10,10,11,.7);color:#fff;backdrop-filter:blur(6px);pointer-events:none}
.ba .tag.l{left:14px}.ba .tag.r{right:14px;background:rgba(61,123,255,.85)}
@media (max-width:700px){.ba{aspect-ratio:4/3}}
"""

JS = """<script>/* Showcase + Vorher/Nachher (05.12.2026) */
(function(){
var RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
var show=document.getElementById('show');
if(show){
  var tabs=[].slice.call(show.querySelectorAll('.stab')),D=[].slice.call(show.querySelectorAll('.browser img')),M=[].slice.call(show.querySelectorAll('.phone img')),url=show.querySelector('.bbar>span'),live=document.getElementById('slive'),tilt=show.querySelector('.tilt');
  var i=0,t0=performance.now(),DUR=5200,paused=false,started=false;
  function load(im){if(im&&im.dataset.src){im.src=im.dataset.src;im.removeAttribute('data-src');}}
  function go(n){i=(n+tabs.length)%tabs.length;t0=performance.now();
    tabs.forEach(function(b,k){b.setAttribute('aria-selected',k===i);b.tabIndex=k===i?0:-1;b.firstElementChild.style.transform='scaleX(0)';});
    [D,M].forEach(function(L){L.forEach(function(im,k){if(k===i||k===(i+1)%L.length)load(im);im.classList.toggle('on',k===i);});});
    url.textContent='allrich-webdesign.com'+tabs[i].dataset.href;live.href=tabs[i].dataset.href;}
  tabs.forEach(function(b,k){b.addEventListener('click',function(){go(k);});
    b.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){go(i+1);tabs[i].focus();}if(e.key==='ArrowLeft'){go(i-1);tabs[i].focus();}});});
  show.addEventListener('mouseenter',function(){paused=true;});show.addEventListener('mouseleave',function(){paused=false;t0=performance.now()-pp;});
  var pp=0;
  function tick(now){var e=now-t0;if(paused){pp=e;}else if(!RM){var f=Math.min(1,e/DUR);tabs[i].firstElementChild.style.transform='scaleX('+f+')';if(f>=1)go(i+1);}
    requestAnimationFrame(tick);}
  addEventListener('load',function(){[D,M].forEach(function(L){L.forEach(load);});});
  go(0);requestAnimationFrame(tick);
  if(!RM&&matchMedia('(pointer:fine)').matches){var st=show.querySelector('.stage');
    st.addEventListener('mousemove',function(e){var r=st.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;tilt.style.transform='rotateY('+(x*7)+'deg) rotateX('+(-y*5)+'deg)';});
    st.addEventListener('mouseleave',function(){tilt.style.transform='';});}
}
var ba=document.getElementById('ba');
if(ba){var r=ba.querySelector('input'),set=function(v){ba.style.setProperty('--p',v+'%');};
  r.addEventListener('input',function(){set(r.value);});
  if(!RM&&'IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){io.disconnect();var s=performance.now();
    (function a(n){var k=Math.min(1,(n-s)/1800),v=50-Math.sin(k*Math.PI*2)*18;set(v);r.value=v;if(k<1)requestAnimationFrame(a);})(s);}},{threshold:.5});io.observe(ba);}
}
})();
</script>
"""


def show_html(t):
    tabs = "".join(
        f'<button type="button" class="stab" role="tab" data-href="/{s}/" aria-selected="{"true" if k == 0 else "false"}">'
        f'<i aria-hidden="true"></i>{n}</button>' for k, (s, n) in enumerate(zip(ITEMS, t["tabs"])))

    def imgs(suf, w, h):
        out = []
        for k, (s, n) in enumerate(zip(ITEMS, t["tabs"])):
            attr = f'src="{S}{s}-{suf}.webp"' if k == 0 else f'data-src="{S}{s}-{suf}.webp"'
            pri = ' fetchpriority="high"' if k == 0 and suf == "d" else ""
            out.append(f'<img {attr} alt="{n}" width="{w}" height="{h}"{pri}{" class=\"on\"" if k == 0 else ""}>')
        return "".join(out)

    return f"""<div class="show" id="show">
    <div class="stabs" role="tablist" aria-label="{t['tablist']}">{tabs}</div>
    <div class="stage"><div class="tilt">
      <div class="browser"><div class="bbar"><b></b><b></b><b></b><span>allrich-webdesign.com/velaro/</span><a class="slive" id="slive" href="/velaro/">{t['live']} <span aria-hidden="true">→</span></a></div><div class="scr">{imgs('d', 1280, 800)}</div></div>
      <div class="phone" aria-hidden="true"><div class="scr">{imgs('m', 390, 844)}</div></div>
    </div></div>
  </div><!--/hcards-->"""


def vn_html(t):
    return f"""
<section class="sec vn" id="vorher-nachher" aria-label="{t['vk']}">
  <div class="wrap">
    <div class="intro">
      <div class="rv"><p class="kicker">{t['vk']}</p><h2 class="h h2">{t['vh']}</h2></div>
      <p class="lead2 rv">{t['vl']}</p>
    </div>
    <div class="ba rv" id="ba">
      <img src="{S}velaro-d.webp" alt="{t['new']}" width="1280" height="800" loading="lazy">
      <div class="old"><img src="{S}vorher.webp" alt="{t['old']}" width="1280" height="800" loading="lazy"></div>
      <span class="tag l">{t['old']}</span><span class="tag r">{t['new']}</span>
      <span class="line"></span><span class="knob" aria-hidden="true">⇆</span>
      <input type="range" min="0" max="100" value="50" aria-label="{t['range']}">
    </div>
  </div>
</section>
"""


def run(path, lang):
    t = T[lang]
    s = path.read_text()
    s, n = re.subn(r'<div class="(hcards[^"]*|show)" id="(hcards|show)">.*?</div><!--/hcards-->', lambda m: show_html(t), s, count=1, flags=re.S)
    assert n == 1, path
    s = re.sub(r'\n<section class="sec vn" id="vorher-nachher".*?</section>\n', "\n", s, flags=re.S)
    s = re.sub(r'\n(<section class="sec" id="arbeiten")', lambda m: vn_html(t) + "\n" + m.group(1), s, count=1)
    assert 'id="vorher-nachher"' in s, "trust-Anker fehlt " + str(path)
    if "/* Showcase (05.12" not in s:
        s = s.replace("</style>", CSS + "</style>", 1)
        s = s.replace("</body>", JS + "</body>", 1)
    path.write_text(s)
    print("Showcase:", path)


run(ROOT / "allrich/index.html", "de")
run(ROOT / "en/index.html", "en")
