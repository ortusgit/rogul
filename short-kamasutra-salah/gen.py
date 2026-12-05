import sys, re, html; sys.path.insert(0,'../video07-kamasutra')
from kama_kit import *
S=[]
def add(*a,**k): S.append(scene(len(S)+1,*a,**k))

# 1 hook
add("hook","Hook","Dengar kata Kamasutra, kamu pasti membayangkan buku posisi seks. Padahal, itu salah paham terbesar soal buku ini.",
  manuscript(400,180,1.15,"d1")
  +T(400,70,0,"KAMASUTRA",52,GOLD,cls="zoomIn d1")
  +stamp(400,300,380,"BUKU POSISI?",BRICK,40,"d3",rot=-5)
  +lontar(660,372,.65,"sign","peek","d4",sign="✗",flip=True),tr="zoom")

# 2 asal
add("asal","Abad ke-3","Kamasutra ditulis dalam bahasa Sanskerta, kemungkinan sekitar abad ketiga Masehi, oleh seorang bernama Vatsyayana.",
  manuscript(400,130,.9,"d1",open_=True)
  +T(400,250,0,"± abad ke-3 M",40,GOLD,cls="zoomIn d2")
  +T(400,300,0,"bahasa Sanskerta · India utara",22,CREAM,N,cls="fadeIn d3")
  +T(400,345,0,"penulis: Vatsyayana",24,SKY,N,cls="fadeIn d4"),year="± 1.750 tahun lalu",tr="rise")

# 3 tujuh bagian
add("tujuh","1 dari 7","Isinya tujuh bagian. Hanya satu yang khusus membahas hubungan seks. Sisanya soal pacaran, pernikahan, sampai seni hidup.",
  sevenbook(400,300,hi=(2,),d0=1,w=70,h=190)
  +T(400,60,0,"7 bagian",40,CREAM,cls="fadeIn d1")
  +pill(320,350,200,"cuma 1!",BRICK,CREAM,26,"d5"),tr="pan")

# 4 64 keterampilan
add("seni","64 seni","Bagian pertamanya malah memuat enam puluh empat keterampilan: menyanyi, memasak, membuat parfum, bahkan mengajari burung beo bicara.",
  T(400,62,0,"64",70,GOLD,cls="zoomIn")+T(400,98,0,"keterampilan",24,CREAM,N,cls="fadeIn d1")
  +icon_circle(190,170,"d2",T(0,14,0,"♪",54,GOLD),"menyanyi",52)
  +icon_circle(400,170,"d3",T(0,14,0,"🍲",46,GOLD),"memasak",52)
  +icon_circle(610,170,"d4",T(0,14,0,"🌸",46,GOLD),"parfum",52)
  +parrot(400,325,.7,"d5")+bubble(510,300,120,"halo!",20,"d6",fill=CREAM),tr="iris")

# 5 tiga malam
add("tigamalam","3 malam","Untuk pengantin baru, nasihatnya: tiga malam pertama jangan berhubungan dulu. Bangun kepercayaan pelan-pelan.",
  moon(180,80,.8,"d1")+moon(400,70,.8,"d2")+moon(620,80,.8,"d3")
  +person(330,175,TEAL,1,"bob",cls="slideL d2")+person(470,175,GOLD,1,"bob",skirt=True,cls="slideR d2")
  +heart(400,125,.6,BRICK,"pop d4")
  +pill(400,355,320,"3 malam: kenalan dulu",GOLD,DARK,22,"d5"),bg="#22182a",tr="travel")

# 6 CTA
add("CTA","CTA","Lalu kenapa dunia salah paham? Jawabannya di video Kamasutra yang sebenarnya, tayang jam lima sore ini. Simpan dulu!",
  T(400,52,0,"VERSI LENGKAP · 17.00 WIB",22,GOLD,M,cls="zoomIn")
  +f'<rect x="170" y="74" width="460" height="160" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  +T(400,135,0,"Kamasutra yang",32,CREAM,cls="fadeIn d1")+T(400,178,0,"Sebenarnya",32,CREAM,cls="fadeIn d1")
  +lotus(400,226,.45,d="d2")
  +f'<g transform="translate(400 300)"><g class="pop d3"><rect x="-130" y="-28" width="260" height="48" rx="24" fill="{TEAL}"/><text y="4" text-anchor="middle" {N} font-size="21" fill="{CREAM}">simpan &amp; tonton 🔖</text></g></g>'
  +lontar(660,372,.75,"point","slideR","d4",flip=True),tr="iris")

open('scenes-short.html','w').write("\n".join(S))
tot=0
for m in re.findall(r'data-text="([^"]*)"',"\n".join(S)):
    t=html.unescape(m); tot+=len(t); print(len(t), t)
print("total",tot)
