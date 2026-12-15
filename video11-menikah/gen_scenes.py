import sys; sys.path.insert(0, '.')
from nikah_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx11", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m)
TXT = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TXT[sid], body, **k))
def xout(x, y, w, d="d2"):
    return f'<g class="strike {d}"><line x1="{x-w/2}" y1="{y}" x2="{x+w/2}" y2="{y}" stroke="{BRICK}" stroke-width="8"/></g>'
def bar(x, base, h, w, c, lab, val, d):
    return (f'<g class="growUp {d}"><rect x="{x-w/2}" y="{base-h}" width="{w}" height="{h}" rx="6" fill="{c}"/></g>'
            + T(x, base - h - 14, 0, val, 32, c, cls=f"zoomIn {d}") + T(x, base + 30, 0, lab, 22, CREAM, N, cls=f"fadeIn {d}"))
def doc(x, y, w, h, title, lines, d="d1", rot=-2):
    out = f'<g transform="translate({x} {y}) rotate({rot})"><g class="pop {d}"><rect width="{w}" height="{h}" rx="8" fill="{CREAM}"/><rect width="{w}" height="10" rx="4" fill="{BRICK}"/>'
    out += f'<text x="{w/2}" y="44" text-anchor="middle" {F} font-size="22" fill="{DARK}">{title}</text>'
    for k, l in enumerate(lines):
        out += f'<text x="{w/2}" y="{84+k*30}" text-anchor="middle" {N} font-size="19" fill="#5a423b">{l}</text>'
    return out + '</g></g>'
def check(x, y, d="d2", c=LEAF):
    return T(x, y, 0, "✓", 44, c, cls=f"pop {d}")

# 1 hook: orang tua memilihkan, cinta dicap ide nekat
add("hook", "Hook",
  gentleman(120, 150, .75, "", c="#6b2d2d") + gentleman(220, 150, .75, "", c="#2d4a6b")
  + arrow(270, 200, 400, 200, GOLD, "d1")
  + person(470, 160, TEAL, .75, "bob") + person(560, 160, PINK, .75, "bob", skirt=True)
  + heart(690, 120, 1.3, RED, "beat") + T(690, 135, 0, "✗", 44, CREAM, cls="pop d1")
  + stamp(560, 330, 300, "IDE NEKAT?", BRICK, 36, "d1", rot=-5)
  + T(170, 330, 0, "dipilihkan keluarga", 22, GOLD, N, cls="fadeIn d1"), bg=NIGHT, tr="zoom")

# 2 angka pernikahan turun
add("turun", "Turun",
  bar(270, 320, 220, 140, SKY, "2018", "2,02 jt", "")
  + bar(480, 320, 161, 140, BRICK, "2024", "1,48 jt", "d1")
  + stamp(660, 150, 200, "−27%", BRICK, 44, "d1", rot=-6)
  + card(560, 250, "Statistik Indonesia", "BPS 2019–2025", rot=-2, d="d2"), year="BPS", bg=NIGHT, tr="pan")

# 3 janji isi
add("janji", "Janji",
  T(400, 70, 0, "Di akhir video kamu akan tahu…", 28, GOLD, cls="fadeIn")
  + broken_heart(300, 210, 1.5, "d1", RED, 14)
  + T(520, 200, 0, "cinta =", 34, CREAM, cls="fadeIn d1")
  + pill(560, 270, 220, "lebih rapuh?", PINK, DARK, 28, "d2")
  + lontar(720, 372, .55, "sign", "peek", "d2", sign="?", flip=True), tr="rise")

# 4 mundur
add("mundur", "Mundur",
  lontar(200, 330, 1.3, "wave", "pop", "")
  + f'<g class="fadeIn d1"><rect x="330" y="200" width="400" height="10" rx="5" fill="{MUTED}"/></g>'
  + T(700, 180, 0, "2026", 24, CREAM, N, cls="fadeIn d1") + T(380, 180, 0, "±1750 SM", 24, GOLD, N, cls="zoomIn d2")
  + f'<g class="slideL d1"><path d="M690 260H400" stroke="{GOLD}" stroke-width="8"/><path d="M402 246l-24 14 24 14z" fill="{GOLD}"/></g>', tr="travel")

