import sys; sys.path.insert(0, '../video10-patah-hati')
from ph_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

# 1 hook: kamu (api cemburu) vs foto mantan pasangan + cap
add("hook", "Hook",
  person(200, 250, TEAL, 1.1, "bob") + flame(200, 95, .8, "")
  + photo(560, 150, 1.2, "", rot=8, lab="mantannya")
  + T(560, 245, 0, "putus 5 tahun lalu…", 20, MUTED, N, cls="fadeIn d1")
  + arrowh(280, 150, 470, 150, BRICK, "d1", 7)
  + stamp(450, 335, 420, "CEMBURU RETROAKTIF", BRICK, 30, "d1", rot=-4), bg=NIGHT, tr="zoom")

# 2 lingkaran setan: Facebook -> cemburu -> cek -> cemburu
add("loop", "Lingkaran",
  T(320, 60, 0, "308 mahasiswa", 36, GOLD, cls="zoomIn")
  + profile(400, 215, .7, "d1", rot=0, name="pasanganmu")
  + pill(190, 150, 200, "makin lama online", SKY, DARK, 20, "d1")
  + pill(610, 150, 170, "makin cemburu", BRICK, CREAM, 22, "d2")
  + pill(610, 300, 170, "makin ngecek", GOLD, DARK, 22, "d2")
  + pill(190, 300, 200, "makin cemburu lagi", BRICK, CREAM, 20, "d3")
  + arrowh(300, 150, 515, 150, CREAM, "d2", 5) + arrowh(610, 175, 610, 270, CREAM, "d2", 5)
  + arrowh(515, 300, 300, 300, CREAM, "d3", 5) + arrowh(190, 275, 190, 180, CREAM, "d3", 5)
  + card(480, 22, "CyberPsychology & Behavior", "Muise dkk., 2009", rot=2, d="d3"), year="2009", tr="pan")

# 3 membandingkan diri dengan mantan; 0 yang merasa lebih dekat
add("banding", "Banding",
  photo(170, 150, 1.0, "", rot=-6, lab="kamu") + photo(390, 150, 1.0, "d1", rot=6, lab="si mantan")
  + T(280, 160, 0, "vs", 40, GOLD, cls="zoomIn d1")
  + T(620, 170, 0, "0", 150, GOLD, cls="zoomIn d2")
  + T(620, 225, 0, "yang merasa", 22, CREAM, N, cls="fadeIn d2")
  + T(620, 255, 0, "lebih dekat", 22, CREAM, N, cls="fadeIn d2")
  + card(130, 300, "Social Media + Society", "Frampton & Fox, 2018", rot=-2, d="d3")
  + lontar(590, 372, .45, "lup", "peek", "d3", flip=True), year="36 wawancara", tr="iris")

# 4 batas wajar vs tanda bahaya
add("batas", "Batas",
  f'<rect x="90" y="70" width="290" height="230" rx="18" fill="{BG2}" stroke="{TEAL}" stroke-width="5"/>'
  + T(235, 125, 0, "WAJAR", 34, TEAL, cls="zoomIn") + T(235, 175, 0, "penasaran", 24, CREAM, N, cls="fadeIn")
  + T(235, 210, 0, "sesekali", 24, CREAM, N, cls="fadeIn") + heart(235, 260, .6, TEAL, "beat")
  + f'<g class="pop d1"><rect x="420" y="70" width="290" height="230" rx="18" fill="{BG2}" stroke="{RED}" stroke-width="5"/></g>'
  + T(565, 125, 0, "BAHAYA", 34, RED, cls="zoomIn d1") + T(565, 175, 0, "menginterogasi", 24, CREAM, N, cls="fadeIn d2")
  + T(565, 210, 0, "ngecek tiap hari", 24, CREAM, N, cls="fadeIn d2")
  + T(565, 268, 0, "⚠", 44, RED, cls="zoomIn d2"), bg=NIGHT, tr="rise")

# 5 CTA
add("CTA", "CTA",
  f'<rect x="245" y="60" width="430" height="90" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 118, 0, "▶ VIDEO LENGKAP", 32, CREAM, cls="zoomIn d1")
  + T(460, 195, 0, "Kenapa kita cemburu,", 24, GOLD, N, cls="fadeIn d1")
  + T(460, 228, 0, "bahkan pada pasangan setia?", 22, GOLD, N, cls="fadeIn d2")
  + heart(150, 190, 1.2, BRICK, "beat")
  + lontar(560, 372, .55, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S))
print(len(S))
