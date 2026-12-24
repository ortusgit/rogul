import sys; sys.path.insert(0, '.')
from capek_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx15", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m)
TXT = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TXT[sid], body, **k))

def bars(x, y, vals, c, lab, d="d1", w=30, gap=10, hmax=130):
    out = f'<g transform="translate({x} {y})">'
    for i, v in enumerate(vals):
        h = v * hmax
        out += f'<g class="pop {d}"><rect x="{i*(w+gap)}" y="{-h}" width="{w}" height="{h}" rx="5" fill="{c}"/></g>'
    out += f'<line x1="-6" y1="0" x2="{len(vals)*(w+gap)}" y2="0" stroke="{MUTED}" stroke-width="2"/>'
    out += f'<text x="{len(vals)*(w+gap)/2}" y="30" text-anchor="middle" {N} font-size="18" fill="{c}">{lab}</text></g>'
    return out

def chipx(x, y, w, txt, up, d):
    col = BRICK if up else MUTED
    arr = "▲" if up else "▼"
    return pill(x, y, w, f"{txt} {arr}", col, CREAM, 20, d)

# 1 hook: jam 03.17, capek vs kesal, -40%
add("hook", "Hook",
  digi(170, 80, "03.17", "")
  + tired(130, 220, TEAL, .95) + angry(300, 220, PINK, .95, skirt=True) + T(215, 235, 0, "⚡", 54, GOLD, cls="blink d1")
  + T(590, 170, 0, "−40%", 120, BRICK, cls="zoomIn d2")
  + T(590, 225, 0, "kualitas komunikasi", 24, CREAM, N, cls="fadeIn d2")
  + T(590, 255, 0, "saat stres", 22, MUTED, N, cls="fadeIn d3")
  + battery(590, 320, .12, .55, "d3"), bg=NIGHT, tr="zoom")

# 2 janji
add("janji", "Janji",
  T(400, 50, 0, "Di akhir video kamu akan tahu…", 26, GOLD, cls="fadeIn")
  + icon_circle(150, 170, "", battery(0, 0, .15, .38, "", cls=""), "kenapa menjauh", r=56)
  + icon_circle(330, 170, "d1", broken_heart(0, 0, .5, ""), "cinta memudar?", r=56)
  + icon_circle(510, 170, "d1", T(0, 14, 0, "🤝", 40, CREAM), "solusinya", r=56)
  + icon_circle(690, 170, "d2", T(0, 22, 0, "“…”", 40, GOLD), "1 kalimat", r=56)
  + lontar(400, 372, .5, "sign", "peek", "d2", sign="?"), tr="rise")

# 3 kenalan: Si Lontar + Berkeley
add("kenalan", "Berkeley",
  lontar(110, 350, .8, "wave", "pop", "")
  + moon(330, 90, 1.1, "d1") + bed(400, 250, .9, "d1") + tired(360, 180, TEAL, .6, "d1") + zzz(420, 130, .6, "d1")
  + angry(640, 220, PINK, .8, "d2", skirt=True) + T(560, 140, 0, "?", 60, GOLD, cls="zoomIn d2")
  + card(530, 300, "Soc. Psychol. Pers. Sci.", "Gordon & Chen, 2014", rot=-2, d="d3"), bg=NIGHT, tr="travel")

# 4 diary 78 orang 14 hari
add("diary", "Catatan harian",
  calendar(160, 180, n="14", lab="hari", d="")
  + T(160, 310, 0, "78 orang", 28, CREAM, N, cls="fadeIn d1")
  + clipboard(420, 190, .9, "d1", title="TIDUR", line="★★☆☆☆", rot=-3)
  + clipboard(630, 190, .9, "d2", title="KONFLIK", line="✓ ✓ ✓", rot=3), tr="pan")

# 5 hasil1: tidur buruk -> konflik lebih sering
add("hasil1", "Hasil 1",
  bars(110, 280, [.25, .2, .3, .22, .18], TEAL, "setelah tidur nyenyak", "")
  + bars(470, 280, [.55, .7, .62, .8, .66], BRICK, "setelah tidur buruk", "d1")
  + T(570, 90, 0, "konflik ▲", 30, BRICK, cls="zoomIn d2")
  + T(210, 340, 0, "skematis", 14, MUTED, N, cls="fadeIn d2"), tr="rise")

