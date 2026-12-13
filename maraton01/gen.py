import sys; sys.path.insert(0, '../video10-patah-hati')
from ph_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))
def chip(x, y, n, lab, d, c=GOLD):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><circle r="46" fill="{BG2}" stroke="{c}" stroke-width="5"/>'
            f'<text y="14" text-anchor="middle" {F} font-size="40" fill="{c}">{n}</text>'
            f'<text y="78" text-anchor="middle" {N} font-size="15" fill="{CREAM}">{lab}</text></g></g>')
PARTS = ["cinta 3 tahun?", "kimia cinta", "cemburu", "selingkuh", "setia", "konflik"]
def bab(n, title, icon, c=GOLD):
    dots = "".join(f'<circle cx="{280 + k * 48}" cy="352" r="11" fill="{c if k < n else MUTED}" class="pop d{min(k+1,4)}"/>' for k in range(6))
    return (T(400, 70, 0, f"BAGIAN {n} / 6", 24, c, M).replace('font-size="24"', 'font-size="24" letter-spacing="6"')
            + f'<g transform="translate(400 170)"><g class="zoomIn"><text text-anchor="middle" {F} font-size="54" fill="{CREAM}">{title}</text></g></g>'
            + icon + dots)

# 1 hook: 21 tahun + otak menyala
add("hook", "Hook 21 tahun",
  T(200, 175, 0, "21", 140, GOLD, cls="zoomIn")
  + T(200, 225, 0, "tahun menikah", 26, CREAM, N, cls="fadeIn d1")
  + brain(540, 145, 1.0, "d1", glow=((10, -30, GOLD), (-40, 10, PINK)))
  + T(540, 272, 0, "masih menyala seperti baru jatuh cinta", 22, CREAM, N, cls="fadeIn d2")
  + stamp(400, 335, 420, "CINTA CUMA 3 TAHUN?", BRICK, 30, "d3", rot=-2), bg=NIGHT, tr="zoom")

# 2 janji: 6 bagian
add("janji", "Isi maraton",
  T(400, 60, 0, "MARATON: Cinta, Cemburu & Kesetiaan", 30, GOLD, cls="fadeIn")
  + "".join(chip(125 + k * 110, 175, k + 1, PARTS[k], f"d{min(k // 2 + 1, 4)}", [GOLD, PINK, RED, BRICK, TEAL, SKY][k]) for k in range(6))
  + lontar(400, 372, .6, "wave", "peek", "d4"), tr="pan")

# 3 bab1
add("bab1", "Bagian 1",
  bab(1, "Cinta cuma 3 tahun?", calendar(400, 248, "3", "tahun?", "d2", BRICK)), bg=NIGHT, tr="iris")

# 4 bab2
add("bab2", "Bagian 2",
  bab(2, "Kimia jatuh cinta", molecule(300, 250, "dopamin", PINK, "d1", 1.3) + molecule(500, 250, "oksitosin", GOLD, "d2", 1.3), PINK), tr="travel")

# 5 bab3
add("bab3", "Bagian 3",
  bab(3, "Kenapa kita cemburu?", phone(400, 255, .7, "d2", rot=8, txt="siapa itu?") + lontar(700, 372, .55, "lup", "peek", "d3"), RED), bg=NIGHT, tr="travel")

# 6 bab4
add("bab4", "Bagian 4",
  bab(4, "Kenapa orang selingkuh?", crack_heart(400, 255, .8, "d2"), BRICK), tr="travel")

# 7 bab5
add("bab5", "Bagian 5",
  bab(5, "Setia: kodrat atau budaya?", f'<g class="pop d2"><circle cx="370" cy="255" r="30" fill="none" stroke="{GOLD}" stroke-width="10"/><circle cx="420" cy="255" r="30" fill="none" stroke="{CREAM}" stroke-width="10"/></g>', TEAL), bg=NIGHT, tr="travel")

# 8 bab6
add("bab6", "Bagian 6",
  bab(6, "Cara kalian bertengkar", bubble(320, 240, 150, "kamu selalu…", 18, "d1", fill=PINK) + bubble(500, 270, 150, "maaf, tadi…", 18, "d2", fill=SKY, tail="r"), SKY), tr="travel")

# 9 ringkas
add("ringkas", "Ringkasan",
  pill(240, 100, 300, "cinta bisa awet", PINK, DARK, 24, "")
  + pill(560, 100, 300, "cemburu = alarm", RED, CREAM, 24, "d1")
  + pill(240, 200, 300, "setia = pilihan", TEAL, CREAM, 24, "d2")
  + pill(560, 200, 300, "konflik ≠ bubar", GOLD, DARK, 24, "d3")
  + heart(400, 300, 1.4, BRICK)
  + lontar(720, 372, .6, "point", "slideR", "d3", flip=True), bg=NIGHT, tr="zoom")

# 10 komentar
add("komentar", "Komentar",
  T(400, 70, 0, "Bagian mana yang paling mengubahmu?", 30, GOLD, cls="fadeIn")
  + "".join(chip(125 + k * 110, 190, k + 1, PARTS[k], f"d{min(k // 2 + 1, 4)}", [GOLD, PINK, RED, BRICK, TEAL, SKY][k]) for k in range(6))
  + T(400, 330, 0, "tulis di kolom komentar ↓", 24, CREAM, N, cls="fadeIn d4"), tr="rise")

# 11 penutup + ruang layar akhir
add("penutup", "Penutup",
  T(400, 60, 0, "tonton berikutnya", 22, GOLD, M)
  + f'<rect x="110" y="95" width="270" height="160" rx="10" fill="none" stroke="{MUTED}" stroke-width="3" stroke-dasharray="10 8"/>'
  + f'<rect x="420" y="95" width="270" height="160" rx="10" fill="none" stroke="{MUTED}" stroke-width="3" stroke-dasharray="10 8"/>'
  + T(245, 300, 0, "Kenapa patah hati sakit?", 20, CREAM, N, cls="fadeIn d1")
  + T(555, 300, 0, "subscribe Kamasastra", 20, CREAM, N, cls="fadeIn d2")
  + lontar(400, 372, .6, "wave", "peek", "d2"), tr="iris")

open('scenes.html', 'w').write("\n".join(S))
print(len(S))
