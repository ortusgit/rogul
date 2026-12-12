import sys, re; sys.path.insert(0, '.')
from ph_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx10", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m)
TXT = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TXT[sid], body, **k))
def arrow(x1, y, x2, d="d1", c=GOLD):
    return f'<g class="fadeIn {d}"><path d="M{x1} {y}H{x2-14}" stroke="{c}" stroke-width="7"/><path d="M{x2-16} {y-14}l22 14-22 14z" fill="{c}"/></g>'

# 1 hook: foto mantan = kulit kepanasan
add("hook", "Hook",
  broken_heart(130, 170, 1.3, "", RED, 16)
  + photo(330, 170, .9, "d1", rot=-6, lab="mantan")
  + T(470, 185, 0, "=", 60, GOLD, cls="zoomIn d1")
  + arm_heat(630, 175, .85, "d2")
  + stamp(400, 320, 380, "BUKAN LEBAY", BRICK, 34, "d3", rot=-3)
  + lontar(760, 372, .5, "sign", "peek", "d3", sign="!", flip=True), bg=NIGHT, tr="zoom")
# 2 janji
add("janji", "Janji isi",
  T(400, 58, 0, "Di akhir video kamu akan tahu…", 26, GOLD, cls="fadeIn")
  + icon_circle(150, 180, "d1", brain(0, 0, .33, ""), "kenapa sakit", 60)
  + icon_circle(310, 180, "d2", heart_organ(0, 6, .35, ""), "bahaya jantung?", 60)
  + icon_circle(470, 180, "d3", T(0, 14, 0, "11 mg?", 26, GOLD), "berapa lama", 60)
  + icon_circle(630, 180, "d4", T(0, 14, 0, "✚", 44, LEAF), "yang membantu", 60)
  + lontar(60, 372, .6, "wave", "peek", "d4"), tr="pan")
# 3 bahasa
add("bahasa", "Bahasa rasa sakit",
  bubble(200, 90, 220, "sakit hati", 26, "", fill=PINK)
  + bubble(560, 120, 220, "hati hancur", 26, "d1", fill=CREAM, tail="r")
  + bubble(250, 220, 220, "luka batin", 26, "d2", fill=SKY)
  + bubble(560, 250, 200, "“it hurts”", 24, "d2", fill=GOLD, tail="r")
  + T(400, 345, 0, "kebetulan?", 30, CREAM, cls="zoomIn d3"), year="banyak bahasa", tr="travel")
# 4 alarm evolusi
add("alarm", "Alarm sosial",
  "".join(person(380 + k * 60, 230, c, .7, "bob", cls="pop d1") for k, c in enumerate((TEAL, GOLD, VIOLET, SKY)))
  + person(140, 240, MUTED, .7, "bob", cls="pop")
  + f'<path d="M190 240h120" stroke="{MUTED}" stroke-width="4" stroke-dasharray="10 8" class="fadeIn d2"/>'
  + f'<g transform="translate(140 110)"><g class="pop d2"><g class="beat"><circle r="40" fill="{RED}"/><text y="14" text-anchor="middle" {F} font-size="40" fill="{CREAM}">!</text></g></g></g>'
  + T(470, 90, 0, "terbuang = bahaya", 30, GOLD, cls="fadeIn d2")
  + T(470, 340, 0, "rasa sakit sosial = alarm agar tetap terhubung", 22, CREAM, N, cls="fadeIn d3"), year="hipotesis", bg=NIGHT, tr="rise")
# 5 cyberball
add("cyberball", "Cyberball 2003",
  T(620, 70, 0, "2003", 56, GOLD, cls="zoomIn")
  + person(200, 270, TEAL, .8, "bob") + person(400, 150, GOLD, .7, "bob", cls="pop d1") + person(580, 270, VIOLET, .8, "bob", cls="pop d1")
  + f'<path d="M420 170Q500 180 560 230" stroke="{CREAM}" stroke-width="3" stroke-dasharray="6 6" fill="none" class="fadeIn d2"/>'
  + ball(500, 190, 14, "d2")
  + T(200, 345, 0, "kamu", 20, TEAL, N, cls="fadeIn d1")
  + card(560, 300, "Science", "Eisenberger dkk., 2003", rot=2, d="d3"), year="lempar bola virtual", tr="pan")