# 6 lab 71 pasangan
add("lab", "Di lab",
  T(400, 55, 0, "71 pasangan · bahas 1 konflik · direkam", 24, GOLD, N, cls="fadeIn")
  + f'<rect x="200" y="250" width="300" height="20" rx="6" fill="#7a5638" class="pop d1"/>'
  + person(250, 160, TEAL, .8) + person(450, 160, PINK, .8, skirt=True)
  + f'<g transform="translate(650 180)"><g class="pop d2"><rect x="-50" y="-34" width="80" height="60" rx="10" fill="{DARK}" stroke="{MUTED}" stroke-width="4"/>'
    f'<circle cx="-10" cy="-4" r="20" fill="{SKY}"/><path d="M30-20l30-16v56l-30-16z" fill="{MUTED}"/><circle cx="-38" cy="-24" r="5" fill="{RED}" class="blink"/></g></g>'
  + lontar(90, 372, .45, "lup", "peek", "d3"), tr="zoom")

# 7 hasil2: lebih negatif, jarang selesai
add("hasil2", "Hasil 2",
  tired(150, 180, TEAL, .85) + tired(290, 180, PINK, .85, skirt=True)
  + gauge(570, 120, "emosi negatif", .82, BRICK, "d1")
  + gauge(570, 200, "masalah selesai", .22, TEAL, "d2")
  + T(570, 275, 0, "menurut diri sendiri & pengamat", 18, MUTED, N, cls="fadeIn d2")
  + card(470, 300, "Soc. Psychol. Pers. Sci.", "Gordon & Chen, 2014", rot=2, d="d3"), tr="pan")

# 8 empati: salah baca emosi
add("empati", "Membaca emosi",
  qperson(230, 210, 1.0, TEAL, "", "?") + qperson(570, 210, 1.0, PINK, "d1", "?")
  + bubble(230, 70, 200, "dia marah?", 20, "d1") + bubble(570, 70, 200, "dia cuek?", 20, "d2", tail="r")
  + T(400, 230, 0, "😐", 54, CREAM, cls="zoomIn d1")
  + T(400, 340, 0, "entah kamu yang kurang tidur, atau dia", 22, GOLD, N, cls="fadeIn d3"), bg=NIGHT, tr="iris")

# 9 tanya1: pencuri kedua dari kantor
add("tanya1", "Pencuri kedua",
  laptop(170, 230, .9, "", "DEADLINE")
  + arrow(280, 200, 420, 200, MUTED, "d1")
  + door(520, 210, .9, "d1", BRICK, "", lit=True)
  + fog(650, 200, 220, "d2") + T(650, 210, 0, "?", 80, GOLD, cls="zoomIn d2")
  + T(400, 340, 0, "pencuri kedua ikut pulang…", 24, CREAM, N, cls="fadeIn d3"), bg=NIGHT, tr="travel")

# 10 stres -40% (Bodenmann)
add("stres", "−40%",
  T(250, 190, 0, "−40%", 130, BRICK, cls="zoomIn")
  + T(250, 245, 0, "kualitas komunikasi", 24, CREAM, N, cls="fadeIn d1")
  + T(250, 275, 0, "setelah stres buatan di lab", 20, MUTED, N, cls="fadeIn d1")
  + person(560, 190, TEAL, .75, "shake") + person(680, 190, PINK, .75, "shake", skirt=True)
  + f'<g transform="translate(620 90)"><g class="pop d2"><rect x="-56" y="-26" width="112" height="52" rx="10" fill="{BRICK}"/>' + T(0, 9, 0, "STRES", 24, CREAM, N) + '</g></g>'
  + card(480, 300, "Swiss J. Psychol.", "Bodenmann, 1997", rot=-2, d="d3"), tr="zoom")

# 11 detail: lebih sedikit / lebih banyak
add("detail", "Bukan pasangannya",
  chipx(200, 80, 250, "perhatian", False, "") + chipx(200, 145, 250, "empati", False, "d1")
  + chipx(580, 80, 250, "kritik", True, "d1") + chipx(580, 145, 250, "sinis", True, "d2") + chipx(580, 210, 250, "nada menyerang", True, "d2")
  + stamp(400, 310, 420, "MASALAHNYA: HARINYA", GOLD, 30, "d3", rot=-3), tr="pan")

# 12 negatif: pengantin baru lebih jeli menangkap yang negatif
add("negatif", "Lensa stres",
  person(560, 200, PINK, .9, skirt=True)
  + "".join(T(x, y, 0, "−", 40, BRICK, cls=f"pop {dd}") for x, y, dd in ((470, 120, "d1"), (650, 110, "d1"), (640, 250, "d2")))
  + f'<g transform="translate(300 190)"><g class="slideR d1"><circle r="70" fill="none" stroke="{GOLD}" stroke-width="12"/>'
    f'<circle r="62" fill="{SKY}" opacity=".18"/><line x1="-50" y1="50" x2="-110" y2="110" stroke="{GOLD}" stroke-width="16" stroke-linecap="round"/></g></g>'
  + T(170, 60, 0, "79 pengantin baru", 22, CREAM, N, cls="fadeIn")
  + card(530, 305, "Soc. Psychol. Pers. Sci.", "Neff & Buck, 2022", rot=2, d="d3"), tr="iris")

