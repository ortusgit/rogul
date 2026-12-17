import sys; sys.path.insert(0, '../video12-tertarik')
from tarik_kit import *
from ciuman_kit import dotgrid
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))
def wallet(x, y, s=1, d="d1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="shake">'
            f'<rect x="-60" y="-40" width="120" height="80" rx="12" fill="#8a5a3c" stroke="{DARK}" stroke-width="4"/>'
            f'<rect x="10" y="-14" width="56" height="28" rx="8" fill="#6b4430" stroke="{DARK}" stroke-width="3"/><circle cx="28" cy="0" r="5" fill="{GOLD}"/>'
            f'<rect x="-50" y="-58" width="70" height="26" rx="3" fill="{GREEN}" stroke="{DARK}" stroke-width="2"/></g></g></g>')

# 1 hook: parfum feromon + dompet, TAHAN DULU
add("hook", "Hook",
  spray(250, 210, 1.5, "") + heart(130, 70, .8, PINK, "beat") + heart(360, 60, .6, PINK, "beat")
  + wallet(560, 190, 1.4, "d1")
  + T(560, 110, 0, "?", 60, GOLD, cls="zoomIn d1")
  + stamp(400, 335, 420, "TAHAN DULU!", BRICK, 40, "d1", rot=-4), bg=NIGHT, tr="zoom")

# 2 belum ada feromon seks manusia yang terbukti
add("belum", "Belum terbukti",
  T(250, 200, 0, "0", 170, GOLD, cls="zoomIn")
  + T(250, 260, 0, "feromon seks manusia", 22, CREAM, N, cls="fadeIn d1")
  + T(250, 290, 0, "yang terbukti", 22, CREAM, N, cls="fadeIn d1")
  + nose(530, 160, 1.1, "d1")
  + lontar(640, 372, .55, "lup", "peek", "d2", flip=True)
  + card(150, 310, "Proc. R. Soc. B", "Wyatt, 2015 · Oxford", rot=-2, d="d2"), year="dekade yang hilang", tr="pan")

# 3 uji 2017: 94 orang, AND & EST, rating wajah tak berubah
add("uji", "Hare 2017",
  dotgrid(110, 60, 94, 94, cols=19, gap=17, r=6, c_on=TEAL)
  + molecule(250, 190, "AND", SKY, "d1") + molecule(380, 190, "EST", PINK, "d1")
  + mugface(560, 160, .9, "d1") + T(560, 240, 0, "★★★", 28, GOLD, cls="fadeIn d2")
  + T(560, 275, 0, "= sama saja", 22, CREAM, N, cls="fadeIn d2")
  + stamp(310, 300, 300, "TIDAK BERUBAH", BRICK, 30, "d2", rot=-4)
  + card(450, 305, "R. Soc. Open Sci.", "Hare dkk., 2017", rot=2, d="d3"), year="94 orang · 2017", tr="iris")

# 4 androstenon = feromon babi
add("babi", "Babi",
  pig(480, 210, 1.2, "") + heart(390, 90, .7, PINK, "beat")
  + spray(190, 220, 1.1, "d1", "ANDROSTENON", SKY)
  + T(190, 345, 0, "di sebagian produk", 20, MUTED, N, cls="fadeIn d2")
  + pill(520, 345, 240, "bekerja pada babi", GOLD, DARK, 22, "d2"), bg=NIGHT, tr="rise")

# 5 CTA: bau pasangan menenangkan + video lengkap
add("CTA", "CTA",
  shirt(160, 150, .8, SKY, "", "♥") + waves(160, 60, .7, GOLD, "d1") + T(160, 255, 0, "bau pasanganmu", 20, GOLD, N, cls="fadeIn d1")
  + f'<rect x="245" y="70" width="430" height="90" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 128, 0, "▶ VIDEO LENGKAP", 32, CREAM, cls="zoomIn d1")
  + T(460, 205, 0, "Kenapa kamu tertarik pada dia?", 22, GOLD, N, cls="fadeIn d2")
  + T(460, 240, 0, "wajah · suara · bau", 22, MUTED, N, cls="fadeIn d2")
  + lontar(600, 372, .55, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