# 6 hasil cyberball
add("cyberhasil", "dACC aktif",
  brain(230, 190, 1.1, "", glow=((10, -30, RED),))
  + T(540, 110, 0, "dikucilkan", 32, CREAM, cls="fadeIn d1")
  + arrow(420, 175, 660, "d1")
  + pill(540, 240, 300, "area ‘tidak enak’ rasa sakit", RED, CREAM, 20, "d2")
  + T(540, 320, 0, "makin aktif = makin tersisih", 22, GOLD, N, cls="fadeIn d3"), year="anterior cingulate", bg=NIGHT, tr="zoom")
# 7 Kross
add("kross", "Kross 2011",
  T(560, 70, 0, "2011", 56, GOLD, cls="zoomIn")
  + broken_heart(200, 180, 1.4, "", RED, 18)
  + T(560, 160, 0, "40 orang", 44, CREAM, cls="zoomIn d1")
  + T(560, 205, 0, "baru diputus, tanpa mau", 22, PINK, N, cls="fadeIn d2")
  + card(455, 290, "PNAS", "Kross, Berman, Mischel dkk.", rot=-2, d="d3"), year="Univ. Michigan", tr="travel")
# 8 dua tugas
add("tugas", "Dua tugas",
  mri(170, 220, .75, "")
  + photo(340, 170, .7, "d1", rot=-5, lab="mantan")
  + T(255, 330, 0, "tugas 1: foto mantan", 20, CREAM, N, cls="fadeIn d1")
  + f'<line x1="440" y1="80" x2="440" y2="330" stroke="{MUTED}" stroke-width="3" stroke-dasharray="8 6"/>'
  + arm_heat(610, 180, .85, "d2")
  + T(610, 330, 0, "tugas 2: panas di lengan", 20, CREAM, N, cls="fadeIn d2"), bg=NIGHT, tr="pan")
# 9 hasil Kross
add("hasil", "Tumpang tindih",
  venn(260, 190, 100, "", "foto mantan", "panas")
  + pill(580, 120, 300, "korteks somatosensorik II", GOLD, DARK, 20, "d1")
  + pill(580, 180, 300, "insula belakang", GOLD, DARK, 20, "d2")
  + T(580, 260, 0, "area SENSASI TUBUH", 28, RED, cls="zoomIn d3")
  + T(580, 300, 0, "ikut menyala", 22, CREAM, N, cls="fadeIn d3"), tr="zoom")
# 10 kutipan
add("kutip", "Kutipan",
  f'<g transform="translate(400 170) rotate(-1)"><g class="pop"><rect x="-320" y="-90" width="640" height="180" rx="8" fill="{CREAM}"/>'
  f'<text x="-290" y="-30" {F} font-size="70" fill="{BRICK}">“</text>'
  f'<text y="0" text-anchor="middle" {F} font-size="28" fill="{DARK}">makna baru bagi ungkapan</text>'
  f'<text y="45" text-anchor="middle" {F} font-size="28" fill="{DARK}">bahwa penolakan itu MENYAKITKAN</text></g></g>'
  + T(400, 310, 0, "— Kross dkk., PNAS 2011", 20, GOLD, M, cls="fadeIn d2")
  + lontar(720, 372, .55, "lup", "peek", "d2", flip=True), tr="iris")
# 11 subscribe
_s = subscribe_scene(TXT["subscribe"])
S.append(scene(len(S) + 1, _s[0], _s[1], _s[2], _s[3] + pillbottle(690, 260, .7, "d2"), tr="iris"))
# 12 parasetamol
add("parasetamol", "Parasetamol 2010",
  T(560, 70, 0, "2010", 56, GOLD, cls="zoomIn")
  + pillbottle(200, 200, 1.1, "")
  + calendar(470, 210, "21", "hari", "d1", TEAL)
  + T(640, 190, 0, "vs", 30, MUTED, cls="fadeIn d2")
  + T(640, 240, 0, "pil kosong", 22, CREAM, N, cls="fadeIn d2")
  + T(400, 340, 0, "catatan ‘sakit hati’ setiap malam", 22, CREAM, N, cls="fadeIn d3"), year="DeWall dkk.", tr="travel")
