import sys; sys.path.insert(0, '../video11-menikah')
from nikah_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))
def bubble(x, y, w, txt, d="d1", c=CREAM, col=DARK, size=24, cls="pop"):
    return (f'<g class="{cls} {d}"><rect x="{x-w/2}" y="{y-32}" width="{w}" height="60" rx="20" fill="{c}"/>'
            f'<path d="M{x-12} {y+26}l-4 18 22-18z" fill="{c}"/>'
            f'<text x="{x}" y="{y+8}" text-anchor="middle" {N} font-size="{size}" fill="{col}">{txt}</text></g>')
def xout(x, y, w, d):
    return f'<g class="strike {d}"><line x1="{x-w/2}" y1="{y-6}" x2="{x+w/2}" y2="{y-6}" stroke="{BRICK}" stroke-width="7"/></g>'

# 1 hook: "terserah" -> kamu pilih -> dia cemberut
add("hook", "Hook",
  person(220, 190, PINK, 1.15, "bob", skirt=True)
  + bubble(220, 70, 230, "terserah…", "", CREAM, DARK, 30)
  + person(560, 190, TEAL, 1.15, "bob")
  + bubble(560, 70, 190, "bakso ya?", "d1", SKY, DARK, 26)
  + face(300, 150, .7, "sad", "d2", PINK)
  + stamp(400, 330, 380, "BUKAN TERSERAH", BRICK, 32, "d2", rot=-4), bg=NIGHT, tr="zoom")

# 2 menghindari beda pendapat
add("hindar", "Hindari beda pendapat",
  person(200, 180, PINK, 1.0, "bob", skirt=True)
  + f'<g class="fadeIn d1"><rect x="110" y="60" width="180" height="44" rx="12" fill="{BG2}"/></g>'
  + T(200, 90, 0, "aku mau sate…", 20, MUTED, N, cls="fadeIn d1") + xout(200, 90, 160, "d1")
  + pill(530, 110, 330, "beda pendapat = bahaya?", GOLD, DARK, 22, "d1")
  + T(530, 190, 0, "keyakinan ini →", 22, CREAM, N, cls="fadeIn d2")
  + crack_heart(530, 250, .9, "d2")
  + card(450, 300, "The Family Journal", "Zagefka & Bahul, 2021", rot=-2, d="d3"), tr="pan")

# 3 pola mendesak-menarik diri
add("pola", "Demand-withdraw",
  person(230, 190, TEAL, 1.05, "bob")
  + bubble(230, 70, 210, "kenapa sih?!", "", BRICK, CREAM, 24)
  + arrow(300, 210, 430, 210, BRICK, "d1")
  + f'<g transform="translate(560 0)"><g class="fadeIn d1">' + person(0, 190, PINK, 1.05, "", skirt=True) + '</g></g>'
  + blockbtn(560, 70, "DIAM", "d1", MUTED)
  + counter_badge(665, 250, "74", "d2", GOLD)
  + T(520, 345, 0, "74 studi: keintiman turun", 20, CREAM, N, cls="fadeIn d2")
  + card(95, 300, "Communication Monographs", "Schrodt dkk., 2014", rot=-3, d="d3"), bg=NIGHT, tr="travel")

# 4 solusi: dua pilihan + tanya perasaan
add("solusi", "Solusi",
  T(400, 50, 0, "jangan main tebak", 30, GOLD, F, cls="fadeIn")
  + pill(270, 130, 200, "🍜 bakso", SKY, DARK, 28, "")
  + T(400, 138, 0, "atau", 24, CREAM, N, cls="fadeIn d1")
  + pill(530, 130, 200, "🍢 sate", GOLD, DARK, 28, "d1")
  + bubble(400, 245, 470, "capek, atau kesal sama aku?", "d2", CREAM, DARK, 24)
  + heart(400, 330, .9, PINK, "beat")
  + lontar(700, 372, .55, "lup", "peek", "d3", flip=True), tr="rise")

# 5 CTA
add("CTA", "CTA",
  T(400, 70, 0, "tanda bahaya saat bertengkar", 26, GOLD, N, cls="fadeIn")
  + f'<rect x="150" y="110" width="500" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(400, 162, 0, "▶ VIDEO LENGKAP", 34, CREAM, cls="zoomIn d1")
  + T(400, 240, 0, "Konflik Rumah Tangga Itu Normal", 22, MUTED, N, cls="fadeIn d2")
  + T(400, 275, 0, "link di deskripsi", 20, MUTED, N, cls="fadeIn d2")
  + lontar(640, 372, .6, "point", "slideR", "d2", flip=True), tr="iris")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
