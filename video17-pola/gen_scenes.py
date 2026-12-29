import sys; sys.path.insert(0, '.')
from pola_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx17", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m)
TXT = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TXT[sid], body, **k))

def profile5(x, y, vals, c, d, lab=""):
    out = f'<g transform="translate({x} {y})"><g class="pop {d}"><rect x="-80" y="-70" width="160" height="110" rx="10" fill="{CREAM}"/>'
    for i, v in enumerate(vals):
        out += f'<rect x="{-66+i*28}" y="{30-v*85:.0f}" width="20" height="{v*85:.0f}" rx="4" fill="{c}" class="growUp {d}"/>'
    out += '</g></g>'
    return out + (T(x, y + 70, 0, lab, 20, CREAM, N, cls=f"fadeIn {d}") if lab else "")

# 1 hook — tiga orang bertipe sama + loop
add("hook", "Hook", STYLE
  + tperson(150, 140, TEAL, .85, "", hair=GOLD, glasses=True, lab="mantan")
  + tperson(330, 140, TEAL, .85, "d1", hair=GOLD, glasses=True, lab="sekarang")
  + T(560, 110, 0, "TIPE ITU NYATA", 40, GOLD, cls="zoomIn d2")
  + T(560, 150, 0, "332 orang · data Jerman", 22, CREAM, N, cls="fadeIn d2")
  + loop(560, 255, 55, "d3", BRICK, "")
  + T(560, 345, 0, "…dan polanya terulang", 24, BRICK, N, cls="fadeIn d4"), bg=NIGHT, tr="zoom")

# 2 janji
add("janji", "Janji",
  T(400, 50, 0, "Di akhir video kamu akan tahu…", 26, GOLD, cls="fadeIn")
  + icon_circle(170, 175, "", magnet(0, 10, .45, "", rot=0), "kenapa tertarik", r=62)
  + icon_circle(400, 175, "d1", loop(0, 0, 32, "", GOLD), "kenapa terulang", r=62)
  + icon_circle(630, 175, "d2", T(0, 18, 0, "3?", 46, CREAM), "3 pertanyaan", r=62)
  + lontar(735, 372, .45, "sign", "peek", "d2", sign="?"), tr="rise")

# 3 kenalan
add("kenalan", "Si Lontar",
  lontar(110, 350, .8, "wave", "pop", "")
  + bubble(430, 100, 400, "aku selalu jatuh ke orang yang sama…", 20, "d1")
  + T(430, 215, 0, "kesan… atau data?", 36, GOLD, cls="zoomIn d2")
  + pill(430, 300, 260, "Univ. of Toronto", BG2, CREAM, 22, "d3"), tr="travel")

# 4 panel Jerman
add("panel", "Panel Jerman",
  T(400, 55, 0, "panel keluarga Jerman (pairfam)", 26, GOLD, N, cls="fadeIn")
  + dotgrid(90, 100, 84, 84, cols=14, gap=30, r=10, c_on=MUTED)
  + calendar(600, 190, "2008", "sejak", "d1")
  + T(600, 320, 0, "ditanya setiap tahun", 22, CREAM, N, cls="fadeIn d2"), tr="pan")

# 5 cara
add("cara", "Cara",
  tperson(150, 140, CREAM, .8, "", hair=DARK, lab="kamu")
  + arrowh(205, 160, 300, 120, GOLD, "d1") + arrowh(205, 180, 300, 230, GOLD, "d1")
  + tperson(360, 80, BRICK, .55, "d1", hair=GOLD, lab="mantan")
  + tperson(360, 210, TEAL, .55, "d2", hair=GOLD, lab="baru")
  + clipboard(600, 190, .9, "d2", title="BIG FIVE", line="isi sendiri", rot=3)
  + card(470, 300, "PNAS 116(26)", "Park & MacDonald, 2019", rot=-2, d="d3"), tr="rise")

# 6 hasil
add("hasil", "Hasil",
  profile5(200, 170, [.8, .4, .7, .3, .9], BRICK, "", "mantan")
  + T(400, 180, 0, "≈", 100, GOLD, cls="zoomIn d1")
  + profile5(600, 170, [.75, .45, .62, .38, .85], TEAL, "d1", "pasangan baru")
  + pill(400, 330, 520, "di luar kemiripan dengan dirimu & orang rata-rata", BG2, CREAM, 19, "d2"), bg=NIGHT, tr="iris")

