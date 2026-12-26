import sys; sys.path.insert(0, '.')
from phub_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx16", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m)
TXT = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TXT[sid], body, **k))

CHB = "Comput. Hum. Behav."
def chipx(x, y, w, txt, up, d):
    return pill(x, y, w, f"{txt} {'▲' if up else '▼'}", BRICK if up else MUTED, CREAM, 20, d)

# 1 hook
add("hook", "Hook",
  phubber(160, 150, TEAL, 1.0, notif=True) + ignored(330, 150, PINK, 1.0, "", bubble_txt="halo?")
  + T(600, 165, 0, "46%", 120, GOLD, cls="zoomIn d1")
  + T(600, 215, 0, "merasa di-phubbing", 24, CREAM, N, cls="fadeIn d1")
  + pill(600, 290, 300, "1 dari 5: jadi bertengkar", BRICK, CREAM, 22, "d2"), bg=NIGHT, tr="zoom")

# 2 janji
add("janji", "Janji",
  T(400, 50, 0, "Di akhir video kamu akan tahu…", 26, GOLD, cls="fadeIn")
  + icon_circle(170, 175, "", phubber(0, -40, TEAL, .45, "", glow=False), "apa yang terjadi", r=62)
  + icon_circle(400, 175, "d1", T(0, 16, 0, "🧲", 44, CREAM), "kenapa sulit berhenti", r=62)
  + icon_circle(630, 175, "d2", nophone(0, 0, 42, ""), "1 aturan", r=62)
  + lontar(400, 372, .5, "sign", "peek", "d2", sign="?"), tr="rise")

# 3 kenalan
add("kenalan", "Phubbing",
  lontar(110, 350, .8, "wave", "pop", "")
  + T(450, 120, 0, "PHONE + SNUBBING", 42, GOLD, cls="zoomIn d1")
  + T(450, 170, 0, "= mengabaikan orang demi ponsel", 24, CREAM, N, cls="fadeIn d1")
  + stamp(450, 250, 280, "PHUBBING", BRICK, 40, "d2", rot=-4)
  + pill(450, 320, 260, "Australia · 2012", BG2, CREAM, 22, "d3"), tr="travel")

# 4 pew 89%
add("pew", "Pew",
  table(400, 250, 520, "")
  + phubber(230, 120, TEAL, .7, "") + phubber(400, 115, GOLD, .7, "d1") + phubber(570, 120, PINK, .7, "d1", skirt=True)
  + T(400, 80, 0, "89%", 60, GOLD, cls="zoomIn d2")
  + T(400, 345, 0, "pakai ponsel di pertemuan sosial terakhir", 22, CREAM, N, cls="fadeIn d2")
  + card(590, 30, "Pew Research Center", "Aug 2015", rot=3, d="d3"), tr="pan")

# 5 pew 82%
add("pew2", "Merusak obrolan",
  bigpct(250, 170, "82%", "bilang itu merusak obrolan", BRICK, "", 110)
  + T(600, 140, 0, "tahu buruk…", 30, CREAM, N, cls="fadeIn d1")
  + phubber(600, 190, TEAL, .6, "d2", notif=True)
  + T(600, 345, 0, "…tetap dilakukan", 26, GOLD, N, cls="fadeIn d3"), tr="iris")

# 6 baylor
add("baylor", "Baylor",
  T(400, 60, 0, "453 orang dewasa · Amerika", 28, GOLD, N, cls="fadeIn")
  + dotgrid(110, 110, 60, 60, cols=12, gap=34, r=11, c_on=MUTED)
  + clipboard(600, 220, .9, "d1", title="PONSEL", line="& PASANGAN", rot=3)
  + card(110, 300, CHB, "Roberts & David, 2016", rot=-2, d="d2"), tr="rise")

# 7 hasil
add("hasil", "Hasil",
  bigpct(230, 160, "46%", "merasa diabaikan demi ponsel", GOLD, "", 110)
  + bigpct(570, 160, "22%", "bilang memicu konflik", BRICK, "d1", 110)
  + angry(400, 260, PINK, .5, "d2", skirt=True), bg=NIGHT, tr="zoom")

# 8 rantai
add("rantai", "Rantai",
  chain(145, 180, [("di-phubbing", "▲"), ("konflik ponsel", "▲", BRICK), ("puas hubungan", "▼", SKY), ("puas hidup", "▼", SKY)], 0, gap=170)
  + T(400, 300, 0, "model jalur dari data survei", 18, MUTED, N, cls="fadeIn d3"), tr="pan")

