import sys, re, html, os; sys.path.insert(0, '.')
from lim_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx9", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m)
TXT = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TXT[sid], body, **k))

# 1 hook: temuan paling mengejutkan langsung
add("hook", "Hook",
  qperson(170, 280, 1.0, TEAL, "")
  + T(500, 80, 0, "perasaannya TIDAK JELAS", 32, CREAM, cls="zoomIn")
  + T(500, 130, 0, "=", 36, GOLD, cls="fadeIn d1")
  + stamp(500, 200, 400, "MAKIN DIPIKIRKAN", BRICK, 34, "d2", rot=-4)
  + T(500, 290, 0, "dibuktikan eksperimen", 22, GOLD, N, cls="fadeIn d3")
  + lontar(750, 372, .55, "sign", "peek", "d3", sign="?!", flip=True), bg=NIGHT, tr="zoom")
# 2 janji isi
add("janji", "Janji isi",
  T(400, 58, 0, "Di akhir video kamu akan tahu…", 26, GOLD, cls="fadeIn")
  + icon_circle(150, 180, "d1", T(0, 12, 0, "?", 50, PINK), "apa itu limerence", 60)
  + icon_circle(310, 180, "d2", brain(0, 0, .35, ""), "kenapa terjebak", 60)
  + icon_circle(470, 180, "d3", T(0, 14, 0, "18 bln?", 26, GOLD), "berapa lama", 60)
  + icon_circle(630, 180, "d4", T(0, 14, 0, "🔓", 40, CREAM), "cara keluar", 60)
  + lontar(60, 372, .6, "wave", "peek", "d4"), tr="pan")
# 3 Tennov 1979
add("tennov", "Tennov 1979",
  T(560, 80, 0, "1979", 64, GOLD, cls="zoomIn")
  + manuscript(250, 190, .9, "d1")
  + T(250, 300, 0, "Love and Limerence", 26, CREAM, cls="fadeIn d1")
  + person(520, 260, VIOLET, .8, "bob", cls="pop d2") + person(600, 265, TEAL, .75, "bob", cls="pop d2") + person(680, 262, GOLD, .8, "bob", skirt=True, cls="pop d3")
  + T(600, 155, 0, "ratusan wawancara", 22, CREAM, N, cls="fadeIn d3"), year="Dorothy Tennov", tr="zoom")
# 4 definisi
add("definisi", "Definisi",
  T(400, 70, 0, "LIMERENCE", 60, PINK, cls="zoomIn")
  + pill(255, 170, 260, "tergila-gila", GOLD, DARK, 26, "d1")
  + pill(545, 170, 260, "ingin dibalas", TEAL, CREAM, 26, "d2")
  + photo(400, 285, .7, "d3", rot=-4)
  + lontar(700, 372, .55, "lup", "peek", "d3", flip=True), bg=NIGHT, tr="travel")
# 5 umum: 64%
add("umum", "64%",
  T(230, 180, 0, "64%", 110, GOLD, cls="zoomIn")
  + T(230, 240, 0, "pernah mengalami", 24, CREAM, N, cls="fadeIn d1")
  + T(560, 180, 0, "1/3", 90, BRICK, cls="zoomIn d2")
  + T(560, 240, 0, "sangat tersiksa", 24, CREAM, N, cls="fadeIn d2")
  + T(400, 320, 0, "survei pembaca Tom Bellamy · bukan sampel acak", 18, MUTED, N, cls="fadeIn d3"), year="survei daring", tr="rise")
# 6 pikiran menyusup
add("pikiran", "Pikiran menyusup",
  icon_circle(150, 170, "d1", T(0, 14, 0, "💼", 40, CREAM), "kerja", 56)
  + icon_circle(320, 170, "d2", T(0, 14, 0, "🍜", 40, CREAM), "makan", 56)
  + icon_circle(490, 170, "d3", T(0, 14, 0, "🚿", 40, CREAM), "mandi", 56)
  + photo(650, 170, .8, "d4", rot=8)
  + T(400, 320, 0, "ciri 1: pikiran yang menyusup", 26, GOLD, N, cls="fadeIn d4"), tr="pan")
# 7 mood
add("mood", "Mood",
  moodline(400, 190, 600, 90, "", GOLD, 3)
  + face(130, 80, .9, "sad", "d1", SKY) + chat(290, 60, 110, "ok.", "22.14", "d1", size=18)
  + face(660, 80, .9, "happy", "d2", GOLD) + T(560, 70, 0, "😍 1 emoji", 22, PINK, N, cls="fadeIn d2")
  + T(400, 330, 0, "ciri 2: suasana hati tergantung DIA", 26, CREAM, N, cls="fadeIn d3"), bg=NIGHT, tr="travel")