# 13 lapar: boneka + jarum, gula darah
add("lapar", "Lapar",
  plate(150, 260, 1.0, "d1") + T(150, 150, 0, "🍽", 50, CREAM, cls="zoomIn")
  + gauge(150, 330, "gula darah malam", .22, BRICK, "d1", 200)
  + doll(430, 220, 1.4, "d1", pins=5)
  + T(640, 130, 0, "107 pasangan", 26, GOLD, N, cls="fadeIn d2") + T(640, 165, 0, "21 hari", 22, CREAM, N, cls="fadeIn d2")
  + card(540, 290, "PNAS", "Bushman dkk., 2014", rot=-2, d="d3"), bg=NIGHT, tr="rise")

# 14 subscribe
S.append(scene(len(S) + 1, *subscribe_scene(TXT["subscribe"]), tr="zoom"))

# 15 ATC: menarik diri, jarang marah
add("atc", "Pengatur lalu lintas udara",
  tower(130, 330, .9, "") + plane(300, 90, .8, "d1") + plane(220, 150, .6, "d2")
  + house(520, 250, 1.0, "d1") + tired(520, 240, TEAL, .55, "d1")
  + pill(690, 120, 200, "menarik diri ▲", TEAL, DARK, 18, "d2")
  + pill(690, 180, 200, "marah ▼", MUTED, CREAM, 18, "d3")
  + card(560, 300, "J. Pers. Soc. Psychol.", "Repetti, 1989", rot=-2, d="d3"), tr="travel")

# 16 pulih: menarik diri = mengisi ulang, dukungan pasangan
add("pulih", "Mengisi ulang",
  charging(220, 160, 1.1, "")
  + T(220, 260, 0, "kembali tenang", 24, CREAM, N, cls="fadeIn d1")
  + person(520, 200, TEAL, .8, "sway") + person(650, 200, PINK, .8, "bob", skirt=True)
  + heart(590, 100, .9, BRICK, "beat pop d2")
  + T(590, 345, 0, "paling jelas saat pasangan mendukung", 20, GOLD, N, cls="fadeIn d3"), tr="zoom")

# 17 arti: diam ≠ cinta memudar
add("arti", "Bukan cinta pudar",
  door(140, 210, .9, "", TEAL, "", lit=True) + tired(260, 220, TEAL, .8, "d1")
  + broken_heart(470, 150, .8, "d1") + bigx(470, 150, 50, "d2")
  + T(470, 250, 0, "cinta memudar?", 22, MUTED, N, cls="fadeIn d1")
  + charging(660, 160, .7, "d2") + T(660, 250, 0, "isi ulang baterai", 22, GREEN, N, cls="fadeIn d3"), bg=NIGHT, tr="pan")

# 18 tanya2: sesuatu ikut redup
add("tanya2", "Ikut redup",
  flame(400, 200, 1.4, "", dim=True)
  + T(400, 330, 0, "ada satu hal lagi yang ikut redup…", 24, CREAM, N, cls="fadeIn d1")
  + T(560, 140, 0, "?", 80, GOLD, cls="zoomIn d2") + T(250, 150, 0, "?", 60, MUTED, cls="zoomIn d1"), bg=NIGHT, tr="iris")

# 19 gairah: +1 jam tidur -> +14%
add("gairah", "+14%",
  moon(130, 100, 1.0, "") + T(150, 220, 0, "+1 jam", 54, SKY, cls="zoomIn") + T(150, 260, 0, "tidur", 24, CREAM, N, cls="fadeIn")
  + arrow(250, 200, 350, 200, GOLD, "d1")
  + T(540, 210, 0, "+14%", 110, BRICK, cls="zoomIn d1")
  + heart(720, 90, .9, BRICK, "beat pop d2")
  + T(540, 260, 0, "peluang bermesraan besoknya", 22, CREAM, N, cls="fadeIn d2")
  + card(420, 300, "J. Sex. Med.", "Kalmbach dkk., 2015 · 171 perempuan", rot=-2, d="d3"), tr="zoom")