# 7 catatan (pertanyaan menggantung)
add("catatan", "Catatan",
  T(220, 120, 0, "efeknya kecil", 34, MUTED, N, cls="fadeIn")
  + T(220, 170, 0, "tidak semua punya tipe kuat", 20, CREAM, N, cls="fadeIn d1")
  + stamp(220, 260, 260, "TAPI BERPOLA", GOLD, 30, "d2", rot=-4)
  + loop(570, 170, 80, "d2", BRICK, "?")
  + T(570, 320, 0, "dinamikanya ikut terulang?", 24, BRICK, N, cls="fadeIn d3"), tr="zoom")

# 8 Johnson & Neyer
add("johnson", "Johnson & Neyer",
  T(400, 55, 0, "554 orang · ganti pasangan · 8 tahun", 26, GOLD, N, cls="fadeIn")
  + tperson(180, 160, CREAM, .8, "", hair=DARK, lab="")
  + arrowh(240, 170, 340, 170, MUTED, "d1")
  + tperson(400, 160, BRICK, .7, "d1", hair=GOLD) + T(400, 300, 0, "hubungan 1", 20, CREAM, N, cls="fadeIn d1")
  + arrowh(460, 170, 540, 170, MUTED, "d2")
  + tperson(600, 160, TEAL, .7, "d2", hair=GOLD) + T(600, 300, 0, "hubungan 2", 20, CREAM, N, cls="fadeIn d2")
  + card(70, 300, "J. Family Psychology", "Johnson & Neyer, 2019", rot=-3, d="d3"), tr="pan")

# 9 bulan madu: kurva
add("madu", "Bulan madu",
  axes(110, 90, 600, 200)
  + curve(110, 90, 600, 200, "", [.6, .55, .15, .95, .9, .55, .5], GOLD)
  + T(240, 330, 0, "akhir hubungan lama", 18, MUTED, N, cls="fadeIn d1")
  + T(410, 75, 0, "bulan madu ♥", 22, PINK, N, cls="fadeIn d2")
  + T(610, 330, 0, "±1 tahun kemudian", 18, MUTED, N, cls="fadeIn d3")
  + f'<line x1="310" y1="90" x2="310" y2="290" stroke="{CREAM}" stroke-width="3" stroke-dasharray="8 8" class="fadeIn d1"/>', bg=NIGHT, tr="rise")

# 10 sama
add("sama", "Sama",
  T(400, 55, 0, "fase paling stabil: lama vs baru", 26, GOLD, N, cls="fadeIn")
  + pill(250, 140, 300, "kepuasan  =", CREAM, DARK, 24, "d1")
  + pill(250, 215, 300, "pertengkaran  =", CREAM, DARK, 24, "d2")
  + pill(250, 290, 300, "yakin bertahan  =", CREAM, DARK, 24, "d3")
  + loop(600, 210, 75, "d2", BRICK, "sama"), tr="iris")

# 11 beda
add("beda", "Beda",
  T(400, 55, 0, "yang berubah cuma dua", 26, GOLD, N, cls="fadeIn")
  + icon_circle(220, 170, "d1", heart(0, 0, 1.4, BRICK), "seks lebih sering ▲", r=62)
  + icon_circle(440, 170, "d2", T(0, 16, 0, "★", 52, GOLD), "lebih dikagumi ▲", r=62)
  + bubble(640, 110, 230, "baru ≠ otomatis beda", 18, "d3")
  + lontar(660, 372, .45, "point", "peek", "d3"), tr="travel")

# 12 emosi negatif
add("emosi", "Emosi negatif",
  tperson(200, 150, CREAM, .9, "", hair=DARK)
  + f'<g class="floatY"><g transform="translate(200 60)"><path d="M-40 10q-20-30 10-36q10-26 40-10q30-10 34 20q20 10 0 30h-80z" fill="{MUTED}"/></g></g>'
  + arrowh(290, 180, 420, 180, GOLD, "d1")
  + T(355, 160, 0, "ikut pindah", 20, GOLD, N, cls="fadeIn d1")
  + f'<g class="pop d2"><rect x="450" y="80" width="260" height="200" rx="20" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/></g>'
  + T(580, 120, 0, "hubungan baru", 22, CREAM, N, cls="fadeIn d2")
  + tperson(580, 170, CREAM, .6, "d2", hair=DARK)
  + T(400, 350, 0, "yang terbawa: kita sendiri", 26, BRICK, N, cls="fadeIn d3"), bg=NIGHT, tr="pan")