# 13 hasil parasetamol
add("parahasil", "Hasil",
  f'<line x1="120" y1="290" x2="700" y2="290" stroke="{MUTED}" stroke-width="3"/><line x1="120" y1="80" x2="120" y2="290" stroke="{MUTED}" stroke-width="3"/>'
  + f'<g class="fadeIn d1"><polyline points="120,170 300,172 500,168 700,170" fill="none" stroke="{MUTED}" stroke-width="6"/></g>'
  + f'<g class="fadeIn d2"><polyline points="120,170 300,180 380,200 500,225 700,240" fill="none" stroke="{TEAL}" stroke-width="7" class="ecg"/></g>'
  + T(700, 155, 0, "pil kosong", 18, MUTED, N, anchor="end", cls="fadeIn d1")
  + T(700, 270, 0, "parasetamol", 18, TEAL, N, anchor="end", cls="fadeIn d2")
  + f'<line x1="380" y1="80" x2="380" y2="290" stroke="{GOLD}" stroke-width="3" stroke-dasharray="6 6" class="fadeIn d3"/>'
  + T(380, 70, 0, "± hari ke-9", 20, GOLD, N, cls="fadeIn d3")
  + T(410, 335, 0, "sakit hati ↓ · area sakit sosial kurang aktif", 20, CREAM, N, cls="fadeIn d3"), year="Psychological Science", tr="rise")
# 14 jangan
add("jangan", "Jangan dicoba",
  pillbottle(220, 190, 1.1, "")
  + f'<g class="pop d1"><circle cx="250" cy="190" r="120" fill="none" stroke="{RED}" stroke-width="14"/><path d="M165 105l170 170" stroke="{RED}" stroke-width="14"/></g>'
  + pill(560, 110, 260, "studi kecil", MUTED, DARK, 22, "d1")
  + pill(560, 170, 260, "efek tipis", MUTED, DARK, 22, "d2")
  + stamp(560, 260, 300, "JANGAN DICOBA", RED, 30, "d3", rot=-4), bg=NIGHT, tr="zoom")
# 15 koreksi 2014
add("koreksi", "Koreksi 2014",
  T(400, 60, 0, "2014: dianalisis ulang", 30, GOLD, cls="zoomIn")
  + brain(220, 210, .9, "d1", glow=((-20, 0, RED),))
  + brain(580, 210, .9, "d2", glow=((20, 10, PINK),))
  + T(220, 330, 0, "sakit fisik", 22, RED, N, cls="fadeIn d1") + T(580, 330, 0, "ditolak", 22, PINK, N, cls="fadeIn d2")
  + T(400, 215, 0, "≠", 64, CREAM, cls="zoomIn d3"), year="Woo dkk., Nature Comm.", tr="pan")
# 16 jadi
add("jadi", "Bertetangga",
  f'<g class="pop"><rect x="120" y="100" width="260" height="160" rx="14" fill="{RED}" opacity=".85"/><rect x="420" y="100" width="260" height="160" rx="14" fill="{PINK}" opacity=".85"/></g>'
  + T(250, 190, 0, "🔥 terbakar", 26, CREAM, N, cls="fadeIn d1") + T(550, 190, 0, "💔 ditolak", 26, DARK, N, cls="fadeIn d1")
  + T(400, 70, 0, "bertetangga, kodenya lain", 26, GOLD, N, cls="fadeIn d2")
  + stamp(400, 320, 320, "TAPI SAKITNYA NYATA", BRICK, 26, "d3", rot=-3), tr="travel")
# 17 gantung
add("gantung", "Pertanyaan",
  heart_organ(240, 200, 1.2, "")
  + T(530, 150, 0, "bisa melukai", 34, CREAM, cls="zoomIn d1")
  + T(530, 200, 0, "JANTUNG?", 48, RED, cls="zoomIn d2")
  + ecg(530, 280, 300, "d2")
  + lontar(100, 372, .7, "sign", "peek", "d2", sign="?"), bg=NIGHT, tr="iris")
