import sys; sys.path.insert(0, '../video09-limerence')
from lim_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

def meter(x, y, lab, pct, c, d="d1", w=300):
    return (f'<g class="fadeIn {d}"><text x="{x}" y="{y-12}" {N} font-size="20" fill="{CREAM}">{lab}</text>'
            f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="15" fill="{BG2}"/>'
            f'<rect x="{x}" y="{y}" width="{w*pct:.0f}" height="30" rx="15" fill="{c}" class="fill"/></g>')

def bubble(x, y, w, txt, d="d1", c=CREAM, col=DARK, size=22):
    return (f'<g class="pop {d}"><rect x="{x-w/2}" y="{y-30}" width="{w}" height="56" rx="18" fill="{c}"/>'
            f'<text x="{x}" y="{y+6}" text-anchor="middle" {N} font-size="{size}" fill="{col}">{txt}</text></g>')

# 1 hook: dia senyum, kamu ragu
add("hook", "Hook",
  person(230, 170, PINK, 1.3, "bob", skirt=True) + heart(300, 80, 1.2, PINK, "beat")
  + qperson(580, 190, 1.1, TEAL, "")
  + stamp(400, 320, 340, "CUMA RAMAH?", BRICK, 34, "d1", rot=-4), bg=NIGHT, tr="zoom")

# 2 studi: ngobrol 5 menit
add("studi", "Studi",
  person(200, 170, PINK, 1.0, "bob", skirt=True) + person(420, 170, TEAL, 1.0, "bob")
  + bubble(260, 95, 110, "hai!", "d1") + bubble(400, 95, 150, "kamu dari?", "d1", SKY)
  + counter_badge(640, 110, "5'", "d2", GOLD)
  + T(640, 190, 0, "menit ngobrol", 22, CREAM, N, cls="fadeIn d2")
  + card(470, 240, "Psychological Science", "Boothby dkk., 2018", rot=-2, d="d3"), year="Psychological Science, 2018", tr="pan")

# 3 celah
add("celah", "Liking gap",
  meter(120, 110, "dia menyukaimu", .82, PINK, "")
  + meter(120, 210, "tebakanmu", .52, MUTED, "d1")
  + f'<path d="M282 245v-60" stroke="{GOLD}" stroke-width="4" stroke-dasharray="6 6" class="fadeIn d2"/>'
  + pill(590, 160, 230, "LIKING GAP", GOLD, DARK, 32, "d2")
  + T(400, 330, 0, "kamu meremehkannya", 26, CREAM, N, cls="fadeIn d3"), bg=NIGHT, tr="travel")

# 4 kenapa: sibuk menilai diri, melewatkan sinyal
add("kenapa", "Sinyal terlewat",
  person(220, 170, TEAL, 1.1, "bob") + f'<g class="fadeIn d1">' + bubble(220, 50, 220, "aku aneh ya?", "d1", SKY, DARK, 20) + '</g>'
  + face(560, 110, 1.1, "happy", "d1", GOLD) + T(640, 80, 0, "😊", 30, GOLD, cls="zoomIn d2")
  + T(560, 190, 0, "senyum · antusias", 22, PINK, N, cls="fadeIn d2")
  + pill(560, 280, 280, "berbulan-bulan", BRICK, CREAM, 26, "d3")
  + T(560, 330, 0, "teman sekamar kuliah", 20, MUTED, N, cls="fadeIn d3"), tr="rise")

# 5 CTA
add("CTA", "CTA",
  T(400, 60, 0, "jangan buru-buru menyimpulkan", 26, GOLD, N, cls="fadeIn")
  + heart(400, 135, 1.6, PINK, "beat")
  + f'<rect x="150" y="210" width="500" height="64" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(400, 253, 0, "▶ video lengkap: limerence", 26, CREAM, cls="zoomIn d2")
  + T(400, 320, 0, "kepikiran terus? tonton ini", 20, MUTED, N, cls="fadeIn d3")
  + lontar(690, 372, .55, "point", "slideR", "d3", flip=True), tr="iris")

open('scenes-short.html', 'w').write("\n".join(S))
