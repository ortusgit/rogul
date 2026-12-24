import sys; sys.path.insert(0, '../video15-capek')
from capek_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))
UNSUR = ["menyesal", "menjelaskan", "mengakui", "bertobat", "memperbaiki", "minta dimaafkan"]

# 1 hook: sudah minta maaf, masih marah
add("hook", "Hook",
  person(230, 235, TEAL, .9) + bubble(250, 120, 170, "maaf ya…", 24, "")
  + angry(560, 240, PINK, .95, skirt=True)
  + T(640, 120, 0, "😤", 46, CREAM, cls="pop d1")
  + stamp(400, 318, 340, "MASIH MARAH", BRICK, 34, "d2", rot=-4), bg=NIGHT, tr="zoom")

# 2 studi 755 orang, 6 unsur
add("studi", "755 orang",
  T(400, 95, 0, "755 orang", 40, GOLD, cls="zoomIn")
  + T(400, 132, 0, "menguji 6 unsur permintaan maaf", 20, CREAM, N, cls="fadeIn d1")
  + "".join(pill(250 + (i % 2) * 300, 175 + (i // 2) * 52, 250, f"{i+1}. {u}", fill=BG2, col=CREAM, size=20, d=("d1", "d2", "d3")[i // 2]) for i, u in enumerate(UNSUR))
  + card(295, 318, "Negot. Confl. Manag. Res.", "Lewicki dkk., 2016", rot=-2, d="d3"), year="2016", tr="pan")

# 3 juara: mengakui kesalahan
add("juara", "Mengakui",
  T(400, 88, 0, "🏆 #1 MENGAKUI KESALAHAN", 30, GOLD, cls="zoomIn")
  + bubble(350, 150, 230, "itu salahku.", 24, "d1")
  + check(540, 155, 34, "d1")
  + bubble(350, 250, 380, "maaf kalau kamu tersinggung…", 20, "d2")
  + bigx(605, 252, 34, "d2")
  + lontar(150, 372, .4, "lup", "peek", "d3"), tr="rise")

# 4 kedua: tawarkan perbaikan; paling lemah minta dimaafkan
add("kedua", "Perbaikan",
  T(400, 95, 0, "#2 TAWARKAN PERBAIKAN", 30, GOLD, cls="zoomIn")
  + T(400, 165, 0, "🔧 “biar aku yang beresin”", 26, CREAM, N, cls="pop d1")
  + gauge(400, 240, "paling lemah: minta dimaafkan", .15, BRICK, "d2", w=300)
  + T(400, 330, 0, "“maafin aku dong?”", 22, MUTED, N, cls="fadeIn d3"), bg=NIGHT, tr="iris")

# 5 CTA
add("CTA", "CTA",
  T(460, 110, 0, "akui → perbaiki → beri waktu", 24, GOLD, N, cls="fadeIn")
  + f'<rect x="245" y="160" width="430" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 212, 0, "▶ VIDEO LENGKAP", 30, CREAM, cls="zoomIn d1")
  + T(460, 280, 0, "4 hal yang bikin cerai", 24, GOLD, N, cls="fadeIn d2")
  + lontar(600, 372, .5, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