# 20 berdua: dyadic coping
add("berdua", "Hadapi berdua",
  person(280, 200, TEAL, .85) + person(520, 200, PINK, .85, skirt=True)
  + f'<g transform="translate(400 120)"><g class="dropIn d1"><rect x="-90" y="-36" width="180" height="72" rx="12" fill="{BRICK}"/>' + T(0, 10, 0, "STRES", 30, CREAM, N) + '</g></g>'
  + f'<path d="M310 200 L330 150 M490 200 L470 150" stroke="{CREAM}" stroke-width="10" stroke-linecap="round" class="fadeIn d1"/>'
  + pill(400, 340, 300, "dyadic coping", GOLD, DARK, 24, "d2"), tr="rise")

# 21 meta: 72 sampel, ~18 ribu orang
add("meta", "Meta-analisis",
  dotgrid(90, 90, 72, 72, cols=12, gap=24, r=8)
  + T(220, 300, 0, "72 sampel", 26, GOLD, N, cls="fadeIn d2")
  + T(600, 150, 0, "17.856", 66, CREAM, cls="zoomIn d1") + T(600, 190, 0, "orang", 22, MUTED, N, cls="fadeIn d1")
  + pill(600, 250, 280, "jauh lebih puas", GREEN, DARK, 24, "d2")
  + card(500, 300, "Clin. Psychol. Rev.", "Falconier dkk., 2015", rot=2, d="d3"), tr="pan")

# 22 kalimat
add("kalimat", "Kalimatnya",
  bubble(230, 80, 300, "kamu menyebalkan!", 24, "", fill=MUTED) + bigx(380, 60, 26, "d1")
  + f'<g transform="translate(400 210)"><g class="pop d1"><rect x="-330" y="-50" width="660" height="100" rx="20" fill="{CREAM}"/>'
    + T(0, -10, 0, "“aku capek karena kerjaan, aku butuh", 24, DARK, N) + T(0, 24, 0, "tenang sebentar, nanti kita ngobrol ya.”", 24, DARK, N) + '</g></g>'
  + check(700, 150, 30, "d2")
  + lontar(110, 372, .45, "sign", "peek", "d3", sign="✓"), tr="zoom")

# 23 tunda
add("tunda", "Tunda dulu",
  icon_circle(170, 160, "", moon(0, 0, .9, "") , "tidur dulu", r=62)
  + icon_circle(400, 160, "d1", plate(0, 10, .7, "", empty=False), "makan dulu", r=62)
  + icon_circle(630, 160, "d2", T(0, 14, 0, "💬", 44, CREAM), "baru bicara", r=62)
  + arrow(245, 160, 320, 160, GOLD, "d1") + arrow(475, 160, 550, 160, GOLD, "d2"), tr="pan")

# 24 jujur
add("jujur", "Catatan jujur",
  doc(150, 70, 500, 230, "CATATAN JUJUR", ["• sampel kecil", "• korelasi ≠ sebab-akibat", "• Amerika & Eropa", "• bisa beda di Indonesia"], "", rot=-1)
  + lontar(720, 372, .45, "lup", "peek", "d2"), tr="rise")

# 25 komentar
add("komentar", "Komentar",
  icon_circle(250, 160, "", tired(0, -10, TEAL, .5, ""), "menyendiri", r=70)
  + T(400, 170, 0, "atau", 28, MUTED, N, cls="fadeIn d1")
  + icon_circle(550, 160, "d1", T(0, 16, 0, "🤗", 54, CREAM), "dipeluk", r=70)
  + bubble(400, 320, 280, "tulis di komentar 💬", 22, "d2"), tr="zoom")

# 26 penutup + teaser
add("penutup", "Penutup",
  f'<rect x="80" y="70" width="300" height="200" rx="16" fill="{BG2}" stroke="{GOLD}" stroke-width="4" class="pop"/>'
  + T(230, 120, 0, "SABTU", 30, GOLD, cls="fadeIn") + T(230, 165, 0, "📱 ponsel merusak", 22, CREAM, N, cls="fadeIn d1") + T(230, 195, 0, "hubunganmu?", 22, CREAM, N, cls="fadeIn d1")
  + T(230, 245, 0, "17.00 WIB", 20, MUTED, N, cls="fadeIn d1")
  + f'<rect x="420" y="70" width="300" height="200" rx="16" fill="{BG2}" stroke="{TEAL}" stroke-width="4" class="pop d1"/>'
  + ghost(570, 140, .6, "d2") + T(570, 215, 0, "kenapa dia", 22, CREAM, N, cls="fadeIn d2") + T(570, 245, 0, "ghosting kamu?", 22, CREAM, N, cls="fadeIn d2")
  + lontar(400, 372, .5, "wave", "peek", "d2"), tr="travel")

open('scenes.html', 'w').write("\n".join(S))
print(len(S))
