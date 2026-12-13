import sys; sys.path.insert(0, '../video10-patah-hati')
from ph_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: profil mantan dilihat 43x + cap MOVE ON TERTUNDA
add("hook", "Hook",
  profile(240, 190, 1.15, "", rot=-6, name="mantan")
  + counter_badge(345, 70, "43×", "")
  + broken_heart(580, 130, 1.0, "", RED, 12)
  + stamp(560, 290, 320, "MOVE ON TERTUNDA", RED, 28, "d1", rot=-5), bg=NIGHT, tr="zoom")

# 2 survei 2012: 464 orang; panah naik rindu & sedih, turun tumbuh
add("survei", "Survei 2012",
  T(400, 100, 0, "464 orang", 40, GOLD, cls="zoomIn")
  + T(400, 145, 0, "makin sering intip Facebook mantan…", 22, CREAM, N, cls="fadeIn d1")
  + pill(205, 215, 180, "rindu ▲", PINK, DARK, 26, "d1")
  + pill(400, 215, 180, "sedih ▲", SKY, DARK, 26, "d2")
  + pill(595, 215, 180, "tumbuh ▼", RED, CREAM, 26, "d3")
  + card(295, 275, "Cyberpsych., Behav. & Soc. Netw.", "Marshall, 2012", rot=-2, d="d3"), year="Marshall 2012", tr="pan")

# 3 otak: area hadiah menyala saat lihat foto mantan
add("otak", "Otak",
  brain(260, 190, 1.25, "", glow=((-20, 20, GOLD), (40, -10, RED)))
  + photo(600, 150, .7, "d1", rot=6, lab="mantan")
  + T(600, 270, 0, "foto mantan", 22, CREAM, N, cls="fadeIn d1")
  + stamp(400, 345, 420, "AREA HADIAH & KECANDUAN", BRICK, 24, "d2", rot=-3)
  + lontar(90, 372, .5, "lup", "peek", "d3"), year="Fisher dkk. 2010", bg=NIGHT, tr="rise")

# 4 bisukan: korelasi, tombol bisukan
add("bisukan", "Bisukan",
  T(400, 70, 0, "korelasi ≠ sebab-akibat", 24, MUTED, N, cls="fadeIn")
  + profile(230, 210, .85, "d1", rot=-4, name="mantan")
  + blockbtn(560, 170, "BISUKAN", "d2", TEAL)
  + T(560, 250, 0, "kalau tiap cek", 24, CREAM, N, cls="fadeIn d3")
  + T(560, 285, 0, "makin sakit", 30, GOLD, cls="fadeIn d3"), tr="iris")

# 5 CTA
add("CTA", "CTA",
  f'<rect x="150" y="60" width="500" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(400, 110, 0, "▶ kenapa patah hati sakit di dada?", 23, CREAM, cls="zoomIn")
  + chest_person(300, 290, .8, TEAL, "d1")
  + lontar(560, 372, .6, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
