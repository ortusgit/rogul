import sys, re, html; sys.path.insert(0, '../video09-limerence')
from lim_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: crush vs cinta, timbangan
add("hook", "Hook",
  pill(230, 90, 220, "CRUSH?", PINK, DARK, 34, "")
  + pill(570, 90, 220, "CINTA?", TEAL, CREAM, 34, "")
  + T(400, 100, 0, "vs", 30, GOLD, cls="zoomIn")
  + heart(230, 220, 1.6, PINK, "beat") + heart(570, 220, 1.6, TEAL, "beat")
  + T(400, 340, 0, "1 pertanyaan pembeda", 26, GOLD, N, cls="fadeIn d1")
  + lontar(700, 372, .5, "sign", "peek", "d2", sign="?", flip=True), bg=NIGHT, tr="zoom")

# 2 limerence: apakah dia membalasku?
add("tanya", "Limerence",
  T(400, 60, 0, "LIMERENCE bertanya:", 28, PINK, cls="fadeIn")
  + f'<g class="pop d1"><rect x="150" y="100" width="500" height="80" rx="20" fill="{CREAM}"/><path d="M220 178l-10 30l40-30z" fill="{CREAM}"/></g>'
  + T(400, 152, 0, "“Apakah dia membalasku?”", 28, DARK, N, cls="fadeIn d1")
  + person(230, 330, PINK, .8, "bob") + T(330, 300, 0, "→ aku", 26, GOLD, N, cls="fadeIn d2")
  + phone(560, 290, .7, "d3", rot=8, txt="dibaca"), tr="pan")

# 3 cinta: apakah dia bahagia?
add("cinta", "Cinta",
  T(400, 60, 0, "CINTA bertanya:", 28, TEAL, cls="fadeIn")
  + f'<g class="pop d1"><rect x="150" y="100" width="500" height="80" rx="20" fill="{CREAM}"/><path d="M580 178l10 30l-40-30z" fill="{CREAM}"/></g>'
  + T(400, 152, 0, "“Apakah dia bahagia?”", 28, DARK, N, cls="fadeIn d1")
  + person(570, 330, TEAL, .8, "bob") + face(470, 270, .8, "happy", "d2", GOLD)
  + stamp(250, 290, 300, "limerence ≠ cinta", BRICK, 24, "d3", rot=-5), tr="travel")

# 4 kristalisasi
add("kristal", "Kristalisasi",
  crystal(220, 190, 1.4, "")
  + T(220, 330, 0, "kristalisasi", 26, SKY, N, cls="fadeIn d1")
  + pill(540, 110, 260, "+ sisi baik ✨", GOLD, DARK, 24, "d1")
  + pill(540, 190, 260, "− kekurangan = lucu", PINK, DARK, 22, "d2")
  + T(540, 270, 0, "versi dia di kepalamu", 22, CREAM, N, cls="fadeIn d3")
  + lontar(710, 372, .5, "lup", "peek", "d3", flip=True), bg=NIGHT, tr="rise")

# 5 CTA
add("CTA", "CTA",
  T(400, 60, 0, "perasaanmu yang mana?", 28, GOLD, N, cls="fadeIn")
  + pill(260, 140, 200, "CRUSH", PINK, DARK, 30, "d1") + pill(540, 140, 200, "CINTA", TEAL, CREAM, 30, "d1")
  + f'<rect x="150" y="210" width="500" height="64" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(400, 253, 0, "▶ video lengkap: limerence", 26, CREAM, cls="zoomIn d2")
  + T(400, 320, 0, "tulis di komentar ↓", 22, MUTED, N, cls="fadeIn d3")
  + lontar(690, 372, .55, "point", "slideR", "d3", flip=True), tr="iris")

open('scenes-short.html', 'w').write("\n".join(S))
