import sys; sys.path.insert(0, '.')
from gairah_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx18", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m)
TXT = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TXT[sid], body, **k))

# 1 hook — pasangan diikat velcro + meter naik (visual bergerak sejak frame 1)
add("hook", "Hook", STYLE
  + crawler(200, 210, TEAL, 1.1, "", hair=DARK)
  + crawler(225, 262, PINK, 1.1, "", hair=GOLD)
  + strap(210, 228, 235, 280, "")
  + barrier(390, 290, 40, 90, "")
  + T(560, 95, 0, "VELCRO?!", 52, GOLD, cls="zoomIn")
  + meter(600, 300, .85, "kualitas hubungan ▲", GREEN, "d1")
  + T(560, 140, 0, "7 menit", 26, CREAM, N, cls="fadeIn d1"), bg=NIGHT, tr="zoom")

# 2 kejutan kedua (detik ±8–17): 40%
add("kejutan", "40 persen",
  bigpct(230, 190, "40%", "masih sangat cinta", GOLD, "", 120)
  + T(230, 300, 0, "menikah > 10 tahun (AS)", 22, CREAM, N, cls="fadeIn d1")
  + couple(620, 190, .9, "d1")
  + heart(620, 90, .7, RED)
  + card(470, 300, "SPPS 3(2)", "O'Leary dkk., 2012", rot=2, d="d2"), bg=NIGHT, tr="iris")

# 3 janji
add("janji", "Janji",
  T(400, 50, 0, "Di akhir video kamu akan tahu…", 26, GOLD, cls="fadeIn")
  + icon_circle(170, 175, "", flame(0, 10, .55, "", dim=True), "kenapa memudar", r=62)
  + icon_circle(400, 175, "d1", T(0, 18, 0, "😐", 46, CREAM), "bahaya bosan", r=62)
  + icon_circle(630, 175, "d2", T(0, 18, 0, "3", 50, CREAM), "ide kencan sains", r=62)
  + lontar(735, 372, .45, "wave", "peek", "d2"), tr="rise")

# 4 ekspansi diri
add("ekspansi", "Ekspansi diri",
  f'<g class="pop"><circle cx="230" cy="190" r="70" fill="{TEAL}" opacity=".85"/></g>'
  + f'<g class="pop d1"><circle cx="330" cy="190" r="70" fill="{PINK}" opacity=".7"/></g>'
  + T(230, 195, 0, "aku", 26, CREAM, cls="fadeIn")
  + T(330, 195, 0, "kamu", 26, DARK, cls="fadeIn d1")
  + T(280, 300, 0, "diri yang meluas", 24, GOLD, N, cls="fadeIn d2")
  + checklist(450, 110, ["dunia baru", "cerita baru", "kebiasaan baru"], 2, 280)
  + T(400, 50, 0, "teori ekspansi diri — Aron & Aron", 22, MUTED, N, cls="fadeIn"), tr="pan")

# 5 laju melambat — kurva naik lalu landai
add("lambat", "Melambat", STYLE
  + axes(110, 100, 580, 200, "penemuan baru")
  + curve(110, 100, 580, 200, "", pts=[0, .55, .78, .86, .9, .92, .93, .94], c=GOLD)
  + T(230, 80, 0, "awal: cepat!", 22, GOLD, N, cls="fadeIn d1")
  + T(560, 85, 0, "lalu melambat…", 22, CREAM, N, cls="fadeIn d3")
  + lontar(735, 372, .4, "lup", "peek", "d3"), bg=NIGHT, tr="rise")

# 6 bulan madu Jerman
add("madu", "Bulan madu", STYLE
  + axes(110, 100, 580, 200, "kepuasan")
  + curve(110, 100, 580, 200, "", pts=[.35, .95, .85, .6, .55, .55, .55], c=PINK)
  + T(260, 120, 0, "±1 tahun", 26, GOLD, cls="fadeIn d2")
  + arrowh(260, 135, 320, 185, GOLD, "d2")
  + pill(560, 90, 280, "554 orang · 8 tahun", BG2, CREAM, 20, "d1")
  + card(470, 300, "J. Family Psych.", "Johnson & Neyer, 2019", rot=-2, d="d3"), tr="pan")

