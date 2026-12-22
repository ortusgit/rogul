import sys; sys.path.insert(0, '.')
from ghost_kit import *
sys.path.insert(0, '../video08-kimia-cinta'); from cinta_kit import brain
import importlib.util as _u; _s = _u.spec_from_file_location("tx14", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m)
TXT = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TXT[sid], body, **k))

# 1 hook: chat dibaca, hantu, "tak peduli?" -> "tak ingin menyakitimu"
add("hook", "Hook",
  phone(170, 180, 1.3, "", -6, "dibaca ✓✓", glow=False)
  + chat(300, 60, 220, "kamu di mana?", "21.03", "", True)
  + ghost(420, 200, 1.1, "d1")
  + T(620, 120, 0, "tidak peduli?", 32, CREAM, cls="zoomIn d1") + bigx(765, 112, 24, "d2")
  + stamp(600, 250, 330, "TAK INGIN MENYAKITIMU", BRICK, 28, "d2", rot=-4), bg=NIGHT, tr="zoom")

# 2 data 1 dari 4, 1 dari 5
ppl = "".join(person(110 + i * 55, 230, (PINK if i == 0 else TEAL), .55, cls="d1") for i in range(4))
ppl2 = "".join(person(480 + i * 52, 230, (GOLD if i == 0 else TEAL), .5, cls="d2") for i in range(5))
add("data", "1 dari 4",
  T(190, 110, 0, "1 dari 4", 54, PINK, cls="zoomIn") + ppl + ghost(110, 160, .4, "d1")
  + T(190, 335, 0, "pernah di-ghosting", 22, CREAM, N, cls="fadeIn d1")
  + T(585, 110, 0, "1 dari 5", 54, GOLD, cls="zoomIn d2") + ppl2
  + T(585, 335, 0, "pernah ghosting", 22, CREAM, N, cls="fadeIn d2")
  + card(295, 20, "J. Soc. Pers. Relat.", "Freedman dkk., 2019", rot=-2, d="d3"), tr="pan")

# 3 janji
add("janji", "Janji",
  T(400, 50, 0, "Di akhir video kamu akan tahu…", 26, GOLD, cls="fadeIn")
  + icon_circle(150, 175, "", ghost(0, 0, .55, ""), "kenapa ghosting", r=56)
  + icon_circle(330, 175, "d1", broken_heart(0, 0, .5, ""), "kenapa sakit", r=56)
  + icon_circle(510, 175, "d1", T(0, 14, 0, "💬", 40, CREAM), "putus tanpa hilang", r=56)
  + icon_circle(690, 175, "d2", T(0, 22, 0, "“…”", 40, GOLD), "1 kalimat", r=56)
  + lontar(400, 372, .5, "sign", "peek", "d2", sign="?"), tr="rise")

# 4 definisi
add("definisi", "Definisi",
  lontar(90, 350, .8, "wave", "pop", "")
  + chat(220, 50, 200, "halo?", "Sen", "", True) + chat(220, 100, 200, "kok diam?", "Rab", "d1", True)
  + chat(220, 150, 200, "😢", "Jum", "d2", True)
  + handset(330, 270, .7, "d2", BRICK, ring=False) + bigx(330, 270, 30, "d2")
  + f'<g class="fadeOut">{person(600, 260, PINK, .9, skirt=True)}</g>' + ghost(600, 200, 1.1, "d3")
  + T(600, 345, 0, "lenyap tanpa penjelasan", 20, MUTED, N, cls="fadeIn d3"), tr="travel")

# 5 alasan umum: mudah
add("mudah", "Lebih mudah",
  pill(220, 90, 280, "ketertarikan hilang", MUTED, CREAM, 24, "")
  + pill(220, 160, 280, "lebih mudah", GREEN, DARK, 26, "d1") + check(380, 160, 22, "d1")
  + person(570, 270, TEAL, .9) + sweat(610, 160)
  + bubble(560, 70, 230, "kita perlu bicara…", 20, "d2")
  + T(230, 330, 0, "percakapan putus = canggung", 20, MUTED, N, cls="fadeIn d3")
  + card(90, 230, "Imagin. Cogn. Pers.", "LeFebvre dkk., 2019", rot=2, d="d3"), bg=NIGHT, tr="iris")

