import sys, re, html; sys.path.insert(0, '../video08-kimia-cinta')
from cinta_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

def awake(x, y, s=1, d="d1", c=TEAL):
    """Orang berbaring di kasur, mata melotot terbuka."""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<rect x="-150" y="10" width="300" height="30" rx="8" fill="#7a5638"/>'
            f'<rect x="-140" y="-14" width="280" height="28" rx="12" fill="{CREAM}"/>'
            f'<rect x="-150" y="-50" width="20" height="90" rx="6" fill="#7a5638"/><rect x="130" y="-30" width="20" height="70" rx="6" fill="#7a5638"/>'
            f'<rect x="-128" y="-30" width="60" height="22" rx="10" fill="#f3e6d0"/>'
            f'<circle cx="-96" cy="-38" r="24" fill="{CREAM}"/>'
            f'<circle cx="-104" cy="-42" r="6" fill="#fff" stroke="{DARK}" stroke-width="2"/><circle cx="-88" cy="-42" r="6" fill="#fff" stroke="{DARK}" stroke-width="2"/>'
            f'<circle cx="-104" cy="-42" r="2.5" fill="{DARK}"/><circle cx="-88" cy="-42" r="2.5" fill="{DARK}"/>'
            f'<path d="M-104-28h14" stroke="{DARK}" stroke-width="3" stroke-linecap="round"/>'
            f'<rect x="-70" y="-34" width="200" height="30" rx="14" fill="{c}"/></g></g>')

def digi(x, y, txt="02.00", d="d1"):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><rect x="-80" y="-34" width="160" height="68" rx="12" fill="{DARK}" stroke="{MUTED}" stroke-width="4"/>'
            f'<text y="18" text-anchor="middle" {M} font-size="44" fill="{BRICK}" class="glow">{txt}</text></g></g>')

def thought(x, y, d="d2"):
    return (f'<g class="fadeIn {d}"><circle cx="{x-60}" cy="{y+50}" r="7" fill="{CREAM}"/><circle cx="{x-40}" cy="{y+30}" r="11" fill="{CREAM}"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="62" ry="40" fill="{CREAM}"/></g>' + photo(x, y + 2, .5, d, rot=0))

# 1 hook
add("hook", "Hook",
  moon(160, 75, 1.2, "")
  + digi(560, 70, "02.00", "")
  + awake(330, 280, 1.0, "")
  + thought(450, 160, "d1")
  + phone(640, 250, .8, "d2", rot=12, txt="♥ dia")
  + T(400, 360, 0, "masih kepikiran dia?", 24, CREAM, N, cls="fadeIn d2"), bg=NIGHT, tr="zoom")

# 2 insomnia +41%
add("insom", "Insomnia",
  T(400, 50, 0, "7.072 remaja di Tiongkok", 26, CREAM, N, cls="fadeIn")
  + T(400, 150, 0, "+41%", 90, GOLD, cls="zoomIn d1")
  + T(400, 200, 0, "peluang gejala insomnia", 24, CREAM, N, cls="fadeIn d2")
  + T(400, 235, 0, "saat baru mulai pacaran", 20, MUTED, N, cls="fadeIn d2")
  + heart(170, 150, .9, BRICK, "pop d2") + digi(610, 300, "03.14", "d2")
  + card(200, 290, "Behavioral Sleep Medicine", "Liu dkk., 2023", rot=-2, d="d3"), bg=NIGHT, tr="pan")

# 3 kimia: dopamin + norepinefrin = siaga
add("kimia", "Kimia otak",
  brain(285, 190, 1.0, "", glow=((-50, -20, GOLD), (30, 10, PINK)))
  + molecule(520, 110, "dopamin", GOLD, "d1", 1.1)
  + molecule(520, 230, "norepinefrin", PINK, "d2", 1.1)
  + pill(400, 335, 260, "otak tetap SIAGA ⚡", BRICK, CREAM, 24, "d3")
  + T(660, 170, 0, "diduga", 18, MUTED, N, cls="fadeIn d3")
  + lontar(700, 372, .5, "lup", "peek", "d3", flip=True), bg=NIGHT, tr="travel")

# 4 Swiss: tidur lebih singkat tapi lebih nyenyak
add("swiss", "Studi Swiss",
  T(400, 50, 0, "remaja kasmaran (Swiss)", 26, CREAM, N, cls="fadeIn")
  + gauge(250, 140, "lama tidur ↓", .45, MUTED, "d1", 240)
  + gauge(550, 140, "rasa nyenyak ↑", .85, LEAF, "d2", 240)
  + f'<g class="pop d3"><circle cx="400" cy="235" r="34" fill="{GOLD}"/>'
  + "".join(f'<line x1="400" y1="235" x2="{400+56*__import__("math").cos(a*0.785)}" y2="{235+56*__import__("math").sin(a*0.785)}" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/>' for a in range(8))
  + f'<circle cx="400" cy="235" r="34" fill="{GOLD}"/></g>'
  + T(400, 300, 0, "segar di siang hari", 22, CREAM, N, cls="fadeIn d3")
  + card(295, 322, "J. Adolescent Health", "Brand dkk., 2007", rot=2, d="d4"), tr="rise")

# 5 CTA limerence besok
add("CTA", "CTA",
  T(400, 60, 0, "kepikiran terus = obsesi?", 26, GOLD, N, cls="fadeIn")
  + T(400, 150, 0, "LIMERENCE", 64, PINK, cls="zoomIn d1")
  + f'<rect x="170" y="210" width="460" height="64" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(400, 253, 0, "▶ besok, 17.00 WIB", 30, CREAM, cls="zoomIn d2")
  + T(400, 320, 0, "video lengkap di Kamasastra", 20, MUTED, N, cls="fadeIn d3")
  + lontar(690, 372, .55, "point", "slideR", "d3", flip=True), tr="iris")

open('scenes-short.html', 'w').write("\n".join(S))
for m in re.findall(r'data-text="([^"]*)"', "\n".join(S)): print(len(html.unescape(m)))