# 18 takotsubo
add("takotsubo", "Takotsubo",
  T(400, 60, 0, "SINDROM TAKOTSUBO", 38, PINK, cls="zoomIn")
  + T(400, 100, 0, "alias sindrom patah hati · Jepang 1990", 20, CREAM, N, cls="fadeIn d1")
  + octopot(250, 250, 1.0, "d2")
  + T(560, 230, 0, "takotsubo =", 28, GOLD, cls="fadeIn d2")
  + T(560, 275, 0, "perangkap gurita", 28, CREAM, cls="fadeIn d3"), year="kardiologi", tr="zoom")
# 19 mekanisme
add("mekanisme", "Mekanisme",
  molecule(150, 140, "hormon stres", RED, "", 1.1)
  + arrow(230, 200, 330, "d1")
  + heart_organ(450, 210, 1.1, "d1", balloon=True)
  + T(430, 352, 0, "bilik kiri melemah & menggelembung", 20, CREAM, N, cls="fadeIn d2")
  + octopot(660, 230, .7, "d3")
  + T(660, 320, 0, "mirip!", 20, GOLD, N, cls="fadeIn d3"), year="diduga", bg=NIGHT, tr="pan")
# 20 siapa
add("siapa", "Siapa",
  chest_person(150, 260, .9, PINK, "")
  + pill(150, 80, 220, "nyeri dada + sesak", RED, CREAM, 18, "d1")
  + "".join(person(330 + k * 45, 230, PINK if k < 9 else SKY, .42, "bob", cls=f"pop d{2 + k // 5}", skirt=k < 9) for k in range(10))
  + T(530, 130, 0, "±9 dari 10", 40, GOLD, cls="zoomIn d2")
  + T(530, 320, 0, "perempuan, umumnya pascamenopause", 20, CREAM, N, cls="fadeIn d3"), year="ACC 2024", tr="rise")
# 21 pulih
add("pulih", "Pulih",
  heart_organ(200, 200, 1.1, "")
  + ecg(500, 140, 380, "d1", LEAF)
  + pill(500, 210, 340, "pulih: beberapa hari–minggu", LEAF, DARK, 20, "d1")
  + f'<g class="pop d2"><rect x="330" y="260" width="340" height="70" rx="14" fill="{RED}"/></g>'
  + T(500, 303, 0, "nyeri dada mendadak → dokter!", 22, CREAM, N, cls="fadeIn d3"), tr="zoom")
# 22 duka
add("duka", "Duka",
  T(230, 200, 0, "21×", 120, RED, cls="zoomIn")
  + T(230, 260, 0, "risiko serangan jantung", 22, CREAM, N, cls="fadeIn d1")
  + f'<g class="pop d1"><circle cx="560" cy="170" r="80" fill="{BG2}" stroke="{GOLD}" stroke-width="5"/><path d="M560 170V115M560 170l35 20" stroke="{CREAM}" stroke-width="6" stroke-linecap="round"/></g>'
  + T(560, 290, 0, "24 jam setelah orang", 20, CREAM, N, cls="fadeIn d2") + T(560, 318, 0, "terdekat meninggal", 20, CREAM, N, cls="fadeIn d2")
  + card(120, 300, "Circulation", "Mostofsky dkk., 2012", rot=-2, d="d3"), bg=NIGHT, tr="travel")
# 23 durasi
add("durasi", "11 minggu",
  calendar(230, 180, "11", "minggu", "", TEAL)
  + T(530, 120, 0, "155 mahasiswa", 28, CREAM, cls="fadeIn d1")
  + T(530, 175, 0, "mulai melihat", 22, MUTED, N, cls="fadeIn d1")
  + T(530, 215, 0, "sisi positifnya", 30, GOLD, cls="zoomIn d2")
  + T(530, 300, 0, "tiap orang berbeda", 20, PINK, N, cls="fadeIn d3"), year="J. Positive Psychology", tr="pan")
