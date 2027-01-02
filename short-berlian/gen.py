import sys; sys.path.insert(0, '../video18-gairah'); sys.path.insert(0, '../video11-menikah')
from gairah_kit import *
from nikah_kit import ring, hand
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

def diamond(x, y, s=1, d="d1"):
    return (f'<g class="pop {d}"><g transform="translate({x},{y}) scale({s})">'
            f'<polygon points="-40,-14 -22,-36 22,-36 40,-14 0,40" fill="#bfe6f5" stroke="{CREAM}" stroke-width="3"/>'
            f'<polygon points="-40,-14 40,-14 0,40" fill="#8fd0ea"/>'
            f'<polygon points="-22,-36 0,-14 22,-36" fill="#e6f7fd"/>'
            f'<line x1="-40" y1="-14" x2="40" y2="-14" stroke="{CREAM}" stroke-width="2"/></g></g>')

def poster(x, y, s=1, d="d1", rot=-3):
    return (f'<g class="pop {d}"><g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<rect x="-120" y="-90" width="240" height="180" rx="6" fill="#f1e3c3" stroke="#8a6420" stroke-width="5"/>'
            f'<rect x="-106" y="-76" width="212" height="152" fill="none" stroke="#c9a45a" stroke-width="2" stroke-dasharray="6 4"/>'
            f'<text y="-38" text-anchor="middle" {F} font-size="20" fill="{DARK}">A DIAMOND</text>'
            f'<text y="-12" text-anchor="middle" {F} font-size="20" fill="{DARK}">IS FOREVER</text>'
            f'<text y="62" text-anchor="middle" {M} font-size="13" fill="#7a5638">IKLAN 1940-AN</text></g></g>'
            + diamond(x, y + 25, .55, d))

def star(x, y, d="d1"):
    return (f'<g class="pop {d}"><g transform="translate({x},{y})"><polygon points="0,-26 7,-8 26,-8 11,4 17,23 0,12 -17,23 -11,4 -26,-8 -7,-8" fill="{GOLD}"/></g></g>')

# 1 hook: cincin berlian + stempel IKLAN
add("hook", "Hook", STYLE
  + ring(300, 230, 2.4, "")
  + diamond(300, 120, 1.3, "")
  + spark(210, 90, "d1") + spark(395, 80, "d1", PINK)
  + stamp(580, 190, 220, "IKLAN!", RED, 44, "d1", -10)
  + T(560, 90, 0, "bukan tradisi kuno", 24, CREAM, N, cls="fadeIn d2"), bg=NIGHT, tr="zoom")

# 2 angka: 10%
add("angka", "10 persen", STYLE
  + bigpct(240, 180, "10%", "cincin tunangan berlian", GOLD, "", 120)
  + T(240, 300, 0, "AS, sebelum Perang Dunia II", 22, CREAM, N, cls="fadeIn d1")
  + ring(520, 170, .9, "d1") + ring(600, 170, .9, "d1") + ring(680, 170, .9, "d1")
  + diamond(600, 110, .5, "d2")
  + T(600, 240, 0, "1 dari 10", 26, GOLD, cls="fadeIn d2"), bg=NIGHT, tr="pan")

# 3 iklan: 1938, Hollywood, slogan
add("iklan", "Iklan", STYLE
  + pill(170, 70, 150, "1938", GOLD, DARK, 30, "")
  + poster(400, 185, 1.0, "d1")
  + star(620, 120, "d1") + star(680, 170, "d2") + star(600, 230, "d2")
  + T(610, 290, 0, "bintang Hollywood", 22, CREAM, N, cls="fadeIn d2")
  + T(160, 150, 0, "biro iklan", 24, CREAM, N, cls="fadeIn d1")
  + T(160, 180, 0, "N.W. Ayer", 20, MUTED, M, cls="fadeIn d1")
  + card(120, 300, "Washington Post", "Sullivan, 2014", rot=-2, d="d3"), tr="rise")

# 4 hasil: 80% 1951
add("hasil", "80 persen", STYLE
  + bigpct(250, 175, "8/10", "pengantin AS, 1951", GREEN, "", 110)
  + diamond(520, 150, .6, "d1") + diamond(590, 150, .6, "d1") + diamond(660, 150, .6, "d1")
  + diamond(555, 220, .6, "d2") + diamond(625, 220, .6, "d2")
  + T(400, 60, 0, "cuma butuh 13 tahun", 28, GOLD, cls="fadeIn d2")
  + arrowh(250, 300, 560, 300, GOLD, "d2")
  + T(250, 330, 0, "1938", 20, MUTED, M, cls="fadeIn d2") + T(560, 330, 0, "1951", 20, MUTED, M, cls="fadeIn d3"), bg=NIGHT, tr="iris")

# 5 CTA
add("CTA", "CTA",
  ring(300, 110, 1.0, "") + heart(300, 45, .5, RED)
  + T(400, 112, 0, "cinta", 24, CREAM, N, cls="fadeIn") + T(480, 112, 0, "atau", 20, MUTED, N, cls="fadeIn d1")
  + T(560, 112, 0, "iklan?", 24, GOLD, N, cls="fadeIn d1")
  + f'<rect x="245" y="200" width="430" height="70" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 246, 0, "▶ VIDEO LENGKAP", 30, CREAM, cls="zoomIn d1")
  + T(460, 305, 0, "link di atas", 22, GOLD, N, cls="fadeIn d2")
  + lontar(590, 372, .5, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S)); print(len(S))
