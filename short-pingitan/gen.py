import sys; sys.path.insert(0, '../video16-phubbing')
from phub_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))
BATIK = "#8b5a2b"

def bride(x, y, s=1, d="", c=GOLD, sad=False):
    """Calon pengantin perempuan: kebaya + sanggul."""
    mouth = (f'<path d="M-8 18q8-6 16 0" stroke="{DARK}" stroke-width="3" fill="none"/>' if sad
             else f'<path d="M-8 14q8 6 16 0" stroke="{DARK}" stroke-width="3" fill="none"/>')
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="bob {d}">'
            f'<circle cx="0" cy="-30" r="17" fill="{DARK}"/><circle r="32" fill="{CREAM}"/>'
            f'<path d="M-30-8q2-30 30-30t30 30q-14-16-30-16t-30 16z" fill="{DARK}"/>'
            f'<path d="M-34 36h68l14 104h-96z" fill="{c}"/><path d="M-36 96h72l6 44h-84z" fill="{BATIK}"/>'
            f'<path d="M-20 100q8 10 0 20M0 100q8 10 0 20M20 100q8 10 0 20" stroke="{GOLD}" stroke-width="3" fill="none"/>'
            f'<circle cx="-10" cy="0" r="4" fill="{DARK}"/><circle cx="10" cy="0" r="4" fill="{DARK}"/>{mouth}</g></g>')

def window(x, y, w=170, h=200, d="d1", bars=True):
    b = "".join(f'<rect x="{-w/2 + i * w / 5 - 3}" y="{-h/2}" width="6" height="{h}" fill="{BATIK}"/>' for i in range(1, 5)) if bars else ""
    return (f'<g transform="translate({x} {y})"><g class="pop {d}">'
            f'<rect x="{-w/2-14}" y="{-h/2-14}" width="{w+28}" height="{h+28}" rx="6" fill="#6b4226" stroke="{DARK}" stroke-width="4"/>'
            f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="#1c1412"/>'
            f'<path d="M{-w/2-24} {-h/2-14}l{w/2+24}-40l{w/2+24} 40z" fill="{BRICK}" stroke="{DARK}" stroke-width="4"/></g></g>'), b

def icon(x, y, sym, lab, d, c=GOLD):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><circle r="58" fill="{BG2}" stroke="{c}" stroke-width="5"/>{sym}'
            f'<text y="92" text-anchor="middle" {N} font-size="20" fill="{CREAM}">{lab}</text></g></g>')

SHIELD = f'<path d="M0-34l28 10v18q0 26-28 38q-28-12-28-38v-18z" fill="{TEAL}"/><path d="M-11 0l8 9 15-17" stroke="{CREAM}" stroke-width="6" fill="none" stroke-linecap="round"/>'
BOWL = (f'<path d="M-34-4h68q-4 34-34 34t-34-34z" fill="{CREAM}"/><ellipse cy="-4" rx="34" ry="8" fill="#e9dcb8"/>'
        f'<circle cx="-10" cy="-10" r="5" fill="{GOLD}"/><circle cx="6" cy="-12" r="4" fill="{GOLD}"/><circle cx="16" cy="-8" r="4" fill="{GOLD}"/>')

add("hook", "Hook",
  person(170, 120, TEAL, .85)
  + bride(630, 120, .85, "d1")
  + f'<g transform="translate(400 190)"><g class="zoomIn d1"><rect x="-14" y="-150" width="28" height="270" rx="6" fill="{BRICK}" stroke="{DARK}" stroke-width="4"/></g></g>'
  + calendar(400, 120, "30", "hari", "d2", BRICK)
  + T(400, 250, 0, "tanpa bertemu", 26, CREAM, N, cls="fadeIn d2")
  + stamp(400, 320, 260, "SANGGUP?", GOLD, 36, "d3", rot=-4), bg=NIGHT, tr="zoom")

w, b = window(240, 170, d="")
add("pingit", "Pingitan",
  w + bride(240, 150, .7, "d1", sad=True) + f'<g transform="translate(0 0)"><g class="fadeIn d1">{b.replace("x=\"", "x=\"").replace("<rect x=\"", "<rect transform=\"translate(240 170)\" x=\"")}</g></g>'
  + person(560, 150, TEAL, .7, cls="d2") + bigx(560, 210, 50, "d2")
  + T(560, 75, 0, "PINGITAN", 36, GOLD, cls="zoomIn")
  + T(560, 320, 0, "dulu 1–2 bulan", 30, BRICK, N, cls="zoomIn d3"), tr="pan")

add("alasan", "Alasan",
  icon(180, 120, SHIELD, "\"perlindungan\"", "")
  + icon(400, 120, BOWL, "lulur & mutih", "d1")
  + icon(620, 120, heart(0, 0, 1.1, PINK, "beat"), "rindu", "d2", PINK)
  + T(400, 310, 0, "versi tradisi Jawa", 22, MUTED, N, cls="fadeIn d3"), bg=NIGHT, tr="rise")

w2, b2 = window(250, 170, d="")
add("kartini", "Kartini",
  w2 + bride(250, 150, .7, "d1", c=SKY, sad=True) + f'<g class="fadeIn d1">{b2.replace("<rect x=\"", "<rect transform=\"translate(250 170)\" x=\"")}</g>'
  + T(560, 110, 0, "12", 110, GOLD, cls="zoomIn d1")
  + T(560, 150, 0, "tahun", 26, CREAM, N, cls="fadeIn d1")
  + T(560, 230, 0, "Kartini dipingit", 28, CREAM, N, cls="fadeIn d2")
  + T(560, 275, 0, "bertahun-tahun", 30, BRICK, N, cls="zoomIn d3"), tr="iris")

add("CTA", "CTA",
  bubble(400, 70, 360, "kamu mau dipingit?", 22, "")
  + T(400, 140, 0, "sekarang: beberapa hari", 22, GOLD, N, cls="fadeIn d1")
  + f'<rect x="245" y="170" width="430" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 222, 0, "▶ VIDEO LENGKAP", 30, CREAM, cls="zoomIn d1")
  + T(460, 288, 0, "sejarah pernikahan", 22, GOLD, N, cls="fadeIn d2")
  + lontar(590, 372, .5, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S)); print(len(S))