# 13 tanya1 (≈40%)
add("tanya1", "Kenapa tertarik",
  magnet(260, 200, 1.1, "")
  + tperson(520, 170, TEAL, .9, "d1", hair=GOLD, glasses=True)
  + T(400, 70, 0, "kenapa yang mirip lagi?", 32, GOLD, cls="zoomIn d1")
  + pill(400, 340, 300, "satu penjelasan aneh…", BRICK, CREAM, 22, "d2"), tr="zoom")

# 14 rasa akrab — Zajonc
add("akrab", "Rasa akrab",
  T(400, 55, 0, "efek paparan (mere exposure)", 26, GOLD, N, cls="fadeIn")
  + "".join(face_outline(140 + i * 95, 170, .55, f"d{min(i,3)}", hair=GOLD) for i in range(4))
  + T(285, 270, 0, "makin sering terlihat…", 20, CREAM, N, cls="fadeIn d2")
  + heart(620, 170, 2.2, PINK)
  + T(620, 270, 0, "…makin disukai", 22, PINK, N, cls="fadeIn d3")
  + card(470, 300, "JPSP Monograph", "Zajonc, 1968", rot=-2, d="d3"), tr="rise")

# 15 akrab ≠ cocok
add("akrab2", "Akrab ≠ cocok",
  icon_circle(220, 170, "", T(0, 18, 0, "🏠", 46, CREAM), "akrab = nyaman", r=70)
  + T(400, 185, 0, "≠", 110, BRICK, cls="zoomIn d1")
  + puzzle(560, 150, 1.0, TEAL, "d2", rot=-10) + puzzle(640, 200, 1.0, PINK, "d2", rot=25)
  + T(600, 300, 0, "belum tentu cocok", 24, CREAM, N, cls="fadeIn d3"), tr="iris")

# 16 ayah angkat — Bereczkei
add("ayah", "Ayah angkat",
  T(400, 50, 0, "Hungaria · perempuan yang diadopsi", 24, GOLD, N, cls="fadeIn")
  + face_outline(220, 175, .95, "", hair=DARK, lab="ayah angkat")
  + T(400, 180, 0, "≈", 90, GOLD, cls="zoomIn d1")
  + face_outline(580, 175, .95, "d2", c="#d9b08c", hair=DARK, lab="suami")
  + pill(400, 335, 340, "tanpa hubungan darah", BRICK, CREAM, 22, "d3")
  + card(30, 290, "Proc. R. Soc. B", "Bereczkei dkk., 2004", rot=-3, d="d3"), bg=NIGHT, tr="pan")

# 17 dipelajari sejak kecil
add("ayah2", "Dipelajari",
  person(240, 140, GOLD, 1.0, cls="") + child(330, 200, PINK)
  + heart(285, 80, 1.3, BRICK)
  + T(270, 340, 0, "dukungan emosional ▲", 22, CREAM, N, cls="fadeIn d1")
  + bubble(560, 120, 300, "selera bisa dipelajari", 22, "d2")
  + T(560, 250, 0, "26 keluarga", 22, MUTED, N, cls="fadeIn d3")
  + T(560, 285, 0, "(sampel kecil)", 20, MUTED, N, cls="fadeIn d3"), tr="rise")

# 18 subscribe
S.append(scene(len(S) + 1, *subscribe_scene(TXT["subscribe"]), tr="zoom"))

# 19 verifikasi diri (≈70%)
add("verif", "Verifikasi diri",
  mirror(220, 175, .95, "", inner=tperson(0, -30, CREAM, .6, "", hair=DARK, cls=""))
  + arrowh(330, 175, 440, 175, GOLD, "d1")
  + tperson(540, 140, TEAL, .85, "d2", hair=GOLD)
  + bubble(540, 55, 440, "aku melihatmu seperti kamu melihat dirimu", 18, "d2")
  + T(540, 340, 0, "verifikasi diri", 28, GOLD, cls="zoomIn d3"), bg=NIGHT, tr="travel")

# 20 Swann
add("swann", "Swann",
  T(400, 55, 0, "pandangan diri negatif →", 24, CREAM, N, cls="fadeIn")
  + icon_circle(230, 175, "d1", T(0, 18, 0, "−", 60, BRICK), "pasangan menilai negatif", r=62)
  + T(230, 300, 0, "lebih berkomitmen", 22, GOLD, N, cls="fadeIn d2")
  + icon_circle(570, 175, "d2", T(0, 18, 0, "+", 60, GREEN), "pasangan menilai positif", r=62)
  + stamp(270, 340, 330, "PAHIT TAPI 'BENAR'", BRICK, 26, "d3", rot=-3)
  + card(520, 300, "Psychological Science 3(2)", "Swann dkk., 1992", rot=3, d="d3"), tr="iris")

