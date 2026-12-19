import sys; sys.path.insert(0, '../video12-tertarik')
from tarik_kit import *
sys.path.insert(0, '../video13-keperawanan'); from perawan_kit import couple, bigx, check, padlock
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: pesanmu menumpuk, "dibaca" tanpa balasan
add("hook", "Hook",
  phone(590, 175, 1.4, "", 8, "dibaca ✓✓", glow=False)
  + chat(215, 60, 230, "kamu lagi apa?", "19.02", "", True)
  + chat(215, 125, 230, "halo? 🥺", "20.47", "d1", True)
  + chat(215, 190, 230, "kok cuma dibaca…", "22.10", "d1", True)
  + T(590, 30, 0, "1 balasan / hari", 22, MUTED, N, cls="fadeIn d1")
  + stamp(400, 335, 440, "TIDAK DISAYANG?", BRICK, 38, "d1", rot=-4), bg=NIGHT, tr="zoom")

# 2 Ohadi dkk. 2018: 205 anak muda; paling sering chat != paling puas
add("studi", "Ohadi 2018",
  T(220, 120, 0, "205", 110, GOLD, cls="zoomIn")
  + T(220, 170, 0, "anak muda berpacaran", 22, CREAM, N, cls="fadeIn")
  + couple(220, 290, .7, "d1")
  + pill(580, 90, 230, "paling sering chat", SKY, DARK, 22, "d1")
  + T(580, 160, 0, "≠", 60, GOLD, cls="zoomIn d2")
  + pill(580, 225, 230, "paling puas", GREEN, DARK, 24, "d2")
  + card(480, 300, "Comput. Hum. Behav.", "Ohadi dkk., 2018", rot=2, d="d3"), year="18–29 th · 2018", tr="pan")

# 3 yang paling puas: gaya chat mirip, terutama siapa memulai
add("mirip", "Mirip",
  phone(190, 150, 1.0, "", -6, "hai 👋", glow=False) + phone(610, 150, 1.0, "d1", 6, "hai juga 👋", glow=False)
  + T(400, 120, 0, "=", 70, GOLD, cls="zoomIn d1")
  + T(400, 60, 0, "gaya mirip", 26, CREAM, cls="fadeIn d1")
  + pill(400, 270, 400, "siapa yang memulai obrolan?", GOLD, DARK, 22, "d2")
  + gauge(290, 330, "puas", .88, GREEN, "d3")
  + heart(560, 330, .7, PINK, "beat"), bg=NIGHT, tr="iris")

# 4 beda gaya, belum tentu beda rasa
add("beda", "Beda gaya",
  person(170, 260, TEAL, .75)
  + chat(185, 40, 200, "pesan 1", "", "", True, 14) + chat(185, 85, 200, "pesan 2…", "", "", True, 14)
  + chat(185, 130, 200, "…pesan 10!", "", "d1", True, 14)
  + person(630, 260, PINK, .75, skirt=True)
  + chat(615, 120, 190, "oke 👍", "", "d1", False, 16)
  + T(400, 150, 0, "10 : 1", 44, GOLD, cls="zoomIn d1")
  + pill(400, 345, 420, "beda gaya ≠ beda rasa", GOLD, DARK, 26, "d2")
  + lontar(400, 280, .4, "sign", "peek", "d3", sign="💬"), tr="rise")

# 5 CTA -> video #5 konflik
add("CTA", "CTA",
  f'<rect x="245" y="60" width="430" height="90" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 118, 0, "▶ VIDEO LENGKAP", 32, CREAM, cls="zoomIn d1")
  + T(460, 195, 0, "Konflik itu normal.", 24, GOLD, N, cls="fadeIn d1")
  + T(460, 228, 0, "Yang bikin cerai: 4 hal ini", 22, GOLD, N, cls="fadeIn d2")
  + phone(150, 200, .9, "", -10, "✓✓", glow=True)
  + lontar(560, 372, .55, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
