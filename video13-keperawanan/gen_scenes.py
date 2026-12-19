import sys; sys.path.insert(0, '.')
from perawan_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx13", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m)
TXT = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TXT[sid], body, **k))

# 1 hook: seprai + "tak berdarah = tak perawan?" -> MITOS
add("hook", "Hook",
  sheet(220, 170, 1.1, "", stain=False, held=True)
  + T(220, 300, 0, "tak ada noda…", 22, CREAM, N, cls="fadeIn")
  + T(530, 120, 0, "= tidak perawan?", 32, CREAM, cls="zoomIn d1")
  + bigx(530, 200, 55, "d2")
  + stamp(560, 300, 240, "MITOS", RED, 48, "d2", rot=-6), bg=NIGHT, tr="zoom")

# 2 data: sekitar separuh tak berdarah
add("data", "Separuh",
  dotgrid(90, 60, 100, 53, cols=10, gap=26, r=10, c_on=BLOOD, c_off=MUTED)
  + T(205, 340, 0, "± separuh berdarah", 20, CREAM, N, cls="fadeIn d1")
  + T(560, 150, 0, "hampir separuh", 30, GOLD, cls="zoomIn d1") + T(560, 190, 0, "TIDAK berdarah", 30, CREAM, cls="zoomIn d2")
  + card(450, 260, "Healthify NZ · Whitley", "ringkasan studi", rot=2, d="d3"), year="ilustrasi skematis", tr="pan")

# 3 janji
add("janji", "Janji",
  T(400, 50, 0, "Di akhir video kamu akan tahu…", 26, GOLD, cls="fadeIn")
  + icon_circle(150, 175, "", drop(0, 8, .8, ""), "mitos darah", r=56)
  + icon_circle(330, 175, "d1", T(0, 14, 0, "1573", 30, CREAM), "sejarahnya", r=56)
  + icon_circle(510, 175, "d1", T(0, 18, 0, "🌙", 44, CREAM), "malam pertama", r=56)
  + icon_circle(690, 175, "d2", T(0, 22, 0, "?", 64, GOLD), "hal terpenting", r=56)
  + lontar(400, 372, .5, "sign", "peek", "d2", sign="?"), tr="rise")

# 4 anatomi: bukan segel, cincin / bulan sabit
add("anatomi", "Bukan segel",
  lontar(90, 350, .8, "wave", "pop", "")
  + padlock(260, 170, .9, "") + bigx(260, 175, 60, "d1")
  + ringshape(470, 160, "d1") + T(470, 255, 0, "cincin", 22, CREAM, N, cls="fadeIn d1")
  + crescent(650, 160, "d2") + T(650, 255, 0, "bulan sabit", 22, CREAM, N, cls="fadeIn d2")
  + pill(560, 320, 300, "berlubang sejak lahir", GOLD, DARK, 22, "d2"), year="ilustrasi skematis", tr="travel")

# 5 variasi + estrogen
add("variasi", "Variasi",
  ringshape(150, 140, "", s=.7) + crescent(290, 140, "d1", s=.7) + fringe(430, 140, "d1", s=.7)
  + f'<g class="pop d2"><circle cx="570" cy="140" r="43" fill="none" stroke="{PINK}" stroke-width="3" stroke-dasharray="6 6"/></g>'
  + T(570, 215, 0, "hampir tak terlihat", 16, MUTED, N, cls="fadeIn d2")
  + T(290, 230, 0, "beda pada tiap orang", 22, CREAM, N, cls="fadeIn d1")
  + pill(400, 310, 360, "pubertas → makin elastis", TEAL, CREAM, 22, "d3")
  + T(700, 150, 0, "↔", 64, TEAL, cls="zoomIn d3"), year="ilustrasi skematis", bg=NIGHT, tr="pan")