# 9 technoference
add("techno", "Technoference",
  T(400, 60, 0, "TECHNOFERENCE", 40, GOLD, cls="zoomIn")
  + T(400, 100, 0, "143 perempuan menikah/kumpul", 20, CREAM, N, cls="fadeIn")
  + icon_circle(180, 220, "d1", plate_food(0, 0, .9, ""), "makan", r=56)
  + icon_circle(400, 220, "d2", T(0, 14, 0, "💬", 40, CREAM), "obrolan", r=56)
  + icon_circle(620, 220, "d3", T(0, 14, 0, "🛋️", 40, CREAM), "santai", r=56)
  + card(40, 40, "Psychol. Pop. Media Cult.", "McDaniel & Coyne, 2016", rot=-2, d="d3"), tr="rise")

# 10 tanya1
add("tanya1", "Diamati",
  T(400, 90, 0, "survei = ingatan", 32, CREAM, N, cls="fadeIn")
  + bigx(250, 210, 60, "d1")
  + f'<g transform="translate(560 210)"><g class="pop d2"><rect x="-50" y="-34" width="80" height="60" rx="10" fill="{DARK}" stroke="{MUTED}" stroke-width="4"/>'
    f'<circle cx="-10" cy="-4" r="20" fill="{SKY}"/><path d="M30-20l30-16v56l-30-16z" fill="{MUTED}"/><circle cx="-38" cy="-24" r="5" fill="{RED}" class="blink"/></g></g>'
  + T(560, 300, 0, "diam-diam diamati", 24, GOLD, N, cls="fadeIn d3")
  + lontar(110, 372, .45, "lup", "peek", "d2"), bg=NIGHT, tr="zoom")

# 11 amati
add("amati", "100 obrolan",
  T(400, 50, 0, "100 obrolan · 10 menit · Belanda", 26, GOLD, N, cls="fadeIn")
  + "".join(f'<circle cx="{170 + (i % 20) * 24}" cy="{100 + (i // 20) * 24}" r="8" fill="{BRICK if i < 62 else "#5a423b"}" class="pop {"d1" if i < 62 else ""}"/>' for i in range(100))
  + T(400, 270, 0, "62 diselingi ponsel", 44, BRICK, cls="zoomIn d2")
  + card(560, 290, CHB, "Vanden Abeele dkk., 2019", rot=2, d="d3"), tr="pan")

# 12 lupa
add("lupa", "Lupa",
  bigpct(230, 160, "3×+", "per obrolan", GOLD, "", 110)
  + qperson(560, 120, .8, TEAL, "d1", "?")
  + T(560, 280, 0, "ingat pakai ponsel?", 24, CREAM, N, cls="fadeIn d2")
  + T(560, 315, 0, "sedikit yang tepat", 24, BRICK, N, cls="fadeIn d3"), tr="rise")

# 13 akrab
add("akrab", "Akrab",
  phubber(170, 120, PINK, .75, "", skirt=True) + T(170, 250, 0, "ponsel DIA", 22, CREAM, N, cls="fadeIn")
  + gauge(480, 120, "rasa akrab", .3, BRICK, "d1", w=280)
  + gauge(480, 200, "ponselku: terasa?", .1, MUTED, "d2", w=280)
  + T(480, 280, 0, "kita jarang sadar diri", 26, GOLD, N, cls="fadeIn d3"), tr="iris")

# 14 subscribe
S.append(scene(len(S) + 1, *subscribe_scene(TXT["subscribe"]), tr="zoom"))

# 15 makan
add("makan", "Makan malam",
  T(400, 50, 0, "Kanada · 300+ orang · makan malam", 26, GOLD, N, cls="fadeIn")
  + table(220, 230, 280, "") + plate_food(170, 222, .8, "") + plate_food(270, 222, .8, "") + flatphone(220, 205, .8, "d1", buzz=True)
  + T(220, 340, 0, "ponsel di meja", 22, CREAM, N, cls="fadeIn d1")
  + table(580, 230, 280, "d1") + plate_food(530, 222, .8, "d1") + plate_food(630, 222, .8, "d1")
  + T(580, 340, 0, "ponsel disimpan", 22, CREAM, N, cls="fadeIn d2")
  + card(520, 70, "J. Exp. Soc. Psychol.", "Dwyer dkk., 2018", rot=2, d="d3"), tr="pan")

# 16 makan2
add("makan2", "Hasil makan",
  gauge(400, 110, "terdistraksi (ponsel di meja)", .7, BRICK, "", w=320)
  + gauge(400, 190, "menikmati (ponsel di meja)", .55, TEAL, "d1", w=320)
  + pill(400, 280, 380, "selisih ±0,5 dari skala 7", GOLD, DARK, 22, "d2")
  + lontar(700, 372, .45, "point", "peek", "d3", flip=True), tr="rise")

# 17 mitos
add("mitos", "Mitos",
  table(260, 230, 280, "") + flatphone(260, 215, .9, "") + person(160, 120, TEAL, .6, cls="") + person(360, 120, PINK, .6, cls="", skirt=True)
  + T(260, 70, 0, "“ponsel diam = kurang dekat”", 22, CREAM, N, cls="fadeIn")
  + stamp(590, 170, 260, "TIDAK TERULANG", BRICK, 28, "d1", rot=-5)
  + card(470, 260, "PLOS ONE", "Linares & Sellier, 2021", rot=2, d="d2"), tr="zoom")

