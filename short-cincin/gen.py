import sys; sys.path.insert(0, '../video11-menikah')
from nikah_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: tangan besar, cincin berkilau, tanda tanya + cap SALAH ANATOMI?
add("hook", "Hook",
  hand(330, 360, 1.55, "")
  + T(560, 190, 0, "?", 110, GOLD, cls="pop d1")
  + heart(620, 250, 1.1, RED, "beat")
  + stamp(560, 320, 300, "SALAH ANATOMI?", BRICK, 32, "d1", rot=-5), bg=NIGHT, tr="zoom")

# 2 Macrobius: gulungan, piramida, garis saraf jari manis -> jantung
add("macrobius", "Macrobius",
  pyramid(130, 330, 1.1, "")
  + hand(300, 360, 1.05, "d1", glow=False)
  + f'<g class="fadeIn d2"><path d="M344 225 C420 150 500 260 590 200" stroke="{GOLD}" stroke-width="6" fill="none" stroke-dasharray="12 9"/></g>'
  + heart(620, 200, 1.6, RED, "beat")
  + T(470, 140, 0, "\"saraf ke jantung\"", 26, CREAM, N, cls="fadeIn d2")
  + card(455, 290, "Saturnalia VII.13", "Macrobius, abad ke-4", rot=-3, d="d3")
  + lontar(735, 372, .5, "lup", "peek", "d3"), year="abad ke-4", bg=NIGHT, tr="pan")

# 3 vena amoris: label, lalu dicoret; semua jari ke jantung
lines = "".join(f'<path d="M{250+k*22} 205 C{330+k*20} {260+k*10} 470 300 560 250" stroke="{RED}" stroke-width="4" fill="none" opacity=".8"/>' for k in range(4))
add("vena", "Vena amoris",
  hand(250, 360, 1.05, "", glow=False)
  + pill(420, 130, 330, "VENA AMORIS", PINK, DARK, 28, "")
  + f'<g class="strike d1"><line x1="290" y1="130" x2="550" y2="130" stroke="{BRICK}" stroke-width="8"/></g>'
  + stamp(470, 205, 260, "TIDAK ADA", BRICK, 34, "d1", rot=-4)
  + f'<g class="fadeIn d2">{lines}</g>'
  + heart(590, 260, 1.4, RED, "beat")
  + T(580, 345, 0, "semua jari sama", 22, CREAM, N, cls="fadeIn d3"), year="Swinburne 1686", bg=NIGHT, tr="iris")

# 4 tradisi: garis waktu cincin, cinta kecil di ujung
add("tradisi", "Tradisi",
  f'<g class="fadeIn"><rect x="90" y="200" width="620" height="10" rx="5" fill="{MUTED}"/></g>'
  + ring(150, 160, .9, "") + T(150, 250, 0, "Romawi", 20, CREAM, N, cls="fadeIn")
  + ring(330, 160, .9, "d1") + T(330, 250, 0, "abad pertengahan", 20, CREAM, N, cls="fadeIn d1")
  + ring(520, 160, .9, "d2") + T(520, 250, 0, "sekarang", 20, CREAM, N, cls="fadeIn d2")
  + pill(250, 320, 220, "harta", GOLD, DARK, 24, "d2") + pill(480, 320, 220, "keluarga", SKY, DARK, 24, "d3")
  + heart(640, 330, .6, PINK, "beat")
  + T(640, 290, 0, "cinta?", 20, PINK, N, cls="fadeIn d3"), tr="pan")

# 5 CTA
add("CTA", "CTA",
  T(400, 120, 0, "kenapa dulu orang menikah?", 30, GOLD, N, cls="fadeIn")
  + f'<rect x="150" y="150" width="500" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(400, 202, 0, "▶ HARI INI 17.00 WIB", 34, CREAM, cls="zoomIn d1")
  + T(400, 280, 0, "video lengkap di Kamasastra", 22, MUTED, N, cls="fadeIn d2")
  + ring(200, 300, .8, "d2")
  + lontar(640, 372, .6, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
