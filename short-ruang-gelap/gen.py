import sys; sys.path.insert(0, '../video12-tertarik')
from tarik_kit import *
sys.path.insert(0, '../video13-keperawanan'); from perawan_kit import couple, bigx, check
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))
INK = "#120c10"

def eyes(x, y, d="d1", s=1):
    """Sepasang mata menyala di kegelapan."""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="fadeIn {d}"><g class="blink">'
            f'<ellipse cx="-12" rx="8" ry="11" fill="{CREAM}"/><ellipse cx="12" rx="8" ry="11" fill="{CREAM}"/>'
            f'<circle cx="-10" cy="2" r="4" fill="{DARK}"/><circle cx="14" cy="2" r="4" fill="{DARK}"/></g></g></g>')

def room(x, y, w, h, dark, d=""):
    fill = INK if dark else "#5a4436"
    return f'<rect class="fadeIn {d}" x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{GOLD}" stroke-width="4"/>'

def bulb(x, y, s=1, d="d1", on=True):
    g = f'<circle r="34" fill="{GOLD}" opacity=".35" class="glow"/>' if on else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">{g}<line y1="-40" y2="-18" stroke="{MUTED}" stroke-width="3"/>'
            f'<circle r="16" fill="{GOLD if on else MUTED}"/><rect x="-7" y="12" width="14" height="10" fill="{MUTED}"/></g></g>')

# 1 hook: ruang gelap gulita, hanya mata menyala + hati
add("hook", "Hook",
  room(120, 30, 560, 280, True)
  + eyes(230, 120, "") + eyes(380, 200, "d1") + eyes(520, 110, "d1") + eyes(600, 230, "d2")
  + heart(400, 110, .8, PINK, "beat")
  + stamp(400, 345, 420, "TANPA MELIHAT?", BRICK, 38, "d2", rot=-4), bg=NIGHT, tr="zoom")

# 2 Gergen 1973: 8 orang asing, 60 menit, ruang gelap
ppl = "".join(f'<g class="fadeIn d1">{eyes(390 + (i % 4) * 70, 130 + (i // 4) * 110, "", .9)}</g>' for i in range(8))
add("gelap", "Gergen 1973",
  T(220, 120, 0, "1973", 70, GOLD, cls="zoomIn")
  + T(220, 175, 0, "8 orang asing", 26, CREAM, N, cls="fadeIn d1")
  + T(220, 215, 0, "⏱ 60 menit", 26, CREAM, N, cls="fadeIn d2")
  + room(350, 60, 310, 250, True, "") + ppl
  + card(130, 270, "Psychology Today", "Gergen dkk., 1973", rot=-2, d="d3"), tr="pan")

# 3 hasil: terang vs gelap
lit = person(170, 200, TEAL, .55) + person(310, 200, PINK, .55, skirt=True) + bulb(240, 70, .9, "")
dk = (f'<g class="pop d1">{person(500, 200, TEAL, .55)}{person(550, 200, PINK, .55, skirt=True)}</g>'
      + heart(525, 110, .6, PINK, "beat") + bulb(610, 70, .9, "d1", on=False))
add("hasil", "Terang vs gelap",
  room(110, 40, 270, 240, False) + room(420, 40, 270, 240, True, "d1") + lit + dk
  + T(245, 140, 0, "basa-basi…", 22, CREAM, N, cls="fadeIn")
  + gauge(270, 330, "sengaja menyentuh ±90%", .9, PINK, "d2", 260)
  + gauge(560, 330, "berpelukan ±50%", .5, GOLD, "d3", 220), bg=NIGHT, tr="iris")

# 4 kunci: merasa tidak dinilai; mau dikenalkan -> canggung lagi
add("kunci", "Kunci",
  pill(260, 70, 290, "tidak dinilai", GREEN, DARK, 30, "") + check(440, 70, 24, "d1")
  + room(130, 130, 260, 150, True, "") + eyes(210, 200, "") + eyes(310, 200, "")
  + arrowh(410, 200, 470, 200, GOLD, "d1", 6)
  + bubble(580, 90, 210, "nanti dikenalkan, ya", 18, "d1")
  + person(530, 250, TEAL, .55, cls="d2") + person(630, 250, PINK, .55, skirt=True, cls="d2")
  + T(590, 315, 0, "canggung lagi", 22, CREAM, N, cls="fadeIn d2")
  + stamp(330, 345, 330, "EKSPERIMEN KECIL", GOLD, 26, "d3", rot=-3), tr="rise")

# 5 CTA -> video #12 daya tarik
add("CTA", "CTA",
  f'<rect x="245" y="60" width="430" height="90" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 118, 0, "▶ VIDEO LENGKAP", 32, CREAM, cls="zoomIn d1")
  + T(460, 195, 0, "Kenapa kamu tertarik pada dia?", 22, GOLD, N, cls="fadeIn d1")
  + T(460, 228, 0, "Wajah, suara, atau bau", 22, GOLD, N, cls="fadeIn d2")
  + eyes(150, 190, "", 1.4) + heart(150, 260, .6, PINK, "beat")
  + lontar(560, 372, .55, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
