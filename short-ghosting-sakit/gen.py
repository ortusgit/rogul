import sys; sys.path.insert(0, '../video14-ghosting')
from ghost_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: hantu vs tembok "DITOLAK" -> mana lebih sakit?
add("hook", "Hook",
  ghost(220, 150, 1.4, "")
  + T(220, 270, 0, "DI-GHOSTING", 30, CREAM, cls="zoomIn")
  + T(410, 160, 0, "vs", 44, GOLD, cls="zoomIn d1")
  + wall(600, 150, 230, 70, "DITOLAK", "d1")
  + T(600, 270, 0, "terang-terangan", 24, CREAM, N, cls="fadeIn d1")
  + stamp(410, 345, 380, "MANA LEBIH SAKIT?", RED, 34, "d2", rot=-4), bg=NIGHT, tr="zoom")

# 2 eksperimen Telari dkk.: chat 3 hari, hari ke-4 berubah
add("eksperimen", "Telari 2025",
  phone(190, 175, 1.15, "", -6, "chat 15 menit", glow=True)
  + calendar(400, 120, "3", "hari ngobrol", "d1")
  + arrowh(480, 120, 560, 120, GOLD, "d2", 6)
  + calendar(640, 120, "4", "hari keempat", "d2", c=BRICK)
  + pill(390, 265, 190, "ditolak", BRICK, CREAM, 24, "d3") + pill(600, 265, 200, "di-ghosting", MUTED, CREAM, 24, "d3")
  + card(300, 315, "Comput. Hum. Behav.", "Telari dkk., 2025", rot=2, d="d3"), tr="pan")

# 3 hasil: hari 4 sama; ditolak mereda, ghosting bertahan (skematis)
add("hasil", "Hasil",
  daybar(120, 270, [.95, .6, .4, .25], BRICK, "ditolak: mereda", "")
  + daybar(470, 270, [.95, .9, .88, .9], PINK, "di-ghosting: bertahan", "d1")
  + T(400, 75, 0, "rasa sakit per hari", 22, GOLD, N, cls="fadeIn")
  + ghost(660, 110, .5, "d2")
  + T(400, 360, 0, "ilustrasi skematis", 16, MUTED, N, cls="fadeIn d3"), bg=NIGHT, tr="iris")

# 4 Szczesniak dkk.: tetap terikat, cek medsos
add("terikat", "Terikat",
  profile(220, 170, 1.0, "", -4, "dia", "lagi?")
  + fog(530, 120, 260, "d1")
  + T(530, 210, 0, "tak ada kepastian", 26, CREAM, cls="zoomIn d1")
  + pill(530, 280, 290, "masih cek medsosnya", GOLD, DARK, 22, "d2")
  + card(120, 300, "Personal Relationships", "Szczesniak dkk., 2025", rot=-2, d="d3")
  + lontar(700, 372, .32, "lup", "peek", "d3"), tr="rise")

# 5 CTA -> video #14 hari ini 17.00
add("CTA", "CTA",
  f'<rect x="245" y="60" width="430" height="90" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 118, 0, "▶ HARI INI 17.00", 32, CREAM, cls="zoomIn d1")
  + T(460, 195, 0, "Kenapa orang", 24, GOLD, N, cls="fadeIn d1")
  + T(460, 228, 0, "tega ghosting?", 24, GOLD, N, cls="fadeIn d2")
  + ghost(160, 200, .8, "")
  + lontar(560, 372, .55, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
