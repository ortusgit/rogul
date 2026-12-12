import sys; sys.path.insert(0, '../video10-patah-hati')
from ph_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: hati retak raksasa + orang pegang dada
add("hook", "Hook",
  broken_heart(420, 160, 2.3, "", RED, 22)
  + chest_person(200, 300, .7, TEAL, "")
  + stamp(480, 330, 260, "BUKAN LEBAY", BRICK, 30, "d1", rot=-5), bg=NIGHT, tr="zoom")

# 2 scan: 40 orang, foto mantan
add("scan", "Michigan 2011",
  mri(260, 200, .85, "")
  + photo(540, 170, .85, "d1", rot=6, lab="mantan")
  + T(400, 300, 0, "40 orang baru diputus", 26, CREAM, N, cls="fadeIn d2")
  + card(295, 318, "PNAS", "Kross dkk., 2011", rot=-2, d="d3"), year="Univ. Michigan", bg=NIGHT, tr="pan")

# 3 panas: lengan + venn tumpang tindih
add("panas", "Panas vs mantan",
  arm_heat(270, 120, .8, "")
  + T(270, 190, 0, "hampir tak tertahankan", 18, MUTED, N, cls="fadeIn d1")
  + venn(510, 220, 68, "d2", "mantan", "panas")
  + T(400, 330, 0, "area otak TUMPANG TINDIH", 26, GOLD, N, cls="fadeIn d3"), tr="travel")

# 4 nyata
add("nyata", "Nyata",
  brain(250, 190, .85, "", glow=((-30, 0, RED), (30, 10, PINK)))
  + T(520, 110, 0, "pola tidak persis sama", 20, MUTED, N, cls="fadeIn d1")
  + stamp(510, 200, 270, "SAKITNYA NYATA", RED, 28, "d2", rot=-4)
  + T(400, 320, 0, "bukan cuma perasaan", 26, CREAM, N, cls="fadeIn d3"), year="Woo dkk., 2014", tr="rise")

# 5 CTA ke video #10
add("CTA", "CTA",
  T(400, 60, 0, "kenapa bisa? cara meredakan?", 24, GOLD, N, cls="fadeIn")
  + f'<rect x="140" y="110" width="520" height="110" rx="16" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(400, 158, 0, "▶ video lengkap: patah hati", 26, CREAM, cls="zoomIn d1")
  + T(400, 198, 0, "hari ini 17.00 WIB", 22, PINK, M, cls="fadeIn d2")
  + broken_heart(260, 300, .8, "d2", RED, 10)
  + lontar(580, 372, .6, "point", "slideR", "d3", flip=True), tr="iris")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