# 18 tanya2
add("tanya2", "Perhatian",
  T(400, 90, 0, "bukan bendanya…", 34, CREAM, N, cls="fadeIn")
  + T(400, 160, 0, "tapi PERHATIANNYA", 44, GOLD, cls="zoomIn d1")
  + arrow(260, 250, 540, 250, GOLD, "d2")
  + person(200, 230, PINK, .4, cls="d2", skirt=True) + phubber(600, 220, TEAL, .4, "d2")
  + T(400, 340, 0, "kenapa sulit ditahan?", 24, BRICK, N, cls="fadeIn d3"), bg=NIGHT, tr="iris")

# 19 kenapa
add("kenapa", "Kent",
  T(400, 55, 0, "Universitas Kent", 28, GOLD, N, cls="fadeIn")
  + icon_circle(170, 190, "", T(0, 16, 0, "📱", 44, CREAM), "kecanduan ponsel", r=60)
  + icon_circle(400, 190, "d1", T(0, 16, 0, "😰", 44, CREAM), "takut ketinggalan", r=60)
  + icon_circle(630, 190, "d2", battery(0, 0, .15, .55, "", cls=""), "kontrol diri rendah", r=60)
  + card(300, 318, CHB, "Chotpitayasunondh & Douglas, 2016", rot=-2, d="d3"), tr="pan")

# 20 menular
add("menular", "Menular",
  virus(400, 150, 1.0, "")
  + stamp(400, 340, 240, "MENULAR", BRICK, 34, "d3", rot=-4), bg=NIGHT, tr="zoom")

# 21 meta
add("meta", "Meta-analisis",
  T(400, 50, 0, "52 studi · ±19.700 orang", 30, GOLD, N, cls="fadeIn")
  + chipx(210, 130, 250, "kepuasan hubungan", False, "d1")
  + chipx(400, 190, 200, "konflik", True, "d1")
  + chipx(590, 130, 200, "cemburu", True, "d2")
  + T(400, 260, 0, "korelasi — belum tentu sebab-akibat", 20, MUTED, N, cls="fadeIn d2")
  + card(300, 290, "Front. Psychol.", "Ni dkk., 2025", rot=-2, d="d3"), tr="rise")

# 22 aturan
add("aturan", "Aturan",
  nophone(170, 180, 80, "")
  + table(470, 220, 300, "d1") + plate_food(420, 212, .8, "d1") + plate_food(520, 212, .8, "d1") + flatphone(470, 196, .8, "d2", face_down=True)
  + T(470, 110, 0, "ZONA TANPA PONSEL", 30, GOLD, cls="zoomIn d1")
  + pill(470, 340, 380, "makan berdua · 30 menit sebelum tidur", BG2, CREAM, 20, "d3"), tr="travel")

# 23 izin
add("izin", "Izin",
  phubber(220, 140, TEAL, .9, "") + bubble(380, 90, 300, "sebentar ya, aku balas ini", 20, "d1")
  + person(600, 150, PINK, .9, cls="d2", skirt=True) + check(680, 110, 34, "d3")
  + T(400, 345, 0, "abai → izin", 26, GOLD, N, cls="fadeIn d3"), tr="pan")

# 24 jujur
add("jujur", "Catatan jujur",
  doc(150, 70, 500, 230, "CATATAN JUJUR", ["• sebagian besar korelasi", "• Amerika & Eropa", "• arah sebab belum pasti", "• renggang → lari ke ponsel?"], "", rot=-1)
  + lontar(720, 372, .45, "lup", "peek", "d2"), tr="rise")

# 25 komentar
add("komentar", "Komentar",
  phubber(250, 140, TEAL, .9, "") + phubber(550, 140, PINK, .9, "d1", skirt=True)
  + T(400, 90, 0, "kamu atau dia?", 36, GOLD, cls="zoomIn d1")
  + pill(400, 340, 300, "tulis di komentar 💬", BG2, CREAM, 22, "d2"), tr="zoom")

# 26 penutup (ruang layar akhir di kanan)
add("penutup", "Penutup",
  T(250, 90, 0, "Selasa:", 26, GOLD, N, cls="fadeIn")
  + T(250, 135, 0, "pola hubungan yang sama?", 26, CREAM, N, cls="fadeIn d1")
  + battery(250, 230, .15, .7, "d2")
  + T(250, 290, 0, "tonton: capek & kurang tidur", 20, GOLD, N, cls="fadeIn d2")
  + lontar(110, 372, .5, "wave", "peek", "d2"), tr="travel")

open('scenes.html', 'w').write("\n".join(S))
print(len(S))
