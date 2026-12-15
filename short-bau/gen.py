import sys; sys.path.insert(0, '../video11-menikah')
from nikah_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

def shirt(x, y, s=1, c=SKY, d="d1", lab=""):
    """Kaos oblong kartun + garis bau bergelombang."""
    t = f'<text y="30" text-anchor="middle" {F} font-size="34" fill="{DARK}">{lab}</text>' if lab else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="bob">'
            f'<path d="M-30-60l-50 25 18 38 20-10v92h84v-92l20 10 18-38-50-25q-30 22-60 0z" fill="{c}" stroke="{DARK}" stroke-width="4" stroke-linejoin="round"/>'
            f'{t}</g></g></g>')

def waves(x, y, s=1, c=GOLD, d="d1"):
    w = "".join(f'<path d="M{k*18-18} 0q-10-14 0-28t0-28t0-28" stroke="{c}" stroke-width="5" fill="none" stroke-linecap="round" opacity=".85"/>' for k in range(3))
    return f'<g transform="translate({x} {y}) scale({s})"><g class="fadeIn {d}"><g class="bob">{w}</g></g></g>'

def nose(x, y, s=1, d="d1", c=SKIN):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="beat">'
            f'<path d="M-6-60q-20 50-34 70q-8 16 10 22q18 6 30 0q18-6 10-22q-14-20-34-70z" fill="{c}" stroke="{DARK}" stroke-width="4"/>'
            f'<ellipse cx="-14" cy="22" rx="6" ry="4" fill="{DARK}"/><ellipse cx="12" cy="22" rx="6" ry="4" fill="{DARK}"/></g></g></g>')

def gene(x, y, c, d="d1"):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}">'
            + "".join(f'<rect x="-22" y="{-40+k*16}" width="44" height="10" rx="5" fill="{c if k%2 else CREAM}"/>' for k in range(6))
            + '</g></g>')

# 1 hook: hidung besar + dua kaos: satu wangi (hati), satu tidak (silang)
add("hook", "Hook",
  nose(400, 150, 1.6, "")
  + shirt(200, 190, .9, SKY, "d1") + waves(200, 90, .8, GOLD, "d1") + heart(240, 70, .8, PINK, "beat")
  + shirt(600, 190, .9, MUTED, "d1") + waves(600, 90, .8, MUTED, "d1")
  + T(640, 80, 0, "✕", 46, BRICK, cls="zoomIn d2")
  + stamp(400, 330, 420, "HIDUNGMU MEMILIH?", BRICK, 30, "d2", rot=-3), bg=NIGHT, tr="zoom")

# 2 Wedekind 1995: kaos dipakai dua malam
add("kaos", "Wedekind 1995",
  shirt(170, 170, .9, SKY, "", "1") + shirt(310, 170, .9, GOLD, "d1", "2") + shirt(450, 170, .9, TEAL, "d1", "3")
  + person(660, 190, PINK, .9, "bob", skirt=True)
  + T(310, 290, 0, "dipakai pria 2 malam", 22, GOLD, N, cls="fadeIn d2")
  + card(410, 305, "Proc. R. Soc. B", "Wedekind dkk., 1995", rot=-2, d="d3"), year="1995 · Swiss", tr="pan")

# 3 MHC: gen imun berbeda -> lebih disukai; studi lanjutan beragam
add("mhc", "MHC",
  gene(200, 140, PINK, "") + T(200, 215, 0, "kamu", 22, CREAM, N, cls="fadeIn")
  + gene(400, 140, TEAL, "d1") + T(400, 215, 0, "gen imun beda", 20, TEAL, N, cls="fadeIn d1") + heart(445, 90, .7, PINK, "beat")
  + gene(600, 140, PINK, "d1") + T(600, 215, 0, "mirip", 20, MUTED, N, cls="fadeIn d1")
  + stamp(400, 300, 420, "STUDI LANJUTAN: BERAGAM", GOLD, 24, "d2", rot=-3)
  + lontar(700, 372, .5, "lup", "peek", "d3", flip=True), bg=NIGHT, tr="iris")

# 4 kaos pasangan menenangkan, orang asing menaikkan stres
add("pasangan", "Kaos pasangan",
  shirt(220, 140, .75, SKY, "", "♥") + T(220, 240, 0, "kaos pasangan", 20, CREAM, N, cls="fadeIn")
  + thermo(220, 310, .5, "d1", .25) + T(150, 320, 0, "stres ↓", 20, LEAF, N, cls="fadeIn d2")
  + shirt(560, 140, .75, MUTED, "d1", "?") + T(560, 240, 0, "kaos orang asing", 20, CREAM, N, cls="fadeIn d1")
  + thermo(560, 310, .5, "d2", .9) + T(640, 320, 0, "stres ↑", 20, RED, N, cls="fadeIn d3")
  + T(400, 150, 0, "vs", 30, GOLD, cls="zoomIn d1")
  + card(285, 290, "J. Pers. Soc. Psychol.", "Hofer dkk., 2018", rot=-2, d="d3"), year="96 pasangan · 2018", tr="rise")

# 5 CTA
add("CTA", "CTA",
  T(400, 60, 0, "wajah · suara · bau?", 30, GOLD, N, cls="fadeIn")
  + f'<rect x="150" y="100" width="500" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(400, 152, 0, "▶ TAYANG BESOK", 34, CREAM, cls="zoomIn d1")
  + T(400, 225, 0, "Kamis 17.00 WIB · Kamasastra", 22, MUTED, N, cls="fadeIn d2")
  + nose(300, 300, .5, "d2")
  + lontar(640, 372, .6, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
