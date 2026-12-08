import sys, re, html; sys.path.insert(0, '../video08-kimia-cinta')
from cinta_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: DULU vs SEKARANG, kupu-kupu beterbangan vs perut tenang
add("hook", "Hook",
  T(240, 70, 0, "DULU", 40, GOLD, cls="zoomIn")
  + stomach(240, 220, .95, "")
  + butterfly(200, 200, .8, PINK, "") + butterfly(275, 240, .7, GOLD, "") + butterfly(250, 150, .6, SKY, "")
  + f'<line x1="400" y1="40" x2="400" y2="340" stroke="{MUTED}" stroke-width="3" stroke-dasharray="8 8"/>'
  + T(560, 70, 0, "SEKARANG", 40, MUTED, cls="zoomIn d1")
  + stomach(560, 220, .95, "d1", c="#c9a6aa")
  + T(560, 335, 0, "biasa saja…?", 22, CREAM, N, cls="fadeIn d2")
  + lontar(690, 372, .5, "sign", "peek", "d3", sign="?", flip=True), bg=NIGHT, tr="zoom")

# 2 respons siaga: darah pindah dari perut ke otot
add("siaga", "Respons siaga",
  person(260, 110, TEAL, 1.2, "bob")
  + stomach(260, 230, .45, "d1")
  + butterfly(250, 225, .45, PINK, "d2")
  + f'<g class="fadeIn d2"><path d="M300 230q80-10 120-90" stroke="{BRICK}" stroke-width="7" fill="none" stroke-dasharray="14 10"/>'
    f'<path d="M408 130l14 10 6-20z" fill="{BRICK}"/></g>'
  + pill(560, 110, 230, "adrenalin ⚡", GOLD, DARK, 22, "d1")
  + T(560, 200, 0, "darah → otot", 24, CREAM, N, cls="fadeIn d2")
  + T(560, 240, 0, "perut ← kurang darah", 20, MUTED, N, cls="fadeIn d3")
  + card(450, 285, "The Conversation", "Why do we get butterflies? (2017)", rot=-2, d="d4"), year="mode fight-or-flight", tr="pan")

# 3 NGF 58 orang
add("ngf", "NGF tinggi",
  T(400, 60, 0, "NGF: 58 orang baru jatuh cinta", 26, CREAM, N, cls="fadeIn")
  + f'<line x1="140" y1="300" x2="660" y2="300" stroke="{MUTED}" stroke-width="3"/>'
  + bar(250, 300, 200, 110, PINK, "jatuh cinta", "d1", "227")
  + bar(400, 300, 108, 110, MUTED, "lajang", "d2", "149")
  + bar(550, 300, 88, 110, TEAL, "lama bersama", "d3", "123")
  + card(470, 92, "Psychoneuroendocrinology", "Emanuele dkk., 2006", rot=3, d="d4")
  + T(130, 340, 0, "NGF, pg/ml", 14, MUTED, M, anchor="start", cls="fadeIn d2"), bg=NIGHT, tr="travel")

# 4 1-2 tahun kemudian normal
add("normal", "Kembali normal",
  T(240, 70, 0, "1–2 TAHUN", 40, GOLD, cls="zoomIn")
  + f'<line x1="110" y1="300" x2="370" y2="300" stroke="{MUTED}" stroke-width="3"/>'
  + bar(180, 300, 200, 80, MUTED, "dulu", "d1")
  + bar(300, 300, 100, 80, PINK, "kini", "d2")
  + f'<g class="fadeIn d2"><path d="M200 120q60-20 90 70" stroke="{GOLD}" stroke-width="5" fill="none"/><path d="M282 186l10 12 6-16z" fill="{GOLD}"/></g>'
  + person(520, 190, TEAL, .9, "bob", cls="pop d2") + person(610, 195, GOLD, .85, "bob", skirt=True, cls="pop d2")
  + heart(565, 110, .9, BRICK, "pop d3")
  + T(565, 350, 0, "masih bersama ✓", 22, CREAM, N, cls="fadeIn d4"), bg=NIGHT, tr="rise")

# 5 CTA
add("CTA", "CTA",
  T(400, 58, 0, "dari mabuk kepayang → rasa nyaman", 24, GOLD, N, cls="fadeIn")
  + house(400, 150, 1.1, "d1")
  + person(330, 180, TEAL, .6, "bob", cls="pop d1") + person(470, 182, GOLD, .58, "bob", skirt=True, cls="pop d1")
  + f'<rect x="170" y="250" width="460" height="64" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(400, 293, 0, "▶ Kimia Jatuh Cinta", 30, CREAM, cls="zoomIn d2")
  + T(400, 350, 0, "link di deskripsi ↓", 20, MUTED, N, cls="fadeIn d3")
  + lontar(690, 372, .55, "point", "slideR", "d3", flip=True), tr="iris")

open('scenes-short.html', 'w').write("\n".join(S))
tot = 0
for m in re.findall(r'data-text="([^"]*)"', "\n".join(S)):
    t = html.unescape(m); tot += len(t); print(len(t), t)
print("total", tot)
