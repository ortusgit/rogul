import sys; sys.path.insert(0, '../video16-phubbing')
from phub_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

add("hook", "Hook",
  phubber(280, 150, TEAL, 1.05, notif=True) + ignored(520, 150, PINK, 1.05, "", bubble_txt="halo?")
  + stamp(400, 330, 320, "PHUBBING", BRICK, 40, "d2", rot=-4), bg=NIGHT, tr="zoom")

add("baylor", "Baylor",
  bigpct(400, 170, "46%", "merasa diabaikan pasangan demi ponsel", GOLD, "", 120)
  + phubber(170, 250, TEAL, .55, "d1") + ignored(630, 250, PINK, .55, "d2", bubble_txt="…")
  + card(290, 300, "Comput. Hum. Behav.", "Roberts & David, 2016", rot=-2, d="d3"), tr="pan")

add("konflik", "Konflik",
  "".join(person(240 + i*80, 105, BRICK if i == 0 else "#5a423b", .5, cls=("d1" if i == 0 else "")) for i in range(5))
  + T(400, 250, 0, "> 1 dari 5", 64, BRICK, cls="zoomIn d1")
  + T(400, 292, 0, "bilang memicu pertengkaran", 24, CREAM, N, cls="fadeIn d2")
  + angry(130, 230, GOLD, .55, "d2") + angry(670, 230, PINK, .55, "d2", skirt=True), bg=NIGHT, tr="rise")

add("meta", "Meta-analisis",
  T(400, 80, 0, "52 studi · ±19.700 orang", 28, GOLD, N, cls="fadeIn")
  + gauge(400, 150, "seberapa sering di-phubbing", .85, BRICK, "d1", w=300)
  + gauge(400, 230, "kepuasan hubungan", .3, TEAL, "d2", w=300)
  + T(400, 290, 0, "korelasi, bukan sebab-akibat", 18, MUTED, N, cls="fadeIn d3")
  + card(140, 300, "Front. Psychol.", "Ni dkk., 2025", rot=2, d="d3"), tr="iris")

add("CTA", "CTA",
  bubble(400, 100, 420, "kenapa ponsel bikin jarak?", 21, "")
  + f'<rect x="245" y="160" width="430" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 212, 0, "▶ VIDEO 17.00", 32, CREAM, cls="zoomIn d1")
  + T(460, 280, 0, "phubbing & hubunganmu", 22, GOLD, N, cls="fadeIn d2")
  + lontar(590, 372, .5, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S)); print(len(S))
