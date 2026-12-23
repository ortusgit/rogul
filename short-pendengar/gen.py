import sys; sys.path.insert(0, '../video14-ghosting')
from ghost_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

def opt(y, letter, txt, d, fill=BG2, col=CREAM):
    return (f'<g class="slideR {d}"><rect x="110" y="{y}" width="580" height="62" rx="14" fill="{fill}" stroke="{GOLD}" stroke-width="3"/>'
            + f'<circle cx="150" cy="{y+31}" r="22" fill="{GOLD}"/>' + T(150, y+40, 0, letter, 26, DARK, N)
            + T(190, y+39, 0, txt, 21, col, N, anchor="start") + '</g>')

# 1 hook: kabar baik + kamu jawab apa?
add("hook", "Hook",
  person(230, 250, PINK, 1.05, skirt=True)
  + bubble(250, 70, 300, "Aku naik jabatan! 🎉", 24, "")
  + qperson(570, 230, .95, TEAL, "d1", "?")
  + stamp(400, 335, 340, "JAWABANMU?", GOLD, 36, "d2", rot=-4), bg=NIGHT, tr="zoom")

# 2 opsi A/B/C
add("opsi", "Pilih",
  opt(60, "A", "“Wah, selamat.” (sambil main HP)", "")
  + opt(150, "B", "“Nanti makin sibuk dong?”", "d1")
  + opt(240, "C", "“Serius? Ceritain dong!”", "d2")
  + T(400, 350, 0, "pilih satu…", 22, MUTED, N, cls="fadeIn d3"), tr="pan")

# 3 jawaban: C
add("jawab", "Jawaban",
  opt(40, "A", "pasif", "", BG1, MUTED) + bigx(640, 71, 22, "d1")
  + opt(115, "B", "aktif tapi merusak", "", BG1, MUTED) + bigx(640, 146, 22, "d1")
  + opt(190, "C", "aktif-konstruktif", "d1", GREEN, DARK) + check(640, 221, 26, "d2")
  + card(150, 285, "J. Pers. Soc. Psychol.", "Gable dkk., 2006", rot=-2, d="d3")
  + lontar(560, 372, .42, "sign", "peek", "d3", sign="✓"), bg=NIGHT, tr="rise")

# 4 riset: kabar baik > kabar buruk, 2 bulan kemudian
add("riset", "Kabar baik",
  pill(250, 80, 250, "kabar baik 🎉", GOLD, DARK, 24, "")
  + pill(560, 80, 250, "kabar buruk 🌧", MUTED, CREAM, 24, "d1")
  + heart(250, 190, 1.3, BRICK) + T(250, 270, 0, "lebih menentukan", 22, GOLD, N, cls="zoomIn d1")
  + T(560, 335, 0, "dicek lagi", 22, CREAM, N, cls="fadeIn d2")
  + calendar(560, 215, n="2", lab="bulan", d="d2")
  + T(250, 330, 0, "79 pasangan", 22, CREAM, N, cls="fadeIn d3"), tr="iris")

# 5 CTA -> video #5
add("CTA", "CTA",
  f'<rect x="245" y="60" width="430" height="90" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 118, 0, "▶ VIDEO LENGKAP", 32, CREAM, cls="zoomIn d1")
  + T(460, 195, 0, "4 hal yang bikin", 24, GOLD, N, cls="fadeIn d1")
  + T(460, 228, 0, "pasangan bercerai", 24, GOLD, N, cls="fadeIn d2")
  + bubble(200, 270, 210, "ceritain dong!", 18, "")
  + lontar(560, 372, .55, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
