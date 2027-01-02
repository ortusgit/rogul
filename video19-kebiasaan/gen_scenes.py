import sys; sys.path.insert(0, '../video18-gairah')
from gairah_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx19", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m)
TXT = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TXT[sid], body, **k))

def bird(x, y, s=1, d="d1", c=SKY):
    return (f'<g class="pop {d}"><g class="bob"><g transform="translate({x},{y}) scale({s})">'
            f'<ellipse cx="0" cy="0" rx="30" ry="22" fill="{c}"/><circle cx="24" cy="-16" r="15" fill="{c}"/>'
            f'<circle cx="29" cy="-19" r="3.5" fill="{DARK}"/><polygon points="38,-16 52,-12 38,-9" fill="{GOLD}"/>'
            f'<path d="M-8,-6 Q-30,-30 -40,-4 Q-24,4 -8,-6Z" fill="{CREAM}" opacity=".85"/>'
            f'<polygon points="-28,4 -50,10 -30,14" fill="{c}"/></g></g></g>')

def num(x, y, n, d="", c=GOLD):
    return (f'<g class="zoomIn {d}"><circle cx="{x}" cy="{y}" r="58" fill="{c}"/>'
            f'<text x="{x}" y="{y+22}" text-anchor="middle" {F} font-size="66" fill="{DARK}">{n}</text></g>')

def stopwatch(x, y, s=1, d="", lab="3:00"):
    return (f'<g class="pop {d}"><g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-10" y="-78" width="20" height="14" rx="3" fill="{MUTED}"/>'
            f'<circle r="62" fill="{CREAM}" stroke="{DARK}" stroke-width="7"/>'
            f'<line x1="0" y1="0" x2="0" y2="-44" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>'
            f'<text y="34" text-anchor="middle" {M} font-size="22" fill="{DARK}">{lab}</text></g></g>')

def ice(x, y, s=1, d="d1"):
    return (f'<g class="pop {d}"><g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-45" y="-45" width="90" height="90" rx="14" fill="#cfeefa" stroke="{CREAM}" stroke-width="4" opacity=".92"/>'
            f'<path d="M-25,-25 L5,-5 M10,-30 L20,10" stroke="#ffffff" stroke-width="4" opacity=".8"/></g></g>')

# 1 hook — stopwatch 3 menit + pasangan bertengkar + "6 tahun"
add("hook", "Hook", STYLE
  + stopwatch(170, 180, 1.2, "")
  + angry(360, 190, GOLD, .8, "")
  + angry(470, 190, TEAL, .8, "", skirt=True)
  + broken_heart(415, 80, .6, "d1")
  + arrowh(540, 180, 610, 180, GOLD, "d1")
  + calendar(690, 180, "6", "tahun kemudian", "d1")
  + T(400, 350, 0, "3 MENIT PERTAMA", 40, GOLD, cls="zoomIn d2"), bg=NIGHT, tr="zoom")

# 2 kejutan — burung 86 vs 33
add("kejutan", "86 vs 33", STYLE
  + bird(140, 90, .9, "")
  + bubble(300, 80, 220, "lihat burung itu!", 22, "", tail="l")
  + bigpct(250, 230, "86%", "yang bertahan", GREEN, "d1", 110)
  + bigpct(580, 230, "33%", "yang bercerai", RED, "d2", 110)
  + T(415, 215, 0, "vs", 34, MUTED, N, cls="fadeIn d2")
  + card(560, 40, "Gottman Institute", "Gottman & DeClaire, 2001", rot=2, d="d3"), bg=NIGHT, tr="iris")

# 3 janji — 5 kebiasaan, 5 studi, 2 kata
add("janji", "Janji",
  T(400, 50, 0, "Di video ini…", 28, GOLD, cls="fadeIn")
  + "".join(pill(120 + k * 140, 150, 90, str(k + 1), GOLD if k < 5 else BG2, DARK, 36, f"d{min(k//2+1,3)}") for k in range(5))
  + T(400, 235, 0, "5 kebiasaan · 5 studi", 30, CREAM, N, cls="fadeIn d2")
  + pill(400, 310, 360, "+ 2 kata penguat hubungan", BRICK, CREAM, 22, "d3")
  + lontar(735, 372, .45, "wave", "peek", "d2"), tr="rise")

