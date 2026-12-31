import sys; sys.path.insert(0, '../video18-gairah')
from gairah_kit import *
sys.path.insert(0, '../video13-keperawanan'); sys.path.insert(0, '../video12-tertarik')
from perawan_kit import oldbook, crown
from tarik_kit import door
from gairah_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))
JAWA = "#2a2218"

# 1 hook: kitab tua terbuka, cap TABU dicoret
add("hook", "Hook", STYLE
  + oldbook(400, 225, 1.2, "", "1815", "Surakarta")
  + stamp(400, 70, 220, "TABU?", BRICK, 44, "d1", rot=-8)
  + bigx(400, 58, 50, "d2")
  + spark(190, 110, "d2") + spark(620, 120, "d2", PINK, .9)
  + T(400, 350, 0, "ditulis terang-terangan", 26, CREAM, N, cls="fadeIn d2"), bg=JAWA, tr="zoom")

# 2 angka: 722 tembang
add("angka", "Angka", STYLE
  + T(300, 175, 0, "722", 120, GOLD, cls="zoomIn")
  + T(300, 220, 0, "tembang (pupuh)", 26, CREAM, N, cls="fadeIn d1")
  + crown(560, 120, 1.1, "d1")
  + T(560, 200, 0, "putra mahkota", 22, CREAM, N, cls="fadeIn d2")
  + T(560, 228, 0, "Surakarta · 1815", 22, GOLD, N, cls="fadeIn d2")
  + T(400, 60, 0, "SERAT CENTHINI", 34, GOLD, cls="fadeIn d1")
  + card(150, 292, "Wacana 22(3)", "Day, 2021 · 247.766 baris", rot=-2, d="d3"), bg=JAWA, tr="pan")

# 3 isi: ensiklopedia
add("isi", "Isi",
  checklist(120, 85, ["agama", "masakan", "gamelan", "suami–istri"], 1, 300)
  + heart(560, 150, 1.5, RED, "beat")
  + T(560, 245, 0, "titik sensitif", 22, CREAM, N, cls="fadeIn d4")
  + T(560, 275, 0, "cara memuaskan istri", 22, CREAM, N, cls="fadeIn d4")
  + T(400, 345, 0, "semua dalam tembang", 24, GOLD, N, cls="fadeIn d4"), bg=JAWA, tr="rise")

# 4 twist: Centhini menguping di balik pintu
add("twist", "Twist", STYLE
  + f'<rect x="120" y="70" width="380" height="230" rx="10" fill="{BG2}" stroke="{GOLD}" stroke-width="3"/>'
  + tperson(230, 150, TEAL, .8, "", hair=DARK)
  + tperson(380, 155, PINK, .8, "", hair=DARK, skirt=True)
  + oldbook(305, 110, .35, "d1", "", "")
  + T(310, 58, 0, "ilmu agama…", 20, CREAM, N, cls="fadeIn d1")
  + door(530, 200, 1.4, "d1")
  + tperson(640, 165, GOLD, .75, "d2", hair=DARK, skirt=True)
  + T(600, 150, 0, "(", 40, CREAM, cls="fadeIn d3") + T(588, 150, 0, "(", 30, CREAM, cls="fadeIn d3")
  + T(640, 330, 0, "CENTHINI", 28, GOLD, cls="zoomIn d3")
  + T(310, 335, 0, "malam pengantin", 22, MUTED, N, cls="fadeIn"), bg=NIGHT, tr="iris")

# 5 CTA
add("CTA", "CTA",
  oldbook(330, 120, .7, "", "722", "Centhini") 
  + oldbook(590, 120, .7, "d1", "64", "Kamasutra")
  + f'<rect x="245" y="220" width="430" height="70" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 266, 0, "▶ VIDEO LENGKAP", 30, CREAM, cls="zoomIn d1")
  + T(460, 325, 0, "link di atas", 22, GOLD, N, cls="fadeIn d2")
  + lontar(590, 372, .5, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S)); print(len(S))
