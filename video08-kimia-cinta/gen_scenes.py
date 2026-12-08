import sys, re, html, os; sys.path.insert(0, '.')
from cinta_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx8", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m)
TXT = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TXT[sid], body, **k))

def dots(n=12, seed=2):
    return "".join(f'<g transform="translate({(k*137+seed*53)%760+20} {(k*71+seed*29)%150+20})"><g class="pop d{1+k%6}"><circle r="{2+k%3}" fill="{CREAM}" opacity=".8"/></g></g>' for k in range(n))

# 1 hook: temuan paling mengejutkan langsung
add("hook", "Hook",
  brain(220, 200, 1.25, "", glow=((-20, 10, GOLD), (30, -20, PINK)))
  + T(560, 95, 0, "JATUH CINTA", 44, PINK, cls="zoomIn")
  + T(560, 150, 0, "=", 40, CREAM, cls="fadeIn d1")
  + stamp(560, 225, 330, "MIRIP OCD?", BRICK, 40, "d2", rot=-4)
  + T(560, 320, 0, "serotonin di darah ↓", 24, GOLD, N, cls="fadeIn d3")
  + lontar(750, 372, .55, "sign", "peek", "d3", sign="?!", flip=True), bg=NIGHT, tr="zoom")
# 2 janji isi
add("janji", "Janji isi",
  T(400, 58, 0, "Di akhir video kamu akan tahu…", 26, GOLD, cls="fadeIn")
  + icon_circle(150, 180, "d1", heart(0, 6, 1.1, BRICK, "beat"), "deg-degan", 60)
  + icon_circle(310, 180, "d2", moon(0, 0, 1.1, ""), "susah tidur", 60)
  + icon_circle(470, 180, "d3", phone(0, 0, .6, "", rot=0, txt="dia"), "kepikiran dia", 60)
  + icon_circle(630, 180, "d4", T(0, 14, 0, "1–2 th", 30, GOLD), "kenapa mereda", 60)
  + lontar(60, 372, .6, "wave", "peek", "d4"), tr="pan")
# 3 tiga sistem Fisher
add("tiga", "3 sistem",
  pill(170, 120, 200, "NAFSU", BRICK, CREAM, 26, "d1")
  + pill(400, 120, 230, "KETERTARIKAN", PINK, DARK, 24, "d2")
  + pill(630, 120, 220, "KETERIKATAN", TEAL, CREAM, 24, "d3")
  + T(170, 190, 0, "testosteron · estrogen", 17, CREAM, N, cls="fadeIn d1")
  + T(400, 190, 0, "dopamin · norepinefrin", 17, CREAM, N, cls="fadeIn d2")
  + T(630, 190, 0, "oksitosin · vasopresin", 17, CREAM, N, cls="fadeIn d3")
  + card(300, 260, "Archives of Sexual Behavior", "Fisher dkk., 2002", rot=-2, d="d4")
  + lontar(720, 372, .6, "point", "peek", "d4", flip=True), year="Helen Fisher", tr="zoom")
# 4 nafsu
add("nafsu", "Nafsu",
  molecule(220, 170, "testosteron", BRICK, "d1", s=1.4) + molecule(420, 170, "estrogen", PINK, "d2", s=1.4)
  + f'<g class="fadeIn d3"><circle cx="630" cy="170" r="80" fill="none" stroke="{MUTED}" stroke-width="4" stroke-dasharray="10 8"/></g>'
  + T(630, 160, 0, "siapa", 24, MUTED, N, cls="fadeIn d3") + T(630, 190, 0, "saja?", 24, MUTED, N, cls="fadeIn d3")
  + T(400, 330, 0, "dorongan umum, belum ke satu orang", 22, CREAM, N, cls="fadeIn d4"), tr="pan")