# 5 Babilonia
add("babilonia", "Babilonia",
  tablet(120, 170, .9, "")
  + person(300, 150, TEAL, .7, "bob") + money(395, 180, .7, "d1", "$")
  + arrow(335, 215, 470, 215, GOLD, "d1") + gentleman(530, 150, .7, "d1", c="#6b2d2d", hat=False)
  + pill(330, 320, 220, "harta bawaan", GOLD, DARK, 22, "d2")
  + pill(570, 320, 230, "aturan kalau batal", SKY, DARK, 20, "d3")
  + card(560, 30, "Hukum Hammurabi", "±1750 SM, §159–164", rot=2, d="d2"), year="±1750 SM", bg=NIGHT, tr="pan")

# 6 alasan menurut Coontz
add("alasan", "Alasan",
  icon_circle(200, 170, "", T(0, 14, 0, "$", 50, GOLD), "harta")
  + icon_circle(400, 170, "d1", f'<path d="M-24 26L18-22" stroke="{LEAF}" stroke-width="8"/><path d="M8-30l20 4-6 16z" fill="{MUTED}"/>', "tenaga kerja")
  + icon_circle(600, 170, "d2", T(0, 14, 0, "🤝", 44, CREAM, N), "sekutu")
  + card(295, 300, "Marriage, a History", "Stephanie Coontz, 2005", rot=-2, d="d3"), tr="iris")

# 7 mertua & sawah
fields = "".join(f'<rect x="{430+k%3*95}" y="{220+k//3*55}" width="85" height="45" rx="4" fill="{LEAF if k%2 else "#7fa65a"}"/>' for k in range(6))
add("mertua", "Mertua",
  person(130, 170, TEAL, .6, "bob") + person(200, 170, PINK, .6, "bob", skirt=True)
  + T(165, 300, 0, "cocok?", 24, MUTED, N, cls="fadeIn") + xout(165, 292, 100, "d1")
  + gentleman(330, 140, .8, "d1", c="#6b2d2d")
  + f'<g class="pop d2">{fields}</g>' + T(570, 200, 0, "sawah ikut!", 24, GOLD, N, cls="fadeIn d2")
  + T(330, 330, 0, "calon mertua", 22, CREAM, N, cls="fadeIn d1"), bg=BG2, tr="pan")

# 8 Cato & Marcia
add("cato", "Cato",
  gentleman(150, 140, .75, "", c="#7a2d2d", hat=False) + person(400, 140, PINK, .75, "bob", skirt=True)
  + gentleman(650, 140, .75, "d1", c="#2d4a6b", hat=False)
  + arrow(200, 120, 350, 120, MUTED, "d1") + arrow(450, 120, 600, 120, GOLD, "d1")
  + T(150, 310, 0, "Cato", 24, CREAM, N, cls="fadeIn") + T(400, 310, 0, "Marcia", 24, PINK, N, cls="fadeIn")
  + T(650, 310, 0, "Hortensius", 24, CREAM, N, cls="fadeIn d1")
  + f'<g class="fadeIn d3"><path d="M600 345 Q400 395 200 345" stroke="{GOLD}" stroke-width="5" fill="none" stroke-dasharray="10 8"/></g>'
  + T(400, 362, 0, "…lalu kembali ke Cato", 20, GOLD, N, cls="fadeIn d3"), year="abad ke-1 SM", bg=NIGHT, tr="travel")

