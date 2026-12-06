import sys, re, html; sys.path.insert(0,'../video07-kamasutra')
from kama_kit import *
S=[]
def add(*a,**k): S.append(scene(len(S)+1,*a,**k))

def couple(x,y,s=1,d="d1",gap=70):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            +person(-gap/2,0,TEAL,1)+person(gap/2,0,LOTUS,1,skirt=True)+'</g></g>')

def mat(x,y,w=320,d="d1"):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><rect x="{-w/2}" y="-14" width="{w}" height="28" rx="6" fill="{LEAF}" stroke="{LEAF2}" stroke-width="3"/>'
            +"".join(f'<path d="M{-w/2+16+k*24} -12v24" stroke="{LEAF2}" stroke-width="2"/>' for k in range(int((w-20)/24)))+'</g></g>')

def sleeper(x,y,c,d="d1",flip=False):
    fx="scale(-1 1)" if flip else ""
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><g transform="{fx}"><circle cx="-60" cy="-8" r="22" fill="{CREAM}"/>'
            f'<path d="M-68-10h8M-52-10h8" stroke="{DARK}" stroke-width="3" stroke-linecap="round"/>'
            f'<rect x="-40" y="-26" width="100" height="36" rx="16" fill="{c}"/></g></g></g>')

def zzz(x,y,d="d3"):
    return f'<g class="fadeIn {d}"><g class="bob">'+T(x,y,0,"z",22,MUTED,M)+T(x+18,y-20,0,"z",28,MUTED,M)+T(x+40,y-46,0,"Z",34,MUTED,M)+'</g></g>'

def day(x,y,n,c=GOLD,d="d1",lab=None):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><rect x="-28" y="-30" width="56" height="60" rx="8" fill="{CREAM}"/>'
            f'<rect x="-28" y="-30" width="56" height="16" rx="6" fill="{c}"/>'
            f'<text y="22" text-anchor="middle" {F} font-size="26" fill="{DARK}">{n}</text></g></g>')

# 1 hook
add("hook","Hook","Kamasutra, buku yang dicap paling cabul, justru menyuruh pengantin baru menahan diri dari seks di tiga malam pertama.",
  f'<g transform="translate(200 175)"><g class="pop d1"><rect x="-70" y="-95" width="140" height="190" rx="8" fill="#6b2f2a" stroke="{GOLD}" stroke-width="4"/>'
  f'<rect x="-56" y="-80" width="112" height="160" rx="4" fill="none" stroke="{GOLD}" stroke-width="2"/>'
  f'<text y="-10" text-anchor="middle" {F} font-size="22" fill="{GOLD}">KAMA</text><text y="20" text-anchor="middle" {F} font-size="22" fill="{GOLD}">SUTRA</text></g></g>'
  +stamp(200,300,190,"“CABUL”?",BRICK,28,"d2",rot=-8)
  +moon(560,80,1.1,"d2")
  +bed(540,250,.8,"d2")
  +f'<g transform="translate(540 225)"><g class="pop d3"><circle r="70" fill="none" stroke="{BRICK}" stroke-width="10"/><path d="M-50-50L50 50" stroke="{BRICK}" stroke-width="10"/></g></g>'
  +T(540,340,0,"3 malam pertama",30,GOLD,cls="zoomIn d4")
  +lontar(680,372,.55,"sign","peek","d4",flip=True,sign="?!"),bg="#22182a",tr="zoom")

# 2 tidur di lantai
add("lantai","Tidur di lantai","Menurut Kamasutra, tiga hari pertama setelah menikah, suami dan istri tidur di lantai dan tidak bercinta.",
  T(400,74,0,"HARI 1–3",34,GOLD,cls="zoomIn")
  +"".join(day(300+k*100,140,k+1,BRICK,f"d{k+1}") for k in range(3))
  +mat(400,300,360,"d2")+sleeper(330,280,TEAL,"d3")+sleeper(470,280,LOTUS,"d3",flip=True)
  +zzz(560,230,"d4")
  +leafpage(400,350,330,"d4","“tidur di lantai, menahan diri”",16),year="Kamasutra, Buku III",bg="#22182a",tr="pan")

# 3 tujuh hari
add("tujuhhari","Tujuh hari","Tujuh hari berikutnya diisi mandi diiringi musik, berdandan, makan bersama, dan menjamu kerabat.",
  T(400,72,0,"HARI 4–10",32,GOLD,cls="zoomIn")
  +icon_circle(160,180,"d1",f'<path d="M-30 0h60q0 34-30 34t-30-34z" fill="{SKY}"/><circle cx="-10" cy="-14" r="6" fill="{SKY}" class="bob"/><circle cx="12" cy="-22" r="5" fill="{SKY}" class="bob"/>',"mandi",r=52)
  +icon_circle(310,180,"d2",f'<path d="M-6 20v-40l26-8v40" stroke="{GOLD}" stroke-width="6" fill="none"/><circle cx="-12" cy="20" r="9" fill="{GOLD}"/><circle cx="14" cy="12" r="9" fill="{GOLD}"/>',"musik",r=52)
  +icon_circle(460,180,"d3",f'<circle r="26" fill="none" stroke="{GOLD}" stroke-width="5"/><path d="M-20-10l40 20M-20 10l40-20" stroke="{CREAM}" stroke-width="3"/><circle r="7" fill="{BRICK}"/>',"berdandan",r=52)
  +icon_circle(610,180,"d4",f'<ellipse cy="10" rx="34" ry="12" fill="{CREAM}"/><path d="M-20 4q20-30 40 0z" fill="{SAFFRON}"/>',"makan",r=52)
  +"".join(f'<g transform="translate({x} 330)"><g class="pop d5">{person(0,0,c,.45,"bob")}</g></g>' for x,c in [(300,GOLD),(360,TEAL),(440,BRICK),(500,SAFFRON)])
  +T(400,368,0,"menjamu kerabat",18,CREAM,N,cls="fadeIn d5"),year="Kamasutra, Buku III",tr="rise")

