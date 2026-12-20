import sys; sys.path.insert(0, '../video12-tertarik')
from tarik_kit import *
sys.path.insert(0, '../video13-keperawanan'); from perawan_kit import couple, bigx, check
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

def ghost(x, y, s=1, d="d1", c=CREAM, cls="floatY"):
    """Hantu kartun (ghosting)."""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="{cls}">'
            f'<path d="M-46 40V-10a46 46 0 0 1 92 0V40l-15-14-16 14-15-14-15 14-15-14z" fill="{c}" opacity=".92" stroke="{DARK}" stroke-width="4"/>'
            f'<ellipse cx="-16" cy="-8" rx="7" ry="10" fill="{DARK}"/><ellipse cx="16" cy="-8" rx="7" ry="10" fill="{DARK}"/>'
            f'<ellipse cx="0" cy="16" rx="8" ry="10" fill="{DARK}"/></g></g></g>')

# 1 hook: chatmu tak dibalas, dia memudar jadi hantu
add("hook", "Hook",
  phone(235, 175, 1.3, "", -6, "dibaca ✓✓", glow=False)
  + chat(450, 45, 230, "kamu di mana?", "21.03", "", True)
  + chat(450, 105, 230, "halo?? 🥺", "23.40", "d1", True)
  + f'<g class="fadeOut">{person(610, 280, PINK, .9, skirt=True)}</g>'
  + ghost(610, 230, 1.1, "d3")
  + stamp(420, 345, 360, "MENGHILANG", BRICK, 40, "d2", rot=-4), bg=NIGHT, tr="zoom")

# 2 Freedman dkk.: 1 dari 4 di-ghosting, 1 dari 5 pernah ghosting
ppl = "".join(person(150 + i * 52, 235, (MUTED if i == 0 else TEAL), .5, cls="d1") for i in range(4))
ppl2 = "".join(person(460 + i * 52, 235, (GOLD if i == 0 else TEAL), .45, cls="d2") for i in range(5))
add("angka", "Freedman 2019",
  T(230, 130, 0, "1 dari 4", 50, GOLD, cls="zoomIn") + ppl + ghost(150, 170, .4, "d1")
  + T(230, 300, 0, "pernah di-ghosting", 22, CREAM, N, cls="fadeIn d1")
  + T(565, 130, 0, "1 dari 5", 50, PINK, cls="zoomIn d2") + ppl2
  + T(565, 300, 0, "pernah ghosting", 22, CREAM, N, cls="fadeIn d2")
  + card(300, 20, "J. Soc. Pers. Relat.", "Freedman dkk., 2019", rot=-2, d="d3"), tr="pan")

# 3 alasan: bukan benci, tapi lebih mudah
add("alasan", "Alasan",
  pill(260, 80, 220, "benci", BRICK, CREAM, 30, "") + bigx(260, 80, 40, "d1")
  + pill(270, 190, 250, "lebih mudah", GREEN, DARK, 30, "d1") + check(420, 190, 26, "d2")
  + person(570, 270, TEAL, .85) + sweat(610, 160)
  + bubble(560, 70, 230, "kita perlu bicara…", 20, "d2")
  + T(500, 365, 0, "putus langsung = canggung", 20, MUTED, N, cls="fadeIn d3")
  + card(130, 280, "Imagin. Cogn. Pers.", "LeFebvre dkk., 2019", rot=2, d="d3"), bg=NIGHT, tr="iris")

# 4 twist: percaya "jodoh pasti cocok" -> lebih menganggap ghosting wajar
add("jodoh", "Destiny",
  heart(210, 110, 1.1, PINK, "beat") + T(210, 118, 0, "JODOH", 26, CREAM, cls="zoomIn")
  + T(210, 210, 0, "“kalau jodoh,", 22, GOLD, N, cls="fadeIn d1") + T(210, 240, 0, "pasti cocok”", 22, GOLD, N, cls="fadeIn d1")
  + arrowh(320, 160, 430, 160, GOLD, "d2", 6)
  + ghost(560, 120, 1.0, "d2")
  + gauge(560, 245, "anggap ghosting wajar", .82, RED, "d2")
  + stamp(420, 335, 430, "LEBIH SERING GHOSTING", BRICK, 30, "d3", rot=-3)
  + lontar(130, 372, .32, "lup", "peek", "d3"), tr="rise")

# 5 CTA -> video #14 besok 17.00
add("CTA", "CTA",
  f'<rect x="245" y="60" width="430" height="90" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 118, 0, "▶ BESOK 17.00", 34, CREAM, cls="zoomIn d1")
  + T(460, 195, 0, "Kenapa di-ghosting", 24, GOLD, N, cls="fadeIn d1")
  + T(460, 228, 0, "terasa begitu sakit?", 24, GOLD, N, cls="fadeIn d2")
  + ghost(160, 200, .8, "")
  + lontar(560, 372, .55, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
