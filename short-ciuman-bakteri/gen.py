import sys, re, html; sys.path.insert(0,'../video06-ciuman')
from ciuman_kit import *
S=[]
def add(*a,**k): S.append(scene(len(S)+1,*a,**k))
PINK="#e07a8a"
def swarm(cx,cy,n,rx,ry,c=TEAL,s=.8,d0=1):
    import math
    out=""
    for k in range(n):
        a=k*2.39996; r=math.sqrt((k+.5)/n)
        out+=germ(round(cx+rx*r*math.cos(a)),round(cy+ry*r*math.sin(a)),s,[TEAL,GOLD,PINK,SKY][k%4],f"d{min(8,d0+k*6//n)}")
    return out
def mouth(x,y,s=1,d="d1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><ellipse rx="120" ry="80" fill="#7a2e22"/>'
            f'<path d="M-120 0q120-120 240 0" fill="{BRICK}"/><path d="M-120 0q120 120 240 0" fill="{BRICK}" opacity=".9"/>'
            f'<ellipse cy="22" rx="70" ry="26" fill="{PINK}"/></g></g>')

# 1 hook: 80 juta bakteri
add("hook","Hook","Satu ciuman mesra selama sepuluh detik bisa memindahkan sekitar delapan puluh juta bakteri. Masih mau dicium?",
  kisspair(400,190,1.0,d="d1",heartd="d2")
  +swarm(400,150,18,170,110,d0=2)
  +T(400,60,0,"80.000.000",54,GOLD,cls="zoomIn d3")
  +T(400,365,0,"dalam 10 detik",28,CREAM,N,cls="fadeIn d4")
  +lontar(660,372,.65,"sign","peek","d5",sign="ew",flip=True),tr="zoom")

# 2 700 jenis bakteri di mulut
add("mulut","700 jenis","Mulut kita dihuni lebih dari tujuh ratus jenis bakteri. Saat berciuman, sebagian ikut pindah ke pasangan.",
  mouth(300,190,1.1,"d1")
  +swarm(300,195,14,90,40,d0=2,s=.7)
  +T(590,150,0,"700+",64,GOLD,cls="zoomIn d3")
  +T(590,195,0,"jenis bakteri",24,CREAM,N,cls="fadeIn d3")
  +germ(560,280,1.2,PINK,"d4")+germ(640,300,1.0,SKY,"d5")
  +arrowh(430,250,520,290,GOLD,"d5"),tr="iris")

# 3 studi Belanda 2014
add("studi","Studi Belanda","Angka itu perkiraan studi di Belanda tahun dua ribu empat belas, terhadap dua puluh satu pasangan.",
  "".join(f'<g transform="translate({150+(k%7)*83} {95+(k//7)*80})"><g class="pop d{1+k//4}"><circle r="15" fill="{TEAL}"/><circle cx="20" r="15" fill="{GOLD}"/></g></g>' for k in range(21))
  +T(400,330,0,"21 pasangan",40,CREAM,cls="zoomIn d6")
  +card(505,10,"Microbiome 2, 41","Kort dkk., 2014",rot=2,d="d2")
  +T(330,40,0,"(perkiraan)",20,MUTED,M,cls="fadeIn d3"),year="2014",tr="rise")

# 4 eksperimen probiotik: naik 3x
add("probiotik","Probiotik","Satu orang di tiap pasangan minum probiotik. Setelah berciuman, bakteri itu di air liur pasangannya naik tiga kali lipat.",
  f'<g transform="translate(170 200)"><g class="pop d1"><path d="M-36-70h72l-10 150h-52z" fill="{CREAM}" opacity=".9"/><path d="M-32-20h64l-7 100h-50z" fill="{SKY}"/>'
  f'<path d="M10-70l20-50" stroke="{BRICK}" stroke-width="7" stroke-linecap="round"/></g></g>'
  +T(170,345,0,"probiotik",22,CREAM,N,cls="fadeIn d1")
  +arrowh(240,200,320,200,GOLD,"d2")
  +f'<rect x="400" y="{310-60}" width="90" height="60" rx="6" fill="{MUTED}" class="growUp d3"/>'
  +T(445,340,0,"sebelum",18,CREAM,N,cls="fadeIn d3")
  +f'<rect x="540" y="{310-180}" width="90" height="180" rx="6" fill="{GOLD}" class="growUp d4"/>'
  +T(585,340,0,"sesudah",18,CREAM,N,cls="fadeIn d4")
  +T(585,110,0,"×3",48,BRICK,cls="stampIn d5")
  +f'<rect x="380" y="310" width="270" height="5" fill="{CREAM}"/>',tr="pan")

# 5 9 kali sehari
add("sembilan","9x sehari","Pasangan yang berciuman setidaknya sembilan kali sehari punya bakteri air liur yang lebih mirip satu sama lain.",
  "".join(lips(150+(k%5)*62,70+(k//5)*60,.42,f"d{1+k//2}") for k in range(9))
  +T(275,220,0,"≥ 9 ciuman/hari",30,GOLD,cls="zoomIn d5")
  +f'<g class="pop d5"><circle cx="545" cy="160" r="70" fill="{TEAL}" opacity=".55"/><circle cx="615" cy="160" r="70" fill="{GOLD}" opacity=".55"/></g>'
  +germ(580,150,1.0,PINK,"d6")+germ(575,185,.8,SKY,"d6")
  +T(580,270,0,"air liur makin mirip",22,CREAM,N,cls="fadeIn d6")
  +lontar(150,372,.6,"lup","peek","d6"),tr="travel")

# 6 pria 10, wanita 5
add("hitung","Salah hitung","Lucunya, pria mengaku berciuman sekitar sepuluh kali sehari. Wanita? Cuma lima. Ada yang salah hitung?",
  person(230,140,TEAL,1.0,"bob")
  +bubble(230,55,140,"10×",28,"d1",fill=CREAM)
  +person(570,140,GOLD,1.0,"bob",skirt=True)
  +bubble(570,55,140,"5×",28,"d2",fill=CREAM,tail="r")
  +T(400,175,0,"?",80,BRICK,cls="stampIn d3")
  +T(400,340,0,"rata-rata pengakuan per hari",22,MUTED,M,cls="fadeIn d3")
  +lontar(400,300,.6,"sign","peek","d4",sign="?"),tr="zoom")

# 7 CTA
add("CTA","CTA","Lalu kenapa manusia rela bertukar jutaan bakteri? Jawabannya di video Kenapa Manusia Berciuman. Kirim ke pasanganmu!",
  T(400,52,0,"VERSI LENGKAP",24,GOLD,M,cls="zoomIn")
  +f'<rect x="190" y="74" width="420" height="160" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  +T(400,130,0,"Kenapa Manusia",30,CREAM,cls="fadeIn d1")+T(400,170,0,"Berciuman?",30,CREAM,cls="fadeIn d1")
  +lips(400,205,.5,"d2")
  +f'<g transform="translate(400 300)"><g class="pop d3"><rect x="-150" y="-28" width="300" height="48" rx="24" fill="{TEAL}"/><text y="4" text-anchor="middle" {N} font-size="21" fill="{CREAM}">kirim ke pasanganmu 💌</text></g></g>'
  +germ(150,290,1.1,PINK,"d4")+germ(650,120,1.0,SKY,"d4")
  +lontar(660,372,.75,"point","slideR","d4",flip=True),tr="iris")

open('scenes-short.html','w').write("\n".join(S))
tot=0
for m in re.findall(r'data-text="([^"]*)"',"\n".join(S)):
    t=html.unescape(m); tot+=len(t); print(len(t), t)
print("total",tot)