# 7 normal
add("normal", "Normal",
  flame(230, 200, 1.1, "", dim=True)
  + T(230, 330, 0, "mereda = NORMAL", 26, GREEN, cls="zoomIn d1")
  + T(560, 140, 0, "yang perlu diwaspadai…", 22, CREAM, N, cls="fadeIn d2")
  + T(560, 215, 0, "BOSAN", 64, BRICK, cls="zoomIn d3")
  + zzz(660, 120, .7, "d3"), bg=NIGHT, tr="zoom")

# 8 Tsapelas: tahun 7 -> tahun 16
add("tsapelas", "Tahun ke-7",
  calendar(200, 180, "7", "tahun ke-", "")
  + tired(320, 170, TEAL, .6, "d1")
  + arrowh(380, 180, 470, 180, GOLD, "d2")
  + calendar(580, 180, "16", "tahun ke-", "d2")
  + battery(700, 180, .2, .6, "d3")
  + T(400, 60, 0, "123 pasangan · Detroit", 24, GOLD, N, cls="fadeIn")
  + card(260, 300, "Psychological Science 20(5)", "Tsapelas dkk., 2009", rot=2, d="d3"), tr="travel")

# 9 rasa dekat
add("dekat", "Rasa dekat",
  chain(150, 180, [("rasa", "BOSAN"), ("rasa dekat", "↓ turun", BRICK), ("kepuasan", "↓ turun", BRICK)], 1, GOLD, 250)
  + T(400, 310, 0, "bukan pertengkaran besar —", 22, CREAM, N, cls="fadeIn d3")
  + T(400, 345, 0, "hari-hari yang datar", 26, GOLD, cls="fadeIn d4"), bg=NIGHT, tr="iris")

# 10 tanya ±40%
add("tanya1", "Bisa dinyalakan?",
  flame(400, 170, 1.3, "")
  + T(400, 60, 0, "bisa dinyalakan lagi?", 34, GOLD, cls="zoomIn")
  + strap(300, 300, 500, 300, "d2")
  + T(400, 345, 0, "eksperimen velcro…", 22, CREAM, N, cls="fadeIn d2")
  + lontar(110, 372, .5, "sign", "peek", "d1", sign="?"), tr="zoom")

# 11 velcro detail
add("velcro", "Laboratorium", STYLE
  + crawler(170, 220, TEAL, 1, "", hair=DARK)
  + crawler(195, 270, PINK, 1, "", hair=GOLD)
  + strap(180, 238, 205, 290, "d1")
  + pillow(300, 160, .8, "d1")
  + barrier(430, 300, 40, 90, "d2")
  + f'<line x1="80" y1="310" x2="720" y2="310" stroke="{MUTED}" stroke-width="4"/>'
  + pill(600, 110, 260, "tanpa tangan · lengan · gigi", BRICK, CREAM, 19, "d2")
  + T(600, 200, 0, "pergelangan + kaki", 22, CREAM, N, cls="fadeIn d3"), bg=NIGHT, tr="pan")

# 12 hadiah vs bola
add("hadiah", "Kontrol",
  T(210, 70, 0, "< 1 menit = 🍬", 30, GOLD, cls="zoomIn")
  + crawler(210, 200, TEAL, .8, "d1", hair=DARK)
  + T(210, 300, 0, "seru & baru", 22, GREEN, N, cls="fadeIn d1")
  + f'<line x1="400" y1="60" x2="400" y2="330" stroke="{MUTED}" stroke-width="3" stroke-dasharray="6 8"/>'
  + tperson(520, 170, SKY, .65, "d2", hair=DARK) + tperson(700, 170, MUTED, .65, "d2", hair=GOLD)
  + ball(610, 240, 14, "d2")
  + T(610, 80, 0, "bip… bip…", 24, MUTED, N, cls="fadeIn d2")
  + T(610, 300, 0, "membosankan", 22, MUTED, N, cls="fadeIn d3"), tr="rise")

