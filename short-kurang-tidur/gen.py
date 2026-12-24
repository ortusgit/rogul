import sys; sys.path.insert(0, '../video15-capek')
from capek_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: jam 03.00 + capek + pasangan kesal
add("hook", "Hook",
  digi(400, 135, "03.17", "")
  + tired(210, 225, TEAL, .9)
  + angry(590, 225, PINK, .9, skirt=True)
  + T(400, 265, 0, "⚡", 60, GOLD, cls="blink d1")
  + stamp(400, 312, 360, "BUKAN KEBETULAN", BRICK, 32, "d2", rot=-4), bg=NIGHT, tr="zoom")

# 2 diary 78 orang, 2 minggu
add("diary", "Catatan 2 minggu",
  calendar(170, 170, n="14", lab="hari", d="")
  + T(170, 262, 0, "78 orang", 26, CREAM, N, cls="fadeIn d1")
  + moon(380, 150, .9, "d1") + zzz(360, 225, .7, "d1")
  + pill(580, 150, 260, "tidur buruk", MUTED, CREAM, 24, "d2")
  + arrow(580, 180, 580, 225, GOLD, "d2")
  + pill(580, 260, 260, "lebih sering ribut", BRICK, CREAM, 22, "d3")
  + card(95, 300, "Soc. Psychol. Pers. Sci.", "Gordon & Chen, 2014", rot=-2, d="d3"), tr="pan")

# 3 lab 71 pasangan
add("lab", "Di lab",
  T(400, 130, 0, "71 pasangan · bahas konflik", 24, GOLD, N, cls="fadeIn")
  + tired(230, 215, TEAL, .8) + tired(370, 215, PINK, .8, skirt=True)
  + face(560, 190, .7, "sad", "d1")
  + T(580, 260, 0, "lebih negatif", 22, CREAM, N, cls="fadeIn d1")
  + T(560, 305, 0, "jalan keluar", 22, CREAM, N, cls="fadeIn d2") + bigx(670, 298, 16, "d2")
  + lontar(110, 372, .45, "lup", "peek", "d3"), tr="rise")

# 4 cukup satu yang kurang tidur
add("dua", "Satu cukup",
  bed(230, 260, .75, "") + tired(200, 150, TEAL, .8) + zzz(250, 120, .6, "d1")
  + qperson(470, 265, .75, PINK, "d1", "?") + qperson(630, 265, .75, TEAL, "d2", "?")
  + T(550, 130, 0, "dua-duanya salah baca", 24, GOLD, N, cls="zoomIn d2")
  + T(230, 340, 0, "cuma 1 kurang tidur", 20, MUTED, N, cls="fadeIn d1"), bg=NIGHT, tr="iris")

# 5 CTA -> video #15
add("CTA", "CTA",
  f'<rect x="245" y="115" width="430" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 168, 0, "▶ 17.00 WIB", 34, CREAM, cls="zoomIn d1")
  + T(460, 235, 0, "kenapa capek bikin", 24, GOLD, N, cls="fadeIn d1")
  + T(460, 265, 0, "kamu menjauh?", 24, GOLD, N, cls="fadeIn d2")
  + battery(330, 320, .15, .5, "d1")
  + lontar(560, 372, .55, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
