import sys; sys.path.insert(0, '../video17-pola')
from pola_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

def profile5(x, y, vals, c, d):
    out = f'<g transform="translate({x} {y})"><g class="pop {d}"><rect x="-80" y="-70" width="160" height="110" rx="10" fill="{CREAM}"/>'
    for i, v in enumerate(vals):
        out += f'<rect x="{-66+i*28}" y="{30-v*85:.0f}" width="20" height="{v*85:.0f}" rx="4" fill="{c}" class="growUp {d}"/>'
    return out + '</g></g>'

add("hook", "Hook", STYLE
  + tperson(190, 150, TEAL, .9, "", hair=GOLD, glasses=True, lab="mantan 1")
  + tperson(400, 150, TEAL, .9, "d1", hair=GOLD, glasses=True, lab="mantan 2")
  + tperson(610, 150, TEAL, .9, "d2", hair=GOLD, glasses=True, lab="sekarang")
  + T(400, 75, 0, "kok mirip semua?", 30, GOLD, N, cls="fadeIn d3"), bg=NIGHT, tr="zoom")

add("studi", "Studi",
  T(400, 70, 0, "332 orang · Jerman", 30, GOLD, N, cls="fadeIn")
  + dotgrid(130, 110, 48, 48, cols=12, gap=30, r=10, c_on=MUTED)
  + tperson(560, 140, BRICK, .7, "d1", hair=DARK, lab="mantan")
  + tperson(670, 140, TEAL, .7, "d2", hair=DARK, lab="baru")
  + card(140, 280, "PNAS, 2019", "Park & MacDonald", rot=-2, d="d2"), tr="pan")

add("mirip", "Mirip",
  T(400, 70, 0, "jawaban mereka sendiri", 26, CREAM, N, cls="fadeIn")
  + profile5(220, 190, [.8, .4, .7, .3, .9], BRICK, "d1")
  + T(220, 265, 0, "mantan", 22, CREAM, N, cls="fadeIn d1")
  + T(400, 200, 0, "≈", 90, GOLD, cls="zoomIn d2")
  + profile5(580, 190, [.75, .45, .65, .35, .85], TEAL, "d2")
  + T(580, 265, 0, "pasangan baru", 22, CREAM, N, cls="fadeIn d2")
  + T(400, 330, 0, "kepribadian · Big Five", 20, MUTED, N, cls="fadeIn d3"), bg=NIGHT, tr="rise")

add("nyata", "Nyata",
  mirror(230, 190, .8, "", inner=tperson(0, -20, CREAM, .6, "", hair=DARK, cls=""))
  + T(230, 360, 0, "mirip kamu? sudah dihitung", 20, MUTED, N, cls="fadeIn d1")
  + stamp(530, 170, 300, "TIPE ITU NYATA", BRICK, 34, "d2", rot=-5)
  + magnet(530, 300, .6, "d3"), tr="iris")

add("CTA", "CTA",
  loop(330, 120, 50, "", BRICK)
  + T(470, 110, 0, "masalah ikut", 22, CREAM, N, cls="fadeIn")
  + T(470, 140, 0, "terulang?", 22, CREAM, N, cls="fadeIn")
  + f'<rect x="245" y="175" width="430" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 227, 0, "▶ VIDEO LENGKAP", 30, CREAM, cls="zoomIn d1")
  + T(460, 290, 0, "pola hubungan yang sama", 22, GOLD, N, cls="fadeIn d2")
  + lontar(590, 372, .5, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S)); print(len(S))