# 5 ketertarikan
add("tertarik", "Ketertarikan",
  photo(170, 180, 1.2, "d1")
  + f'<g class="fadeIn d1"><circle cx="170" cy="168" r="95" fill="none" stroke="{PINK}" stroke-width="5"/><path d="M110 108l120 120" stroke="{PINK}" stroke-width="0"/></g>'
  + gauge(520, 110, "dopamin", .9, GOLD, "d2", 280)
  + gauge(520, 190, "norepinefrin", .8, PINK, "d3", 280)
  + gauge(520, 270, "serotonin", .25, TEAL, "d4", 280)
  + T(520, 340, 0, "terkunci pada SATU orang", 22, CREAM, N, cls="fadeIn d4"), bg=NIGHT, tr="travel")
# 6 scan 2005
add("scan", "Scan 2005",
  T(560, 70, 0, "2005", 46, GOLD, cls="zoomIn")
  + mri(270, 220, 1.0, "d1")
  + photo(560, 200, .9, "d2")
  + brain(690, 290, .45, "d3", glow=((0, 0, GOLD),))
  + card(440, 300, "J. of Neurophysiology", "Aron, Fisher dkk., 2005", rot=-3, d="d4"),
  year="17 orang · fMRI", bg=NIGHT, tr="zoom")
# 7 kecanduan alami
add("kecanduan", "Kecanduan alami",
  f'<g transform="translate(220 180)"><g class="pop d1"><circle r="80" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  f'<path d="M-30 30v-50q30-30 60 0v50z" fill="{LEAF}"/><text y="64" text-anchor="middle" {N} font-size="16" fill="{CREAM}">lapar</text></g></g>'
  + f'<g transform="translate(400 180)"><g class="pop d2"><circle r="80" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  f'<path d="M-18-40h36l-8 80h-20z" fill="{SKY}"/><text y="64" text-anchor="middle" {N} font-size="16" fill="{CREAM}">haus</text></g></g>'
  + f'<g transform="translate(580 180)"><g class="pop d3"><circle r="80" fill="{BG2}" stroke="{PINK}" stroke-width="5"/>'
  + heart(0, -5, 1.4, PINK, "beat") + f'<text y="64" text-anchor="middle" {N} font-size="16" fill="{CREAM}">cinta</text></g></g>'
  + stamp(400, 330, 340, "kecanduan alami", BRICK, 28, "d4", rot=-3), year="Fisher dkk., 2016", tr="rise")
# 8 dopamin = ingin
add("ingin", "Zat kimia ingin",
  T(400, 58, 0, "zat kimia INGIN, bukan senang", 30, GOLD, cls="zoomIn")
  + f'<line x1="150" y1="300" x2="650" y2="300" stroke="{MUTED}" stroke-width="3"/>'
  + bar(280, 300, 190, 130, GOLD, "menanti ⏳", "d1", "↑↑")
  + bar(520, 300, 60, 130, MUTED, "sudah dapat ✓", "d2", "↓")
  + phone(690, 200, .9, "d3", rot=12, txt="mengetik…")
  + card(40, 100, "Brain Research Reviews", "Berridge & Robinson 1998", rot=-3, d="d4"), tr="pan")
# 9 ketidakpastian
add("acak", "Tidak pasti",
  chat(200, 90, 250, "dia ✓✓", "1 menit", "d1")
  + chat(210, 150, 250, "dia ✓✓", "3 jam…", "d2")
  + chat(190, 210, 250, "dia ✓✓", "?", "d3")
  + f'<g class="fadeIn d2"><path d="M440 300q90-200 120-200t120 200" stroke="{GOLD}" stroke-width="6" fill="none"/>'
    f'<line x1="430" y1="300" x2="700" y2="300" stroke="{MUTED}" stroke-width="3"/>'
    f'<text x="440" y="324" {M} font-size="13" fill="{MUTED}">0%</text><text x="680" y="324" {M} font-size="13" fill="{MUTED}">100%</text></g>'
  + T(560, 88, 0, "50%", 28, GOLD, cls="zoomIn d3")
  + T(560, 355, 0, "peluang hadiah", 17, CREAM, N, cls="fadeIn d3")
  + card(70, 270, "Science", "Fiorillo, Tobler &amp; Schultz 2003", rot=-2, d="d4"), year="studi pada monyet", bg=NIGHT, tr="travel")
