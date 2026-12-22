import sys; sys.path.insert(0, '../video14-ghosting')
from ghost_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: tombol "menghilang" menggoda -> TUNGGU
add("hook", "Hook",
  phone(220, 170, 1.25, "", -6, "kita perlu bicara…", glow=False)
  + pill(530, 110, 260, "👻 menghilang", MUTED, CREAM, 28, "")
  + T(530, 170, 0, "lebih gampang?", 30, CREAM, cls="zoomIn d1")
  + bigx(690, 110, 26, "d2")
  + stamp(520, 250, 260, "TUNGGU!", RED, 44, "d2", rot=-5), bg=NIGHT, tr="zoom")

# 2 riset: langsung & jujur = paling berbelas kasih, amarah lebih sedikit
add("riset", "Strategi putus",
  couple(200, 230, .9, "")
  + bubble(200, 70, 250, "aku mau jujur…", 20, "d1")
  + gauge(560, 110, "berbelas kasih", .9, GREEN, "d1")
  + gauge(560, 190, "amarah setelahnya", .3, BRICK, "d2")
  + card(450, 260, "Social Psychology", "Sprecher dkk., 2010", rot=2, d="d3"), tr="pan")

# 3 cara: 3 langkah
add("cara", "Caranya",
  icon_circle(190, 150, "", T(0, 16, 0, "1", 48, GOLD), "sendiri & jelas", r=58)
  + icon_circle(400, 150, "d1", T(0, 16, 0, "aku", 34, CREAM), "bukan menyalahkan", r=58)
  + icon_circle(610, 150, "d2", bigx(0, 0, 30, ""), "tanpa harapan palsu", r=58)
  + lontar(400, 372, .4, "sign", "peek", "d3", sign="✓"), bg=NIGHT, tr="rise")

# 4 diam vs pesan jujur
add("diam", "Diam",
  chat(120, 50, 270, "Aku senang mengenalmu,", "20.03", "", True, 16) + chat(120, 110, 270, "tapi ini tidak cocok lanjut.", "20.03", "d1", True, 16)
  + check(255, 210, 30, "d1")
  + ghost(560, 120, 1.0, "d1") + fog(560, 210, 240, "d2")
  + T(560, 290, 0, "berhari-hari bingung", 22, CREAM, N, cls="fadeIn d2")
  + card(130, 280, "Comput. Hum. Behav.", "Telari dkk., 2025", rot=-2, d="d3"), tr="iris")

# 5 CTA -> video #14
add("CTA", "CTA",
  f'<rect x="245" y="60" width="430" height="90" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 118, 0, "▶ VIDEO LENGKAP", 32, CREAM, cls="zoomIn d1")
  + T(460, 195, 0, "Kenapa dia", 24, GOLD, N, cls="fadeIn d1")
  + T(460, 228, 0, "ghosting kamu?", 24, GOLD, N, cls="fadeIn d2")
  + ghost(160, 200, .8, "")
  + lontar(560, 372, .55, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