# 8 tafsir
add("tafsir", "Tafsir sinyal",
  profile(220, 190, .95, "", rot=-5)
  + f'<g class="pop d1"><rect x="380" y="80" width="300" height="56" rx="16" fill="{CREAM}"/></g>'
  + T(530, 116, 0, "👁 dia melihat story-mu", 20, DARK, N, cls="fadeIn d1")
  + T(530, 200, 0, "= PASTI TANDA!", 36, PINK, cls="zoomIn d2")
  + T(530, 300, 0, "ciri 3: membaca makna tersembunyi", 22, GOLD, N, cls="fadeIn d3"), tr="zoom")
# 9 kristalisasi
add("kristal", "Kristalisasi",
  crystal(200, 180, 1.5, "")
  + pill(520, 100, 300, "+ kelebihan: LUAR BIASA", GOLD, DARK, 20, "d1")
  + pill(520, 170, 300, "− kekurangan: lucu kok", PINK, DARK, 20, "d2")
  + T(520, 250, 0, "versi dia di kepalamu", 24, CREAM, N, cls="fadeIn d3")
  + T(200, 330, 0, "ciri 4: kristalisasi", 24, SKY, N, cls="fadeIn d3"), bg=NIGHT, tr="rise")
# 10 nyeri dada
add("dada", "Nyeri dada",
  crack_heart(260, 180, 1.3, "")
  + T(540, 130, 0, "ketidakpastian", 30, CREAM, cls="fadeIn d1")
  + T(540, 175, 0, "memuncak", 30, CREAM, cls="fadeIn d1")
  + T(540, 250, 0, "→ nyeri di dada", 28, BRICK, N, cls="zoomIn d2")
  + lontar(720, 372, .55, "none", "peek", "d3", flip=True), year="Tennov, 1979", bg=NIGHT, tr="pan")
# 11 subscribe
_s = subscribe_scene(TXT["subscribe"])
S.append(scene(len(S) + 1, _s[0], _s[1], _s[2], _s[3] + phone(690, 250, .9, "d2", rot=10, txt="mengetik…"), tr="iris"))
# 12 dua bahan bakar
add("bahan", "Dua bahan bakar",
  flame(400, 200, 1.4, "")
  + pill(180, 120, 240, "HARAPAN", GOLD, DARK, 28, "d1")
  + pill(620, 120, 280, "KETIDAKPASTIAN", PINK, DARK, 24, "d2")
  + f'<g class="fadeIn d1"><path d="M300 130l40 40" stroke="{GOLD}" stroke-width="5"/><path d="M500 130l-40 40" stroke="{PINK}" stroke-width="5"/></g>'
  + T(400, 330, 0, "hilang satu → api meredup", 24, CREAM, N, cls="fadeIn d3"), year="menurut Tennov", bg=NIGHT, tr="zoom")
# 13 eksperimen 2011
add("eksperimen", "Eksperimen 2011",
  T(560, 70, 0, "2011", 56, GOLD, cls="zoomIn")
  + profile(220, 190, .9, "d1", rot=-4, name="kamu")
  + person(470, 220, TEAL, .6, "bob", cls="pop d2") + person(560, 222, VIOLET, .6, "bob", cls="pop d2") + person(650, 220, GOLD, .6, "bob", cls="pop d3")
  + T(560, 140, 0, "“pria-pria ini sudah melihat profilmu”", 18, CREAM, N, cls="fadeIn d2")
  + card(450, 318, "Psychological Science", "Whitchurch, Wilson &amp; Gilbert", rot=-2, d="d4"), year="Virginia · Harvard", tr="travel")
# 14 hasil
add("hasil", "Hasil",
  f'<line x1="130" y1="300" x2="670" y2="300" stroke="{MUTED}" stroke-width="3"/>'
  + bar(220, 300, 110, 120, MUTED, "suka biasa", "d1")
  + bar(400, 300, 170, 120, TEAL, "jelas sangat suka", "d2")
  + bar(580, 300, 240, 120, PINK, "tidak diketahui ?", "d3", "★")
  + T(400, 40, 0, "siapa paling menarik?", 26, CREAM, N, cls="fadeIn")
  + T(580, 360, 0, "+ paling sering dipikirkan", 18, GOLD, N, cls="fadeIn d4"), tr="rise")
# 15 dopamin
add("dopamin", "Dopamin",
  brain(210, 190, 1.0, "", glow=((-20, 0, GOLD),))
  + molecule(430, 110, "dopamin", GOLD, "d1", 1.1)
  + chat(600, 200, 220, "dibalas 2 dtk", "cepat", "d2", size=16)
  + chat(600, 260, 220, "dibalas 6 jam", "lama", "d3", size=16, mine=True)
  + T(430, 340, 0, "hadiah tak pasti = sinyal terkuat", 24, CREAM, N, cls="fadeIn d3"), bg=NIGHT, tr="pan")