# 10 norepinefrin
add("nore", "Norepinefrin",
  person(230, 150, TEAL, 1.2, "shake")
  + heart(230, 235, .9, BRICK, "beat")
  + sweat(180, 110, "d1") + sweat(285, 100, "d2")
  + f'<path class="ecg" d="M420 200h60l15-50 20 100 20-120 18 70h60l12-30 14 30h70" stroke="{PINK}" stroke-width="5" fill="none"/>'
  + molecule(560, 300, "norepinefrin", PINK, "d2", s=.9)
  + T(560, 80, 0, "jantung · keringat · melek", 22, CREAM, N, cls="fadeIn d3"), bg=NIGHT, tr="zoom")
# 11 susah tidur
add("tidur", "Susah tidur",
  dots(14) + moon(640, 70, 1.1, "d1")
  + bed(300, 300, 1.0, "d1")
  + person(260, 240, TEAL, .7, "bob", cls="pop d1")
  + phone(370, 200, .9, "d2", rot=-8, txt="chat dari dia")
  + f'<g transform="translate(600 220)"><g class="pop d3"><rect x="-100" y="-40" width="200" height="80" rx="14" fill="{BG2}" stroke="{MUTED}" stroke-width="3"/>'
    f'<text y="-4" text-anchor="middle" {M} font-size="30" fill="{GOLD}">02:00</text><text y="26" text-anchor="middle" {N} font-size="15" fill="{CREAM}">baca ulang… lagi</text></g></g>'
  + T(600, 330, 0, "tak lapar · penuh energi", 20, MUTED, N, cls="fadeIn d4"), bg=NIGHT, tr="rise")
# 12 kupu-kupu
add("kupu", "Kupu-kupu",
  stomach(230, 210, .9, "d1")
  + butterfly(190, 190, .7, PINK, "d1") + butterfly(260, 230, .6, GOLD, "d2") + butterfly(240, 150, .55, SKY, "d2")
  + pill(560, 100, 230, "adrenalin ⚡", GOLD, DARK, 22, "d2")
  + f'<g class="fadeIn d3"><path d="M330 210q120 0 170-60" stroke="{BRICK}" stroke-width="7" fill="none" stroke-dasharray="14 10"/></g>'
  + T(580, 200, 0, "darah → otot", 24, CREAM, N, cls="fadeIn d3")
  + T(580, 240, 0, "perut ← kurang darah", 20, MUTED, N, cls="fadeIn d4")
  + card(470, 280, "The Conversation", "Why do we get butterflies? (2017)", rot=-2, d="d4"), year="mode siaga (fight-or-flight)", tr="pan")
# 13 subscribe (pertanyaan menggantung ±45%)
_s = subscribe_scene(TXT["subscribe"])
S.append(scene(len(S) + 1, _s[0], _s[1], _s[2], _s[3] + phone(690, 250, .9, "d2", rot=10, txt="🔔 1 notif"), tr="iris"))
# 14 Pisa 1999
add("pisa", "Pisa 1999",
  T(220, 90, 0, "1999", 50, GOLD, cls="zoomIn")
  + T(220, 140, 0, "Pisa, Italia", 22, CREAM, N, cls="fadeIn d1")
  + f'<g transform="translate(560 220) rotate(5)"><g class="pop d1"><rect x="-40" y="-150" width="80" height="250" rx="6" fill="{CREAM}"/>'
  + "".join(f'<rect x="-40" y="{-150+k*42}" width="80" height="6" fill="{MUTED}"/>' for k in range(1, 6)) + '</g></g>'
  + f'<g transform="translate(250 270)"><g class="pop d2"><rect x="-14" y="-60" width="28" height="90" rx="12" fill="{CREAM}" stroke="{MUTED}" stroke-width="3"/>'
    f'<rect x="-10" y="-10" width="20" height="36" rx="8" fill="{BRICK}"/></g></g>'
  + T(360, 340, 0, "darah orang yang baru jatuh cinta", 20, CREAM, N, cls="fadeIn d3")
  + lontar(720, 372, .6, "lup", "peek", "d3", flip=True), year="Marazziti dkk.", tr="travel")
