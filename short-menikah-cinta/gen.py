import sys; sys.path.insert(0, '../video10-patah-hati'); sys.path.insert(0, '../video07-kamasutra')
from ph_kit import *
from kama_kit import gentleman
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

def checklist(x, y, d="d1"):
    rows = [("mapan", LEAF, "✓"), ("baik hati", LEAF, "✓"), ("cocok", LEAF, "✓"), ("cinta", RED, "✗")]
    out = f'<g transform="translate({x} {y})"><g class="pop {d}"><rect x="-110" y="-95" width="220" height="190" rx="14" fill="{CREAM}"/>'
    for k, (lab, c, m) in enumerate(rows):
        out += (f'<text x="-80" y="{-48+k*42}" {F} font-size="30" fill="{c}">{m}</text>'
                f'<text x="-40" y="{-50+k*42}" {N} font-size="24" fill="{DARK}">{lab}</text>')
    return out + '</g></g>'

def bar(x, y, h, w, c, lab, val, d):
    return (f'<g class="growUp {d}"><rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" rx="6" fill="{c}"/></g>'
            + T(x, y - h - 14, 0, val, 34, c, cls=f"zoomIn {d}") + T(x, y + 30, 0, lab, 22, CREAM, N, cls=f"fadeIn {d}"))

# 1 hook: daftar centang lengkap, kecuali cinta + MAU MENIKAH?
add("hook", "Hook",
  f'<g transform="translate(250 175) scale(1.3) translate(-250 -175)">' + checklist(250, 175, "") + '</g>'
  + person(560, 150, TEAL, 1.0, "bob")
  + heart(640, 70, 1.2, RED, "beat")
  + T(660, 85, 0, "✗", 40, CREAM, cls="pop d1")
  + stamp(440, 345, 340, "MAU MENIKAH?", BRICK, 36, "d1", rot=-4), bg=NIGHT, tr="zoom")

# 2 survei 1995: AS 3,5% vs India/Pakistan ±50%
add("survei", "11 negara",
  T(420, 110, 0, "\"mau menikah tanpa cinta\"", 26, CREAM, N, cls="fadeIn")
  + bar(250, 300, 8, 130, SKY, "Amerika", "3,5%", "d1")
  + bar(550, 300, 140, 130, GOLD, "India & Pakistan", "±50%", "d2")
  + lontar(90, 372, .5, "lup", "peek", "d3"), year="Levine dkk. 1995", bg=NIGHT, tr="pan")

# 3 leluhur: urusan keluarga
add("leluhur", "Urusan keluarga",
  gentleman(170, 190, .8, "")
  + gentleman(630, 190, .8, "d1", c="#6b2d2d")
  + f'<g class="pop d1"><path d="M330 175h140" stroke="{GOLD}" stroke-width="8" stroke-dasharray="14 10"/></g>'
  + pill(400, 110, 160, "harta", GOLD, DARK, 24, "d1")
  + pill(400, 175, 160, "tanah", LEAF, DARK, 24, "d2")
  + pill(400, 240, 160, "sekutu", SKY, DARK, 24, "d2")
  + stamp(400, 335, 320, "URUSAN KELUARGA", BRICK, 26, "d3", rot=-3), tr="rise")

# 4 baru: garis waktu panjang, cinta hanya ujungnya
add("baru", "Baru 2 abad",
  f'<g class="fadeIn"><rect x="110" y="170" width="450" height="34" rx="8" fill="{MUTED}"/></g>'
  + T(335, 150, 0, "ribuan tahun: pilihan keluarga", 22, CREAM, N, cls="fadeIn")
  + f'<g class="pop d1"><rect x="560" y="170" width="80" height="34" rx="8" fill="{PINK}"/></g>'
  + heart(600, 115, 1.3, RED, "beat")
  + T(600, 245, 0, "±200 thn", 24, PINK, cls="zoomIn d1")
  + card(180, 280, "Marriage, a History", "Coontz, 2005", rot=-2, d="d2")
  + stamp(400, 70, 340, "IDE YANG BARU", TEAL, 30, "d3", rot=-3), year="Coontz 2005", bg=NIGHT, tr="iris")

# 5 CTA
add("CTA", "CTA",
  T(400, 70, 0, "kenapa kita menikah?", 30, GOLD, N, cls="fadeIn")
  + f'<rect x="150" y="120" width="500" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(400, 172, 0, "▶ BESOK 17.00 WIB", 36, CREAM, cls="zoomIn d1")
  + T(400, 260, 0, "video lengkap di Kamasastra", 22, MUTED, N, cls="fadeIn d2")
  + lontar(640, 372, .6, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