# 4 malam kesepuluh
add("kesepuluh","Malam kesepuluh","Baru pada malam kesepuluh, suami mulai mendekat, di tempat yang sepi, dengan kata-kata lembut untuk membangun kepercayaan.",
  day(150,100,10,GOLD,"d1")+T(150,170,0,"malam ke-10",18,GOLD,N,cls="fadeIn d1")
  +moon(660,70,.9,"d1")
  +person(330,220,TEAL,1.1,"bob",cls="slideL d2")+person(520,220,LOTUS,1.1,"bob",skirt=True)
  +bubble(330,110,190,"kata lembut…",19,"d3")
  +heart(430,190,.8,LOTUS,"beat d4")
  +pill(430,345,330,"bangun kepercayaan",TEAL,CREAM,22,"d4")
  +lontar(125,372,.5,"lup","peek","d4"),year="Ilustrasi",bg="#22182a",tr="travel")

# 5 awal yang lembut
add("lembut","Awal yang lembut","Alasannya tertulis jelas: perempuan menginginkan awal yang lembut. Jika didekati dengan paksa, ia bisa jadi membenci hubungan itu.",
  leafpage(400,74,520,"d1","“tender nature, tender beginnings”",19)
  +f'<g transform="translate(230 220)"><g class="pop d2"><circle r="92" fill="{BG2}" stroke="{TEAL}" stroke-width="6"/>{heart(0,0,1.5,LOTUS,"beat")}</g></g>'
  +T(230,350,0,"lembut ✓",24,TEAL,N,cls="fadeIn d2")
  +f'<g transform="translate(570 220)"><g class="pop d3"><circle r="92" fill="{BG2}" stroke="{BRICK}" stroke-width="6"/>'
  f'<path d="M-30-30q0-20 30 0q30-20 30 0q0 30-30 50q-30-20-30-50z" fill="{MUTED}"/><path d="M0-22l-10 22 14 6-8 24" stroke="{BG1}" stroke-width="6" fill="none"/></g></g>'
  +T(570,350,0,"paksaan ✗",24,BRICK,N,cls="fadeIn d3")
  +stamp(570,150,150,"BENCI",BRICK,26,"d4",rot=8),year="Kamasutra, terj. Burton 1883",tr="iris")

# 6 pernikahan cinta
add("gandharva","Nikah karena cinta","Kamasutra juga menghormati pernikahan karena cinta, sebab buah pernikahan yang baik adalah cinta. Tentu, tak semua isinya cocok untuk zaman sekarang.",
  T(400,76,0,"Gandharva",34,GOLD,cls="zoomIn")+T(400,104,0,"pernikahan karena cinta",18,CREAM,N,cls="fadeIn d1")
  +f'<g transform="translate(250 220)"><g class="pop d1"><path d="M-70 60q0-110 70-110t70 110" fill="none" stroke="{LOTUS}" stroke-width="6"/></g></g>'
  +person(215,230,TEAL,.9,"bob",cls="pop d2")+person(285,230,LOTUS,.9,"bob",skirt=True,cls="pop d2")+heart(250,150,.9,LOTUS,"beat d3")
  +f'<g transform="translate(560 220)"><g class="pop d4"><rect x="-150" y="-70" width="300" height="140" rx="12" fill="{BG2}" stroke="{MUTED}" stroke-width="3"/>'
  f'<text y="-24" text-anchor="middle" {F} font-size="22" fill="{GOLD}">Catatan jujur</text>'
  f'<text y="10" text-anchor="middle" {N} font-size="17" fill="{CREAM}">ditulis ±1.700 tahun lalu;</text>'
  f'<text y="38" text-anchor="middle" {N} font-size="17" fill="{CREAM}">tak semua cocok kini</text></g></g>'
  +lotus(400,350,.4,d="d3"),year="Kamasutra, Buku III",tr="pan")

# 7 CTA
add("CTA","CTA","Masih banyak isi yang mengejutkan. Tonton versi lengkapnya: Kamasutra yang sebenarnya.",
  T(400,52,0,"VERSI LENGKAP",24,GOLD,M,cls="zoomIn")
  +f'<rect x="170" y="74" width="460" height="160" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  +T(400,135,0,"Kamasutra yang",32,CREAM,cls="fadeIn d1")+T(400,178,0,"Sebenarnya",32,CREAM,cls="fadeIn d1")
  +lotus(400,226,.45,d="d2")
  +f'<g transform="translate(400 300)"><g class="pop d3"><rect x="-130" y="-28" width="260" height="48" rx="24" fill="{TEAL}"/><text y="4" text-anchor="middle" {N} font-size="21" fill="{CREAM}">tonton sekarang ▶</text></g></g>'
  +lontar(650,372,.7,"point","slideR","d4",flip=True),tr="iris")

open('scenes-short.html','w').write("\n".join(S))
tot=0
for m in re.findall(r'data-text="([^"]*)"',"\n".join(S)):
    t=html.unescape(m); tot+=len(t); print(len(t), t)
print("total",tot)