# 15 OCD
add("ocd", "Setara OCD",
  T(400, 60, 0, "pengangkut serotonin", 28, CREAM, N, cls="fadeIn")
  + f'<line x1="140" y1="300" x2="660" y2="300" stroke="{MUTED}" stroke-width="3"/>'
  + bar(250, 300, 200, 120, TEAL, "orang biasa", "d1")
  + bar(400, 300, 120, 120, PINK, "jatuh cinta", "d2")
  + bar(550, 300, 120, 120, MUTED, "OCD", "d3")
  + stamp(475, 145, 240, "SAMA RENDAH", BRICK, 26, "d4", rot=-4)
  + card(80, 90, "Psychological Medicine", "Marazziti dkk., 1999", rot=-3, d="d4"), year="Ilustrasi proporsi", tr="zoom")
# 16 85 persen
add("pikir", "85 persen",
  f'<g transform="translate(250 200)"><g class="pop d1"><circle r="110" fill="{BG2}" stroke="{MUTED}" stroke-width="4"/>'
  f'<circle r="90" fill="none" stroke="{PINK}" stroke-width="34" stroke-dasharray="481 566" transform="rotate(-90)"/>'
  f'<text y="16" text-anchor="middle" {F} font-size="48" fill="{GOLD}">85%</text></g></g>'
  + T(250, 345, 0, "waktu terjaga", 20, CREAM, N, cls="fadeIn d2")
  + bubble(560, 110, 260, "dia lagi ngapain ya…", 18, "d2", fill=CREAM)
  + bubble(580, 190, 230, "tadi dia senyum…", 18, "d3", fill=GOLD, tail="r")
  + bubble(560, 270, 240, "balas apa ya…", 18, "d4", fill=CREAM)
  + card(470, 320, "Salon (wawancara)", "H. Fisher, 2004", rot=2, d="d4"), year="pengakuan responden", bg=NIGHT, tr="pan")
# 17 testosteron
add("testo", "Testosteron",
  person(230, 140, TEAL, 1.1, "bob") + person(570, 145, GOLD, 1.05, "bob", skirt=True)
  + T(230, 330, 0, "pria: testosteron ↓", 22, SKY, N, cls="fadeIn d1")
  + T(570, 330, 0, "perempuan: testosteron ↑", 22, GOLD, N, cls="fadeIn d2")
  + f'<g class="fadeIn d3"><path d="M300 150h90M500 150h-90" stroke="{PINK}" stroke-width="6"/><path d="M380 140l14 10-14 10M420 140l-14 10 14 10" stroke="{PINK}" stroke-width="5" fill="none"/></g>'
  + heart(400, 100, .8, PINK, "pop d4")
  + card(300, 40, "Psychoneuroendocrinology", "Marazziti &amp; Canale, 2004", rot=0, d="d4"), tr="rise")
# 18 jembatan (pertanyaan menggantung ±70%)
add("jembatan", "Jembatan gantung",
  bridge(400, 190, .95, "d1")
  + T(400, 60, 0, "1974 · Kanada", 30, GOLD, cls="zoomIn d1")
  + person(400, 170, TEAL, .45, "shake", cls="pop d2")
  + lontar(740, 372, .55, "sign", "peek", "d3", sign="?", flip=True), year="Dutton &amp; Aron", bg="#203040", tr="travel")