# 13 hasil
add("hasil", "Hasil",
  meter(250, 280, .85, "seru & baru", GREEN, "")
  + meter(550, 280, .38, "bola", MUTED, "d1")
  + T(250, 70, 0, "▲ naik", 30, GREEN, cls="zoomIn d1")
  + T(550, 70, 0, "≈ tetap", 30, MUTED, cls="zoomIn d2")
  + card(300, 310, "JPSP 78(2)", "Aron dkk., 2000", rot=-2, d="d3"), bg=NIGHT, tr="iris")

# 14 Reissman: 10 minggu
add("reissman", "10 minggu",
  T(400, 55, 0, "di kehidupan nyata", 26, GOLD, cls="fadeIn")
  + calendar(220, 190, "10", "minggu", "d1")
  + T(450, 170, 0, "1,5 jam", 54, CREAM, cls="zoomIn d1")
  + T(450, 215, 0, "per minggu", 22, CREAM, N, cls="fadeIn d1")
  + pill(450, 300, 300, "53 pasangan menikah", BG2, CREAM, 22, "d2")
  + couple(660, 200, .6, "d2"), tr="pan")

# 15 Reissman hasil
add("reissman2", "Seru vs menyenangkan",
  compass_rose(200, 140, 1, "")
  + T(200, 220, 0, "SERU", 32, GOLD, cls="fadeIn")
  + T(200, 270, 0, "kepuasan ▲", 26, GREEN, N, cls="fadeIn d2")
  + plate_food(580, 140, .9, "d1")
  + T(580, 220, 0, "sekadar menyenangkan", 22, CREAM, N, cls="fadeIn d1")
  + T(580, 270, 0, "sedikit ▼", 26, BRICK, N, cls="fadeIn d3")
  + card(260, 310, "J. Soc. Pers. Relat. 10(2)", "Reissman dkk., 1993", rot=2, d="d3"), bg=NIGHT, tr="rise")

# 16 subscribe
S.append(scene(len(S) + 1, *subscribe_scene(TXT["subscribe"]), tr="zoom"))

# 17 Muise: buku harian 3 minggu
add("muise", "Buku harian",
  doc(110, 70, 230, 230, "21 HARI", ["Sen: hal baru ✓", "Sel: rutin", "Rab: hal baru ✓", "Kam: rutin"], "", rot=-3, head=TEAL)
  + arrowh(370, 185, 450, 185, GOLD, "d1")
  + flame(560, 180, 1.1, "d1")
  + T(560, 300, 0, "hasrat ▲", 30, GOLD, cls="zoomIn d2")
  + card(470, 320, "JPSP 116(2)", "Muise dkk., 2019", rot=2, d="d3"), bg=NIGHT, tr="travel")

# 18 Muise 2: pasangan lama
add("muise2", "Pasangan lama",
  couple(260, 180, .9, "")
  + heart(260, 80, .6, RED)
  + T(260, 320, 0, "lebih mungkin intim", 24, CREAM, N, cls="fadeIn d1")
  + calendar(580, 170, "8", "tahun bersama", "d1")
  + stamp(580, 310, 290, "EFEK LEBIH KUAT", GREEN, 26, "d2", rot=-4), tr="pan")

# 19 tanya ±70%
add("tanya2", "Dua dugaan",
  T(400, 70, 0, "kenapa hal baru bekerja?", 32, GOLD, cls="zoomIn")
  + pill(240, 170, 160, "dugaan 1", BG2, CREAM, 22, "d1")
  + pill(560, 170, 160, "dugaan 2", BG2, CREAM, 22, "d1")
  + bridge(400, 290, 360, "d2")
  + lontar(735, 372, .45, "lup", "peek", "d2"), bg=NIGHT, tr="iris")

# 20 jembatan 1974
add("jembatan", "Jembatan gantung", STYLE
  + T(120, 70, 0, "1974", 54, GOLD, anchor="start", cls="zoomIn")
  + bridge(400, 220, 520, "")
  + tperson(330, 150, TEAL, .55, "d1", hair=DARK) + tperson(450, 150, PINK, .55, "d1", hair=GOLD, skirt=True)
  + handset(640, 90, .7, "d2")
  + T(400, 340, 0, "lebih sering menelepon", 24, CREAM, N, cls="fadeIn d2"), tr="travel")

