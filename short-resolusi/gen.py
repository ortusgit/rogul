import sys; sys.path.insert(0, '../video17-pola')
from pola_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

add("hook", "Hook", STYLE
  + badge2027(400, 130, "", .9)
  + spark(250, 90, "d1") + spark(560, 100, "d2", PINK, .8)
  + runner(270, 230, TEAL, .7, "d1") + runner(520, 230, PINK, .7, "d2")
  + T(400, 350, 0, "jangan sendirian", 30, GOLD, N, cls="fadeIn d3"), bg=NIGHT, tr="zoom")

add("studi", "Studi",
  T(400, 70, 0, "3.722 pasangan · Inggris", 30, GOLD, N, cls="fadeIn")
  + T(400, 105, 0, "usia 50+", 24, CREAM, N, cls="fadeIn d1")
  + dotgrid(140, 140, 48, 48, cols=12, gap=28, r=9, c_on=PINK)
  + couple(600, 200, .8, "d1")
  + card(150, 290, "JAMA Intern. Med. 2015", "Jackson, Steptoe & Wardle", rot=-2, d="d2"), tr="pan")

add("rokok", "Rokok",
  T(400, 64, 0, "perempuan perokok berhenti", 24, CREAM, N, cls="fadeIn")
  + cig(240, 140, .8, "")
  + bigpct(240, 250, "8%", "pasangan tetap merokok", MUTED, "d1", 90)
  + cig(560, 140, .8, "d2", broken=True)
  + bigpct(560, 250, "50%", "pasangan ikut berhenti", GOLD, "d2", 90), bg=NIGHT, tr="rise")

add("olahraga", "Olahraga",
  T(400, 64, 0, "jadi aktif berolahraga", 24, CREAM, N, cls="fadeIn")
  + couch(250, 150, PINK, .6, "")
  + bigpct(250, 262, "±26%", "pasangan tetap pasif", MUTED, "d1", 64)
  + runner(515, 105, TEAL, .45, "d2") + runner(585, 112, PINK, .45, "d2")
  + bigpct(550, 262, "±67%", "pasangan ikut aktif", GOLD, "d3", 64), tr="iris")

add("CTA", "CTA",
  T(460, 62, 0, "korelasi, bukan jaminan", 20, MUTED, N, cls="fadeIn")
  + checklist(285, 120, ["resolusi berdua"], 1, 300)
  + f'<rect x="245" y="185" width="430" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 237, 0, "▶ VIDEO LENGKAP", 30, CREAM, cls="zoomIn d2")
  + T(460, 300, 0, "pola hubunganmu", 22, GOLD, N, cls="fadeIn d2")
  + lontar(590, 372, .5, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S)); print(len(S))