# 6 52%
add("lima2", "52%",
  T(230, 180, 0, "52%", 130, GOLD, cls="zoomIn")
  + T(230, 235, 0, "tanpa perubahan", 24, CREAM, N, cls="fadeIn d1")
  + T(230, 265, 0, "apa pun", 24, CREAM, N, cls="fadeIn d1")
  + ringshape(560, 150, "d1") + check(640, 90, 30, "d2")
  + T(560, 250, 0, "padahal sudah", 20, MUTED, N, cls="fadeIn d2") + T(560, 275, 0, "pernah berhubungan", 20, MUTED, N, cls="fadeIn d2")
  + card(480, 300, "Reproductive Health", "Mishori dkk., 2019", rot=2, d="d3"), bg=NIGHT, tr="iris")

# 7 36 remaja hamil, 2 tanda pasti
add("hamil", "2 dari 36",
  dotgrid(110, 80, 36, 2, cols=6, gap=40, r=14, c_on=RED)
  + T(210, 330, 0, "36 remaja hamil", 22, CREAM, N, cls="fadeIn d1")
  + T(560, 150, 0, "2", 120, RED, cls="zoomIn d1")
  + T(560, 200, 0, "tanda pasti penetrasi", 20, CREAM, N, cls="fadeIn d2")
  + stamp(560, 270, 280, "TAMPAK UTUH", GOLD, 30, "d2", rot=-4)
  + card(470, 300, "Pediatrics", "Kellogg dkk., 2004", rot=2, d="d3"), year="2004", tr="rise")

# 8 BMJ >1000 remaja
add("bmj", "BMJ",
  doctor(150, 170, 1.0, "")
  + T(360, 130, 0, "1.000+", 64, GOLD, cls="zoomIn d1") + T(360, 175, 0, "remaja diperiksa", 20, CREAM, N, cls="fadeIn d1")
  + doc(480, 60, 260, 230, "BMJ", ["robek & berdarah", "BUKAN hal yang", "bisa diharapkan"], "d2", rot=2)
  + card(250, 300, "BMJ 318:605", "Curtis & San Lazaro, 1999", rot=-2, d="d3"), year="1999", tr="pan")

# 9 pertanyaan menggantung (±40%)
add("tanya1", "Kenapa bertahan?",
  T(400, 110, 0, "Kenapa mitos ini", 34, CREAM, cls="zoomIn")
  + T(400, 155, 0, "bertahan ratusan tahun?", 34, CREAM, cls="zoomIn d1")
  + pill(250, 260, 220, "biologi", MUTED, DARK, 26, "d1") + bigx(250, 260, 30, "d2")
  + pill(550, 260, 220, "sejarah", GOLD, DARK, 26, "d2") + check(680, 255, 22, "d3")
  + lontar(720, 372, .5, "lup", "peek", "d2", flip=True), bg=NIGHT, tr="zoom")

# 10 Abad Pertengahan: seprai diperiksa, warisan
add("seprai", "Abad Pertengahan",
  castle(170, 200, .85, "")
  + sheet(420, 160, .7, "d1", stain=True, held=True)
  + crown(640, 100, .9, "d2") + child(640, 200, GOLD, "bob", "d2")
  + T(640, 290, 0, "anak pertama = ahli waris", 18, GOLD, N, cls="fadeIn d2")
  + card(300, 300, "SBS · L. Rosewarne", "Univ. Melbourne", rot=-2, d="d3"), year="Abad Pertengahan", tr="travel")

# 11 Paré 1573 kantong ikan
add("pare", "Paré 1573",
  oldbook(200, 170, 1.0, "")
  + fish(500, 130, 1.1, "d1")
  + T(500, 205, 0, "kantong ikan berisi darah", 20, CREAM, N, cls="fadeIn d1")
  + pill(500, 270, 280, "sejak zaman Galen?", MUTED, DARK, 22, "d2")
  + card(400, 300, "Des monstres (1573)", "Ambroise Paré", rot=2, d="d3"), year="1573 · Prancis", bg=NIGHT, tr="pan")

# 12 subscribe (±45%)
_s = subscribe_scene(TXT["subscribe"]); S.append(scene(len(S) + 1, _s[0], _s[1], _s[2], _s[3], tr="zoom"))

