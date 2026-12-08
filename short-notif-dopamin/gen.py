import sys, re, html; sys.path.insert(0, '../video08-kimia-cinta')
from cinta_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: notif + jantung + otak menyala (visual paling mencolok langsung)
add("hook", "Hook",
  phone(200, 190, 1.7, "", rot=-8, txt="dia: hai 🙂")
  + heart(420, 120, 1.9, BRICK, "beat")
  + brain(560, 220, .9, "", glow=((-20, 10, GOLD), (30, -20, GOLD)))
  + T(420, 330, 0, "DOPAMIN", 54, GOLD, cls="zoomIn d1")
  + sweat(470, 60, "d2")
  + lontar(690, 372, .5, "sign", "peek", "d2", sign="!", flip=True), bg=NIGHT, tr="zoom")

# 2 zat kimia "ingin"
add("ingin", "Zat kimia ingin",
  T(400, 58, 0, "zat kimia INGIN", 34, GOLD, cls="zoomIn")
  + f'<line x1="150" y1="300" x2="650" y2="300" stroke="{MUTED}" stroke-width="3"/>'
  + bar(280, 300, 190, 120, GOLD, "menunggu ⏳", "d1", "↑↑")
  + bar(520, 300, 60, 120, MUTED, "sudah dapat ✓", "d2", "↓")
  + card(440, 100, "Neuron / Annu. Rev. Psych.", "Schultz; Berridge", rot=3, d="d3")
  + lontar(110, 372, .55, "point", "peek", "d3"), tr="pan")

# 3 ketidakpastian
add("acak", "Tidak pasti",
  chat(260, 90, 250, "dia ✓✓", "1 menit", "d1")
  + chat(270, 150, 250, "dia ✓✓", "3 jam…", "d2")
  + chat(250, 210, 250, "dia ✓✓", "?", "d3")
  + f'<g class="fadeIn d2"><path d="M440 300q90-200 120-200t120 200" stroke="{GOLD}" stroke-width="6" fill="none"/>'
    f'<line x1="430" y1="300" x2="700" y2="300" stroke="{MUTED}" stroke-width="3"/></g>'
  + T(560, 330, 0, "peluang 50:50 = sinyal terkuat", 17, CREAM, N, cls="fadeIn d3")
  + T(560, 88, 0, "50%", 26, GOLD, cls="zoomIn d3")
  + card(110, 260, "Science", "Fiorillo, Tobler & Schultz 2003", rot=-2, d="d4"), year="studi pada monyet", bg=NIGHT, tr="travel")

# 4 norepinefrin
add("nore", "Norepinefrin",
  person(260, 150, TEAL, 1.1, "shake")
  + heart(260, 230, .8, BRICK, "beat")
  + sweat(215, 120, "d1") + sweat(310, 110, "d2")
  + moon(560, 80, 1, "d2")
  + f'<g transform="translate(560 220)"><g class="pop d3"><rect x="-110" y="-40" width="220" height="80" rx="14" fill="{BG2}" stroke="{MUTED}" stroke-width="3"/>'
    f'<text y="-6" text-anchor="middle" {M} font-size="24" fill="{GOLD}">02:47</text><text y="24" text-anchor="middle" {N} font-size="16" fill="{CREAM}">masih melek 👀</text></g></g>'
  + molecule(560, 315, "norepinefrin", PINK, "d4", s=.8), bg=NIGHT, tr="rise")

# 5 CTA ke video #8
add("CTA", "CTA",
  T(400, 62, 0, "HARI INI 17.00 WIB", 28, GOLD, M, cls="zoomIn")
  + f'<rect x="150" y="86" width="500" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(400, 140, 0, "Kimia Jatuh Cinta", 34, CREAM, cls="fadeIn d1")
  + molecule(250, 225, "dopamin", GOLD, "d1") + molecule(400, 225, "norepinefrin", PINK, "d2", size=15) + molecule(550, 225, "oksitosin", TEAL, "d2")
  + f'<g transform="translate(400 335)"><g class="pop d3"><rect x="-150" y="-26" width="300" height="46" rx="23" fill="{BRICK}"/><text y="5" text-anchor="middle" {N} font-size="20" fill="{CREAM}">▶ video lengkap di channel</text></g></g>'
  + lontar(680, 372, .6, "point", "slideR", "d3", flip=True), tr="iris")

open('scenes-short.html', 'w').write("\n".join(S))
tot = 0
for m in re.findall(r'data-text="([^"]*)"', "\n".join(S)):
    t = html.unescape(m); tot += len(t); print(len(t), t)
print("total", tot)
