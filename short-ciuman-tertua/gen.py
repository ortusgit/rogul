import sys, re, html; sys.path.insert(0,'../video06-ciuman')
from ciuman_kit import *
S=[]
def add(*a,**k): S.append(scene(len(S)+1,*a,**k))
CLAY, CLAYD = "#c89a6a", "#8a6440"

# 1 hook: lempeng tanah liat 4.500 tahun
add("hook","Hook","Catatan ciuman tertua di dunia bukan dari India. Ia tertulis di lempeng tanah liat, sekitar empat ribu lima ratus tahun lalu.",
  tablet(400,165,1.55,"d1",rot=-5)
  +lips(400,165,.75,"d2")
  +T(400,330,0,"± 4.500 tahun lalu",38,GOLD,cls="zoomIn d3")
  +f'<g transform="translate(555 70) rotate(8)"><g class="stampIn d4"><rect x="-105" y="-28" width="210" height="50" rx="8" fill="none" stroke="{BRICK}" stroke-width="6"/><text y="8" text-anchor="middle" {F} font-size="24" fill="{BRICK}">BUKAN INDIA</text></g></g>'
  +lontar(150,372,.65,"sign","peek","d4",sign="?"),tr="zoom")

# 2 meleset seribu tahun: garis waktu
add("meleset","Meleset","Dulu, bukti tertua dianggap berasal dari naskah India, sekitar tiga ribu lima ratus tahun lalu. Ternyata meleset seribu tahun.",
  f'<rect x="100" y="200" width="600" height="6" rx="3" fill="{MUTED}" class="fadeIn"/>'
  +T(400,60,0,"catatan ciuman tertua",22,MUTED,M,cls="fadeIn")
  +f'<g transform="translate(560 200)"><g class="pop d1"><circle r="16" fill="{TEAL}"/></g></g>'
  +T(560,150,0,"India",30,TEAL,cls="fadeIn d1")+T(560,250,0,"± 1500 SM",20,CREAM,M,cls="fadeIn d1")
  +f'<g transform="translate(240 200)"><g class="pop d3"><circle r="20" fill="{GOLD}"/></g></g>'
  +T(240,150,0,"Mesopotamia",30,GOLD,cls="fadeIn d3")+T(240,250,0,"± 2500 SM",20,CREAM,M,cls="fadeIn d3")
  +f'<g class="fadeIn d4"><path d="M530 290H270" stroke="{BRICK}" stroke-width="6" stroke-linecap="round"/><path d="M270 290l18-12v24z" fill="{BRICK}"/></g>'
  +T(400,335,0,"− 1.000 tahun",34,BRICK,cls="stampIn d5")
  +lontar(700,372,.6,"lup","peek","d5",flip=True),tr="pan")

# 3 Mesopotamia: peta sungai
river=lambda d,dl: f'<path d="{d}" stroke="{SKY}" stroke-width="9" fill="none" stroke-linecap="round" class="fadeIn {dl}"/>'
add("mesopotamia","Mesopotamia","Tahun dua ribu dua puluh tiga, peneliti dari Kopenhagen dan Oxford menunjuk Mesopotamia, wilayah yang kini Irak dan Suriah.",
  f'<g class="pop d1"><path d="M150 60q120-30 260 0t200 60l-30 220q-160 20-330-10z" fill="#5a7d4f" opacity=".55"/></g>'
  +river("M230 80q60 90 120 150t150 110","d2")+river("M330 70q40 80 110 130t110 140","d2")
  +T(290,120,0,"Efrat",18,CREAM,N,cls="fadeIn d3")+T(480,160,0,"Tigris",18,CREAM,N,cls="fadeIn d3")
  +T(400,368,0,"kini Irak · Suriah",28,GOLD,cls="zoomIn d4")
  +tablet(150,250,.55,"d4",rot=6)
  +card(505,12,"Science, 2023","Arbøll &amp; Rasmussen",rot=2,d="d5"),year="2023",tr="travel")