# 6 45% keluar dari situasi beracun
add("toxic", "45%",
  T(220, 180, 0, "45%", 120, GOLD, cls="zoomIn")
  + T(220, 235, 0, "keluar dari situasi", 22, CREAM, N, cls="fadeIn d1") + T(220, 262, 0, "yang dirasa beracun", 22, CREAM, N, cls="fadeIn d1")
  + door(560, 200, 1.0, "d1", BRICK, "EXIT", lit=True)
  + T(560, 70, 0, "76 mahasiswa, 20 diskusi", 18, MUTED, N, cls="fadeIn d2")
  + card(540, 300, "Psychology of Popular Media", "Dubar dkk., 2022", rot=2, d="d3"), tr="pan")

# 7 keselamatan
add("aman", "Keselamatan",
  person(200, 270, TEAL, .9) + padlock(200, 110, .8, "d1")
  + bubble(540, 90, 280, "balas!! awas kamu…", 20, "d1", BRICK, CREAM)
  + T(540, 200, 0, "mengancam / memaksa", 24, CREAM, N, cls="fadeIn d2")
  + pill(540, 270, 300, "menghilang = sah", GREEN, DARK, 24, "d2")
  + lontar(720, 372, .35, "point", "peek", "d3", flip=True), bg=NIGHT, tr="rise")

# 8 Park & Klein: tak ingin menyakiti
add("peduli", "Park & Klein",
  T(160, 140, 0, "8", 120, GOLD, cls="zoomIn") + T(160, 200, 0, "eksperimen", 24, CREAM, N, cls="fadeIn")
  + ghost(470, 170, 1.2, "d1") + heart(530, 120, .5, PINK, "beat")
  + bubble(470, 50, 300, "aku tak mau menyakitinya…", 18, "d2")
  + T(470, 285, 0, "niat melindungi perasaan", 22, CREAM, N, cls="fadeIn d2")
  + card(560, 300, "J. Exp. Psychol. Gen.", "Park & Klein, 2024", rot=2, d="d3"), tr="zoom")

# 9 salah baca niat
add("salah", "Salah baca",
  person(180, 270, PINK, .9, skirt=True) + bubble(180, 80, 200, "dia cuek!", 22, "")
  + T(400, 180, 0, "≠", 80, GOLD, cls="zoomIn d1")
  + ghost(620, 200, 1.0, "d1") + bubble(620, 80, 250, "diam lebih halus…", 20, "d2")
  + stamp(400, 330, 340, "NIAT DIREMEHKAN", BRICK, 28, "d3", rot=-3), bg=NIGHT, tr="iris")

# 10 tanya 1 (40%)
add("tanya1", "Tanya",
  broken_heart(250, 170, 1.4, "") + T(250, 300, 0, "kenapa menyiksa?", 26, CREAM, cls="fadeIn d1")
  + phone(560, 180, 1.1, "d1", 8, "3 hari chat")
  + lontar(700, 372, .45, "sign", "peek", "d2", sign="?"), tr="travel")

# 11 Telegram 15 menit, hari ke-4
add("telegram", "Telari 2025",
  phone(150, 180, 1.15, "", -6, "15 menit/hari", glow=True)
  + calendar(330, 130, "1", "hari", "d1") + calendar(470, 130, "2", "hari", "d1") + calendar(610, 130, "3", "hari", "d2")
  + calendar(470, 290, "4", "BERUBAH", "d3", c=BRICK)
  + card(560, 300, "Comput. Hum. Behav.", "Telari dkk., 2025", rot=2, d="d3"), year="eksperimen Italia", tr="pan")

# 12 ditolak: sakit lalu mereda
add("tolak", "Ditolak",
  wall(200, 90, 240, 60, "DITOLAK", "")
  + daybar(110, 300, [.95, .6, .4, .25], BRICK, "mereda", "d1", hmax=150)
  + ghost(560, 110, .8, "d1") + T(560, 190, 0, "di-ghosting", 24, CREAM, N, cls="fadeIn d1")
  + T(560, 240, 0, "hari ke-4: sama sakit", 22, GOLD, N, cls="fadeIn d2")
  + T(400, 368, 0, "ilustrasi skematis", 14, MUTED, N, cls="fadeIn d3"), bg=NIGHT, tr="rise")