# 16 ditolak 2010
add("tolak", "Ditolak 2010",
  T(560, 70, 0, "2010", 56, GOLD, cls="zoomIn")
  + mri(250, 220, .95, "d1")
  + photo(560, 200, .85, "d2", rot=5, lab="mantan")
  + T(560, 310, 0, "15 orang baru diputus", 22, CREAM, N, cls="fadeIn d3"), year="fMRI", bg=NIGHT, tr="zoom")
# 17 frustration attraction
add("frustrasi", "Frustration attraction",
  brain(190, 190, .95, "", glow=((-40, -10, GOLD), (30, 20, PINK)))
  + T(560, 100, 0, "area hadiah MENYALA", 28, GOLD, N, cls="fadeIn d1")
  + stamp(570, 190, 400, "frustration attraction", BRICK, 22, "d2", rot=-3)
  + T(560, 270, 0, "makin dihalangi, makin diinginkan", 22, CREAM, N, cls="fadeIn d3")
  + card(420, 300, "J. Neurophysiology", "Fisher dkk., 2010", rot=2, d="d4"), bg=NIGHT, tr="travel")
# 18 pertanyaan menggantung
add("gantung", "Pertanyaan",
  T(400, 120, 0, "berapa lama?", 44, GOLD, cls="zoomIn")
  + T(400, 210, 0, "bisa jadi cinta sungguhan?", 36, PINK, cls="zoomIn d1")
  + digi(400, 300, "??:??", "d2")
  + lontar(100, 372, .7, "sign", "peek", "d2", sign="?"), tr="iris")
# 19 durasi
add("durasi", "Durasi",
  f'<line x1="100" y1="200" x2="700" y2="200" stroke="{MUTED}" stroke-width="4"/>'
  + f'<g class="growUp d1"><rect x="300" y="180" width="300" height="40" rx="20" fill="{PINK}"/></g>'
  + T(300, 260, 0, "18 bulan", 26, GOLD, cls="fadeIn d1") + T(600, 260, 0, "3 tahun", 26, GOLD, cls="fadeIn d2")
  + T(400, 100, 0, "paling sering", 30, CREAM, N, cls="fadeIn")
  + T(400, 330, 0, "diberi harapan terus → bisa jauh lebih lama", 22, BRICK, N, cls="fadeIn d3"), year="perkiraan Tennov", tr="pan")
# 20 beda dengan cinta
add("beda", "Beda dengan cinta",
  pill(220, 90, 260, "LIMERENCE", PINK, DARK, 28, "")
  + pill(580, 90, 220, "CINTA", TEAL, CREAM, 28, "d1")
  + T(220, 170, 0, "“dia membalasku?”", 24, CREAM, N, cls="fadeIn d1")
  + T(580, 170, 0, "“dia bahagia?”", 24, CREAM, N, cls="fadeIn d2")
  + f'<line x1="400" y1="70" x2="400" y2="230" stroke="{MUTED}" stroke-width="3" stroke-dasharray="8 6"/>'
  + stamp(400, 300, 440, "sering disebut cinta, padahal bukan", BRICK, 20, "d3", rot=-2), year="Tennov", tr="zoom")
# 21 berubah jadi keterikatan
add("ubah", "Berubah",
  flame(200, 190, 1.1, "") 
  + f'<g class="fadeIn d1"><path d="M300 190h120" stroke="{GOLD}" stroke-width="7"/><path d="M415 175l22 15-22 15z" fill="{GOLD}"/></g>'
  + house(560, 180, 1.4, "d2", TEAL)
  + gauge(560, 300, "rasa aman ↑", .85, LEAF, "d3", 240)
  + gauge(200, 300, "debaran ↓", .35, PINK, "d3", 200), tr="rise")
# 22 bahaya
add("bahaya", "Bahaya",
  qperson(170, 280, .9, VIOLET, "", q="?!")
  + pill(500, 80, 280, "tidak tersedia", MUTED, DARK, 22, "d1")
  + pill(500, 140, 280, "tidak cocok", MUTED, DARK, 22, "d1")
  + pill(500, 200, 280, "sinyal campur aduk", MUTED, DARK, 22, "d2")
  + stamp(500, 290, 320, "CEMAS + KETAGIHAN", BRICK, 26, "d3", rot=-4), bg=NIGHT, tr="pan")
# 23 keluar 1: bisukan
add("keluar1", "Cara keluar 1",
  T(400, 50, 0, "cara keluar #1", 26, GOLD, cls="fadeIn")
  + profile(230, 210, .85, "d1", rot=-4)
  + blockbtn(530, 160, "BISUKAN", "d2", BRICK)
  + blockbtn(530, 240, "BLOKIR", "d3", DARK)
  + T(530, 320, 0, "tak ada lagi yang bisa dicek", 22, CREAM, N, cls="fadeIn d3"), year="Tom Bellamy", tr="travel")
