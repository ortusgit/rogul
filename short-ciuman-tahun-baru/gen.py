import sys; sys.path.insert(0, '../video17-pola')
from pola_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

def clock(x, y, r=70, d="", c=CREAM):
    """Jam dinding menunjuk tepat 12."""
    ticks = "".join(f'<line x1="0" y1="{-r+8}" x2="0" y2="{-r+18}" stroke="{DARK}" stroke-width="5" transform="rotate({i*30})"/>' for i in range(12))
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><circle r="{r}" fill="{c}" stroke="{GOLD}" stroke-width="8"/>{ticks}'
            f'<line x1="0" y1="0" x2="0" y2="{-r*0.55:.0f}" stroke="{DARK}" stroke-width="8" stroke-linecap="round"/>'
            f'<line x1="0" y1="0" x2="0" y2="{-r*0.8:.0f}" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>'
            f'<circle r="7" fill="{DARK}"/></g></g>')

def column(x, y, s=1, d="d1", c="#cdbfa8"):
    """Pilar Romawi sederhana."""
    fl = "".join(f'<line x1="{-22+i*11}" y1="-70" x2="{-22+i*11}" y2="70" stroke="#a8977d" stroke-width="3"/>' for i in range(5))
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><rect x="-40" y="-90" width="80" height="20" rx="4" fill="{c}"/>'
            f'<rect x="-30" y="-70" width="60" height="140" fill="{c}"/>{fl}<rect x="-40" y="70" width="80" height="20" rx="4" fill="{c}"/></g></g>')

def cloud(x, y, s=1, d="d1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="floatY">'
            f'<circle cx="-24" cy="0" r="22" fill="{MUTED}"/><circle cx="4" cy="-12" r="28" fill="{MUTED}"/><circle cx="30" cy="2" r="20" fill="{MUTED}"/>'
            + "".join(f'<line x1="{-20+i*18}" y1="28" x2="{-26+i*18}" y2="46" stroke="{SKY}" stroke-width="4" stroke-linecap="round"/>' for i in range(4))
            + '</g></g></g>')

# 1 hook: tengah malam + pasangan + kembang api
add("hook", "Hook",
  clock(400, 120, 66, "")
  + spark(250, 90, "d1") + spark(560, 80, "d2", PINK, .9) + spark(640, 200, "d2", GOLD, .7) + spark(160, 220, "d1", PINK, .7)
  + couple(400, 262, .75, "d1")
  + heart(400, 205, .5, RED)
  + T(400, 360, 0, "00.00 — cium?", 30, GOLD, N, cls="fadeIn d3"), bg=NIGHT, tr="zoom")

# 2 koran 1863: langsung tahun besar
add("koran", "Koran",
  T(250, 130, 0, "1863", 110, GOLD, cls="zoomIn")
  + doc(140, 170, 220, 150, "NEW-YORK TIMES", ["3 Januari 1863", "pesta imigran", "Jerman"], "d1", rot=-3)
  + tperson(540, 170, TEAL, .8, "d1", hair=DARK)
  + tperson(625, 170, PINK, .8, "d2", hair=GOLD, skirt=True)
  + bubble(585, 55, 220, "Prost Neujahr!", 22, "d2")
  + heart(583, 120, .45, RED), bg=NIGHT, tr="pan")

# 3 takhayul: bersama -> hati, sendiri -> mendung
add("takhayul", "Takhayul",
  T(400, 60, 0, "cerita rakyat Jerman & Inggris", 22, MUTED, N, cls="fadeIn")
  + tperson(205, 185, TEAL, .75, "", hair=DARK) + tperson(285, 185, PINK, .75, "", hair=GOLD, skirt=True)
  + heart(245, 105, .6, RED)
  + T(245, 340, 0, "tahun penuh cinta?", 20, GOLD, N, cls="fadeIn d1")
  + tperson(560, 185, TEAL, .75, "d2", hair=DARK)
  + cloud(560, 95, .9, "d2")
  + T(560, 340, 0, "tahun sepi?", 20, MUTED, N, cls="fadeIn d2"), tr="rise")

# 4 Romawi: klaim tanpa bukti
add("romawi", "Romawi",
  column(230, 200, 1, "")
  + T(230, 330, 0, "Saturnalia?", 26, CREAM, N, cls="fadeIn")
  + bigx(230, 200, 80, "d1")
  + stamp(480, 170, 250, "BUKTI: BELUM ADA", BRICK, 23, "d2", rot=-5), bg=NIGHT, tr="iris")

# 5 CTA
add("CTA", "CTA",
  heart(330, 100, .7, RED) + T(330, 160, 0, "tim ciuman", 22, CREAM, N, cls="fadeIn")
  + zzz(560, 90, .8, "") + T(560, 160, 0, "tim tidur", 22, CREAM, N, cls="fadeIn")
  + f'<rect x="245" y="185" width="430" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 237, 0, "▶ VIDEO LENGKAP", 30, CREAM, cls="zoomIn d1")
  + T(460, 300, 0, "sejarah ciuman", 22, GOLD, N, cls="fadeIn d2")
  + lontar(590, 372, .5, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S)); print(len(S))