# 13 ghosting: bertahan
add("hantu", "Bertahan",
  daybar(90, 300, [.95, .9, .88, .9, .87, .9], PINK, "tetap tinggi", "", hmax=150)
  + fog(560, 110, 280, "d1") + T(560, 200, 0, "bingung", 30, CREAM, cls="zoomIn d1")
  + person(560, 300, TEAL, .6, cls="d2") + T(640, 270, 0, "ingin menyendiri", 18, MUTED, N, anchor="start", cls="fadeIn d2")
  + T(400, 368, 0, "ilustrasi skematis", 14, MUTED, N, cls="fadeIn d3"), tr="iris")

# 14 subscribe
S.append(scene(len(S) + 1, *subscribe_scene(TXT["subscribe"]), tr="zoom"))

# 15 tetap terikat (Szczesniak)
add("terikat", "Terikat",
  profile(200, 180, 1.0, "", -4, "taylor", "lagi")
  + T(500, 90, 0, "di-ghosting", 26, PINK, cls="zoomIn d1") + T(500, 130, 0, "≈ diterima", 26, GREEN, cls="zoomIn d2")
  + pill(520, 210, 320, "masih cek medsosnya", GOLD, DARK, 22, "d2")
  + pill(520, 265, 320, "ingin menghubungi lagi", TEAL, CREAM, 22, "d3")
  + card(560, 300, "Personal Relationships", "Szczesniak dkk., 2025", rot=2, d="d3"), bg=NIGHT, tr="pan")

# 16 rasa memiliki & kendali turun (Leckfor)
add("kendali", "Kendali",
  gauge(230, 110, "rasa memiliki", .35, RED, "")
  + gauge(230, 190, "rasa kendali", .3, RED, "d1")
  + ghost(560, 150, 1.0, "d1") + qperson(660, 290, .8, TEAL, "d2", "?")
  + T(560, 260, 0, "salahku di mana?", 22, CREAM, N, cls="fadeIn d2")
  + card(100, 280, "J. Soc. Pers. Relat.", "Leckfor dkk., 2023", rot=-2, d="d3"), tr="rise")

# 17 otak: penolakan & sakit fisik
add("otak", "Otak",
  brain(250, 180, 1.3, "", glow=((10, -20, RED), (-30, 10, GOLD)))
  + T(250, 320, 0, "area tumpang tindih", 22, CREAM, N, cls="fadeIn d1")
  + T(560, 120, 0, "foto mantan", 26, PINK, cls="zoomIn d1") + T(560, 170, 0, "≈", 50, GOLD, cls="zoomIn d2")
  + T(560, 220, 0, "sakit fisik", 26, RED, cls="zoomIn d2")
  + card(480, 290, "PNAS", "Kross dkk., 2011", rot=2, d="d3"), bg=NIGHT, tr="zoom")

# 18 jodoh -> ghosting wajar
add("jodoh", "Destiny",
  heart(200, 110, 1.1, PINK, "beat") + T(200, 118, 0, "JODOH", 26, CREAM, cls="zoomIn")
  + T(200, 210, 0, "“kalau jodoh,", 22, GOLD, N, cls="fadeIn d1") + T(200, 240, 0, "pasti langsung cocok”", 22, GOLD, N, cls="fadeIn d1")
  + arrowh(330, 160, 440, 160, GOLD, "d2", 6)
  + ghost(570, 120, 1.0, "d2") + gauge(570, 245, "anggap ghosting wajar", .82, RED, "d2")
  + card(480, 300, "J. Soc. Pers. Relat.", "Freedman dkk., 2019", rot=2, d="d3"), tr="pan")

# 19 dark triad, sebagian saja
add("gelap", "Sebagian",
  dotgrid(110, 90, 30, 6, cols=6, gap=40, r=14, c_on=RED, c_off=TEAL)
  + T(210, 330, 0, "sebagian pelaku saja", 20, CREAM, N, cls="fadeIn d1")
  + pill(560, 110, 300, "manipulatif", RED, CREAM, 24, "d1") + pill(560, 170, 300, "kurang empati", RED, CREAM, 24, "d2")
  + T(560, 235, 0, "terutama hubungan singkat", 20, MUTED, N, cls="fadeIn d2")
  + card(470, 280, "Acta Psychologica", "Jonason dkk., 2021", rot=2, d="d3"), year="ilustrasi skematis", bg=NIGHT, tr="iris")