# 19 hasil
add("hasil", "Hasil jembatan",
  T(230, 70, 0, "jembatan goyang · 70 m", 22, CREAM, N, cls="fadeIn")
  + T(570, 70, 0, "jembatan rendah", 22, CREAM, N, cls="fadeIn d1")
  + T(230, 190, 0, "9 / 18", 70, GOLD, cls="zoomIn d1")
  + T(570, 190, 0, "2 / 16", 70, MUTED, cls="zoomIn d2")
  + T(400, 270, 0, "pria yang menelepon si pewawancara", 22, CREAM, N, cls="fadeIn d3")
  + phone(400, 330, .55, "d4", rot=0, txt="📞")
  + card(600, 290, "J. Pers. Soc. Psych.", "Dutton &amp; Aron, 1974", rot=3, d="d4"), tr="zoom")
# 20 salah mengartikan
add("salah", "Salah label",
  heart(260, 140, 1.8, BRICK, "beat")
  + T(260, 265, 0, "takut?", 30, SKY, cls="fadeIn d1")
  + T(400, 150, 0, "≈", 50, CREAM, cls="fadeIn d2")
  + heart(540, 140, 1.8, PINK, "beat")
  + T(540, 265, 0, "suka?", 30, PINK, cls="fadeIn d2")
  + stamp(400, 345, 300, "masih diperdebatkan", MUTED, 20, "d3", rot=-2), bg=NIGHT, tr="pan")
# 21 mereda
add("reda", "Setahun kemudian",
  T(400, 60, 0, "± 1 tahun kemudian", 30, GOLD, cls="zoomIn")
  + f'<line x1="150" y1="300" x2="650" y2="300" stroke="{MUTED}" stroke-width="3"/>'
  + bar(300, 300, 120, 140, PINK, "dulu", "d1")
  + bar(500, 300, 200, 140, TEAL, "kini: normal", "d2")
  + f'<g class="fadeIn d3"><path d="M330 150q90-60 150-20" stroke="{GOLD}" stroke-width="5" fill="none"/><path d="M472 120l12 14 4-18z" fill="{GOLD}"/></g>'
  + T(400, 362, 0, "pengangkut serotonin", 18, CREAM, N, cls="fadeIn d3"), tr="rise")
# 22 NGF
add("ngf", "NGF",
  T(400, 58, 0, "NGF: 58 orang baru jatuh cinta", 26, CREAM, N, cls="fadeIn")
  + f'<line x1="140" y1="300" x2="660" y2="300" stroke="{MUTED}" stroke-width="3"/>'
  + bar(220, 300, 200, 100, PINK, "awal", "d1", "227")
  + bar(360, 300, 108, 100, MUTED, "lajang", "d2", "149")
  + bar(500, 300, 98, 100, GOLD, "1–2 th kemudian", "d3", "≈ biasa")
  + heart(620, 220, 1.0, BRICK, "pop d4") + T(620, 280, 0, "masih bersama", 16, CREAM, N, cls="fadeIn d4")
  + card(80, 315, "Psychoneuroendocrinology", "Emanuele dkk., 2006", rot=-2, d="d4"), year="NGF, pg/ml", bg=NIGHT, tr="travel")
# 23 oksitosin
add("oksi", "Oksitosin",
  person(180, 150, TEAL, .95, "bob") + person(270, 155, GOLD, .9, "bob", skirt=True)
  + heart(225, 80, .8, PINK, "beat")
  + molecule(225, 300, "oksitosin", TEAL, "d1", s=.9)
  + f'<line x1="420" y1="300" x2="720" y2="300" stroke="{MUTED}" stroke-width="3"/>'
  + bar(490, 300, 200, 100, TEAL, "pasangan baru", "d2", "≈ 2×")
  + bar(640, 300, 103, 100, MUTED, "lajang", "d3")
  + card(440, 40, "Psychoneuroendocrinology", "Schneiderman dkk., 2012", rot=2, d="d4"), year="keterikatan", tr="zoom")
