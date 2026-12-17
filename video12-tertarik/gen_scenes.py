import sys; sys.path.insert(0, '.')
from tarik_kit import *
from kama_kit import icon_circle
from ciuman_kit import globe
import importlib.util as _u; _s = _u.spec_from_file_location("tx12", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m)
TXT = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TXT[sid], body, **k))

def clip(x, y, title, lines, d="d1", rot=-3, w=230):
    out = f'<g transform="translate({x} {y}) rotate({rot})"><g class="pop {d}"><rect x="{-w/2}" y="0" width="{w}" height="{60+len(lines)*30}" rx="8" fill="{CREAM}"/>'
    out += f'<rect x="-30" y="-10" width="60" height="20" rx="4" fill="{MUTED}"/><text y="38" text-anchor="middle" {F} font-size="20" fill="{DARK}">{title}</text>'
    for k, l in enumerate(lines):
        out += f'<text x="{-w/2+18}" y="{72+k*30}" {N} font-size="18" fill="#5a423b">☐ {l}</text>'
    return out + '</g></g>'
def doc(x, y, w, h, title, lines, d="d1", rot=-2):
    out = f'<g transform="translate({x} {y}) rotate({rot})"><g class="pop {d}"><rect width="{w}" height="{h}" rx="8" fill="{CREAM}"/><rect width="{w}" height="10" rx="4" fill="{BRICK}"/>'
    out += f'<text x="{w/2}" y="44" text-anchor="middle" {F} font-size="22" fill="{DARK}">{title}</text>'
    for k, l in enumerate(lines):
        out += f'<text x="{w/2}" y="{84+k*30}" text-anchor="middle" {N} font-size="19" fill="#5a423b">{l}</text>'
    return out + '</g></g>'
def arrow(x1, y1, x2, y2, c=GOLD, d="d1", w=6):
    import math
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = x2 - 16 * math.cos(a), y2 - 16 * math.sin(a)
    p1 = (hx + 9 * math.sin(a), hy - 9 * math.cos(a)); p2 = (hx - 9 * math.sin(a), hy + 9 * math.cos(a))
    return (f'<g class="fadeIn {d}"><line x1="{x1}" y1="{y1}" x2="{hx:.0f}" y2="{hy:.0f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M{x2} {y2}L{p1[0]:.0f} {p1[1]:.0f}L{p2[0]:.0f} {p2[1]:.0f}z" fill="{c}"/></g>')
def stars(x, y, n, d="d1", size=26):
    return T(x, y, 0, "★" * n + "☆" * (5 - n), size, GOLD, cls=f"fadeIn {d}")
FACEV = [dict(eye=10, mouth=10, jaw=6, brow=4, tilt=-6), dict(eye=6, mouth=18, jaw=-4, brow=-2, tilt=4), dict(eye=9, mouth=14, jaw=8, brow=2, tilt=8),
         dict(eye=7, mouth=8, jaw=-6, brow=6, tilt=-3), dict(eye=11, mouth=16, jaw=2, brow=-4, tilt=5), dict(eye=8, mouth=12, jaw=-2, brow=0, tilt=-8)]
SKINS = ["#f1d3b3", "#e8c39e", "#d6a77a", "#c48c5e", "#f4ecd8", "#b07a50"]

# 1 hook: daftar tipe ideal dicap SALAH?
add("hook", "Hook",
  clip(220, 60, "Tipe idealku", ["tinggi", "humoris", "mapan", "suka kucing"], "", rot=-4)
  + qperson(560, 170, .9, PINK, "d1", "?")
  + stamp(250, 300, 300, "SALAH?", BRICK, 46, "d1", rot=-8), bg=NIGHT, tr="zoom")

# 2 kencan kilat: yang ditulis vs yang disukai
add("kencan", "Kencan kilat",
  speeddate(400, 130, .9, "")
  + pill(190, 280, 230, "yang ditulis", MUTED, DARK, 24, "d1") + T(400, 290, 0, "≠", 56, BRICK, cls="zoomIn d2")
  + pill(610, 280, 230, "yang disukai", PINK, DARK, 24, "d2")
  + card(560, 20, "J. Pers. Soc. Psychol.", "Eastwick & Finkel, 2008", rot=2, d="d2"), year="kencan kilat", tr="pan")

