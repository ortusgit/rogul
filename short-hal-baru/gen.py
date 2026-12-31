import sys; sys.path.insert(0, '../video18-gairah')
from gairah_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: dua orang, tangan diikat velcro
add("hook", "Hook", STYLE
  + tperson(300, 150, TEAL, .95, "", hair=DARK)
  + tperson(500, 150, PINK, .95, "", hair=GOLD, skirt=True)
  + strap(345, 205, 455, 205, "d1")
  + T(400, 75, 0, "IKAT?!", 64, GOLD, cls="zoomIn d1")
  + spark(200, 80, "d2") + spark(620, 90, "d2", PINK, .9)
  + T(400, 350, 0, "eksperimen sungguhan", 26, CREAM, N, cls="fadeIn d2"), bg=NIGHT, tr="zoom")

# 2 velcro: merangkak melewati rintangan -> puas naik
add("velcro", "Velcro", STYLE
  + crawler(190, 215, TEAL, 1.05, "", hair=DARK)
  + crawler(215, 265, PINK, 1.05, "", hair=GOLD)
  + strap(200, 230, 225, 280, "d1")
  + pillow(300, 150, .7, "d1")
  + barrier(400, 260, 40, 80, "d1")
  + meter(590, 250, .85, "rasa puas ▲", GREEN, "d2")
  + T(400, 75, 0, "7 menit · rintangan · tanpa tangan", 22, GOLD, N, cls="fadeIn")
  + card(260, 300, "JPSP 78(2)", "Aron dkk., 2000", rot=-2, d="d3"), bg=NIGHT, tr="pan")

# 3 bola: tugas membosankan, tidak naik
add("bola", "Bola", STYLE
  + tperson(200, 150, TEAL, .8, "", hair=DARK) + tperson(600, 150, PINK, .8, "", hair=GOLD, skirt=True)
  + f'<line x1="260" y1="245" x2="540" y2="245" stroke="{MUTED}" stroke-width="4" stroke-dasharray="8 8"/>'
  + ball(400, 228, 16, "d1")
  + T(400, 90, 0, "bip… bip… bip…", 26, MUTED, N, cls="fadeIn")
  + stamp(400, 330, 330, "TIDAK NAIK BERARTI", BRICK, 26, "d2", rot=-4), tr="rise")

# 4 kunci: tiga syarat + bosan dicoret
add("kunci", "Kunci",
  checklist(110, 110, ["hal BARU", "sedikit MENANTANG", "BERDUA"], 1, 360)
  + T(600, 120, 0, "bosan", 40, MUTED, cls="fadeIn d3")
  + bigx(600, 110, 55, "d4")
  + T(600, 210, 0, "menggerus", 22, CREAM, N, cls="fadeIn d4")
  + T(600, 240, 0, "rasa dekat", 22, CREAM, N, cls="fadeIn d4")
  + lontar(560, 372, .45, "lup", "peek", "d3"), tr="iris")

# 5 CTA
add("CTA", "CTA",
  flame(330, 110, .8, "") + T(330, 170, 0, "gairah memudar?", 22, CREAM, N, cls="fadeIn")
  + compass_rose(560, 100, .9, "d1") + T(560, 170, 0, "coba hal baru", 22, CREAM, N, cls="fadeIn d1")
  + f'<rect x="245" y="195" width="430" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 247, 0, "▶ VIDEO LENGKAP", 30, CREAM, cls="zoomIn d1")
  + T(460, 310, 0, "link di atas", 22, GOLD, N, cls="fadeIn d2")
  + lontar(590, 372, .5, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S)); print(len(S))
