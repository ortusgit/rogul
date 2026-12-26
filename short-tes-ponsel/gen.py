import sys; sys.path.insert(0, '../video16-phubbing')
from phub_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

add("hook", "Hook",
  phubber(250, 140, TEAL, 1.0, notif=True)
  + T(530, 190, 0, "?×", 130, GOLD, cls="zoomIn")
  + T(530, 245, 0, "kamu cek ponsel", 24, CREAM, N, cls="fadeIn d1")
  + stamp(400, 330, 300, "TES DIRIMU", BRICK, 36, "d2", rot=-4), bg=NIGHT, tr="zoom")

add("amati", "Diamati",
  T(400, 70, 0, "100 obrolan · 10 menit", 28, GOLD, N, cls="fadeIn")
  + "".join(f'<circle cx="{150 + (i % 20) * 26}" cy="{120 + (i // 20) * 26}" r="9" fill="{BRICK if i < 62 else "#5a423b"}" class="pop {"d1" if i < 62 else ""}"/>' for i in range(100))
  + T(400, 290, 0, "62 diselingi ponsel", 40, BRICK, cls="zoomIn d2")
  + card(150, 310, "Comput. Hum. Behav.", "Vanden Abeele dkk., 2019", rot=-2, d="d3"), tr="pan")

add("lupa", "Lupa",
  bigpct(250, 170, "3×+", "per obrolan", GOLD, "", 100)
  + qperson(560, 135, .65, TEAL, "d1", "?")
  + T(560, 300, 0, "ingat pakai ponsel?", 22, CREAM, N, cls="fadeIn d2")
  + T(560, 332, 0, "sedikit yang tepat", 22, BRICK, N, cls="fadeIn d3"), bg=NIGHT, tr="rise")

add("akrab", "Akrab",
  phubber(170, 140, PINK, .7, "", skirt=True) + T(170, 280, 0, "ponsel DIA", 22, CREAM, N, cls="fadeIn")
  + gauge(470, 140, "rasa akrab", .3, BRICK, "d1", w=260)
  + gauge(470, 230, "ponsel sendiri: terasa?", .1, MUTED, "d2", w=260)
  + T(470, 300, 0, "kita jarang sadar", 24, GOLD, N, cls="fadeIn d3"), tr="iris")

add("CTA", "CTA",
  bubble(400, 100, 420, "jawabanmu terlalu kecil?", 21, "")
  + f'<rect x="245" y="160" width="430" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 212, 0, "▶ VIDEO LENGKAP", 30, CREAM, cls="zoomIn d1")
  + T(460, 280, 0, "phubbing & hubunganmu", 22, GOLD, N, cls="fadeIn d2")
  + lontar(590, 372, .5, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S)); print(len(S))