# 20 tanya 2 (70%)
add("tanya2", "Tanya 2",
  qperson(220, 250, 1.1, TEAL, "", "?") + T(220, 90, 0, "kalau kamu yang pergi?", 22, GOLD, N, cls="fadeIn")
  + qperson(580, 250, 1.1, PINK, "d1", "?") + T(580, 90, 0, "kalau kamu di-ghosting?", 22, PINK, N, cls="fadeIn d1")
  + lontar(400, 372, .45, "lup", "peek", "d2"), tr="travel")

# 21 strategi putus terbaik
add("langsung", "Langsung",
  couple(200, 240, 1.0, "") + bubble(200, 70, 220, "aku mau jujur…", 20, "d1")
  + gauge(560, 110, "berbelas kasih", .9, GREEN, "d1")
  + gauge(560, 190, "amarah setelahnya", .3, BRICK, "d2")
  + card(450, 260, "Social Psychology", "Sprecher dkk., 2010", rot=2, d="d3"), tr="pan")

# 22 satu kalimat
add("kalimat", "Kalimat",
  f'<rect x="90" y="50" width="620" height="130" rx="20" fill="{CREAM}" stroke="{GOLD}" stroke-width="5"/>'
  + T(400, 105, 0, "“Aku senang mengenalmu, tapi aku", 24, DARK, N, cls="fadeIn")
  + T(400, 145, 0, "merasa ini tidak cocok untuk dilanjutkan.”", 24, DARK, N, cls="fadeIn")
  + pill(160, 250, 140, "singkat", TEAL, CREAM, 22, "d1") + pill(320, 250, 140, "jujur", GREEN, DARK, 22, "d1")
  + pill(480, 250, 140, "tanpa salah", GOLD, DARK, 19, "d2") + pill(640, 250, 140, "tanpa PHP", PINK, DARK, 22, "d2")
  + lontar(700, 372, .35, "point", "peek", "d3", flip=True), bg=NIGHT, tr="zoom")

# 23 pulih
add("pulih", "Pulih",
  ghost(200, 150, 1.0, "") + T(200, 250, 0, "cara dia menghindar", 22, MUTED, N, cls="fadeIn")
  + T(400, 160, 0, "≠", 70, GOLD, cls="zoomIn d1")
  + heart(600, 140, 1.0, GOLD, "beat") + T(600, 250, 0, "nilaimu", 28, CREAM, cls="zoomIn d1")
  + pill(400, 320, 380, "beri dirimu penutup sendiri", GREEN, DARK, 22, "d2"), tr="rise")

# 24 catatan jujur
add("jujur", "Catatan jujur",
  doc(120, 70, 250, 210, "CATATAN JUJUR", ["sampel kecil", "mahasiswa AS & Eropa", "budaya bisa beda"], "", rot=-2)
  + T(590, 140, 0, "🇺🇸 🇮🇹 → 🇮🇩 ?", 40, CREAM, cls="zoomIn d1")
  + T(590, 220, 0, "hasil bisa berbeda", 24, GOLD, N, cls="fadeIn d2")
  + lontar(620, 372, .45, "lup", "peek", "d2"), bg=NIGHT, tr="pan")

# 25 komentar
add("komentar", "Komentar",
  bubble(250, 90, 330, "pernah di-ghosting? 👻", 24, "")
  + bubble(560, 190, 330, "atau pernah ghosting? 🙊", 24, "d1", PINK, DARK)
  + T(400, 300, 0, "tulis di komentar — tanpa nama", 24, GOLD, N, cls="fadeIn d2")
  + lontar(110, 372, .45, "wave", "peek", "d2"), tr="travel")

# 26 penutup + teaser (ruang layar akhir kanan)
add("penutup", "Penutup",
  T(230, 80, 0, "KAMIS 17.00", 30, GOLD, cls="zoomIn")
  + T(230, 130, 0, "capek & kurang tidur", 22, CREAM, N, cls="fadeIn d1")
  + T(230, 160, 0, "bikin kamu menjauh?", 22, CREAM, N, cls="fadeIn d1")
  + digi(230, 230, "02.00", "d2")
  + lontar(120, 372, .5, "point", "slideL", "d2")
  + f'<rect x="440" y="40" width="320" height="180" rx="16" fill="none" stroke="{MUTED}" stroke-width="3" stroke-dasharray="10 8" class="fadeIn d3"/>'
  + T(600, 135, 0, "▶ patah hati", 22, MUTED, N, cls="fadeIn d3"), tr="zoom")

open('scenes.html', 'w').write("\n".join(S))
print(len(S))