# 13 kini: India, Georgia, Kiribati
add("kini", "Masih ada",
  globe(170, 180, 110, "")
  + "".join(f'<g class="pop d{k+1}"><circle cx="{x}" cy="{y}" r="9" fill="{GOLD}"/><circle cx="{x}" cy="{y}" r="18" fill="{GOLD}" opacity=".4" class="beat"/></g>' for k, (x, y) in enumerate(((205, 175), (180, 140), (250, 215))))
  + pill(440, 90, 170, "India", GOLD, DARK, 22, "d1") + pill(440, 160, 170, "Georgia", GOLD, DARK, 22, "d2") + pill(440, 230, 170, "Kiribati", GOLD, DARK, 22, "d3")
  + sheet(660, 160, .55, "d2", stain=False, held=True)
  + T(660, 270, 0, "tanpa noda =", 18, CREAM, N, cls="fadeIn d3") + T(660, 295, 0, "dipermalukan", 20, RED, N, cls="fadeIn d3"), year="sebagian komunitas", tr="rise")

# 14 tes keperawanan: WHO
add("tes", "WHO",
  clipboard(200, 170, .9, "", "TES", "PERAWAN?") + bigx(200, 175, 60, "d1")
  + f'<g class="pop d1"><circle cx="520" cy="130" r="78" fill="{SKY}" stroke="{CREAM}" stroke-width="5"/></g>'
  + T(520, 125, 0, "WHO", 38, DARK, cls="zoomIn d1") + T(520, 158, 0, "+ badan PBB", 18, DARK, N, cls="fadeIn d1")
  + stamp(500, 285, 470, "TAK ADA YANG BISA MEMBUKTIKAN", RED, 20, "d2", rot=-3)
  + card(70, 22, "Pernyataan antarlembaga", "WHO dkk., 2018", rot=2, d="d3"), bg=NIGHT, tr="iris")

# 15 Indonesia
add("indo", "Indonesia",
  flag_id(110, 110, .9, "")
  + soldier(320, 190, 1.0, "d1") + T(320, 345, 0, "ilustrasi", 16, MUTED, N, cls="fadeIn d1")
  + calendar(520, 140, "2021", "TNI AD", "d1", TEAL)
  + calendar(700, 140, "2022", "matra lain", "d2", SKY)
  + stamp(610, 280, 240, "DIHAPUS", GREEN, 36, "d2", rot=-5)
  + card(60, 290, "Human Rights Watch", "HRW, 2022", rot=-2, d="d3"), year="2021–2022", tr="pan")

# 16 operasi selaput dara
add("bedah", "Operasi",
  person(200, 160, PINK, .95, skirt=True) + T(200, 70, 0, "takut…", 22, MUTED, N, cls="fadeIn")
  + scalpel(420, 150, 1.2, "d1")
  + T(420, 235, 0, "operasi \u201cmemperbaiki\u201d", 20, CREAM, N, cls="fadeIn d1")
  + stamp(620, 160, 240, "UJIAN TAK ILMIAH", BRICK, 22, "d2", rot=6)
  + lontar(700, 372, .5, "sign", "peek", "d2", flip=True, sign="!"), tr="travel")

# 17 pertanyaan menggantung (±70%)
add("tanya2", "Malam pertama",
  bed(400, 230, 1.3, "")
  + T(400, 110, 0, "Apa yang sebenarnya terjadi?", 30, CREAM, cls="zoomIn d1")
  + T(620, 330, 0, "?", 70, GOLD, cls="zoomIn d2") + T(180, 330, 0, "?", 50, GOLD, cls="zoomIn d2"), bg=NIGHT, tr="zoom")

# 18 sakit: tegang, gugup, kurang terangsang
add("sakit", "Tidak harus sakit",
  stamp(220, 110, 360, "TIDAK HARUS SAKIT", GREEN, 28, "", rot=-3)
  + pill(560, 90, 220, "tegang", BRICK, CREAM, 24, "d1")
  + pill(560, 165, 220, "gugup", BRICK, CREAM, 24, "d2")
  + pill(560, 240, 260, "belum terangsang", BRICK, CREAM, 22, "d3")
  + girl(220, 250, .8, "d1")
  + card(380, 300, "Brook (UK)", "Painful sex", rot=2, d="d3"), tr="pan")

