import sys; sys.path.insert(0, '../video11-menikah')
from nikah_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))
def xout(x, y, w, d):
    return f'<g class="strike {d}"><line x1="{x-w/2}" y1="{y-6}" x2="{x+w/2}" y2="{y-6}" stroke="{BRICK}" stroke-width="7"/></g>'

# 1 hook: kantong mahar + 3 pilihan
add("hook", "Hook",
  money(230, 250, 2.0, "", "?")
  + pill(520, 175, 260, "istri?", PINK, DARK, 26, "")
  + pill(520, 245, 260, "orang tua?", GOLD, DARK, 26, "d1")
  + pill(520, 315, 260, "harta bersama?", SKY, DARK, 24, "d1")
  + stamp(300, 350, 300, "BANYAK YANG SALAH", BRICK, 24, "d2", rot=-4), bg=NIGHT, tr="zoom")

# 2 Babilonia: lempeng hukum, calon suami membayar ke ayah
add("babilonia", "Babilonia",
  tablet(150, 220, .9, "")
  + person(330, 190, TEAL, .8, "bob")
  + money(445, 220, .8, "d1", "$")
  + arrow(370, 250, 530, 250, GOLD, "d1")
  + gentleman(600, 190, .8, "d2", c="#6b2d2d", hat=False)
  + T(600, 330, 0, "ayah", 22, CREAM, N, cls="fadeIn d2")
  + T(330, 330, 0, "calon suami", 22, CREAM, N, cls="fadeIn d1")
  + card(115, 300, "Hukum Hammurabi", "±1750 SM, §159–161", rot=-3, d="d3"), year="±1750 SM", bg=NIGHT, tr="pan")

# 3 Islam: arah berubah, mahar ke perempuan
add("islam", "Islam",
  manuscript(190, 230, .65, "", open_=True)
  + person(330, 190, TEAL, .8, "bob")
  + money(445, 220, .8, "d1", "$")
  + arrow(370, 250, 530, 250, LEAF, "d1")
  + person(600, 190, PINK, .8, "bob", cls="pop d2", skirt=True)
  + heart(640, 150, .7, RED, "beat")
  + T(600, 330, 0, "perempuan itu sendiri", 22, PINK, N, cls="fadeIn d2")
  + card(110, 300, "QS An-Nisa' 4:4", "\"berikanlah maskawin kepada perempuan\"", rot=-2, d="d3"), tr="iris")

# 4 KHI pasal 32
add("khi", "KHI",
  person(220, 200, PINK, 1.0, "bob", skirt=True)
  + money(300, 260, .9, "d1", "$")
  + stamp(520, 170, 320, "HAK PRIBADI ISTRI", LEAF, 28, "d1", rot=-4)
  + pill(450, 265, 180, "orang tua", MUTED, DARK, 22, "d2") + xout(450, 265, 170, "d2")
  + pill(630, 265, 180, "harta bersama", MUTED, DARK, 20, "d2") + xout(630, 265, 170, "d2")
  + card(420, 300, "Kompilasi Hukum Islam", "Pasal 32", rot=-2, d="d3")
  + lontar(700, 372, .5, "lup", "peek", "d3", flip=True), year="KHI 1991", bg=NIGHT, tr="pan")

# 5 CTA
add("CTA", "CTA",
  T(400, 120, 0, "kenapa dulu menikah = urusan keluarga?", 24, GOLD, N, cls="fadeIn")
  + f'<rect x="150" y="150" width="500" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(400, 202, 0, "▶ VIDEO SUDAH TAYANG", 32, CREAM, cls="zoomIn d1")
  + T(400, 280, 0, "Kenapa Kamu Menikah? — Kamasastra", 22, MUTED, N, cls="fadeIn d2")
  + ring(200, 320, .7, "d2")
  + lontar(640, 372, .6, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