# 24 keluar 2: realistis
add("keluar2", "Cara keluar 2",
  T(400, 50, 0, "cara keluar #2", 26, GOLD, cls="fadeIn")
  + f'<g class="pop d1"><ellipse cx="230" cy="180" rx="150" ry="90" fill="{CREAM}"/></g>'
  + T(230, 170, 0, "lamunan indah…", 24, DARK, N, cls="fadeIn d1") + heart(230, 215, .6, PINK, "pop d1")
  + f'<g class="fadeIn d2"><path d="M400 180h70" stroke="{GOLD}" stroke-width="6"/><path d="M465 167l18 13-18 13z" fill="{GOLD}"/></g>'
  + chat(590, 150, 200, "maaf ya…", "ditolak", "d2", size=18)
  + face(590, 240, .9, "o", "d3", SKY)
  + T(400, 330, 0, "bayangkan versi realistis", 24, CREAM, N, cls="fadeIn d3"), bg=NIGHT, tr="zoom")
# 25 keluar 3: isi ruang kosong
add("keluar3", "Cara keluar 3",
  T(400, 50, 0, "cara keluar #3", 26, GOLD, cls="fadeIn")
  + icon_circle(180, 180, "d1", T(0, 14, 0, "🎯", 40, CREAM), "tujuan baru", 60)
  + icon_circle(400, 180, "d2", T(0, 14, 0, "🎨", 40, CREAM), "hobi", 60)
  + icon_circle(620, 180, "d3", T(0, 14, 0, "👥", 40, CREAM), "teman", 60)
  + T(400, 320, 0, "sumber hadiah lain selain dia", 24, CREAM, N, cls="fadeIn d3")
  + lontar(740, 372, .55, "wave", "peek", "d3", flip=True), tr="pan")
# 26 catatan jujur + pustaka
refs = [("Tennov 1979", "Love and Limerence"), ("Whitchurch dkk. 2011", "Psychological Science"),
        ("Fisher dkk. 2010", "J. Neurophysiology"), ("Marshall dkk. 2025", "Psychological Reports"),
        ("Bellamy 2025", "Smitten (buku)"), ("Wyant 2021", "J. Patient Experience")]
add("catatan", "Catatan jujur & pustaka",
  f'<g transform="translate(400 70) rotate(-1)"><g class="pop"><rect x="-300" y="-40" width="600" height="80" rx="6" fill="{CREAM}"/>'
  f'<text x="-280" y="-6" {F} font-size="24" fill="{BRICK}">Catatan jujur</text>'
  f'<text x="-280" y="24" {N} font-size="16" fill="{DARK}">bukan diagnosis resmi · riset masih muda · mengganggu? → psikolog</text></g></g>'
  + "".join(card(70 + (k % 3) * 230, 140 + (k // 3) * 90, j, a, rot=(-2 if k % 2 else 2), d=f"d{k+1}") for k, (a, j) in enumerate(refs))
  + T(400, 350, 0, "lengkap di deskripsi ↓", 20, CREAM, N, cls="fadeIn d6"), tr="rise")
# 27 komentar
add("komentar", "Komentar",
  bubble(280, 120, 300, "pernah, 2 tahun 😵", 24, "d1", fill=PINK)
  + bubble(520, 210, 280, "lepas dalam 3 bulan 💪", 22, "d2", fill=TEAL, col=CREAM, tail="r")
  + T(400, 320, 0, "tulis di kolom komentar ↓", 26, CREAM, cls="fadeIn d3")
  + lontar(110, 372, .8, "point", "peek", "d3"), tr="zoom")
# 28 penutup (ruang layar akhir)
add("penutup", "Penutup",
  T(400, 50, 0, "SABTU 17.00 WIB", 24, GOLD, M, cls="fadeIn")
  + T(400, 100, 0, "Kenapa patah hati terasa sakit di badan?", 30, CREAM, cls="zoomIn d1")
  + T(400, 140, 0, "sambil menunggu: kimia di otakmu saat jatuh cinta ↓", 19, MUTED, N, cls="fadeIn d2")
  + f'<g class="fadeIn d3"><rect x="90" y="165" width="300" height="170" rx="12" fill="none" stroke="{MUTED}" stroke-width="3" stroke-dasharray="10 8"/>'
  f'<rect x="440" y="165" width="270" height="170" rx="12" fill="none" stroke="{MUTED}" stroke-width="3" stroke-dasharray="10 8"/></g>'
  + lontar(745, 372, .7, "wave", "peek", "d2", flip=True), tr="iris")

open('scenes.html', 'w').write("\n".join(S))
ids = re.findall(r'data-id="([^"]+)"', "\n".join(S))
print(len(S), "adegan"); print(" ".join(ids))
