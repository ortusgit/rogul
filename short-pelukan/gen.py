import sys, re, html; sys.path.insert(0, '../video08-kimia-cinta')
from cinta_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

def hug(x, y, s=1, d="d1", c1=TEAL, c2=PINK):
    """Dua orang berpelukan: badan berdempet, lengan melingkar."""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="bob">'
            + person(-26, 0, c1, 1, "", face=True) + person(26, 4, c2, .95, "", skirt=True)
            + f'<path d="M-50 60q50 34 100 0" stroke="{c1}" stroke-width="18" fill="none" stroke-linecap="round"/>'
            + f'<path d="M50 74q-50 30-100 0" stroke="{c2}" stroke-width="16" fill="none" stroke-linecap="round"/>'
            + '</g></g></g>')

def watch(x, y, s=1, d="d1", lab="20 dtk"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><rect x="-12" y="-74" width="24" height="16" rx="4" fill="{MUTED}"/>'
            f'<circle r="58" fill="{CREAM}" stroke="{GOLD}" stroke-width="8"/>'
            f'<path d="M0 0L0-50A50 50 0 0 1 43 25z" fill="{GOLD}" opacity=".5"/>'
            f'<g class="needle" style="transform-origin:0 0"><line y2="-44" stroke="{BRICK}" stroke-width="5" stroke-linecap="round"/></g>'
            f'<circle r="5" fill="{DARK}"/><text y="34" text-anchor="middle" {N} font-size="16" fill="{DARK}">{lab}</text></g></g>')

def gender(x, y, sym, c, d):
    return f'<g class="pop {d}"><circle cx="{x}" cy="{y}" r="44" fill="{c}"/>' + T(x, y + 18, 0, sym, 48, CREAM) + '</g>'

# 1 hook
add("hook", "Hook",
  T(400, 64, 0, "PELUK 20 DETIK", 46, GOLD, cls="zoomIn")
  + hug(250, 150, 1.1, "")
  + heart(250, 118, .6, BRICK, "pop d2")
  + watch(560, 195, 1.25, "d1")
  + T(400, 345, 0, "stres langsung turun?", 28, CREAM, N, cls="fadeIn d2"), bg=NIGHT, tr="zoom")

# 2 UNC: tekanan darah naik lebih sedikit
add("unc", "Riset UNC",
  T(400, 50, 0, "kenaikan tekanan darah saat stres", 24, CREAM, N, cls="fadeIn")
  + f'<line x1="120" y1="300" x2="480" y2="300" stroke="{MUTED}" stroke-width="3"/>'
  + bar(210, 300, 190, 110, BRICK, "tanpa sentuhan", "d1", "↑↑")
  + bar(390, 300, 100, 110, TEAL, "gandeng + peluk", "d2", "↑")
  + hug(610, 150, .7, "d2")
  + pill(610, 255, 200, "20 detik ⏱", GOLD, DARK, 22, "d3")
  + card(505, 310, "Behavioral Medicine", "Grewen dkk., 2003 (UNC)", rot=3, d="d4"), bg=NIGHT, tr="pan")

# 3 kortisol: perempuan ya, laki-laki tidak
add("kortisol", "Kortisol",
  T(400, 52, 0, "kortisol (hormon stres) setelah peluk 20 dtk", 22, CREAM, N, cls="fadeIn")
  + gender(250, 160, "♀", PINK, "d1") + T(250, 250, 0, "turun ✓", 32, LEAF, cls="zoomIn d2")
  + gender(550, 160, "♂", TEAL, "d2") + T(550, 250, 0, "tidak ✗", 32, BRICK, cls="zoomIn d3")
  + f'<line x1="400" y1="110" x2="400" y2="280" stroke="{MUTED}" stroke-width="3" stroke-dasharray="8 8"/>'
  + card(295, 300, "PLoS ONE", "Berretz dkk., 2022 · 76 orang", rot=-2, d="d4"), tr="travel")

# 4 sering > lama
add("sering", "Sering",
  T(400, 70, 0, "130+ STUDI", 50, GOLD, cls="zoomIn")
  + pill(250, 160, 240, "lama ✗", MUTED, DARK, 28, "d1")
  + pill(550, 160, 240, "sering ✓", LEAF, DARK, 28, "d2")
  + "".join(heart(160 + i * 80, 250, .45, BRICK, f"pop d{min(4, 2 + i // 2)}") for i in range(7))
  + T(400, 295, 0, "peluk tiap hari", 20, CREAM, N, cls="fadeIn d3")
  + card(295, 318, "Nature Human Behaviour", "Packheiser dkk., 2024", rot=2, d="d4")
  + lontar(115, 372, .5, "point", "slideL", "d3"), bg=NIGHT, tr="rise")

# 5 CTA
add("CTA", "CTA",
  T(400, 58, 0, "kenapa sentuhan bikin tenang?", 26, GOLD, N, cls="fadeIn")
  + molecule(400, 140, "oksitosin", PINK, "d1", 1.2)
  + f'<rect x="170" y="230" width="460" height="64" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(400, 273, 0, "▶ Kimia Jatuh Cinta", 30, CREAM, cls="zoomIn d2")
  + T(400, 335, 0, "link di deskripsi ↓", 20, MUTED, N, cls="fadeIn d3")
  + lontar(690, 372, .55, "point", "slideR", "d3", flip=True), tr="iris")

open('scenes-short.html', 'w').write("\n".join(S))
for m in re.findall(r'data-text="([^"]*)"', "\n".join(S)): print(len(html.unescape(m)))
