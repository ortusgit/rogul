import sys; sys.path.insert(0, '../video10-patah-hati')
from ph_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: jantung normal -> menggelembung
add("hook", "Hook",
  heart_organ(260, 175, 1.0, "")
  + f'<g class="fadeIn d1"><path d="M345 185h70" stroke="{GOLD}" stroke-width="7"/><path d="M410 171l20 14-20 14z" fill="{GOLD}"/></g>'
  + heart_organ(540, 175, 1.1, "d2", balloon=True)
  + stamp(400, 345, 300, "BUKAN KIASAN", RED, 30, "d3", rot=-4), bg=NIGHT, tr="zoom")

# 2 nama: takotsubo, Jepang 1990
add("nama", "Takotsubo 1990",
  T(400, 115, 0, "SINDROM TAKOTSUBO", 34, PINK, cls="zoomIn")
  + T(400, 155, 0, "alias sindrom patah hati", 22, CREAM, N, cls="fadeIn d1")
  + T(280, 260, 0, "1990", 70, GOLD, cls="zoomIn d2")
  + f'<g class="pop d2"><rect x="440" y="195" width="150" height="100" rx="4" fill="{CREAM}" stroke="{DARK}" stroke-width="3"/><circle cx="515" cy="245" r="30" fill="{RED}"/></g>'
  + T(515, 325, 0, "Jepang", 22, CREAM, N, cls="fadeIn d3"), year="kardiologi", tr="pan")

# 3 gurita: hormon stres -> bilik menggelembung, mirip guci
add("gurita", "Perangkap gurita",
  heart_organ(250, 240, .95, "", balloon=True)
  + molecule(250, 55, "hormon stres", RED, "d1", .8)
  + T(400, 215, 0, "≈", 50, GOLD, cls="zoomIn d2")
  + octopot(550, 230, 1.0, "d2")
  + T(550, 350, 0, "takotsubo = perangkap gurita", 20, CREAM, N, cls="fadeIn d3"), bg=NIGHT, tr="travel")

# 4 pasien: 9 dari 10 perempuan, pulih
add("pasien", "Siapa & pulih",
  "".join(person(170 + k * 52, 150, PINK if k < 9 else SKY, .42, "bob", cls=f"pop d{1 + k // 4}", skirt=k < 9) for k in range(10))
  + T(400, 70, 0, "±9 dari 10 pasien: perempuan", 24, GOLD, N, cls="fadeIn")
  + ecg(400, 270, 420, "d2")
  + pill(400, 340, 300, "pulih dalam beberapa minggu", LEAF, DARK, 20, "d3"), year="ACC 2024", tr="rise")

# 5 CTA: periksa dokter + video lengkap
add("CTA", "CTA",
  f'<g class="pop"><rect x="150" y="40" width="500" height="64" rx="14" fill="{RED}"/></g>'
  + T(400, 82, 0, "nyeri dada? periksa ke dokter", 26, CREAM, N, cls="fadeIn")
  + f'<rect x="150" y="140" width="500" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(400, 190, 0, "▶ video: kenapa patah hati sakit?", 24, CREAM, cls="zoomIn d1")
  + broken_heart(260, 300, .8, "d2", RED, 10)
  + lontar(580, 372, .6, "point", "slideR", "d3", flip=True), tr="iris")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