# 9 cinta terlalu labil
add("labil", "Labil",
  f'<g class="fadeIn"><path d="M400 110V320" stroke="{MUTED}" stroke-width="8"/><path d="M200 140H600" stroke="{MUTED}" stroke-width="8" transform="rotate(8 400 140)"/></g>'
  + f'<g class="shake">' + heart(250, 150, 1.0, PINK, "") + '</g>'
  + money(560, 190, .8, "d1", "$") + money(630, 200, .6, "d1", "$")
  + T(250, 260, 0, "terlalu labil", 24, PINK, N, cls="fadeIn d1")
  + T(590, 290, 0, "lebih pasti", 24, GOLD, N, cls="fadeIn d2"), tr="zoom")

# 10 siapa yang pertama? (pertanyaan menggantung 40%)
add("siapa", "Siapa",
  T(250, 230, 0, "?", 200, GOLD, cls="pop")
  + person(450, 170, TEAL, .6, "bob") + person(520, 170, PINK, .6, "bob", skirt=True)
  + church(660, 320, .9, "d2")
  + T(485, 320, 0, "kedua mempelai?", 22, CREAM, N, cls="fadeIn d1"), bg=NIGHT, tr="iris")

# 11 Paus Aleksander III: konsensus cukup
add("paus", "Paus",
  church(140, 330, .9, "")
  + person(330, 170, TEAL, .7, "bob") + person(410, 170, PINK, .7, "bob", skirt=True)
  + heart(370, 110, .7, RED, "beat")
  + pill(370, 320, 200, "sepakat = sah", LEAF, DARK, 22, "d1")
  + gentleman(600, 160, .6, "d2", c="#6b2d2d") + T(600, 300, 0, "restu orang tua", 20, MUTED, N, cls="fadeIn d2") + xout(600, 293, 170, "d3")
  + card(540, 30, "Alexander III", "Paus 1159–1181", rot=2, d="d2"), year="abad ke-12", bg=BG2, tr="pan")

# 12 Lateran IV 1215
add("lateran", "Lateran",
  moon(120, 80, 1, "")
  + person(170, 200, TEAL, .55, "bob") + person(230, 200, PINK, .55, "bob", skirt=True)
  + T(200, 330, 0, "nikah diam-diam", 22, MUTED, N, cls="fadeIn") + xout(200, 322, 190, "d1")
  + church(470, 300, 1.0, "d1")
  + doc(560, 120, 200, 150, "PENGUMUMAN", ["nama pengantin…", "ada keberatan?"], "d2", rot=3)
  + card(560, 300, "Konsili Lateran IV", "1215, kanon 51", rot=-2, d="d3"), year="1215", bg=NIGHT, tr="rise")

# 13 subscribe
_s = subscribe_scene(TXT["subscribe"]); S.append(scene(len(S) + 1, _s[0], _s[1], _s[2], _s[3], tr="zoom"))

# 14 abad ke-18
add("abad18", "Abad 18",
  f'<g class="fadeIn"><rect x="80" y="230" width="640" height="10" rx="5" fill="{MUTED}"/></g>'
  + T(150, 270, 0, "1200", 20, MUTED, N, cls="fadeIn") + T(380, 270, 0, "1500", 20, MUTED, N, cls="fadeIn") + T(600, 270, 0, "1700-an", 22, PINK, N, cls="fadeIn d1")
  + heart(600, 170, 1.6, RED, "beat")
  + stamp(330, 120, 380, "MENIKAH KARENA CINTA", BRICK, 28, "d1", rot=-4)
  + T(400, 330, 0, "Eropa Barat & Amerika Utara", 22, CREAM, N, cls="fadeIn d2"), year="abad ke-18", tr="pan")

# 15 kerja berupah -> mandiri
add("upah", "Upah",
  f'<g class="growUp"><rect x="80" y="200" width="150" height="110" fill="{BRICK}"/><path d="M70 205L155 140 240 205z" fill="{GOLD}"/></g>'
  + T(155, 340, 0, "tanah orang tua", 20, MUTED, N, cls="fadeIn")
  + f'<g class="slideR d1">' + person(420, 170, TEAL, .7, "bob") + money(470, 220, .5, "", "$") + '</g>'
  + arrow(260, 260, 360, 260, GOLD, "d1")
  + person(610, 170, PINK, .7, "bob", cls="pop d2", skirt=True) + heart(515, 120, .8, RED, "beat")
  + pill(520, 330, 200, "memilih sendiri", PINK, DARK, 22, "d3"), bg=BG2, tr="travel")

