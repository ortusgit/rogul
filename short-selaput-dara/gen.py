import sys; sys.path.insert(0, '../video10-patah-hati')
from ph_kit import *
from ciuman_kit import dotgrid
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

def padlock(x, y, s=1, d="", c=GOLD):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="shake">'
            f'<path d="M-38-20v-30a38 38 0 0 1 76 0v30" fill="none" stroke="{MUTED}" stroke-width="14"/>'
            f'<rect x="-60" y="-24" width="120" height="96" rx="16" fill="{c}" stroke="{DARK}" stroke-width="5"/>'
            f'<circle cy="16" r="12" fill="{DARK}"/><rect x="-5" y="18" width="10" height="28" fill="{DARK}"/></g></g></g>')
def bigx(x, y, r=70, d="d1", c=RED):
    return (f'<g transform="translate({x} {y})"><g class="zoomIn {d}"><path d="M{-r} {-r}L{r} {r}M{r} {-r}L{-r} {r}" stroke="{c}" stroke-width="16" stroke-linecap="round"/></g></g>')
def ringshape(x, y, d="d1", c=PINK):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><g class="bob"><circle r="62" fill="{c}"/><circle r="30" fill="{BG1}"/></g></g></g>')
def crescent(x, y, d="d1", c=PINK):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><g class="bob"><path d="M-62 0a62 62 0 0 0 124 0a62 62 0 0 0 -124 0z" fill="{c}"/>'
            f'<ellipse cy="-14" rx="40" ry="38" fill="{BG1}"/></g></g></g>')

# 1 hook: gembok "segel" dicoret + MITOS
add("hook", "Hook",
  padlock(400, 195, 1.2) + bigx(400, 200, 80, "d1")
  + T(400, 62, 0, "\u201cSEGEL\u201d?", 40, CREAM, cls="zoomIn")
  + stamp(400, 330, 260, "MITOS", RED, 44, "d1", rot=-6)
  + lontar(160, 372, .5, "sign", "peek", "d2", sign="?"), bg=NIGHT, tr="zoom")

# 2 bentuk: cincin / bulan sabit, sudah berlubang, lentur
add("bentuk", "Bentuk",
  ringshape(220, 160, "") + T(220, 260, 0, "cincin", 24, CREAM, N, cls="fadeIn")
  + crescent(450, 160, "d1") + T(450, 260, 0, "bulan sabit", 24, CREAM, N, cls="fadeIn d1")
  + pill(330, 320, 300, "sudah berlubang sejak lahir", GOLD, DARK, 20, "d2")
  + T(640, 150, 0, "\u2194", 70, TEAL, cls="zoomIn d2") + T(640, 205, 0, "lentur", 26, TEAL, N, cls="fadeIn d2")
  + T(640, 235, 0, "setelah pubertas", 18, MUTED, N, cls="fadeIn d2"), year="ilustrasi skematis", tr="pan")

# 3 data: 52% tanpa perubahan; 2 dari 36 remaja hamil
add("data", "Data",
  T(220, 140, 0, "52%", 100, GOLD, cls="zoomIn")
  + T(220, 185, 0, "tanpa perubahan", 22, CREAM, N, cls="fadeIn")
  + T(220, 212, 0, "apa pun", 22, CREAM, N, cls="fadeIn")
  + dotgrid(440, 70, 36, 2, cols=6, gap=34, r=12, c_on=RED)
  + T(525, 295, 0, "2 dari 36 remaja hamil", 20, CREAM, N, cls="fadeIn d2")
  + card(120, 285, "Reproductive Health", "Mishori dkk., 2019", rot=-2, d="d3"), year="tinjauan 2019", bg=NIGHT, tr="iris")

# 4 WHO & PBB: hapus tes keperawanan
add("who", "WHO",
  f'<g class="pop"><circle cx="230" cy="170" r="90" fill="{SKY}" stroke="{CREAM}" stroke-width="5"/></g>'
  + T(230, 165, 0, "WHO", 44, DARK, cls="zoomIn") + T(230, 200, 0, "+ badan PBB", 20, DARK, N, cls="fadeIn")
  + f'<g class="pop d1"><rect x="420" y="70" width="230" height="200" rx="10" fill="{CREAM}" stroke="{DARK}" stroke-width="4"/></g>'
  + T(535, 120, 0, "TES", 30, DARK, cls="fadeIn d1") + T(535, 155, 0, "KEPERAWANAN", 24, DARK, cls="fadeIn d1")
  + bigx(535, 200, 40, "d2")
  + stamp(400, 330, 380, "TAK ADA DASAR ILMIAH", RED, 28, "d2", rot=-3)
  + card(100, 22, "Pernyataan antarlembaga", "WHO dkk., 2018", rot=2, d="d3"), tr="rise")

# 5 CTA: besok video lengkap
add("CTA", "CTA",
  f'<rect x="245" y="60" width="430" height="90" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 118, 0, "\u25b6 BESOK 17.00", 32, CREAM, cls="zoomIn d1")
  + T(460, 195, 0, "Mitos darah malam pertama:", 22, GOLD, N, cls="fadeIn d1")
  + T(460, 228, 0, "dari mana asalnya?", 22, GOLD, N, cls="fadeIn d2")
  + calendar(165, 200, "19", "Des", "d1")
  + lontar(570, 372, .55, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
