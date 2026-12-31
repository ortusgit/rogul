import sys; sys.path.insert(0, '../video18-gairah')
from gairah_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: 12 anggur mengelilingi angka 12 detik
add("hook", "Hook",
  grapes(400, 200, 1.15, "")
  + T(400, 195, 0, "12", 80, GOLD, cls="zoomIn")
  + T(400, 235, 0, "detik", 24, CREAM, N, cls="fadeIn d1")
  + spark(160, 90, "d2") + spark(650, 100, "d3", PINK, .9)
  + T(400, 355, 0, "Spanyol · 00.00", 26, GOLD, N, cls="fadeIn d2"), bg=NIGHT, tr="zoom")

# 2 anggur: dentang lonceng = bulan; 1909
add("anggur", "Anggur",
  T(220, 110, 0, "1909", 84, GOLD, cls="zoomIn")
  + T(220, 160, 0, "panen melimpah", 22, CREAM, N, cls="fadeIn d1")
  + f'<g class="pop d1"><circle cx="560" cy="150" r="80" fill="{CREAM}" stroke="{GOLD}" stroke-width="8"/>'
  + "".join(f'<line x1="560" y1="80" x2="560" y2="92" stroke="{DARK}" stroke-width="5" transform="rotate({i*30} 560 150)"/>' for i in range(12))
  + f'<line x1="560" y1="150" x2="560" y2="95" stroke="{RED}" stroke-width="6" stroke-linecap="round"/><circle cx="560" cy="150" r="7" fill="{DARK}"/></g>'
  + T(560, 275, 0, "1 dentang = 1 anggur", 22, CREAM, N, cls="fadeIn d2")
  + T(560, 305, 0, "= 1 bulan", 22, GOLD, N, cls="fadeIn d3")
  + f'<g transform="translate(220 260)"><g class="pop d2">' + "".join(f'<circle cx="{-40+i*20}" cy="{(i%2)*16}" r="13" fill="#7fb24a" stroke="#4d7a25" stroke-width="3"/>' for i in range(5)) + '</g></g>', tr="pan")

# 3 warna: merah untuk cinta
add("warna", "Warna",
  undies(400, 175, 1.5, "")
  + heart(300, 100, .55, RED) + heart(510, 110, .45, PINK)
  + T(400, 60, 0, "tahun penuh cinta?", 28, GOLD, N, cls="fadeIn")
  + pill(400, 320, 330, "Spanyol · Brasil", BG2, CREAM, 24, "d2"), bg=NIGHT, tr="rise")

# 4 koper & tujuh ombak
add("koper", "Koper",
  suitcase(240, 180, 1, "")
  + T(240, 310, 0, "Kolombia: keliling blok", 20, CREAM, N, cls="fadeIn")
  + T(240, 335, 0, "→ sering bepergian", 20, GOLD, N, cls="fadeIn d1")
  + wave(560, 170, 220, "d2", SKY, 3)
  + T(560, 110, 0, "7×", 54, CREAM, cls="zoomIn d2")
  + T(560, 310, 0, "Brasil: 7 ombak", 20, CREAM, N, cls="fadeIn d3"), tr="travel")

# 5 CTA
add("CTA", "CTA",
  couple(400, 120, .55, "")
  + T(400, 50, 0, "kalian pilih yang mana?", 24, GOLD, N, cls="fadeIn")
  + f'<rect x="245" y="195" width="430" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 247, 0, "▶ VIDEO LENGKAP", 30, CREAM, cls="zoomIn d1")
  + T(460, 310, 0, "biar tetap hangat", 22, GOLD, N, cls="fadeIn d2")
  + lontar(590, 372, .5, "point", "slideR", "d2", flip=True), bg=NIGHT, tr="zoom")

open('scenes-short.html', 'w').write("\n".join(S)); print(len(S))
