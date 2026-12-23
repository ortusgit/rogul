import sys; sys.path.insert(0, '../video14-ghosting')
from ghost_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

def stackbar(x, y0, h1, h2, d1, d2):
    # dua klaim ditumpuk; garis 100% di y0-200
    return (f'<rect x="{x}" y="{y0-h1}" width="110" height="{h1}" fill="{TEAL}" class="rise {d1}"/>'
            + T(x+55, y0-h1/2+10, 0, "klaim suami", 20, DARK, N, cls=f"fadeIn {d1}")
            + f'<rect x="{x}" y="{y0-h1-h2}" width="110" height="{h2}" fill="{PINK}" class="rise {d2}"/>'
            + T(x+55, y0-h1-h2/2+10, 0, "klaim istri", 20, DARK, N, cls=f"fadeIn {d2}"))

# 1 hook: dua orang sama-sama merasa paling berkorban
add("hook", "Hook",
  person(200, 250, TEAL, 1.05) + person(600, 250, PINK, 1.05, skirt=True)
  + bubble(235, 60, 260, "Aku terus yang berkorban!", 19, "")
  + bubble(575, 140, 220, "Lho, aku juga!", 20, "d1", tail="r")
  + stamp(400, 330, 300, "DUA-DUANYA?", RED, 36, "d2", rot=-4), bg=NIGHT, tr="zoom")

# 2 riset: 37 pasangan, 20 urusan, dinilai terpisah
add("riset", "Studi 37 pasangan",
  dotgrid(120, 90, 37, 37, cols=8, gap=34, r=11, c_on=GOLD)
  + T(230, 290, 0, "37 pasangan", 26, CREAM, N, cls="fadeIn d1")
  + doc(440, 60, 250, 230, "20 URUSAN", ["masak", "belanja", "cuci piring", "ambil keputusan", "memicu pertengkaran"], "d1", rot=2)
  + card(500, 300, "J. Pers. Soc. Psychol.", "Ross & Sicoly, 1979", rot=-2, d="d3"), year="1979", tr="pan")

# 3 hasil: 27 dari 37, jumlah klaim > 100%
add("hasil", "Lebih dari 100%",
  dotgrid(110, 80, 37, 27, cols=8, gap=28, r=10, c_on=RED)
  + T(208, 260, 0, "27 dari 37", 30, GOLD, N, cls="zoomIn d1")
  + f'<line x1="430" y1="120" x2="715" y2="120" stroke="{CREAM}" stroke-width="4" stroke-dasharray="10 8"/>'
  + T(680, 110, 0, "100%", 20, CREAM, N)
  + stackbar(520, 320, 120, 120, "d1", "d2")
  + T(575, 62, 0, "&gt; 100%!", 34, RED, N, cls="zoomIn d2")
  + pill(400, 335, 400, "termasuk: memicu pertengkaran", BRICK, CREAM, 20, "d3"), bg=NIGHT, tr="rise")

# 4 sebab: usahamu terlihat, usahanya tidak
add("sebab", "Kenapa?",
  f'<circle cx="230" cy="170" r="120" fill="{GOLD}" opacity=".18" class="pop"/>'
  + person(230, 230, TEAL, .9)
  + T(230, 330, 0, "usahamu: terlihat", 22, GOLD, N, cls="fadeIn d1")
  + person(570, 230, PINK, .9, skirt=True, cls="d1") + fog(570, 190, 240, "d2")
  + T(570, 330, 0, "usaha dia: tak terlihat", 22, CREAM, N, cls="fadeIn d2")
  + lontar(400, 372, .4, "lup", "peek", "d3"), tr="iris")

# 5 CTA -> video #5
add("CTA", "CTA",
  f'<rect x="245" y="60" width="430" height="90" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 118, 0, "▶ VIDEO LENGKAP", 32, CREAM, cls="zoomIn d1")
  + T(460, 195, 0, "4 hal yang bikin", 24, GOLD, N, cls="fadeIn d1")
  + T(460, 228, 0, "pasangan bercerai", 24, GOLD, N, cls="fadeIn d2")
  + bubble(200, 270, 210, "kamu ngapain aja?", 18, "")
  + lontar(560, 372, .55, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
