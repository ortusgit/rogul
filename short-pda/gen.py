import sys; sys.path.insert(0, '../video15-capek')
from capek_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))
def bars(x, y, w=200, h=170, d="d2"):
    return (f'<g transform="translate({x} {y})"><g class="rise {d}">'
            + "".join(f'<rect x="{-w/2 + i*w/6}" y="{-h/2}" width="8" height="{h}" rx="4" fill="#8a8f98"/>' for i in range(7))
            + f'<rect x="{-w/2}" y="{-h/2}" width="{w+8}" height="10" fill="#8a8f98"/><rect x="{-w/2}" y="{h/2-10}" width="{w+8}" height="10" fill="#8a8f98"/></g></g>')

# 1 hook
add("hook", "Hook",
  couple(400, 230, 1.0, "")
  + T(520, 140, 0, "😳", 44, CREAM, cls="pop d1") + T(280, 140, 0, "👀", 40, CREAM, cls="pop d1")
  + stamp(400, 320, 300, "CANGGUNG?", BRICK, 34, "d2", rot=-4), bg=NIGHT, tr="zoom")

# 2 Dubai 2010
add("dubai", "Dubai",
  T(400, 92, 0, "DUBAI", 34, GOLD, cls="zoomIn")
  + kisspair(400, 220, .8, d="d1")
  + bars(400, 215, 230, 180, "d2")
  + pill(400, 322, 300, "1 bulan penjara", fill=BRICK, col=CREAM, size=24, d="d3")
  + card(500, 70, "Al Jazeera", "4 April 2010", rot=3, d="d3"), year="2010", tr="pan")

# 3 Aceh
add("aceh", "Aceh",
  T(400, 95, 0, "ACEH", 34, GOLD, cls="zoomIn")
  + T(400, 165, 0, "bermesraan, bukan suami-istri", 24, CREAM, N, cls="fadeIn d1")
  + T(400, 250, 0, "≤ 30× cambuk", 54, BRICK, cls="zoomIn d2")
  + card(295, 285, "Qanun Aceh 6/2014", "Pasal 25 (ikhtilath)", rot=-2, d="d3")
  + lontar(140, 372, .4, "lup", "peek", "d3"), bg=NIGHT, tr="rise")

# 4 Eropa Barat & Amerika Latin
add("eropa", "Biasa",
  T(400, 92, 0, "Eropa Barat · Amerika Latin", 28, GOLD, cls="zoomIn")
  + couple(260, 235, .8, "d1") + kisspair(540, 225, .7, d="d1")
  + check(400, 200, 34, "d2")
  + stamp(400, 325, 260, "BIASA AJA", GREEN, 32, "d3", rot=-3), tr="iris")

# 5 CTA
add("CTA", "CTA",
  bubble(400, 105, 420, "kamu nyamannya sampai mana?", 21, "")
  + f'<rect x="245" y="170" width="430" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 222, 0, "▶ VIDEO LENGKAP", 30, CREAM, cls="zoomIn d1")
  + T(460, 290, 0, "kenapa manusia berciuman?", 22, GOLD, N, cls="fadeIn d2")
  + lontar(600, 372, .5, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
