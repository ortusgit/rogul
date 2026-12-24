import sys; sys.path.insert(0, '../video15-capek')
from capek_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))
ICON = ["🎁", "🤗", "💬", "🧹", "⏰"]
def chip(x, y, i, d, hi=False):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><circle r="30" fill="{GOLD if hi else BG2}" stroke="{GOLD}" stroke-width="3"/>'
            + T(0, 11, 0, ICON[i], 30, CREAM) + '</g></g>')

# 1 hook
add("hook", "Hook",
  person(230, 235, TEAL, .9) + bubble(250, 125, 190, "🎁 hadiah!", 22, "")
  + qperson(570, 235, .9, PINK, "d1", "?")
  + chip(480, 140, 1, "d1") + chip(560, 125, 2, "d1") + chip(640, 140, 4, "d1")
  + stamp(400, 312, 320, "BELUM TENTU", BRICK, 32, "d2", rot=-4), bg=NIGHT, tr="zoom")

# 2 studi 100 pasangan
add("studi", "100 pasangan",
  T(400, 130, 0, "100 pasangan", 34, GOLD, cls="zoomIn")
  + person(220, 225, TEAL, .7) + T(220, 345, 0, "ingin dicintai lewat…", 18, CREAM, N, cls="fadeIn d1")
  + chip(300, 200, 2, "d1", True)
  + person(560, 225, PINK, .7, skirt=True) + T(560, 345, 0, "dia menunjukkan lewat…", 18, CREAM, N, cls="fadeIn d2")
  + chip(480, 200, 0, "d2", True)
  + card(295, 262, "PLoS ONE", "Mostova dkk., 2022", rot=-2, d="d3"), tr="pan")

# 3 selisih -> kepuasan turun
add("selisih", "Selisih",
  chip(170, 170, 2, "", True) + T(240, 180, 0, "≠", 50, BRICK, cls="zoomIn d1") + chip(310, 170, 0, "d1", True)
  + T(240, 250, 0, "selisih", 22, CREAM, N, cls="fadeIn d1")
  + gauge(560, 170, "kepuasan hubungan", .3, BRICK, "d2")
  + gauge(560, 250, "kepuasan seksual", .3, BRICK, "d3")
  + T(400, 335, 0, "untuk dua-duanya", 22, GOLD, N, cls="fadeIn d3"), tr="rise")

# 4 waktu: tidak mengecil
add("waktu", "Waktu",
  calendar(180, 190, n="1", lab="tahun", d="") + calendar(400, 190, n="5", lab="tahun", d="d1") + calendar(620, 190, n="10", lab="tahun", d="d2")
  + "".join(T(x, 270, 0, "≠", 36, BRICK, cls=f"zoomIn {dd}") for x, dd in ((180, ""), (400, "d1"), (620, "d2")))
  + stamp(400, 318, 360, "TIDAK MENGECIL", GOLD, 28, "d3", rot=-3)
  + lontar(110, 372, .4, "sign", "peek", "d3", sign="!"), bg=NIGHT, tr="iris")

# 5 CTA
add("CTA", "CTA",
  bubble(360, 120, 470, "kamu paling merasa disayang kalau aku…?", 19, "")
  + f'<rect x="245" y="200" width="430" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 252, 0, "▶ VIDEO LENGKAP", 30, CREAM, cls="zoomIn d1")
  + T(460, 315, 0, "capek bikin kamu menjauh?", 22, GOLD, N, cls="fadeIn d2")
  + lontar(600, 372, .5, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