# 19 darah: lecet kecil / tidak ada juga normal
add("darah", "Darah",
  drop(200, 160, 1.4, "") + T(200, 260, 0, "sedikit darah?", 22, CREAM, N, cls="fadeIn") + T(200, 290, 0, "lecet kecil", 20, MUTED, N, cls="fadeIn")
  + T(400, 180, 0, "/", 70, MUTED, cls="fadeIn d1")
  + drop(600, 160, 1.4, "d1", c=MUTED) + bigx(600, 160, 40, "d2", c=MUTED)
  + T(600, 260, 0, "tidak ada darah?", 22, CREAM, N, cls="fadeIn d2")
  + stamp(600, 320, 200, "NORMAL", GREEN, 32, "d3", rot=-5), bg=NIGHT, tr="rise")

# 20 vaginismus
add("vaginismus", "Vaginismus",
  thermo(170, 190, .7, "", .9) + T(170, 330, 0, "cemas", 22, CREAM, N, cls="fadeIn")
  + T(420, 120, 0, "otot mengencang", 26, CREAM, cls="zoomIn d1") + T(420, 155, 0, "sendiri", 26, CREAM, cls="zoomIn d1")
  + pill(420, 240, 340, "kondisi medis, bisa ditangani", TEAL, CREAM, 20, "d2")
  + doctor(680, 180, .8, "d2"), year="vaginismus", tr="iris")

# 21 hal terpenting
add("kunci", "Hal terpenting",
  couple(220, 170, 1.0, "") + heart(220, 80, .8, RED, "beat")
  + stamp(560, 80, 300, "BUKAN UJIAN", GOLD, 34, "d1", rot=-4)
  + pill(560, 170, 260, "bicarakan", TEAL, CREAM, 24, "d1")
  + pill(560, 235, 260, "pelan-pelan", TEAL, CREAM, 24, "d2")
  + pill(560, 300, 300, "berhenti kalau sakit", BRICK, CREAM, 22, "d3"), bg=NIGHT, tr="zoom")

# 22 kepercayaan bukan noda
add("percaya", "Kepercayaan",
  couple(250, 170, 1.0, "") + heart(250, 70, 1.2, RED, "beat")
  + sheet(590, 150, .6, "d1", stain=True) + bigx(590, 150, 50, "d2")
  + T(400, 320, 0, "kejujuran > noda di seprai", 26, GOLD, cls="zoomIn d2")
  + lontar(740, 372, .5, "wave", "peek", "d2", flip=True), tr="rise")

# 23 catatan jujur
add("jujur", "Catatan jujur",
  doc(180, 30, 380, 300, "Catatan jujur", ["edukasi umum", "bukan nasihat medis", "sakit berulang → dokter", "data perdarahan: kecil", "sumber → deskripsi"], "", rot=-1)
  + lontar(660, 340, 1.0, "lup", "slideR", "d1", flip=True), tr="pan")

# 24 komentar
add("komentar", "Komentar",
  bubble(400, 90, 600, "Mitos malam pertama yang kamu dengar?", 26, "")
  + pill(200, 240, 200, "harus berdarah", RED, CREAM, 22, "d1") + pill(410, 240, 180, "pasti sakit", BRICK, CREAM, 22, "d2") + pill(610, 240, 180, "…lainnya?", GOLD, DARK, 22, "d3")
  + lontar(400, 372, .55, "point", "peek", "d2"), bg=NIGHT, tr="zoom")

# 25 penutup + teaser (kanan kosong untuk layar akhir)
add("penutup", "Penutup",
  T(200, 80, 0, "SELASA 17.00", 34, GOLD, cls="fadeIn")
  + T(200, 125, 0, "kenapa orang", 22, CREAM, N, cls="fadeIn d1") + T(200, 152, 0, "menghilang tanpa kabar?", 22, CREAM, N, cls="fadeIn d1")
  + T(200, 200, 0, "#14 ghosting", 18, MUTED, N, cls="fadeIn d1")
  + lontar(200, 372, .6, "wave", "peek", "d2"), tr="travel")

open('scenes.html', 'w').write("\n".join(S))
print(len(S))