# 4 kecil — bukan ledakan, tapi tetes
add("kecil", "Terkikis", STYLE
  + T(220, 70, 0, "💥 ledakan besar", 28, MUTED, N, cls="fadeIn")
  + bigx(220, 180, 60, "d1")
  + T(580, 70, 0, "terkikis pelan-pelan", 28, GOLD, N, cls="fadeIn d1")
  + daybar(440, 310, [.95, .88, .8, .7, .62, .5, .42], BRICK, "hari demi hari", "d2")
  + heart(220, 180, .8, RED, "beat"), bg=NIGHT, tr="pan")

# 5 no1
add("no1", "Nomor 1", STYLE
  + num(150, 180, "1")
  + T(470, 140, 0, "cuek pada", 40, CREAM, cls="fadeIn")
  + T(470, 200, 0, "AJAKAN KECIL", 50, GOLD, cls="zoomIn d1")
  + pill(470, 290, 360, "“bids” — John Gottman", BG2, CREAM, 24, "d2"), bg=NIGHT, tr="zoom")

# 6 contoh bids
add("contoh", "Contoh bids",
  icon_circle(140, 170, "", bird(0, 6, .7, ""), "menunjuk sesuatu", r=62)
  + icon_circle(310, 170, "d1", laptop(0, 20, .45, "", "KANTOR"), "mengeluh", r=62)
  + icon_circle(480, 170, "d1", T(0, 16, 0, "🤝", 46, CREAM), "menyentuh bahu", r=62)
  + icon_circle(650, 170, "d2", T(0, 16, 0, "😂", 46, CREAM), "kirim meme", r=62)
  + T(400, 330, 0, "pesannya: “perhatikan aku”", 30, GOLD, cls="fadeIn d3"), tr="rise")

# 7 data1 86/33 (batang)
add("data1", "Data bids", STYLE
  + T(400, 50, 0, "pengantin baru → dicek 6 tahun kemudian", 24, GOLD, N, cls="fadeIn")
  + meter(280, 320, .86, "masih menikah", GREEN, "d1", 200, 70)
  + T(280, 95, 0, "86%", 40, GREEN, cls="zoomIn d1")
  + meter(520, 320, .33, "bercerai", RED, "d2", 200, 70)
  + T(520, 95, 0, "33%", 40, RED, cls="zoomIn d2")
  + T(690, 200, 0, "menoleh", 24, CREAM, N, cls="fadeIn d2")
  + T(690, 228, 0, "pada ajakan", 20, MUTED, N, cls="fadeIn d2"), bg=NIGHT, tr="pan")

# 8 tips1
add("tips1", "Cukup menoleh",
  ignored(170, 190, PINK, .85, "", True, "Lihat!")
  + tperson(360, 190, TEAL, .85, "d1", hair=DARK)
  + bubble(470, 95, 160, "oh iya?", 22, "d1", tail="l")
  + check(560, 180, 36, "d1")
  + T(620, 260, 0, "diam / ketus", 24, MUTED, N, cls="fadeIn d2")
  + bigx(620, 255, 45, "d3")
  + T(300, 345, 0, "tidak harus heboh", 28, GOLD, cls="fadeIn d2"), tr="iris")

# 9 no2
add("no2", "Nomor 2", STYLE
  + num(150, 180, "2", "", BRICK)
  + T(470, 110, 0, "membuka dengan", 36, CREAM, cls="fadeIn")
  + T(470, 170, 0, "SERANGAN", 56, BRICK, cls="zoomIn d1")
  + bubble(470, 270, 420, "kamu tuh nggak pernah peduli!", 22, "d2", fill=BRICK, col=CREAM), bg=NIGHT, tr="zoom")

# 10 data2: 124 pasangan, 17 cerai
add("data2", "Studi 1999",
  T(140, 70, 0, "1999", 52, GOLD, anchor="start", cls="zoomIn")
  + "".join(f'<circle cx="{110+ (k%20)*16}" cy="{140+(k//20)*24}" r="6" fill="{RED if k in (3,11,19,22,30,38,41,47,55,63,70,78,86,92,101,110,117) else TEAL}" class="fadeIn d{1 if k<62 else 2}"/>' for k in range(124))
  + T(270, 310, 0, "124 pasangan pengantin baru", 22, CREAM, N, cls="fadeIn d1")
  + T(610, 150, 0, "6 tahun", 30, CREAM, cls="fadeIn d2")
  + T(610, 205, 0, "17 bercerai", 34, RED, cls="zoomIn d3")
  + card(520, 280, "Family Process 38(3)", "Carrère & Gottman, 1999", rot=2, d="d3"), tr="travel")

