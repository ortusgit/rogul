import sys; sys.path.insert(0, '../video18-gairah')
from gairah_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: dia mendekat membawa hati, kamu kabur
add("hook", "Hook", STYLE
  + tperson(230, 150, PINK, .95, "", hair=GOLD, skirt=True)
  + heart(300, 175, .9, RED)
  + runner(560, 160, TEAL, 1.0, "d1")
  + f'<g class="fadeIn d1" stroke="{CREAM}" stroke-width="5" stroke-linecap="round"><line x1="470" y1="150" x2="510" y2="150"/><line x1="460" y1="175" x2="505" y2="175"/><line x1="475" y1="200" x2="510" y2="200"/></g>'
  + T(400, 75, 0, "KABUR?!", 66, GOLD, cls="zoomIn d1")
  + spark(140, 90, "d2", PINK) + spark(680, 80, "d2")
  + T(400, 350, 0, "saat dia mulai dekat", 26, CREAM, N, cls="fadeIn d2"), bg=NIGHT, tr="zoom")

# 2 angka: 1 dari 4
add("angka", "Angka", STYLE
  + bigpct(230, 175, "1 dari 4", "orang", GOLD, "", 84)
  + tperson(420, 170, MUTED, .55, "d1", hair=DARK)
  + tperson(480, 170, MUTED, .55, "d1", hair=GOLD, skirt=True)
  + tperson(540, 170, MUTED, .55, "d1", hair=DARK)
  + tperson(650, 185, TEAL, .55, "d2", hair=DARK)
  + T(600, 140, 0, "⟶", 34, GOLD, cls="fadeIn d2")
  + T(530, 290, 0, "25% tak nyaman terlalu dekat", 22, CREAM, N, cls="fadeIn d2")
  + T(400, 60, 0, "KELEKATAN MENGHINDAR", 30, GOLD, cls="fadeIn d3")
  + card(140, 300, "JPSP 52(3)", "Hazan & Shaver, 1987 · 620 orang", rot=-2, d="d3"), bg=NIGHT, tr="pan")

# 3 tubuh: luar cuek, dalam tegang
add("tubuh", "Tubuh", STYLE
  + face_outline(250, 180, 1.1, "", SKIN, DARK, "")
  + T(250, 80, 0, "LUAR: cuek", 28, CREAM, N, cls="fadeIn")
  + heart(560, 170, 1.6, RED, "beat")
  + T(560, 80, 0, "DALAM: tegang", 28, RED, N, cls="fadeIn d1")
  + T(560, 270, 0, "♥ ♥ ♥ detak naik", 22, GOLD, N, cls="fadeIn d2")
  + card(300, 300, "JPSP 73(5)", "Fraley & Shaver, 1997", rot=2, d="d3"), tr="rise")

# 4 kunci: bisa berubah + kalimat
add("kunci", "Kunci", STYLE
  + f'<rect x="110" y="90" width="420" height="110" rx="22" fill="{BG2}" stroke="{GREEN}" stroke-width="4" class="pop"/>'
  + T(320, 138, 0, "“aku butuh waktu", 30, CREAM, cls="fadeIn")
  + T(320, 178, 0, "sebentar”", 30, CREAM, cls="fadeIn")
  + check(580, 140, 36, "d1")
  + T(320, 260, 0, "bukan “aku mau pergi”", 26, MUTED, N, cls="fadeIn d2")
  + bigx(320, 252, 40, "d3")
  + T(400, 50, 0, "gaya kelekatan BISA berubah", 24, GOLD, N, cls="fadeIn d2")
  + lontar(640, 372, .45, "point", "peek", "d2", flip=True), tr="iris")

# 5 CTA
add("CTA", "CTA",
  loop(330, 120, 55, "", GOLD, "") + T(330, 200, 0, "pola yang sama?", 22, CREAM, N, cls="fadeIn")
  + magnet(560, 115, .9, "d1") + T(560, 200, 0, "tipe yang sama?", 22, CREAM, N, cls="fadeIn d1")
  + f'<rect x="245" y="220" width="430" height="70" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 266, 0, "▶ VIDEO LENGKAP", 30, CREAM, cls="zoomIn d1")
  + T(460, 325, 0, "link di atas", 22, GOLD, N, cls="fadeIn d2")
  + lontar(590, 372, .5, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S)); print(len(S))
