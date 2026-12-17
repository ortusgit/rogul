import sys; sys.path.insert(0, '../video12-tertarik')
from tarik_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: chat vs telepon, cap SALAH TEBAK?
add("hook", "Hook",
  phone(220, 170, 1.4, "", -8, "dia: oke 👍")
  + chat(230, 40, 190, "ketik… hapus…", "23.14", "d1", True)
  + T(400, 175, 0, "vs", 40, GOLD, cls="zoomIn")
  + handset(560, 170, 1.3, "")
  + stamp(400, 335, 400, "SALAH TEBAK?", BRICK, 40, "d1", rot=-4), bg=NIGHT, tr="zoom")

# 2 Seltzer 2012: anak stres, dihibur 3 cara
add("stres", "Seltzer 2012",
  girl(400, 120, 1.0, "") + T(400, 40, 0, "dibuat stres", 22, GOLD, N, cls="fadeIn")
  + mom(170, 250, .55, "d1") + T(170, 350, 0, "langsung", 20, CREAM, N, cls="fadeIn d1")
  + handset(400, 280, .7, "d2") + T(400, 350, 0, "telepon", 20, CREAM, N, cls="fadeIn d2")
  + bubble(630, 270, 140, "chat…", 22, "d3") + T(630, 350, 0, "chat", 20, CREAM, N, cls="fadeIn d3")
  + card(470, 40, "Evol. Hum. Behav.", "Seltzer dkk., 2012", rot=2, d="d2"), year="68 anak · 2012", tr="pan")

# 3 hasil: telepon menurunkan kortisol, chat tidak
add("hasil", "Hasil",
  handset(200, 120, .8, "") + thermo(200, 270, .55, "d1", .25) + T(200, 355, 0, "stres ↓", 26, GREEN, cls="zoomIn d2")
  + bubble(600, 110, 150, "chat…", 22, "d1") + thermo(600, 270, .55, "d2", .9) + T(600, 355, 0, "tetap tinggi", 24, RED, cls="zoomIn d3")
  + soundwave(400, 130, 120, 50, "d1") + T(400, 210, 0, "suara ibu", 20, GOLD, N, cls="fadeIn d1")
  + lontar(400, 372, .5, "lup", "peek", "d3"), bg=NIGHT, tr="iris")

# 4 Kumar & Epley: orang dewasa, telepon lebih dekat, tak secanggung dugaan
add("dewasa", "Kumar & Epley",
  person(150, 150, TEAL, .8) + person(650, 150, PINK, .8, skirt=True)
  + handset(290, 140, .6, "d1", ring=False) + soundwave(400, 140, 160, 50, "d1") + handset(510, 140, .6, "d1", GOLD, ring=False)
  + heart(400, 80, .9, PINK, "beat")
  + gauge(270, 290, "kedekatan", .85, GREEN, "d2") + gauge(530, 290, "canggung", .2, MUTED, "d2")
  + card(295, 315, "J. Exp. Psychol.: General", "Kumar & Epley, 2020", rot=-2, d="d3"), year="orang dewasa", tr="rise")

# 5 CTA
add("CTA", "CTA",
  handset(160, 150, 1.0, "") + T(160, 270, 0, "malam ini ☎", 24, GOLD, N, cls="fadeIn d1")
  + f'<rect x="245" y="70" width="430" height="90" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 128, 0, "▶ VIDEO 17.00 WIB", 32, CREAM, cls="zoomIn d1")
  + T(460, 205, 0, "Kenapa kamu tertarik pada dia?", 22, GOLD, N, cls="fadeIn d2")
  + T(460, 240, 0, "wajah · suara · bau", 22, MUTED, N, cls="fadeIn d2")
  + lontar(600, 372, .55, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