# 11 hasil2: 3 menit pertama
add("hasil2", "3 menit pertama",
  stopwatch(170, 180, 1.1, "", "3:00")
  + moodline(520, 160, 300, 70, "d1", RED, 4)
  + T(520, 90, 0, "emosi negatif ▲", 26, RED, N, cls="fadeIn d1")
  + T(520, 250, 0, "emosi positif ▼", 26, MUTED, N, cls="fadeIn d2")
  + T(520, 320, 0, "pada pasangan yang akhirnya bercerai", 20, CREAM, N, cls="fadeIn d3"), bg=NIGHT, tr="rise")

# 12 tips2: keluhan lembut
add("tips2", "Keluhan lembut",
  bubble(230, 110, 300, "kamu nggak pernah peduli!", 20, "", fill=BRICK, col=CREAM)
  + bigx(230, 110, 40, "d1")
  + arrowh(230, 160, 230, 215, GOLD, "d1")
  + bubble(300, 260, 460, "aku kesal piring menumpuk, bisa bantu cuci?", 20, "d2", fill=GREEN, col=DARK)
  + door(650, 200, .9, "d2", GREEN, "", True)
  + T(650, 340, 0, "pintu terbuka", 22, GOLD, N, cls="fadeIn d3"), tr="pan")

# 13 tanya1 (±40%)
add("tanya1", "Lebih licik",
  T(400, 80, 0, "wajar, kan?", 36, CREAM, cls="fadeIn")
  + num(400, 200, "3", "d1", PINK)
  + T(400, 310, 0, "terjadi saat kabar BAIK…", 30, GOLD, cls="zoomIn d2")
  + lontar(110, 372, .5, "sign", "peek", "d1", sign="?"), bg=NIGHT, tr="zoom")

# 14 no3: dingin saat kabar baik
add("no3", "Nomor 3", STYLE
  + num(110, 110, "3", "", PINK)
  + tperson(300, 200, PINK, .85, "", hair=GOLD, skirt=True)
  + bubble(330, 80, 230, "aku naik gaji! 🎉", 22, "", tail="l")
  + phubber(560, 200, TEAL, .85, "d1")
  + bubble(600, 80, 150, "oh, bagus.", 20, "d2", fill=MUTED, tail="r")
  + ice(690, 250, .6, "d2"), bg=NIGHT, tr="travel")

# 15 data3: Gable
add("data3", "Gable",
  T(400, 50, 0, "tanggapanmu pada kabar…", 26, GOLD, N, cls="fadeIn")
  + T(230, 130, 0, "BAIK", 44, GREEN, cls="zoomIn")
  + meter(230, 320, .85, "kaitan dgn kualitas hubungan", GREEN, "d1", 150, 60)
  + T(570, 130, 0, "BURUK", 44, MUTED, cls="zoomIn d1")
  + meter(570, 320, .55, "", MUTED, "d2", 150, 60)
  + T(400, 220, 0, ">", 60, GOLD, cls="zoomIn d2")
  + card(610, 40, "JPSP 91(5)", "Gable dkk., 2006", rot=2, d="d3"), bg=NIGHT, tr="iris")

# 16 tips3
add("tips3", "Tanggapi aktif",
  tperson(220, 200, PINK, .85, "", hair=GOLD, skirt=True)
  + tperson(420, 200, TEAL, .85, "d1", hair=DARK)
  + bubble(500, 80, 340, "wah, serius? gimana ceritanya?", 20, "d1", fill=GOLD, tail="l")
  + heart(320, 110, .6, RED)
  + spark(160, 100, "d2") + spark(560, 160, "d2", PINK)
  + T(600, 300, 0, "aktif + konstruktif", 26, GREEN, N, cls="fadeIn d2"), tr="rise")

# 17 subscribe
S.append(scene(len(S) + 1, *subscribe_scene(TXT["subscribe"]), tr="zoom"))

# 18 no4: phubbing 46%
add("no4", "Nomor 4", STYLE
  + num(110, 110, "4", "", SKY)
  + table(300, 270, 300, "")
  + phubber(230, 200, TEAL, .8, "", glow=True, notif=True)
  + ignored(370, 200, PINK, .8, "d1", True, "…")
  + bigpct(620, 190, "46%", "pernah di-phubbing", GOLD, "d1", 100)
  + card(500, 300, "Comput. Hum. Behav. 54", "Roberts & David, 2016", rot=2, d="d3"), bg=NIGHT, tr="pan")

# 19 data4: konflik + tak ingat
add("data4", "Konflik",
  bigpct(200, 170, ">1 dari 5", "bilang memicu konflik", BRICK, "", 70)
  + angry(200, 290, GOLD, .45, "d1")
  + flatphone(560, 150, 1.0, "d1", False, True)
  + qperson(560, 250, .6, TEAL, "d2")
  + T(560, 340, 0, "sering tak ingat memegang ponsel", 20, CREAM, N, cls="fadeIn d2"), tr="rise")

