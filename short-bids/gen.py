import sys; sys.path.insert(0, '../video18-gairah')
from gairah_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

def bird(x, y, s=1, d="d1", c=SKY):
    return (f'<g class="pop {d}"><g class="bob"><g transform="translate({x},{y}) scale({s})">'
            f'<ellipse cx="0" cy="0" rx="30" ry="22" fill="{c}"/>'
            f'<circle cx="24" cy="-16" r="15" fill="{c}"/>'
            f'<circle cx="29" cy="-19" r="3.5" fill="{DARK}"/>'
            f'<polygon points="38,-16 52,-12 38,-9" fill="{GOLD}"/>'
            f'<path d="M-8,-6 Q-30,-30 -40,-4 Q-24,4 -8,-6Z" fill="{CREAM}" opacity=".85"/>'
            f'<polygon points="-28,4 -50,10 -30,14" fill="{c}"/>'
            f'<line x1="-4" y1="20" x2="-6" y2="32" stroke="{GOLD}" stroke-width="3"/><line x1="8" y1="20" x2="10" y2="32" stroke="{GOLD}" stroke-width="3"/>'
            f'</g></g></g>')

# 1 hook: dia menunjuk burung, kamu main HP
add("hook", "Hook", STYLE
  + ignored(230, 190, PINK, .9, "", True, "!")
  + bubble(215, 80, 230, "Lihat burung itu!", 22, "", tail="l")
  + phubber(520, 190, TEAL, .9, "", False, True, True)
  + bird(430, 120, .9, "d1")
  + T(400, 345, 0, "KAMU JAWAB APA?", 44, GOLD, cls="zoomIn d1")
  + spark(330, 70, "d2", GOLD) + spark(470, 60, "d2", PINK), bg=NIGHT, tr="zoom")

# 2 angka: 86% vs 33%
add("angka", "86 vs 33", STYLE
  + bigpct(250, 175, "86%", "masih menikah", GREEN, "", 110)
  + bigpct(560, 175, "33%", "bercerai", RED, "d1", 110)
  + T(405, 160, 0, "vs", 34, MUTED, N, cls="fadeIn d1")
  + T(400, 60, 0, "MENANGGAPI AJAKAN KECIL", 28, GOLD, cls="fadeIn")
  + pill(400, 300, 300, "6 tahun kemudian", BG2, CREAM, 22, "d2")
  + card(120, 310, "Gottman Institute", "Gottman & DeClaire, 2001", rot=-2, d="d3"), bg=NIGHT, tr="pan")

# 3 bids: tiga bentuk ajakan
add("bids", "Bids", STYLE
  + T(400, 60, 0, "BIDS = ajakan untuk terhubung", 30, GOLD, cls="fadeIn")
  + icon_circle(190, 185, "", bubble(0, -10, 90, "lihat!", 18, ""), "komentar sepele", r=62)
  + icon_circle(400, 185, "d1", T(0, 14, 0, "😩", 44, CREAM), "keluhan", r=62)
  + icon_circle(610, 185, "d2", T(0, 14, 0, "🤝", 44, CREAM), "sentuhan", r=62)
  + T(400, 330, 0, "— psikolog John Gottman", 22, MUTED, N, cls="fadeIn d3"), tr="rise")

# 4 kunci: cukup menoleh
add("kunci", "Kunci", STYLE
  + ignored(200, 190, PINK, .85, "", True, "Lihat!")
  + tperson(440, 190, TEAL, .85, "d1", hair=DARK)
  + bubble(560, 95, 210, "oh iya, lucu ya 😄", 20, "d1", tail="l")
  + check(600, 200, 38, "d2")
  + bird(320, 80, .6, "d1")
  + T(400, 345, 0, "cukup MENOLEH", 34, GOLD, cls="zoomIn d2")
  + lontar(110, 372, .42, "point", "peek", "d3"), tr="iris")

# 5 CTA
add("CTA", "CTA",
  T(460, 70, 0, "menoleh 👀  atau  📱?", 30, CREAM, N, cls="fadeIn")
  + pill(460, 140, 340, "+4 kebiasaan kecil lainnya", GOLD, DARK, 22, "d1")
  + f'<rect x="245" y="200" width="430" height="70" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 246, 0, "▶ VIDEO LENGKAP", 30, CREAM, cls="zoomIn d1")
  + T(460, 305, 0, "link di atas", 22, GOLD, N, cls="fadeIn d2")
  + lontar(590, 372, .5, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S)); print(len(S))