# 3 janji: wajah, suara, bau, ... ?
add("janji", "Janji",
  T(400, 50, 0, "Di akhir video kamu akan tahu…", 26, GOLD, cls="fadeIn")
  + icon_circle(130, 170, "", mugface(0, 0, .8), "wajah", r=56)
  + icon_circle(300, 170, "d1", soundwave(0, 0, 70, 50, ""), "suara", r=56)
  + icon_circle(470, 170, "d1", nose(0, 20, .7, ""), "bau", r=56)
  + icon_circle(640, 170, "d2", T(0, 22, 0, "?", 64, GOLD), "paling diremehkan", r=56)
  + lontar(740, 372, .5, "sign", "peek", "d2", sign="?", flip=True), tr="rise")

# 4 wajah: Langlois menggabungkan sampai 32 wajah
add("wajah", "Langlois 1990",
  lontar(90, 350, .8, "wave", "pop", "")
  + "".join(mugface(230 + (k % 3) * 80, 110 + (k // 3) * 110, .6, f"d{1 + k % 3}", SKINS[k], **FACEV[k]) for k in range(6))
  + arrow(470, 165, 560, 165, GOLD, "d2")
  + mugface(650, 165, 1.3, "d3", "#dcb48c", eye=8, mouth=13, jaw=0, brow=0, tilt=0)
  + pill(650, 320, 200, "2 → 32 wajah", GOLD, DARK, 24, "d3"), year="1990", tr="travel")

# 5 hasil: wajah gabungan lebih menarik
add("rata", "Rata-rata menarik",
  "".join(mugface(120 + k * 70, 90, .45, f"d1", SKINS[k], **FACEV[k]) for k in range(6))
  + mugface(400, 240, 1.0, "d2", "#dcb48c", eye=8, mouth=13) + stars(400, 330, 5, "d3", 30)
  + T(400, 362, 0, "makin banyak digabung, makin menarik", 18, CREAM, N, cls="fadeIn d3")
  + card(560, 220, "Psychological Science", "Langlois & Roggman, 1990", rot=2, d="d2"), bg=NIGHT, tr="zoom")

# 6 akrab = aman
add("akrab", "Akrab",
  brain(230, 180, 1.1, "", glow=((-20, -20, GOLD),))
  + mugface(520, 140, .9, "d1", "#dcb48c") + T(520, 230, 0, "terasa akrab", 22, CREAM, N, cls="fadeIn d1")
  + pill(520, 300, 220, "akrab = aman", TEAL, CREAM, 26, "d2")
  + T(230, 330, 0, "mudah diproses", 20, GOLD, N, cls="fadeIn d2"), tr="iris")

# 7 simetri: masih diperdebatkan
add("simetri", "Simetri",
  mugface(300, 160, 1.6, "")
  + f'<g class="fadeIn d1"><line x1="300" y1="60" x2="300" y2="260" stroke="{GOLD}" stroke-width="4" stroke-dasharray="10 8"/></g>'
  + T(300, 300, 0, "kiri = kanan?", 22, CREAM, N, cls="fadeIn d1")
  + stamp(570, 170, 300, "MASIH DIDEBATKAN", GOLD, 26, "d2", rot=-6)
  + lontar(640, 372, .5, "lup", "peek", "d2", flip=True), tr="pan")

# 8 suara: rendah vs tinggi
add("suara", "Suara",
  person(120, 150, TEAL, .8) + soundwave(300, 150, 200, 110, "d1", SKY, 14) + T(300, 235, 0, "suara pria lebih berat", 18, SKY, N, cls="fadeIn d1")
  + person(680, 150, PINK, .8, skirt=True) + soundwave(500, 150, 200, 40, "d2", PINK, 22) + T(500, 235, 0, "suara perempuan lebih tinggi", 18, PINK, N, cls="fadeIn d2")
  + heart(400, 70, .8, RED, "beat")
  + pill(400, 310, 300, "rata-rata, banyak studi", GOLD, DARK, 22, "d3"), bg=NIGHT, tr="rise")

# 9 Hadza: tidak universal
add("hadza", "Hadza",
  globe(150, 180, 110, "") + f'<g class="pop d1"><circle cx="175" cy="210" r="10" fill="{GOLD}"/><circle cx="175" cy="210" r="20" fill="{GOLD}" opacity=".4" class="beat"/></g>'
  + T(150, 330, 0, "Hadza · Tanzania", 22, GOLD, N, cls="fadeIn d1")
  + mom(400, 140, .8, "d1") + child(440, 200, GOLD, "bob", "")
  + soundwave(600, 140, 160, 40, "d2", PINK, 20) + T(600, 205, 0, "pilih suara pria", 18, CREAM, N, cls="fadeIn d2") + T(600, 228, 0, "lebih tinggi", 18, PINK, N, cls="fadeIn d2")
  + card(450, 290, "Proc. R. Soc. B", "Apicella & Feinberg, 2009", rot=-2, d="d3"), year="ibu menyusui", tr="travel")

# 10 suara naik menjelang masa subur
add("subur", "Bryant & Haselton",
  calendar(180, 170, "14", "hari", "", PINK)
  + soundwave(470, 170, 260, 70, "d1", PINK, 18)
  + arrow(620, 220, 620, 110, GOLD, "d2") + T(680, 175, 0, "sedikit", 18, GOLD, N, cls="fadeIn d2")
  + T(470, 260, 0, "tanpa disadari", 24, CREAM, N, cls="fadeIn d2")
  + card(330, 300, "Biology Letters", "Bryant & Haselton, 2009", rot=2, d="d3"), year="2009", tr="pan")

# 11 suara orang tersayang menenangkan
add("telepon", "Telepon",
  girl(400, 110, .9, "")
  + handset(200, 150, .8, "d1") + thermo(200, 290, .45, "d1", .25) + T(270, 300, 0, "tenang", 22, GREEN, N, cls="fadeIn d2")
  + bubble(600, 140, 150, "chat…", 22, "d1") + thermo(600, 290, .45, "d2", .9) + T(680, 300, 0, "tetap stres", 20, RED, N, cls="fadeIn d3")
  + card(310, 310, "Evol. Hum. Behav.", "Seltzer dkk., 2012", rot=-2, d="d3"), bg=NIGHT, tr="iris")

# 12 subscribe (±40%)
_s = subscribe_scene(TXT["subscribe"]); S.append(scene(len(S) + 1, _s[0], _s[1], _s[2], _s[3], tr="zoom"))

# 13 kaos Wedekind
add("kaos", "Wedekind 1995",
  shirt(140, 160, .8, SKY, "", "1") + shirt(270, 160, .8, GOLD, "d1", "2") + shirt(400, 160, .8, TEAL, "d1", "3")
  + waves(270, 60, .7, GOLD, "d1") + nose(570, 150, 1.0, "d1")
  + gene(680, 160, TEAL, "d2") + heart(700, 80, .6, PINK, "beat")
  + T(270, 280, 0, "dipakai 2 malam", 22, GOLD, N, cls="fadeIn d2")
  + T(640, 270, 0, "gen imun beda", 20, TEAL, N, cls="fadeIn d2"), year="1995 · Swiss", bg=NIGHT, tr="pan")

# 14 studi lanjutan: tidak ada efek
add("ragu", "Studi lanjutan",
  gene(250, 150, PINK, "") + T(350, 160, 0, "+", 40, CREAM, cls="fadeIn") + gene(450, 150, TEAL, "")
  + T(560, 160, 0, "→ ?", 44, GOLD, cls="zoomIn d1")
  + stamp(400, 280, 380, "TAK ADA EFEK", BRICK, 34, "d1", rot=-4)
  + card(540, 20, "Proc. R. Soc. B", "Lobmaier dkk., 2018", rot=2, d="d2")
  + lontar(700, 372, .5, "lup", "peek", "d2", flip=True), year="2018", tr="rise")

# 15 feromon: belum ada yang terbukti
add("feromon", "Feromon",
  T(180, 210, 0, "0", 170, GOLD, cls="zoomIn")
  + T(180, 270, 0, "feromon seks manusia", 20, CREAM, N, cls="fadeIn d1") + T(180, 296, 0, "yang terbukti", 20, CREAM, N, cls="fadeIn d1")
  + molecule(420, 130, "AND", SKY, "d1") + molecule(560, 130, "EST", PINK, "d1")
  + mugface(490, 250, .7, "d2") + stars(490, 320, 3, "d2", 22) + T(640, 260, 0, "tidak berubah", 20, CREAM, N, cls="fadeIn d3")
  + card(560, 20, "R. Soc. Open Sci.", "Hare dkk., 2017 · 94 orang", rot=2, d="d2"), bg=NIGHT, tr="zoom")

# 16 androstenon = babi
add("babi", "Babi",
  spray(170, 220, 1.1, "", "ANDROSTENON", SKY)
  + pig(470, 200, 1.1, "d1") + heart(380, 80, .7, PINK, "beat")
  + pill(470, 330, 260, "bekerja pada babi", GOLD, DARK, 22, "d2")
  + stamp(680, 110, 200, "SIMPAN UANGMU", BRICK, 20, "d2", rot=8), tr="travel")

# 17 kaos pasangan menenangkan + pertanyaan menggantung (±70%)
add("pasangan", "Kaos pasangan",
  shirt(170, 150, .9, SKY, "", "♥") + waves(170, 50, .7, GOLD, "")
  + person(330, 150, PINK, .8, skirt=True) + thermo(430, 200, .45, "d1", .25) + T(430, 300, 0, "stres ↓", 20, GREEN, N, cls="fadeIn d1")
  + T(620, 140, 0, "dan sekarang…", 24, GOLD, N, cls="fadeIn d2")
  + T(620, 190, 0, "faktor paling", 26, CREAM, cls="zoomIn d3") + T(620, 225, 0, "diremehkan", 26, CREAM, cls="zoomIn d3")
  + card(70, 300, "J. Pers. Soc. Psychol.", "Hofer dkk., 2018", rot=-2, d="d2"), bg=NIGHT, tr="pan")

# 18 kedekatan: Westgate
add("dekat", "Westgate",
  "".join(door(120 + k * 112, 170, 1.0, f"d{1 + k // 2}", [BRICK, TEAL, GOLD, SKY, PINK, MUTED][k], str(101 + k), lit=k in (2, 3)) for k in range(6))
  + f'<g class="fadeIn d1"><rect x="60" y="226" width="680" height="10" rx="5" fill="{MUTED}"/></g>'
  + heart(400, 80, .9, PINK, "beat") + T(400, 280, 0, "tetangga sebelah pintu", 24, GOLD, N, cls="fadeIn d2")
  + card(490, 300, "Social Pressures… (buku)", "Festinger dkk., 1950", rot=2, d="d3"), year="Westgate · 1950", tr="travel")

# 19 kelas: 0, 5, 10, 15 kali hadir
add("kelas", "Moreland & Beach",
  "".join(seat(80 + c * 42, 70 + r * 40, MUTED, "", .9) for r in range(3) for c in range(16))
  + "".join(person(160 + k * 160, 230, [MUTED, SKY, TEAL, PINK][k], .5, "bob", skirt=True) + T(160 + k * 160, 320, 0, f"{n}×", 24, CREAM, cls=f"fadeIn d{k+1}")
            + stars(160 + k * 160, 350, 2 + k, f"d{k+1}", 18) for k, n in enumerate((0, 5, 10, 15)))
  + card(560, 4, "J. Exp. Soc. Psychol.", "Moreland & Beach, 1992", rot=2, d="d3"), year="kuliah besar", bg=NIGHT, tr="rise")

# 20 makin kenal, makin berubah
add("kenal", "Kniffin & Wilson",
  person(150, 160, TEAL, .8) + stars(150, 300, 5, "d1", 22) + T(150, 60, 0, "rajin & disukai", 18, GOLD, N, cls="fadeIn")
  + person(330, 160, MUTED, .8) + stars(330, 300, 2, "d1", 22) + T(330, 60, 0, "malas", 18, MUTED, N, cls="fadeIn")
  + T(240, 345, 0, "menurut rekan satu tim", 18, CREAM, N, cls="fadeIn d2")
  + f'<g class="photoIn d2"><rect x="490" y="80" width="200" height="160" rx="6" fill="{CREAM}"/>' + person(550, 150, TEAL, .45, "") + person(630, 150, MUTED, .45, "") + '</g>'
  + T(590, 285, 0, "orang asing: sama saja", 20, CREAM, N, cls="fadeIn d3") + stars(590, 320, 3, "d3", 22)
  + card(470, 4, "Evol. Hum. Behav.", "Kniffin & Wilson, 2004", rot=-2, d="d3"), tr="pan")

# 21 campuran
add("kamu", "Campuran",
  icon_circle(110, 110, "", mugface(0, 0, .55), "wajah", r=44, ly=180)
  + icon_circle(110, 270, "d1", soundwave(0, 0, 54, 36, ""), "suara", r=44, ly=340)
  + icon_circle(690, 110, "d1", nose(0, 16, .5, ""), "bau?", r=44, ly=180)
  + icon_circle(690, 270, "d2", door(0, 6, .55, "", TEAL), "sering bertemu", r=44, ly=340)
  + arrow(160, 120, 330, 170, GOLD, "d2") + arrow(160, 260, 330, 210, GOLD, "d2") + arrow(640, 120, 470, 170, GOLD, "d2") + arrow(640, 260, 470, 210, GOLD, "d2")
  + heart(400, 190, 2.2, RED, "beat") + T(400, 330, 0, "+ kebaikannya padamu", 22, GOLD, N, cls="zoomIn d3"), bg=NIGHT, tr="zoom")

# 22 kabar baik: daya tarik bisa tumbuh
add("kabar", "Kabar baik",
  person(220, 160, TEAL, .9) + person(580, 160, PINK, .9, skirt=True)
  + f'<g class="growUp d1"><rect x="390" y="150" width="20" height="160" rx="8" fill="{GREEN}"/></g>'
  + heart(400, 140, 1.4, RED, "beat")
  + pill(400, 330, 340, "bukan angka tetap", GOLD, DARK, 24, "d2")
  + lontar(720, 372, .5, "wave", "peek", "d2", flip=True), tr="rise")

# 23 catatan jujur
add("jujur", "Catatan jujur",
  doc(180, 40, 380, 280, "Catatan jujur", ["banyak studi kecil", "sebagian besar di Barat", "feromon: belum terbukti", "MHC: hasil beragam", "sumber → deskripsi"], "", rot=-1)
  + lontar(660, 340, 1.0, "lup", "slideR", "d1", flip=True), tr="pan")

# 24 komentar
add("komentar", "Komentar",
  bubble(400, 90, 560, "Yang pertama bikin kamu tertarik?", 26, "")
  + pill(180, 240, 160, "wajah", SKY, DARK, 28, "d1") + pill(400, 240, 160, "suara", PINK, DARK, 28, "d2") + pill(620, 240, 260, "caranya padaku", GOLD, DARK, 24, "d3")
  + lontar(400, 372, .55, "point", "peek", "d2"), bg=NIGHT, tr="zoom")

# 25 penutup + teaser (area kanan kosong untuk layar akhir)
add("penutup", "Penutup",
  T(200, 80, 0, "SABTU 17.00", 34, GOLD, cls="fadeIn")
  + T(200, 125, 0, "mitos keperawanan", 22, CREAM, N, cls="fadeIn d1") + T(200, 152, 0, "& malam pertama", 22, CREAM, N, cls="fadeIn d1")
  + T(200, 200, 0, "dibahas dengan kalem", 18, MUTED, N, cls="fadeIn d1")
  + lontar(200, 372, .6, "wave", "peek", "d2"), tr="travel")

open('scenes.html', 'w').write("\n".join(S))
print(len(S))
