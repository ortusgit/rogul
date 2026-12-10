import sys; sys.path.insert(0, '../video09-limerence')
from lim_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

def eye(x, y, s=1, d="d1", iris=TEAL):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<path d="M-150 0Q0-110 150 0Q0 110-150 0z" fill="{CREAM}" stroke="{DARK}" stroke-width="6"/>'
            f'<g class="bob"><circle r="52" fill="{iris}"/><circle r="26" fill="{DARK}"/><circle cx="-14" cy="-16" r="10" fill="{CREAM}"/></g></g></g>')

def gaze(x, y, n, spread, d="d2", c=GOLD):
    import random; r = random.Random(n + x)
    return "".join(f'<circle cx="{x + r.uniform(-spread, spread):.0f}" cy="{y + r.uniform(-spread*.7, spread*.7):.0f}" r="{r.uniform(6, 12):.0f}" fill="{c}" opacity=".75" class="glow fadeIn {d}"/>' for _ in range(n))

def tracker(x, y, s=1, d="d1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<rect x="-110" y="-80" width="220" height="140" rx="10" fill="{DARK}" stroke="{SKY}" stroke-width="5"/>'
            f'<rect x="-96" y="-66" width="192" height="112" fill="{SKY}"/>' + person(0, -30, PINK, .5, "", skirt=True)
            + f'<rect x="-60" y="62" width="120" height="14" rx="6" fill="{MUTED}"/><circle cy="70" r="5" fill="{BRICK}" class="glow"/></g></g>')

# 1 hook: mata raksasa + dua pilihan
add("hook", "Hook",
  eye(400, 175, 1.25, "")
  + pill(220, 320, 200, "CINTA?", PINK, DARK, 32, "") + pill(580, 320, 200, "NAFSU?", BRICK, CREAM, 32, "")
  + T(400, 335, 0, "vs", 28, GOLD, cls="zoomIn d1"), bg=NIGHT, tr="zoom")

# 2 lab Jenewa
add("lab", "Jenewa 2014",
  tracker(250, 190, 1.2, "")
  + f'<path d="M250 290L330 360" stroke="{BRICK}" stroke-width="3" stroke-dasharray="6 6" class="fadeIn d2"/>'
  + T(580, 100, 0, "Jenewa", 40, GOLD, cls="zoomIn d1")
  + T(580, 150, 0, "pelacak mata", 28, CREAM, N, cls="fadeIn d1")
  + T(580, 200, 0, "foto orang asing", 24, MUTED, N, cls="fadeIn d2")
  + card(470, 240, "Psychological Science", "Bolmont dkk., 2014", rot=-2, d="d3"), year="Psychological Science, 2014", tr="pan")

# 3 hasil: wajah vs tubuh
add("tatap", "Wajah vs tubuh",
  person(220, 150, TEAL, 1.2, "bob") + gaze(220, 150, 14, 26, "d1", GOLD)
  + person(580, 150, BRICK, 1.2, "bob") + gaze(580, 260, 14, 40, "d2", GOLD)
  + pill(220, 60, 200, "CINTA → wajah", PINK, DARK, 22, "d1") + pill(580, 60, 200, "NAFSU → tubuh", BRICK, CREAM, 22, "d2")
  + pill(400, 330, 190, "½ detik", PINK, DARK, 28, "d3"), bg=NIGHT, tr="travel")

# 4 otak: insula belakang -> depan
add("otak", "Insula",
  brain(400, 205, 1.3, "", glow=((-70, 20, BRICK), (50, 0, PINK)))
  + pill(225, 340, 220, "nafsu: belakang", BRICK, CREAM, 22, "d1") + pill(575, 340, 220, "cinta: depan", PINK, DARK, 22, "d2")
  + f'<path d="M310 95Q400 55 490 95" stroke="{GOLD}" stroke-width="6" fill="none" class="fadeIn d2"/><path d="M490 95l-20-4l8 18z" fill="{GOLD}" class="fadeIn d2"/>'
  + T(400, 45, 0, "cinta tumbuh dari nafsu", 24, GOLD, N, cls="fadeIn d3"), tr="rise")

# 5 CTA
add("CTA", "CTA",
  T(400, 60, 0, "matamu biasanya ke mana?", 28, GOLD, N, cls="fadeIn")
  + pill(260, 140, 200, "WAJAH", PINK, DARK, 30, "d1") + pill(540, 140, 200, "TUBUH", BRICK, CREAM, 30, "d1")
  + f'<rect x="150" y="210" width="500" height="64" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(400, 253, 0, "▶ video: kimia jatuh cinta", 26, CREAM, cls="zoomIn d2")
  + T(400, 320, 0, "tulis di komentar ↓", 22, MUTED, N, cls="fadeIn d3")
  + lontar(690, 372, .55, "point", "slideR", "d3", flip=True), tr="iris")

open('scenes-short.html', 'w').write("\n".join(S))
