import sys; sys.path.insert(0, '../video17-pola')
from pola_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

def zipmouth(x, y, s=1, d="d1"):
    """Ritsleting menutup mulut (dipasang di atas wajah tperson)."""
    teeth = "".join(f'<path d="M{-16+i*6} -4v8" stroke="{DARK}" stroke-width="2.5"/>' for i in range(6))
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<rect x="-20" y="-6" width="40" height="12" rx="5" fill="{MUTED}"/>{teeth}'
            f'<rect x="16" y="-8" width="9" height="16" rx="3" fill="{GOLD}"/></g></g>')

def steam(x, y, d="d1"):
    return "".join(f'<path d="M{x+i*22} {y}q-12 -18 0 -36q12 -18 0 -36" stroke="{CREAM}" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7" class="floatY {d}"/>' for i in range(3))

# 1 hook: satu bicara, satu "iya deh" dengan mulut terkunci
add("hook", "Hook",
  tperson(250, 170, BRICK, 1, "", hair=DARK, lab="")
  + bubble(250, 60, 230, "Pokoknya begini!", 22, "", fill=RED, col=CREAM)
  + tperson(560, 170, TEAL, 1, "d1", hair=GOLD, skirt=True)
  + zipmouth(560, 182, 1, "d2")
  + bubble(560, 60, 170, "iya deh…", 22, "d2")
  + T(400, 350, 0, "pura-pura setuju?", 32, GOLD, N, cls="fadeIn d3"), bg=NIGHT, tr="zoom")

# 2 angka: langsung 4x
add("angka", "Angka",
  T(260, 200, 0, "4×", 170, RED, cls="zoomIn")
  + T(260, 260, 0, "risiko meninggal", 26, CREAM, N, cls="fadeIn d1")
  + T(260, 292, 0, "dalam 10 tahun", 22, MUTED, N, cls="fadeIn d1")
  + tperson(560, 150, TEAL, .95, "d1", hair=GOLD, skirt=True, lab="istri memendam")
  + zipmouth(560, 162, .95, "d2"), tr="rise")

# 3 studi: Framingham + beda pendapat tidak terkait
add("studi", "Studi",
  T(400, 64, 0, "3.682 orang dewasa · AS", 28, GOLD, N, cls="fadeIn")
  + dotgrid(130, 100, 48, 48, cols=12, gap=26, r=9, c_on=TEAL)
  + T(590, 140, 0, "sering beda pendapat", 22, CREAM, N, cls="fadeIn d1")
  + T(590, 180, 0, "tidak terkait", 26, GREEN, N, cls="zoomIn d1")
  + T(590, 240, 0, "memendam pendapat", 22, CREAM, N, cls="fadeIn d2")
  + T(590, 280, 0, "4× (perempuan)", 26, RED, N, cls="zoomIn d2")
  + card(140, 270, "Psychosom. Med. 2007", "Eaker dkk. · Framingham", rot=-2, d="d2"), bg=NIGHT, tr="pan")

# 4 jujur: korelasi, tapi tekanan menumpuk
add("jujur", "Jujur",
  stamp(470, 80, 360, "KORELASI ≠ SEBAB", BRICK, 32, "", rot=-4)
  + thermo(230, 250, .9, "d1", .9)
  + steam(205, 165, "d1")
  + T(530, 230, 0, "memendam terus", 28, CREAM, N, cls="fadeIn d2")
  + T(530, 270, 0, "bukan solusi", 30, GOLD, N, cls="zoomIn d2"), tr="iris")

# 5 CTA
add("CTA", "CTA",
  T(460, 70, 0, "kapan terakhir kamu", 22, CREAM, N, cls="fadeIn")
  + T(460, 100, 0, "pura-pura setuju?", 24, GOLD, N, cls="fadeIn")
  + f'<rect x="245" y="175" width="430" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 227, 0, "▶ VIDEO LENGKAP", 30, CREAM, cls="zoomIn d1")
  + T(460, 290, 0, "bertengkar yang sehat", 22, GOLD, N, cls="fadeIn d2")
  + lontar(590, 372, .5, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S)); print(len(S))