# 4 kisah dewa + model tanah liat Babilonia
add("dewa","Kisah dewa","Teks Sumeria tertua menyebut ciuman dalam kisah para dewa. Ada juga model tanah liat Babilonia: sepasang kekasih sedang berciuman.",
  tablet(200,160,1.1,"d1",rot=-6)
  +f'<g transform="translate(200 160)"><g class="pop d2"><path d="M0-34l9 24h26l-21 15 8 25-22-15-22 15 8-25-21-15h26z" fill="{GOLD}"/></g></g>'
  +T(200,300,0,"teks Sumeria",22,CREAM,N,cls="fadeIn d1")+T(200,330,0,"kisah para dewa",20,MUTED,N,cls="fadeIn d2")
  +f'<g class="pop d3"><rect x="470" y="70" width="220" height="230" rx="18" fill="{BG2}" stroke="{CLAY}" stroke-width="4"/></g>'
  +kisspair(580,175,.8,c1=CLAY,c2=CLAYD,d="d3",heartd="d4")
  +T(580,330,0,"Babilonia ± 1800 SM",20,GOLD,M,cls="fadeIn d4")
  +lontar(390,372,.55,"point","peek","d5"),tr="rise")

# 5 ciuman pun diatur: pendeta wanita
add("aturan","Diatur","Ciuman pun diatur. Satu teks bahkan menyalahkan hilangnya kemampuan bicara seseorang, karena ia mencium seorang pendeta wanita.",
  T(450,50,0,"CIUMAN PUN DIATUR",28,GOLD,cls="zoomIn")
  +person(250,170,TEAL,1.0,"shake",cls="")
  +bubble(250,80,120,"…",30,"d3",fill=CREAM)
  +f'<g transform="translate(250 205)"><g class="stampIn d4"><circle r="40" fill="none" stroke="{BRICK}" stroke-width="7"/><path d="M-28-28L28 28" stroke="{BRICK}" stroke-width="7"/></g></g>'
  +f'<g transform="translate(550 170)"><g class="pop d1"><path d="M-46 36h92l14 110h-120z" fill="#7a3e6b"/><circle r="32" fill="{CREAM}"/><path d="M-36-8q36-50 72 0" stroke="{GOLD}" stroke-width="8" fill="none"/>'
  f'<g class="eyes"><circle cx="-10" cy="-2" r="4" fill="{DARK}"/><circle cx="10" cy="-2" r="4" fill="{DARK}"/></g></g></g>'
  +T(550,345,0,"pendeta wanita",22,CREAM,N,cls="fadeIn d2")
  +T(250,345,0,"hilang suara",22,BRICK,N,cls="fadeIn d4"),year="± 700 SM",tr="pan")

# 6 CTA
add("CTA","CTA","Jadi siapa penemu ciuman? Kemungkinan bukan satu bangsa saja. Versi lengkapnya di video Kenapa Manusia Berciuman. Kamu kaget?",
  T(400,52,0,"VERSI LENGKAP",24,GOLD,M,cls="zoomIn")
  +f'<rect x="190" y="74" width="420" height="160" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  +T(400,130,0,"Kenapa Manusia",30,CREAM,cls="fadeIn d1")+T(400,170,0,"Berciuman?",30,CREAM,cls="fadeIn d1")
  +lips(400,205,.5,"d2")
  +f'<g transform="translate(400 300)"><g class="pop d3"><rect x="-140" y="-28" width="280" height="48" rx="24" fill="{TEAL}"/><text y="4" text-anchor="middle" {N} font-size="21" fill="{CREAM}">kaget? tulis di komentar</text></g></g>'
  +lontar(660,372,.75,"point","slideR","d4",flip=True),tr="iris")

open('scenes-short.html','w').write("\n".join(S))
tot=0
for m in re.findall(r'data-text="([^"]*)"',"\n".join(S)):
    t=html.unescape(m); tot+=len(t); print(len(t), t)
print("total",tot)
