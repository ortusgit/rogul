import sys; sys.path.insert(0, '../video10-patah-hati')
from ph_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: kalender 11 minggu dicap SALAH KUTIP
add("hook", "Hook",
  '<g transform="translate(400 165) scale(1.45) translate(-400 -165)">' + calendar(400, 165, "11", "minggu", "", TEAL) + '</g>'
  + broken_heart(170, 180, 1.1, "d1", RED, 12)
  + T(630, 200, 0, "?", 130, GOLD, cls="zoomIn d1")
  + stamp(400, 350, 340, "SALAH KUTIP", RED, 34, "d2", rot=-6), bg=NIGHT, tr="zoom")

# 2 angka: survei orang yang putus <= 11 minggu; 71% merasa tumbuh
add("angka", "Studi 2007",
  T(400, 95, 0, "survei 2007: putus ≤ 11 minggu lalu", 24, CREAM, N, cls="fadeIn")
  + T(250, 230, 0, "71%", 90, LEAF, cls="zoomIn d1")
  + T(250, 290, 0, "merasa TUMBUH", 24, CREAM, cls="fadeIn d2")
  + f'<g class="pop d2"><path d="M520 300v-70" stroke="{LEAF}" stroke-width="8"/><path d="M520 250q-40-10-50-45q40 0 50 30M520 235q40-15 50-50q-40 0-50 35" fill="{LEAF}"/></g>'
  + pill(520, 345, 260, "≠ sudah pulih", RED, CREAM, 22, "d3"), year="J. Positive Psychology", tr="pan")

# 3 tebak: prediksi vs kenyataan, garis turun pelan
add("tebak", "Tebakan vs kenyataan",
  f'<g class="fadeIn"><path d="M140 300H680M140 300V90" stroke="{MUTED}" stroke-width="4"/></g>'
  + f'<g class="fadeIn d1"><polyline points="150,110 680,150" fill="none" stroke="{RED}" stroke-width="7" stroke-dasharray="14 10"/></g>'
  + T(560, 115, 0, "tebakan", 22, RED, N, cls="fadeIn d1")
  + f'<g class="fadeIn d2"><polyline points="150,170 300,190 450,215 680,245" fill="none" stroke="{GOLD}" stroke-width="7"/></g>'
  + T(560, 275, 0, "kenyataan", 22, GOLD, N, cls="fadeIn d2")
  + T(410, 340, 0, "minggu demi minggu →", 20, CREAM, N, cls="fadeIn d3")
  + lontar(110, 372, .5, "lup", "peek", "d3"), year="Eastwick dkk. 2008", bg=NIGHT, tr="rise")

# 4 lambat: masih cinta + belum menerima; tak ada angka ajaib
add("lambat", "Yang memperlambat",
  pill(250, 90, 280, "masih sangat cinta", PINK, DARK, 22, "")
  + pill(550, 90, 280, "belum menerima", SKY, DARK, 22, "d1")
  + f'<g class="pop d2"><circle cx="400" cy="235" r="78" fill="none" stroke="{GOLD}" stroke-width="7"/>'
  + f'<path d="M400 235V185M400 235l35 20" stroke="{CREAM}" stroke-width="7" stroke-linecap="round"/></g>'
  + stamp(400, 345, 380, "TAK ADA ANGKA AJAIB", BRICK, 26, "d3", rot=-3), year="Sbarra 2006", tr="iris")

# 5 CTA
add("CTA", "CTA",
  f'<rect x="150" y="60" width="500" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(400, 110, 0, "▶ video: kenapa patah hati sakit?", 24, CREAM, cls="zoomIn")
  + broken_heart(300, 280, .9, "d1", RED, 10)
  + lontar(560, 372, .6, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