# 24 mode rumah
add("rumah", "Mode rumah",
  T(220, 70, 0, "mabuk kepayang", 26, PINK, N, cls="fadeIn")
  + butterfly(180, 170, .9, PINK, "d1") + butterfly(260, 200, .7, GOLD, "d1")
  + f'<g class="fadeIn d2"><path d="M330 180h120" stroke="{GOLD}" stroke-width="7"/><path d="M445 165l22 15-22 15z" fill="{GOLD}"/></g>'
  + T(580, 70, 0, "mode rumah", 26, TEAL, N, cls="fadeIn d2")
  + house(580, 180, 1.4, "d2")
  + person(520, 300, TEAL, .5, "bob", cls="pop d3") + person(640, 302, GOLD, .48, "bob", skirt=True, cls="pop d3")
  + lontar(80, 372, .6, "wave", "peek", "d3"), tr="pan")
# 25 catatan jujur + pustaka
refs = [("Aron, Fisher dkk. 2005", "J. Neurophysiology"), ("Marazziti dkk. 1999", "Psychological Medicine"),
        ("Emanuele dkk. 2006", "Psychoneuroendocrinology"), ("Schneiderman dkk. 2012", "Psychoneuroendocrinology"),
        ("Fiorillo dkk. 2003", "Science"), ("Dutton &amp; Aron 1974", "J. Pers. Soc. Psych.")]
add("catatan", "Catatan jujur & pustaka",
  f'<g transform="translate(400 70) rotate(-1)"><g class="pop"><rect x="-300" y="-40" width="600" height="80" rx="6" fill="{CREAM}"/>'
  f'<text x="-280" y="-6" {F} font-size="24" fill="{BRICK}">Catatan jujur</text>'
  f'<text x="-280" y="24" {N} font-size="16" fill="{DARK}">studi kecil · zat kimia ≠ seluruh cinta · naskah draf</text></g></g>'
  + "".join(card(70 + (k % 3) * 230, 140 + (k // 3) * 90, j, a, rot=(-2 if k % 2 else 2), d=f"d{k+1}") for k, (a, j) in enumerate(refs))
  + T(400, 350, 0, "lengkap di deskripsi ↓", 20, CREAM, N, cls="fadeIn d6"), tr="rise")
# 26 komentar
add("komentar", "Komentar",
  bubble(280, 120, 280, "tim deg-degan 💓", 24, "d1", fill=PINK)
  + bubble(520, 210, 260, "tim nyaman 🏠", 24, "d2", fill=TEAL, col=CREAM, tail="r")
  + T(400, 320, 0, "tulis di kolom komentar ↓", 26, CREAM, cls="fadeIn d3")
  + lontar(110, 372, .8, "point", "peek", "d3"), tr="zoom")
# 27 penutup (ruang layar akhir)
add("penutup", "Penutup",
  T(400, 50, 0, "KAMIS 17.00 WIB", 24, GOLD, M, cls="fadeIn")
  + T(400, 100, 0, "Limerence: kenapa kamu terobsesi pada crush?", 28, CREAM, cls="zoomIn d1")
  + T(400, 140, 0, "sambil menunggu: Cinta cuma bertahan 3 tahun? ↓", 19, MUTED, N, cls="fadeIn d2")
  + f'<g class="fadeIn d3"><rect x="90" y="165" width="300" height="170" rx="12" fill="none" stroke="{MUTED}" stroke-width="3" stroke-dasharray="10 8"/>'
  f'<rect x="440" y="165" width="270" height="170" rx="12" fill="none" stroke="{MUTED}" stroke-width="3" stroke-dasharray="10 8"/></g>'
  + lontar(745, 372, .7, "wave", "peek", "d2", flip=True), tr="iris")

open('scenes.html', 'w').write("\n".join(S))
ids = re.findall(r'data-id="([^"]+)"', "\n".join(S))
print(len(S), "adegan"); print(" ".join(ids))
