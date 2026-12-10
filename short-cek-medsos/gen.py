import sys, re, html; sys.path.insert(0, '../video09-limerence')
from lim_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: profil + angka besar langsung
add("hook", "Hook",
  profile(250, 190, 1.15, "", rot=-6)
  + counter_badge(355, 70, "27×", "")
  + T(560, 120, 0, "buka profil", 30, CREAM, N, cls="fadeIn")
  + T(560, 160, 0, "dia lagi?", 30, CREAM, N, cls="fadeIn")
  + stamp(560, 260, 300, "LIMERENCE?", BRICK, 34, "d1", rot=-5), bg=NIGHT, tr="zoom")

# 2 Tennov 1979
add("apa", "Tennov",
  T(540, 110, 0, "1979", 64, GOLD, cls="zoomIn")
  + manuscript(230, 190, .8, "d1")
  + T(230, 290, 0, "Dorothy Tennov", 22, CREAM, N, cls="fadeIn d1")
  + T(540, 200, 0, "tergila-gila", 30, PINK, N, cls="fadeIn d2")
  + T(540, 240, 0, "pada SATU orang", 26, CREAM, N, cls="fadeIn d2")
  + photo(690, 300, .55, "d3", rot=6)
  + lontar(90, 372, .5, "lup", "peek", "d3"), year="Love and Limerence", tr="pan")

# 3 mood naik-turun
add("mood", "Mood",
  moodline(400, 200, 560, 80, "", GOLD, 2)
  + face(150, 90, .9, "sad", "d1", SKY) + chat(300, 60, 120, "ok.", "22.14", "d1", size=18)
  + face(620, 90, .9, "happy", "d2", GOLD) + T(620, 160, 0, "♥ 1 like", 22, PINK, N, cls="fadeIn d2")
  + T(400, 330, 0, "suasana hatimu ikut DIA", 26, CREAM, N, cls="fadeIn d3"), bg=NIGHT, tr="travel")

# 4 ketidakpastian
add("ragu", "Ketidakpastian",
  qperson(230, 250, .85, TEAL, "")
  + T(560, 70, 0, "perasaannya", 26, CREAM, N, cls="fadeIn d1")
  + T(560, 108, 0, "TAK TERTEBAK", 34, GOLD, cls="zoomIn d1")
  + T(560, 175, 0, "= paling dipikirkan", 26, PINK, N, cls="fadeIn d2")
  + card(450, 230, "Psychological Science", "Whitchurch dkk., 2011", rot=-2, d="d3"), tr="rise")

# 5 CTA
add("CTA", "CTA",
  T(400, 60, 0, "kapan jadi obsesi? cara lepas?", 24, GOLD, N, cls="fadeIn")
  + T(400, 150, 0, "LIMERENCE", 64, PINK, cls="zoomIn d1")
  + f'<rect x="150" y="210" width="500" height="64" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(400, 253, 0, "▶ hari ini, 17.00 WIB", 30, CREAM, cls="zoomIn d2")
  + T(400, 320, 0, "video lengkap di Kamasastra", 20, MUTED, N, cls="fadeIn d3")
  + lontar(690, 372, .55, "point", "slideR", "d3", flip=True), tr="iris")

open('scenes-short.html', 'w').write("\n".join(S))