# 20 tanya2 (±70%)
add("tanya2", "Tinggal satu",
  T(400, 80, 0, "tinggal satu…", 36, CREAM, cls="fadeIn")
  + num(400, 190, "5", "d1", GREEN)
  + pill(400, 300, 300, "cukup DUA KATA", GOLD, DARK, 28, "d2")
  + lontar(110, 372, .5, "lup", "peek", "d1"), bg=NIGHT, tr="iris")

# 21 no5: lupa terima kasih
add("no5", "Nomor 5", STYLE
  + num(110, 110, "5", "", GREEN)
  + T(440, 80, 0, "lupa bilang", 34, CREAM, cls="fadeIn")
  + T(440, 135, 0, "TERIMA KASIH", 46, GOLD, cls="zoomIn d1")
  + icon_circle(260, 250, "d1", T(0, 16, 0, "☕", 44, CREAM), "kopi", r=52)
  + icon_circle(430, 250, "d2", T(0, 16, 0, "🚗", 44, CREAM), "jemputan", r=52)
  + icon_circle(600, 250, "d2", plate(0, 6, .5, ""), "piring dicuci", r=52), bg=NIGHT, tr="zoom")

# 22 data5: Algoe
add("data5", "Algoe",
  doc(80, 60, 240, 220, "CATATAN HARIAN", ["bersyukur? ✓", "puas? ▲", "besoknya? ▲"], "", rot=-3, head=GREEN)
  + couple(500, 180, .8, "d1")
  + heart(500, 80, .6, RED)
  + T(500, 300, 0, "lebih puas — KEDUANYA", 26, GOLD, cls="fadeIn d2")
  + pill(500, 345, 260, "65+ pasangan", BG2, CREAM, 20, "d2")
  + card(590, 30, "Pers. Relat. 17(2)", "Algoe dkk., 2010", rot=2, d="d3"), tr="travel")

# 23 tips5
add("tips5", "Booster",
  T(400, 60, 0, "suntikan penguat 💉", 30, GOLD, cls="fadeIn")
  + bubble(400, 160, 440, "makasih ya, kopinya pas banget", 22, "d1", fill=GREEN, col=DARK)
  + battery(400, 280, .95, .8, "d2", GREEN, bolt=True)
  + T(620, 290, 0, "sebut yang spesifik", 22, CREAM, N, cls="fadeIn d3"), bg=NIGHT, tr="rise")

# 24 rangkum
add("rangkum", "Rangkuman",
  checklist(120, 60, ["menoleh pada ajakan kecil", "buka obrolan dengan lembut", "ikut senang", "taruh ponsel", "ucapkan terima kasih"], 1, 540)
  + lontar(720, 372, .45, "point", "peek", "d3"), tr="pan")

# 25 jujur
add("jujur", "Catatan jujur",
  doc(150, 50, 500, 270, "CATATAN JUJUR", ["• sebagian besar studi dari AS", "• banyak berupa korelasi", "• angka 86/33 dari lab Gottman", "• kekerasan? cari bantuan"], "", rot=-1)
  + lontar(720, 372, .45, "lup", "peek", "d2"), tr="rise")

# 26 komentar
add("komentar", "Komentar",
  T(400, 70, 0, "yang paling sering terjadi?", 32, GOLD, cls="zoomIn")
  + "".join(pill(160 + k * 120, 180, 80, str(k + 1), GOLD, DARK, 34, f"d{k//2+1}") for k in range(5))
  + pill(400, 300, 340, "tulis nomornya di komentar 💬", BG2, CREAM, 22, "d3"), bg=NIGHT, tr="zoom")

# 27 penutup (ruang layar akhir di kanan)
add("penutup", "Penutup",
  T(250, 90, 0, "Selasa:", 26, GOLD, N, cls="fadeIn")
  + T(250, 135, 0, "kenapa sulit bilang", 28, CREAM, N, cls="fadeIn d1")
  + T(250, 170, 0, "“aku salah”?", 30, CREAM, cls="fadeIn d1")
  + mirror(250, 245, .45, "d2")
  + T(250, 368, 0, "tonton: gairah memudar", 20, GOLD, N, cls="fadeIn d3")
  + lontar(70, 372, .4, "wave", "peek", "d2"), tr="travel")

open('scenes.html', 'w').write("\n".join(S))
print(len(S))
