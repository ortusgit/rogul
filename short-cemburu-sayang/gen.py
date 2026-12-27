import sys; sys.path.insert(0, '../video16-phubbing')
from phub_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

def spy(x, y, c=GOLD, s=1, d=""):
    """Orang curiga memegang teropong."""
    return (person(x, y, c, s, cls=d, face=False)
            + f'<g transform="translate({x} {y}) scale({s})"><g class="{d}">'
              f'<path d="M-18-14l12 6M18-14l-12 6" stroke="{DARK}" stroke-width="4" stroke-linecap="round"/>'
              f'<g class="shake"><rect x="-30" y="-8" width="24" height="20" rx="6" fill="{DARK}"/><rect x="6" y="-8" width="24" height="20" rx="6" fill="{DARK}"/>'
              f'<rect x="-8" y="-2" width="16" height="8" fill="{DARK}"/>'
              f'<circle cx="-18" cy="2" r="7" fill="{SKY}" class="glow"/><circle cx="18" cy="2" r="7" fill="{SKY}" class="glow"/></g>'
              f'<path d="M-8 22q8-5 16 0" stroke="{DARK}" stroke-width="3" fill="none"/></g></g>')

def eqsign(x, y, d="d1"):
    return (f'<g transform="translate({x} {y})"><g class="zoomIn {d}"><rect x="-26" y="-16" width="52" height="10" rx="4" fill="{CREAM}"/>'
            f'<rect x="-26" y="6" width="52" height="10" rx="4" fill="{CREAM}"/></g></g>')

def jealous(x, y, s=1, d=""):
    """Wajah cemburu hijau: tokoh marah + aura hijau."""
    return (f'<g transform="translate({x} {y})"><circle r="70" fill="{GREEN}" opacity=".22" class="beat {d}"/></g>'
            + angry(x, y, GREEN, s, d))

add("hook", "Hook",
  T(400, 70, 0, "CEMBURU", 58, GREEN, cls="zoomIn")
  + jealous(190, 170, .95, "d1")
  + eqsign(400, 200, "d1")
  + heart(600, 195, 1.6, BRICK, "beat d2")
  + T(600, 205, 0, "?", 60, CREAM, cls="zoomIn d3")
  + T(400, 330, 0, "tanda sayang… atau bukan?", 26, GOLD, N, cls="fadeIn d3"), bg=NIGHT, tr="zoom")

add("studi", "Studi",
  T(400, 58, 0, "3 studi · orang menilai…", 24, GOLD, N, cls="fadeIn")
  + angry(220, 150, TEAL, .8, "d1")
  + T(220, 290, 0, "kasar karena cemburu", 19, BRICK, N, cls="fadeIn d1")
  + person(560, 150, TEAL, .8, cls="d1")
  + T(560, 290, 0, "tidak kasar", 19, CREAM, N, cls="fadeIn d1")
  + gauge(220, 330, "“cintanya”", .78, PINK, "d2", w=200)
  + gauge(560, 330, "“cintanya”", .78, PINK, "d2", w=200)
  + T(390, 150, 0, "=", 70, GOLD, cls="zoomIn d3")
  + card(285, 200, "PSPB 29(4)", "Puente & Cohen, 2003", rot=2, d="d3"), tr="pan")

add("maklum", "Maklum",
  f'<rect x="90" y="80" width="280" height="210" rx="16" fill="{BG2}" class="pop"/>'
  + T(230, 120, 0, "alasan lain", 24, CREAM, N, cls="fadeIn")
  + bigx(230, 210, 55, "d1", RED)
  + T(230, 320, 0, "DIKECAM", 30, RED, cls="zoomIn d1")
  + f'<rect x="430" y="80" width="280" height="210" rx="16" fill="{BG2}" class="pop d2"/>'
  + T(570, 120, 0, "karena cemburu", 24, GREEN, N, cls="fadeIn d2")
  + f'<g class="fadeIn d3" opacity=".35">{bigx(570, 210, 55, "", RED)}</g>'
  + heart(570, 215, .8, PINK, "beat d3")
  + T(570, 320, 0, "“dimaklumi”", 30, GOLD, cls="zoomIn d4"), bg=NIGHT, tr="rise")

add("bedakan", "Bedakan",
  T(230, 60, 0, "kesal sesaat", 26, CREAM, N, cls="fadeIn")
  + T(230, 90, 0, "(ada ancaman nyata)", 18, MUTED, N, cls="fadeIn")
  + person(230, 175, PINK, .75, skirt=True)
  + check(310, 120, 30, "d1", GREEN)
  + T(230, 305, 0, "wajar", 28, GREEN, cls="zoomIn d1")
  + T(570, 60, 0, "curiga terus", 26, CREAM, N, cls="fadeIn d2")
  + T(570, 90, 0, "+ memata-matai", 18, MUTED, N, cls="fadeIn d2")
  + spy(570, 175, GOLD, .75, "d2")
  + bigx(660, 130, 30, "d3", RED)
  + T(570, 305, 0, "merusak", 28, RED, cls="zoomIn d3")
  + card(295, 225, "West. J. Commun.", "Elphinston dkk., 2013", rot=-2, d="d4"), tr="iris")

add("CTA", "CTA",
  bubble(400, 70, 470, "sayang = percaya, bukan mengawasi", 21, "")
  + T(400, 140, 0, "tadi kamu jawab apa?", 22, GOLD, N, cls="fadeIn d1")
  + f'<rect x="245" y="170" width="430" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 222, 0, "▶ VIDEO LENGKAP", 30, CREAM, cls="zoomIn d1")
  + T(460, 288, 0, "maraton cinta & cemburu", 22, GOLD, N, cls="fadeIn d2")
  + lontar(590, 372, .5, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S)); print(len(S))
