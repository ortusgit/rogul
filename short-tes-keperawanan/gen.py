import sys; sys.path.insert(0, '../video13-keperawanan')
from perawan_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: dokter + papan "PERAWAN?" -> TIDAK BISA
add("hook", "Hook",
  doctor(220, 170, 1.05, "")
  + clipboard(500, 175, .95, "", "HASIL TES", "PERAWAN?")
  + bigx(500, 175, 70, "d1")
  + stamp(400, 330, 320, "TIDAK BISA", RED, 44, "d1", rot=-5), bg=NIGHT, tr="zoom")

# 2 WHO: tes keperawanan / tes dua jari tak ada dasar ilmiah
add("who", "WHO",
  globe(170, 160, 95, "")
  + T(170, 300, 0, "di banyak negara", 20, CREAM, N, cls="fadeIn")
  + f'<g class="pop d1"><circle cx="530" cy="140" r="82" fill="{SKY}" stroke="{CREAM}" stroke-width="5"/></g>'
  + T(530, 135, 0, "WHO", 40, DARK, cls="zoomIn d1") + T(530, 168, 0, "+ badan PBB", 18, DARK, N, cls="fadeIn d1")
  + stamp(400, 300, 400, "TAK ADA DASAR ILMIAH", RED, 28, "d2", rot=-3)
  + card(110, 22, "Pernyataan antarlembaga", "WHO dkk., 2018", rot=2, d="d3"), tr="pan")

# 3 Indonesia: calon prajurit wanita, TNI AD hapus 2021
add("indo", "Indonesia",
  flag_id(130, 120, .9, "")
  + soldier(330, 190, 1.0, "d1")
  + calendar(560, 150, "2021", "TNI AD", "d1", TEAL)
  + stamp(560, 290, 220, "DIHAPUS", GREEN, 34, "d2", rot=-6)
  + T(330, 345, 0, "ilustrasi", 16, MUTED, N, cls="fadeIn d1")
  + card(90, 280, "Human Rights Watch", "HRW, 2021 & 2022", rot=-2, d="d3"), year="2021–2022", tr="rise")

# 4 kenapa: selaput tak berubah + tes menyakitkan, memalukan, trauma
add("why", "Kenapa",
  ringshape(200, 140, "") + T(200, 245, 0, "bisa tak berubah", 22, CREAM, N, cls="fadeIn")
  + T(200, 272, 0, "setelah berhubungan seks", 18, MUTED, N, cls="fadeIn")
  + pill(560, 90, 230, "menyakitkan", BRICK, CREAM, 24, "d1")
  + pill(560, 165, 230, "mempermalukan", BRICK, CREAM, 24, "d2")
  + pill(560, 240, 230, "trauma", BRICK, CREAM, 24, "d3")
  + card(90, 300, "Reproductive Health", "Mishori dkk., 2019", rot=-2, d="d3"), bg=NIGHT, tr="iris")

# 5 CTA: sore ini 17.00
add("CTA", "CTA",
  f'<rect x="245" y="60" width="430" height="90" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 118, 0, "\u25b6 SORE INI 17.00", 32, CREAM, cls="zoomIn d1")
  + T(460, 195, 0, "Mitos darah malam pertama:", 22, GOLD, N, cls="fadeIn d1")
  + T(460, 228, 0, "dari mana asalnya?", 22, GOLD, N, cls="fadeIn d2")
  + drop(165, 190, 1.4, "d1")
  + lontar(570, 372, .55, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
