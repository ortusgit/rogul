import sys; sys.path.insert(0, '../video16-phubbing')
from phub_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

def bigeye(x, y, s=1, d="d1", closed=False, busy=False):
    """Mata besar: terbuka (opsional dengan huruf berputar = sibuk) atau tertutup."""
    if closed:
        inner = (f'<path d="M-70 0q70 50 140 0" stroke="{DARK}" stroke-width="10" fill="none" stroke-linecap="round"/>'
                 + "".join(f'<line x1="{k}" y1="{18+abs(k)//10}" x2="{k*1.2}" y2="{38+abs(k)//10}" stroke="{DARK}" stroke-width="6" stroke-linecap="round"/>' for k in (-40, 0, 40)))
        return f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><ellipse rx="85" ry="50" fill="{SKIN}"/>{inner}</g></g>'
    lets = "".join(f'<text x="{dx}" y="{dy}" text-anchor="middle" {M} font-size="18" fill="{GOLD}">{c}</text>'
                   for dx, dy, c in ((-58, -38, "K"), (60, -34, "X"), (-62, 44, "H"), (64, 46, "N"), (0, -56, "Z"))) if busy else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><path d="M-80 0q80-70 160 0q-80 70-160 0z" fill="{CREAM}" stroke="{DARK}" stroke-width="6"/>'
            f'<circle r="28" fill="{TEAL}"/><circle r="13" fill="{DARK}"/><circle cx="8" cy="-8" r="5" fill="#fff"/>'
            f'<g class="shake">{lets}</g></g></g>')

def palm(x, y, s=1, d="d1", buzz=True, glow=False):
    """Telapak tangan terbuka dengan garis getar."""
    g = f'<circle r="70" fill="{GOLD}" opacity=".25" class="beat"/>' if glow else ""
    z = (f'<g class="shake"><path d="M-62-20q-10 20 0 40M-78-30q-16 30 0 60M62-20q10 20 0 40M78-30q16 30 0 60" stroke="{GOLD}" stroke-width="5" fill="none" stroke-linecap="round"/></g>' if buzz else "")
    fingers = "".join(f'<rect x="{fx-9}" y="{-70+abs(fx)//3}" width="18" height="{56-abs(fx)//4}" rx="9" fill="{SKIN}"/>' for fx in (-30, -10, 10, 30))
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">{g}<rect x="-40" y="-26" width="80" height="70" rx="26" fill="{SKIN}"/>{fingers}'
            f'<rect x="-66" y="-10" width="18" height="44" rx="9" fill="{SKIN}" transform="rotate(-35 -57 12)"/>{z}</g></g>')

def lettergrid(x, y, d="d1", hard=True):
    pool = "KHZVMX" if hard else "ooooox"
    cells = "".join(f'<text x="{(k%3-1)*56}" y="{(k//3)*52-18}" text-anchor="middle" {M} font-size="34" fill="{CREAM if pool[k]!="X" else GOLD}">{pool[k]}</text>' for k in range(6))
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><rect x="-100" y="-62" width="200" height="124" rx="10" fill="{DARK}" stroke="{MUTED}" stroke-width="5"/>{cells}</g></g>')

add("hook", "Hook",
  kisspair(400, 175, 1.1, TEAL, PINK, 14, "", "d1")
  + bigeye(170, 90, .55, "d2", closed=True)
  + bigeye(630, 90, .55, "d2", closed=True)
  + T(400, 75, 0, "romantis… atau otakmu?", 28, GOLD, N, cls="fadeIn d3"), bg=NIGHT, tr="zoom")

add("eksperimen", "Eksperimen",
  T(400, 60, 0, "16 orang · London", 26, GOLD, N, cls="fadeIn")
  + lettergrid(260, 160, "d1")
  + T(260, 255, 0, "cari X atau N", 20, CREAM, N, cls="fadeIn d1")
  + palm(560, 170, .9, "d2")
  + T(560, 270, 0, "getaran sekilas", 20, CREAM, N, cls="fadeIn d2")
  + card(300, 300, "J. Exp. Psychol. HPP", "Murphy & Dalton, 2016", rot=-2, d="d3"), tr="pan")

add("hasil", "Hasil",
  T(400, 58, 0, "getaran terdeteksi", 24, CREAM, N, cls="fadeIn")
  + lettergrid(230, 140, "", hard=False) 
  + bigpct(230, 270, "89%", "tugas mata mudah", GREEN, "d1", 80)
  + lettergrid(570, 140, "d2", hard=True)
  + bigpct(570, 270, "79%", "tugas mata sulit", BRICK, "d3", 80)
  + arrowh(330, 250, 470, 250, GOLD, "d3"), bg=NIGHT, tr="rise")

add("fokus", "Fokus",
  bigeye(200, 120, .8, "", busy=True)
  + palm(200, 260, .6, "d1", buzz=False)
  + T(200, 345, 0, "kulit kurang peka", 22, MUTED, N, cls="fadeIn d1")
  + arrowh(320, 190, 470, 190, GOLD, "d2")
  + bigeye(590, 110, .8, "d2", closed=True)
  + palm(590, 255, .6, "d3", buzz=True, glow=True)
  + T(590, 345, 0, "fokus ke sentuhan", 22, GOLD, N, cls="fadeIn d3")
  + T(400, 60, 0, "dugaan peneliti", 20, CREAM, N, cls="fadeIn d3"), tr="iris")

add("CTA", "CTA",
  T(400, 62, 0, "studinya tidak meneliti ciuman", 20, MUTED, N, cls="fadeIn")
  + f'<g class="pop d1"><rect x="245" y="88" width="200" height="56" rx="28" fill="{TEAL}"/></g>'
  + T(345, 125, 0, "tutup mata", 22, CREAM, N, cls="fadeIn d1")
  + f'<g class="pop d1"><rect x="470" y="88" width="200" height="56" rx="28" fill="{PINK}"/></g>'
  + T(570, 125, 0, "buka mata", 22, DARK, N, cls="fadeIn d1")
  + f'<rect x="245" y="170" width="430" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 222, 0, "▶ VIDEO LENGKAP", 30, CREAM, cls="zoomIn d2")
  + T(460, 288, 0, "sejarah ciuman", 22, GOLD, N, cls="fadeIn d2")
  + lontar(590, 372, .5, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S)); print(len(S))