# 16 survei 11 negara
add("survei", "Survei",
  T(400, 60, 0, "\"mau menikah tanpa cinta\"", 26, CREAM, N, cls="fadeIn")
  + bar(220, 320, 8, 120, SKY, "Amerika", "3,5%", "d1")
  + bar(420, 320, 196, 120, GOLD, "India", "49%", "d2")
  + bar(620, 320, 202, 120, LEAF, "Pakistan", "50%", "d2")
  + card(60, 100, "J. Cross-Cultural Psych.", "Levine dkk. 1995", rot=-3, d="d3"), year="1995", bg=NIGHT, tr="zoom")

# 17 India: 18% mengenal suami
dots = "".join(f'<circle cx="{120+(k%20)*22}" cy="{120+(k//20)*40}" r="8" fill="{PINK if k<18 else MUTED}"/>' for k in range(100))
add("india", "India",
  f'<g class="fadeIn">{dots}</g>'
  + T(640, 190, 0, "±18%", 60, PINK, cls="zoomIn d1")
  + T(640, 230, 0, "kenal suami", 22, CREAM, N, cls="fadeIn d1") + T(640, 256, 0, "sebelum menikah", 22, CREAM, N, cls="fadeIn d1")
  + card(540, 290, "India Human Development Survey", "2011–12 (NCAER)", rot=-2, d="d2"), year="2011–12", tr="pan")

# 18 Siti Nurbaya
add("nurbaya", "Nurbaya",
  f'<g transform="translate(250 190) rotate(-4)"><g class="pop"><rect x="-100" y="-140" width="200" height="270" rx="8" fill="#6b2d2d"/><rect x="-86" y="-126" width="172" height="242" rx="4" fill="none" stroke="{GOLD}" stroke-width="3"/>'
  f'<text y="-50" text-anchor="middle" {F} font-size="30" fill="{CREAM}">Siti</text><text y="-14" text-anchor="middle" {F} font-size="30" fill="{CREAM}">Nurbaya</text>'
  f'<text y="70" text-anchor="middle" {N} font-size="16" fill="{GOLD}">Marah Rusli · 1922</text></g></g>'
  + broken_heart(520, 160, 1.3, "d1", RED, 14)
  + pill(540, 300, 240, "kawin paksa", BRICK, CREAM, 26, "d2"), year="1922", bg=BG2, tr="iris")

# 19 UU 1/1974
add("uu", "UU 1974",
  doc(110, 60, 340, 260, "UU No. 1/1974 · Pasal 6(1)", ["perkawinan harus", "didasarkan atas", "persetujuan kedua", "calon mempelai"], "", rot=-2)
  + person(580, 160, TEAL, .7, "bob") + person(670, 160, PINK, .7, "bob", skirt=True)
  + check(580, 330, "d1") + check(670, 330, "d2"), year="1974", tr="pan")

# 20 UU TPKS 2022
add("tpks", "TPKS",
  f'<g transform="translate(200 200)"><g class="swing"><rect x="-20" y="-90" width="40" height="150" rx="10" fill="#7a5638" transform="rotate(-35)"/><rect x="-70" y="-120" width="140" height="60" rx="14" fill="#a8834a" transform="rotate(-35)"/></g></g>'
  + stamp(500, 140, 400, "PEMAKSAAN PERKAWINAN", BRICK, 28, "d1", rot=-4)
  + T(500, 230, 0, "= tindak pidana", 32, CREAM, cls="fadeIn d2")
  + card(400, 280, "UU No. 12/2022 (TPKS)", "Pasal 10", rot=-2, d="d3"), year="2022", bg=NIGHT, tr="zoom")

