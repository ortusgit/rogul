import sys; sys.path.insert(0, '../video10-patah-hati')
from ph_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: hati retak + botol obat
add("hook", "Hook",
  broken_heart(250, 190, 1.6, "", RED, 16)
  + T(400, 70, 0, "PATAH HATI?", 40, CREAM, cls="zoomIn")
  + pillbottle(530, 210, 1.15, "d1", "obat")
  + stamp(400, 345, 330, "DIUJI ILMUWAN", RED, 28, "d2", rot=-4), bg=NIGHT, tr="zoom")

# 2 uji: 62 mahasiswa, parasetamol vs pil kosong, 3 minggu
add("uji", "Eksperimen 2010",
  T(400, 95, 0, "2010 · 62 mahasiswa", 30, GOLD, cls="zoomIn")
  + pillbottle(220, 215, .9, "d1", "parasetamol")
  + T(390, 225, 0, "vs", 40, CREAM, cls="pop d2")
  + pillbottle(540, 215, .9, "d2", "pil kosong")
  + calendar(400, 310, "21", "hari", "d3", TEAL), year="Psychological Science", tr="pan")

# 3 hasil: hari ke-9 lebih ringan; dACC meredup
add("hasil", "Hasil",
  calendar(170, 150, "9", "hari ke-", "", GOLD)
  + bar(275, 300, 150, 60, PINK, "pil kosong", "d1")
  + bar(415, 300, 90, 60, LEAF, "parasetamol", "d1")
  + T(345, 100, 0, "rasa sakit hati", 20, CREAM, N, cls="fadeIn d1")
  + brain(575, 200, .85, "d2", glow=((0,-40,"#8a6aa0"),))
  + T(575, 330, 0, "area nyeri meredup", 20, CREAM, N, cls="fadeIn d3"), bg=NIGHT, tr="rise")

# 4 tapi: catatan jujur + penolakan ~ luka fisik
add("tapi", "Catatan jujur",
  f'<g class="pop"><rect x="110" y="45" width="580" height="70" rx="14" fill="{RED}"/></g>'
  + T(400, 85, 0, "jangan minum obat untuk masalah hati", 22, CREAM, N, cls="fadeIn")
  + venn(400, 240, 85, "d2", "ditolak", "luka fisik")
  + lontar(640, 372, .55, "lup", "peek", "d3"), year="catatan jujur", tr="iris")

# 5 CTA
add("CTA", "CTA",
  f'<rect x="150" y="60" width="500" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(400, 110, 0, "▶ video: kenapa patah hati sakit?", 24, CREAM, cls="zoomIn")
  + chest_person(300, 290, .8, PINK, "d1")
  + lontar(560, 372, .6, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
