import sys; sys.path.insert(0, '../video13-keperawanan')
from perawan_kit import *
sys.path.insert(0, '../video12-tertarik')
from tarik_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: kamu penuh hati, crush bingung
add("hook", "Hook",
  person(200, 250, TEAL, 1.1) + heart(150, 80, .7, PINK, "beat") + heart(250, 60, .9, BRICK, "beat") + heart(205, 120, .5, PINK, "beat")
  + qperson(600, 250, 1.1, GOLD, "d1", "?")
  + T(600, 60, 0, "dia tahu?", 30, CREAM, cls="fadeIn d1")
  + stamp(400, 340, 420, "KEMUNGKINAN: BELUM", BRICK, 34, "d1", rot=-4), bg=NIGHT, tr="zoom")

# 2 Vorauer dkk. 2003: takut ditolak -> merasa kode sangat jelas
add("studi", "Vorauer 2003",
  T(200, 120, 0, "4", 120, GOLD, cls="zoomIn") + T(200, 170, 0, "studi", 26, CREAM, N, cls="fadeIn")
  + person(560, 250, TEAL, .9) + sweat(600, 140)
  + bubble(560, 70, 240, "kodeku jelas banget!", 20, "d1")
  + gauge(200, 260, "takut ditolak", .85, RED, "d2")
  + card(100, 300, "J. Pers. Soc. Psychol.", "Vorauer dkk., 2003", rot=-2, d="d3"), year="2003", tr="pan")

# 3 bias amplifikasi sinyal: yang dikira vs yang ditangkap
add("bias", "Bias",
  T(400, 50, 0, "kode yang kamu kirim…", 24, CREAM, N, cls="fadeIn")
  + gauge(400, 110, "yang kamu kira", .92, PINK, "", 420)
  + gauge(400, 190, "yang dia tangkap", .25, MUTED, "d1", 420)
  + stamp(400, 300, 520, "BIAS AMPLIFIKASI SINYAL", GOLD, 30, "d2", rot=-3)
  + lontar(630, 372, .4, "lup", "peek", "d3", flip=True), bg=NIGHT, tr="iris")

# 4 kita menahan diri; dia cuma melihat sikap biasa
add("tahan", "Menahan diri",
  person(190, 250, TEAL, .9) + padlock(190, 100, .8, "d1") + heart(190, 105, .35, PINK, "beat")
  + T(190, 355, 0, "menahan diri", 22, CREAM, N, cls="fadeIn d1")
  + arrowh(300, 180, 480, 180, GOLD, "d2", 6)
  + face(600, 150, 1.4, "happy", "d2")
  + bubble(600, 270, 220, "dia biasa aja 🙂", 20, "d3")
  + T(600, 355, 0, "yang dia lihat", 22, GOLD, N, cls="fadeIn d3"), tr="rise")

# 5 CTA -> video #9 limerence
add("CTA", "CTA",
  f'<rect x="245" y="60" width="430" height="90" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 118, 0, "▶ VIDEO LENGKAP", 32, CREAM, cls="zoomIn d1")
  + T(460, 195, 0, "Crush bikin kamu gila?", 24, GOLD, N, cls="fadeIn d1")
  + T(460, 228, 0, "Ini namanya limerence", 22, GOLD, N, cls="fadeIn d2")
  + heart(150, 190, 1.2, PINK, "beat")
  + lontar(560, 372, .55, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
