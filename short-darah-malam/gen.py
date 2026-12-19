import sys; sys.path.insert(0, '../video13-keperawanan')
from perawan_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: seprai bernoda + PALSU?
add("hook", "Hook",
  sheet(300, 170, 1.15, "", stain=True, held=True)
  + drop(560, 120, 1.3, "d1")
  + T(560, 210, 0, "bukti?", 30, CREAM, cls="fadeIn d1")
  + stamp(470, 320, 360, "DIPALSUKAN", RED, 40, "d2", rot=-6), bg=NIGHT, tr="zoom")

# 2 Abad Pertengahan: seprai diperiksa demi warisan
add("seprai", "Abad Pertengahan",
  castle(190, 190, .9, "")
  + sheet(430, 150, .65, "d1", stain=True)
  + lontar(430, 372, .45, "lup", "peek", "d1")
  + crown(630, 110, .9, "d2") + money(630, 220, .8, "d2", "\u2696")
  + T(630, 300, 0, "warisan", 24, GOLD, N, cls="fadeIn d2"), year="Abad Pertengahan", tr="pan")

# 3 Paré 1573: kantong ikan berisi darah; Yunani: darah ayam jago
add("pare", "Paré 1573",
  oldbook(220, 170, 1.0, "")
  + fish(500, 120, .95, "d1")
  + T(500, 185, 0, "kantong ikan + darah", 20, CREAM, N, cls="fadeIn d1")
  + rooster(560, 290, .8, "d2") + T(410, 300, 0, "Yunani:", 20, GOLD, N, cls="fadeIn d2")
  + card(90, 300, "Des monstres (1573)", "Ambroise Paré", rot=-2, d="d3"), year="1573", bg=NIGHT, tr="travel")

# 4 sains: sekitar separuh tak berdarah
add("sains", "Sains",
  dotgrid(110, 70, 100, 53, cols=10, gap=26, r=10, c_on=BLOOD, c_off=MUTED)
  + T(220, 345, 0, "\u00b1 separuh berdarah", 20, CREAM, N, cls="fadeIn d1")
  + T(560, 140, 0, "tak berdarah", 30, CREAM, cls="zoomIn d1")
  + stamp(560, 220, 220, "NORMAL", GREEN, 40, "d2", rot=-5)
  + card(470, 290, "Healthify NZ · Whitley", "ringkasan studi", rot=2, d="d3"), year="ilustrasi skematis", tr="iris")

# 5 CTA: video lengkap
add("CTA", "CTA",
  f'<rect x="245" y="60" width="430" height="90" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 118, 0, "\u25b6 VIDEO LENGKAP", 32, CREAM, cls="zoomIn d1")
  + T(460, 195, 0, "Kamu kira malam pertama", 22, GOLD, N, cls="fadeIn d1")
  + T(460, 228, 0, "harus berdarah?", 22, GOLD, N, cls="fadeIn d2")
  + T(460, 262, 0, "link di deskripsi \u2193", 18, MUTED, N, cls="fadeIn d2")
  + sheet(150, 210, .5, "d1", stain=False)
  + lontar(570, 372, .55, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