# 21 kelekatan
add("lekat", "Kelekatan",
  tperson(180, 150, PINK, .8, "", hair=DARK, skirt=True)
  + T(180, 330, 0, "cemas ditinggal", 22, CREAM, N, cls="fadeIn")
  + f'<g class="pop d1"><path d="M240 110q30-30 60 0" stroke="{PINK}" stroke-width="6" fill="none"/></g>'
  + tperson(400, 150, TEAL, .8, "d1", hair=GOLD)
  + T(400, 330, 0, "menghindar", 22, CREAM, N, cls="fadeIn d1")
  + arrowh(470, 170, 560, 170, GOLD, "d2")
  + loop(640, 170, 60, "d2", GOLD, "")
  + T(640, 270, 0, "cukup stabil", 22, GOLD, N, cls="fadeIn d3")
  + T(640, 300, 0, "→ terbawa", 22, GOLD, N, cls="fadeIn d3"), bg=NIGHT, tr="pan")

# 22 pertanyaan 1
add("q1", "Pertanyaan 1",
  T(400, 50, 0, "3 pertanyaan memutus pola", 28, GOLD, cls="fadeIn")
  + pill(130, 130, 90, "1", GOLD, DARK, 34, "d1")
  + bubble(440, 130, 470, "apa yang sama dari semua mantanku?", 22, "d1")
  + tperson(300, 240, BRICK, .5, "d2", hair=GOLD) + tperson(400, 240, TEAL, .5, "d2", hair=GOLD) + tperson(500, 240, SKY, .5, "d2", hair=GOLD)
  + pill(400, 345, 420, "bukan wajah, tapi cara memperlakukanku", BG2, CREAM, 18, "d3"), tr="rise")

# 23 pertanyaan 2 & 3
add("q2", "Pertanyaan 2-3",
  pill(110, 110, 80, "2", GOLD, DARK, 32, "")
  + bubble(420, 110, 460, "apa peranku saat pertengkaran berulang?", 20, "")
  + loop(720, 110, 36, "", BRICK)
  + pill(110, 250, 80, "3", GOLD, DARK, 32, "d2")
  + bubble(420, 250, 460, "tertarik karena cocok… atau akrab?", 20, "d2")
  + puzzle(720, 250, .7, TEAL, "d3"), tr="pan")

# 24 pola bukan vonis
add("q3", "Bukan vonis",
  checklist(130, 120, ["sadari polanya", "cek peranmu", "bicara dengan psikolog"], 1, 360)
  + stamp(610, 170, 270, "POLA ≠ VONIS", GREEN, 32, "d3", rot=-5)
  + lontar(640, 372, .5, "lup", "peek", "d3"), tr="zoom")

# 25 jujur
add("jujur", "Catatan jujur",
  doc(150, 60, 500, 250, "CATATAN JUJUR", ["• data tipe & pola: Jerman", "• kebanyakan korelasi", "• studi wajah: 26 keluarga", "• kamu tidak dikutuk mengulang"], "", rot=-1)
  + lontar(720, 372, .45, "lup", "peek", "d2"), tr="rise")

# 26 komentar
add("komentar", "Komentar",
  tperson(260, 140, BRICK, .9, "", hair=GOLD, lab="mantan") + tperson(540, 140, TEAL, .9, "d1", hair=GOLD, lab="sekarang")
  + T(400, 90, 0, "mirip nggak?", 36, GOLD, cls="zoomIn d1")
  + pill(400, 345, 300, "ceritakan di komentar 💬", BG2, CREAM, 22, "d2"), bg=NIGHT, tr="zoom")

# 27 penutup (ruang layar akhir di kanan)
add("penutup", "Penutup",
  T(250, 90, 0, "Kamis:", 26, GOLD, N, cls="fadeIn")
  + T(250, 135, 0, "gairah memudar?", 28, CREAM, N, cls="fadeIn d1")
  + flame(250, 230, .9, "d2")
  + T(250, 310, 0, "tonton: kenapa dia ghosting kamu", 20, GOLD, N, cls="fadeIn d2")
  + lontar(90, 372, .45, "wave", "peek", "d2"), tr="travel")

open('scenes.html', 'w').write("\n".join(S))
print(len(S))