# 24 bantu
add("bantu", "Negative reappraisal",
  photo(200, 170, .9, "", rot=-6, lab="mantan")
  + bubble(220, 300, 260, "ingat sisi buruknya", 20, "d1", fill=GOLD)
  + gauge(560, 140, "rasa cinta ↓", .3, PINK, "d2", 260)
  + gauge(560, 220, "rasa tak enak sesaat ↑", .65, RED, "d3", 260)
  + card(450, 280, "J. Exp. Psychology", "Langeslag &amp; Sanchez, 2018", rot=2, d="d3"), bg=NIGHT, tr="zoom")
# 25 bantu2
add("bantu2", "Rawat seperti luka",
  icon_circle(170, 170, "d1", T(0, 14, 0, "😴", 40, CREAM), "istirahat", 60)
  + icon_circle(400, 170, "d2", T(0, 14, 0, "🚶", 40, CREAM), "bergerak", 60)
  + icon_circle(630, 170, "d3", T(0, 14, 0, "🤝", 40, CREAM), "dukungan", 60)
  + T(400, 320, 0, "jangan menyendiri", 30, GOLD, cls="zoomIn d3"), tr="rise")
# 26 catatan + pustaka
refs = [("Eisenberger 2003", "Science"), ("Kross 2011", "PNAS"), ("DeWall 2010", "Psychological Science"),
        ("Woo 2014", "Nature Communications"), ("Mostofsky 2012", "Circulation"), ("Langeslag 2018", "J. Exp. Psychology")]
add("catatan", "Catatan jujur & pustaka",
  f'<g transform="translate(400 70) rotate(-1)"><g class="pop"><rect x="-300" y="-40" width="600" height="80" rx="6" fill="{CREAM}"/>'
  f'<text x="-280" y="-6" {F} font-size="24" fill="{BRICK}">Catatan jujur</text>'
  f'<text x="-280" y="24" {N} font-size="16" fill="{DARK}">studi kecil · masih diperdebatkan · berlarut? → psikolog</text></g></g>'
  + "".join(card(70 + (k % 3) * 230, 140 + (k // 3) * 90, j, a, rot=(-2 if k % 2 else 2), d=f"d{k+1}") for k, (a, j) in enumerate(refs))
  + T(400, 350, 0, "lengkap di deskripsi ↓", 20, CREAM, N, cls="fadeIn d6"), tr="rise")
# 27 komentar
add("komentar", "Komentar",
  bubble(280, 120, 300, "3 bulan, akhirnya lega 💪", 22, "d1", fill=PINK)
  + bubble(520, 210, 280, "setahun lebih 😵", 22, "d2", fill=TEAL, col=CREAM, tail="r")
  + T(400, 320, 0, "tulis di kolom komentar ↓", 26, CREAM, cls="fadeIn d3")
  + lontar(110, 372, .8, "point", "peek", "d3"), tr="zoom")
# 28 penutup (ruang layar akhir)
add("penutup", "Penutup",
  T(400, 50, 0, "BESOK 17.00 WIB", 24, GOLD, M, cls="fadeIn")
  + T(400, 100, 0, "MARATON: Cinta, Cemburu &amp; Kesetiaan", 30, CREAM, cls="zoomIn d1")
  + T(400, 140, 0, "sambil menunggu: kenapa crush bikin kamu gila ↓", 19, MUTED, N, cls="fadeIn d2")
  + f'<g class="fadeIn d3"><rect x="90" y="165" width="300" height="170" rx="12" fill="none" stroke="{MUTED}" stroke-width="3" stroke-dasharray="10 8"/>'
  f'<rect x="440" y="165" width="270" height="170" rx="12" fill="none" stroke="{MUTED}" stroke-width="3" stroke-dasharray="10 8"/></g>'
  + lontar(745, 372, .7, "wave", "peek", "d2", flip=True), tr="iris")

open('scenes.html', 'w').write("\n".join(S))
ids = re.findall(r'data-id="([^"]+)"', "\n".join(S))
print(len(S), "adegan"); print(" ".join(ids))