# 21 kejutan (70%)
add("twist", "Twist",
  heart(400, 170, 3.2, RED, "beat")
  + pill(190, 300, 250, "lebih bahagia", LEAF, DARK, 26, "d1")
  + pill(610, 300, 250, "lebih rapuh", PINK, DARK, 26, "d2")
  + T(400, 60, 0, "kejutannya…", 28, GOLD, cls="fadeIn")
  + lontar(80, 372, .55, "lup", "peek", "d2"), bg=NIGHT, tr="iris")

# 22 dulu vs kini
add("rapuh", "Rapuh",
  T(200, 60, 0, "DULU", 28, GOLD, cls="fadeIn") + T(600, 60, 0, "KINI", 28, PINK, cls="fadeIn d1")
  + f'<path d="M400 40V350" stroke="{MUTED}" stroke-width="3" stroke-dasharray="8 8"/>'
  + money(140, 170, .8, "", "$") + gentleman(260, 140, .6, "", c="#6b2d2d")
  + pill(200, 300, 260, "harta & keluarga", GOLD, DARK, 22, "d1")
  + broken_heart(560, 170, 1.0, "d2", RED, 12)
  + f'<g class="slideR d2">' + person(690, 160, TEAL, .6, "bob") + '</g>'
  + pill(600, 300, 260, "pergi / tak menikah", PINK, DARK, 20, "d3"), tr="pan")

# 23 kamu & pasanganmu: eksperimen 200 tahun
add("kamu", "Kamu",
  f'<g class="fadeIn"><rect x="80" y="110" width="520" height="30" rx="8" fill="{MUTED}"/></g>'
  + T(340, 95, 0, "ribuan tahun: urusan keluarga", 22, CREAM, N, cls="fadeIn")
  + f'<g class="pop d1"><rect x="600" y="110" width="110" height="30" rx="8" fill="{PINK}"/></g>' + T(655, 95, 0, "±200 thn", 22, PINK, N, cls="zoomIn d1")
  + person(330, 230, TEAL, .7, "bob") + person(420, 230, PINK, .7, "bob", skirt=True) + heart(375, 180, .8, RED, "beat")
  + pill(600, 300, 280, "rawat dengan sengaja", LEAF, DARK, 22, "d2"), bg=BG2, tr="rise")

# 24 catatan jujur
add("jujur", "Catatan jujur",
  doc(180, 50, 360, 270, "Catatan jujur", ["sumber utama: Eropa &", "Timur Tengah", "Nusantara punya", "sejarahnya sendiri", "sumber → deskripsi"], "", rot=-1)
  + lontar(660, 340, 1.0, "lup", "slideR", "d1", flip=True), tr="pan")

# 25 komentar
add("komentar", "Komentar",
  bubble(400, 110, 480, "Cinta atau restu keluarga?", 28, "")
  + pill(240, 260, 200, "cinta", PINK, DARK, 30, "d1") + pill(560, 260, 260, "restu keluarga", GOLD, DARK, 26, "d2")
  + lontar(400, 372, .6, "point", "peek", "d2"), bg=NIGHT, tr="zoom")

# 26 penutup + teaser (area kosong kanan untuk layar akhir)
add("penutup", "Penutup",
  T(230, 80, 0, "KAMIS 17.00", 34, GOLD, cls="fadeIn")
  + T(230, 125, 0, "kenapa kamu tertarik", 22, CREAM, N, cls="fadeIn d1") + T(230, 152, 0, "pada orang tertentu?", 22, CREAM, N, cls="fadeIn d1")
  + T(230, 240, 0, "👃 👂 👀", 30, CREAM, N, cls="pop d2")
  + lontar(230, 372, .6, "wave", "peek", "d2"), tr="travel")

open('scenes.html', 'w').write("\n".join(S))
print(len(S))