# 21 debar menempel
add("debar", "Debar",
  T(200, 90, 0, "deg-deg!", 34, BRICK, cls="zoomIn")
  + heart(200, 190, 1.1, RED, cls="beat")
  + arrowh(290, 190, 380, 190, GOLD, "d1")
  + couple(480, 190, .7, "d1")
  + T(200, 300, 0, "debar → 'tertarik'", 22, CREAM, N, cls="fadeIn d1")
  + pill(600, 320, 300, "dugaan 2: saling menemukan lagi", GOLD, DARK, 18, "d3"), bg=NIGHT, tr="zoom")

# 22 Coulter: Australia
add("coulter", "Program 4 minggu",
  calendar(180, 180, "4", "minggu", "")
  + T(410, 160, 0, "90 menit", 50, CREAM, cls="zoomIn d1")
  + T(410, 205, 0, "hal seru / minggu", 22, CREAM, N, cls="fadeIn d1")
  + meter(640, 260, .8, "kepuasan", GREEN, "d2")
  + pill(500, 320, 380, "101 pasangan · +4 bulan masih ▲", BG2, CREAM, 19, "d3")
  + card(60, 290, "Couple Fam. Psych. 2(1)", "Coulter & Malouff, 2013", rot=-2, d="d3"), tr="rise")

# 23 ide 1-2
add("ide1", "Ide kencan 1-2",
  T(400, 50, 0, "3 ide kencan dari sains", 28, GOLD, cls="fadeIn")
  + pill(130, 140, 80, "1", GOLD, DARK, 32, "d1")
  + bubble(420, 140, 440, "belajar hal baru: masak, dansa", 22, "d1")
  + pill(130, 270, 80, "2", GOLD, DARK, 32, "d2")
  + bubble(420, 270, 440, "jelajahi tempat yang belum pernah", 22, "d2")
  + compass_rose(710, 270, .7, "d3"), tr="pan")

# 24 ide 3 + kunci
add("ide2", "Ide kencan 3",
  pill(130, 110, 80, "3", GOLD, DARK, 32, "")
  + bubble(420, 110, 440, "tantangan kecil: mendaki, puzzle", 22, "")
  + puzzle(700, 110, .7, TEAL, "d1")
  + checklist(170, 180, ["BARU", "sedikit MENANTANG", "BERDUA"], 2, 300)
  + stamp(600, 300, 300, "BUKAN SOAL MAHAL", GREEN, 22, "d4", rot=-5), bg=NIGHT, tr="rise")

# 25 jujur
add("jujur", "Catatan jujur",
  doc(150, 50, 500, 270, "CATATAN JUJUR", ["• studi: AS, Kanada, Australia", "• efeknya sedang", "• studi jembatan diperdebatkan", "• masalah dalam? konselor pasangan"], "", rot=-1)
  + lontar(720, 372, .45, "lup", "peek", "d2"), tr="rise")

# 26 komentar
add("komentar", "Komentar",
  couple(400, 170, .9, "")
  + T(400, 70, 0, "kapan terakhir mencoba hal baru?", 30, GOLD, cls="zoomIn d1")
  + pill(400, 330, 320, "ceritakan di komentar 💬", BG2, CREAM, 22, "d2"), bg=NIGHT, tr="zoom")

# 27 penutup (ruang layar akhir di kanan)
add("penutup", "Penutup",
  T(250, 90, 0, "Sabtu:", 26, GOLD, N, cls="fadeIn")
  + T(250, 135, 0, "5 kebiasaan kecil", 28, CREAM, N, cls="fadeIn d1")
  + T(250, 170, 0, "perusak hubungan", 28, CREAM, N, cls="fadeIn d1")
  + puzzle(250, 250, .8, TEAL, "d2")
  + T(250, 345, 0, "tonton: tipe yang sama", 20, GOLD, N, cls="fadeIn d3")
  + lontar(70, 372, .4, "wave", "peek", "d2"), tr="travel")

open('scenes.html', 'w').write("\n".join(S))
print(len(S))
