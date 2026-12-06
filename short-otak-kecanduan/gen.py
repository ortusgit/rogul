import sys, re, html; sys.path.insert(0,'../video07-kamasutra')
from kama_kit import *
S=[]
def add(*a,**k): S.append(scene(len(S)+1,*a,**k))
PINK, VIOLET = "#e07a8a", "#8a6bbf"

def brain(x,y,s=1,d="d1",glow=(),c="#e9a6b0"):
    """Otak kartun tampak samping; glow: daftar titik (dx,dy,warna) yang berdenyut."""
    folds = ('<path d="M-70-10q20-30 50-10M-40 30q30-20 60 0M10-40q20 20 50 0M-90 20q10 20 30 10M30 40q20-10 40 10" '
             'stroke="#c07a86" stroke-width="5" fill="none" stroke-linecap="round"/>')
    g = "".join(f'<circle cx="{dx}" cy="{dy}" r="16" fill="{gc}" class="glow"/><circle cx="{dx}" cy="{dy}" r="30" fill="{gc}" opacity=".3" class="beat"/>' for dx,dy,gc in glow)
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<path d="M-110 10q-10-80 70-95q60-15 110 20q50 30 30 80q-10 35-60 40q-30 4-50-6q-20 20-50 10q-50-10-50-49z" fill="{c}" stroke="#c07a86" stroke-width="5"/>'
            f'<path d="M10 60q10 30 0 50" stroke="#c07a86" stroke-width="14" fill="none" stroke-linecap="round"/>{folds}{g}</g></g>')

def mri(x,y,s=1,d="d1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<rect x="-120" y="-110" width="240" height="200" rx="40" fill="#cfd8dc" stroke="{MUTED}" stroke-width="4"/>'
            f'<circle cy="-15" r="62" fill="{BG1}" stroke="#90a4ae" stroke-width="8"/>'
            f'<rect x="-170" y="10" width="340" height="22" rx="8" fill="{CREAM}"/>'
            f'<circle cx="-10" cy="-2" r="14" fill="{CREAM}"/><rect x="-150" y="0" width="120" height="14" rx="7" fill="{TEAL}"/>'
            f'<circle cx="95" cy="-85" r="6" fill="{TEAL}" class="glow"/></g></g>')

def phone(x,y,s=1,d="d1",rot=10,txt="♥ 1 pesan"):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><g class="pop {d}"><rect x="-40" y="-70" width="80" height="140" rx="12" fill="{DARK}" stroke="{SKY}" stroke-width="4"/>'
            f'<rect x="-32" y="-56" width="64" height="104" fill="{SKY}" class="glow"/>'
            f'<rect x="-28" y="-40" width="56" height="22" rx="6" fill="{CREAM}"/><text y="-24" text-anchor="middle" {N} font-size="10" fill="{DARK}">{txt}</text></g></g>')

def photo(x,y,s=1,d="d1",rot=-6):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><g class="pop {d}"><rect x="-50" y="-60" width="100" height="120" rx="4" fill="{CREAM}"/>'
            f'<rect x="-40" y="-50" width="80" height="80" fill="{SKY}"/>'+person(0,-12,PINK,.55,"",skirt=True)+
            f'<text y="50" text-anchor="middle" {N} font-size="12" fill="{DARK}">dia ♥</text></g></g>')

def molecule(x,y,lab,c,d="d1"):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><g class="bob">'
            f'<path d="M-30 0L0-20L30 0L0 22z" stroke="{c}" stroke-width="5" fill="none"/>'
            + "".join(f'<circle cx="{a}" cy="{b}" r="9" fill="{c}"/>' for a,b in [(-30,0),(0,-20),(30,0),(0,22)])
            + f'</g><text y="58" text-anchor="middle" {N} font-size="17" fill="{CREAM}">{lab}</text></g></g>')

# 1 hook
add("hook","Hook","Saat kamu jatuh cinta, otakmu menyala di area yang sama dengan otak orang yang kecanduan. Ini bukan kiasan. Ini hasil pemindaian otak.",
  brain(270,190,1.25,"d1",glow=((-20,10,GOLD),(30,-20,GOLD)))
  +heart(400,90,1.1,BRICK,"beat d2")
  +T(560,120,0,"jatuh cinta",30,PINK,cls="fadeIn d2")
  +T(560,170,0,"=",36,CREAM,cls="fadeIn d3")
  +T(560,222,0,"kecanduan?",34,GOLD,cls="zoomIn d3")
  +stamp(560,300,240,"HASIL SCAN OTAK",BRICK,21,"d4",rot=-4)
  +lontar(140,372,.55,"sign","peek","d4",sign="?!"),bg="#2a1d2e",tr="zoom")

# 2 Fisher 2005
add("fisher","Fisher 2005","Tahun dua ribu lima, Helen Fisher dan timnya memindai otak tujuh belas orang yang sedang mabuk kepayang, sambil menatap foto orang yang mereka cintai.",
  T(560,100,0,"2005",44,GOLD,cls="zoomIn")
  +mri(300,230,.95,"d1")
  +photo(560,215,.9,"d2")
  +f'<g transform="translate(570 320)"><g class="pop d3"><rect x="-110" y="-26" width="220" height="44" rx="22" fill="{TEAL}"/><text y="4" text-anchor="middle" {N} font-size="19" fill="{CREAM}">17 orang mabuk cinta</text></g></g>'
  +card(90,318,"J. of Neurophysiology","Aron, Fisher dkk., 2005",rot=-3,d="d4"),
  year="fMRI · 1–17 bulan jatuh cinta",tr="pan")

# 3 VTA & kaudatus
add("vta","VTA","Yang menyala: VTA dan nukleus kaudatus, bagian sistem hadiah otak yang kaya dopamin. Sistem yang sama yang bekerja saat kita mendambakan sesuatu.",
  brain(300,200,1.4,"d1",glow=((10,40,GOLD),(-30,-10,PINK)))
  +f'<g class="fadeIn d2"><path d="M320 255L470 290" stroke="{GOLD}" stroke-width="3"/><path d="M260 185L470 150" stroke="{PINK}" stroke-width="3"/></g>'
  +pill(570,150,220,"nukleus kaudatus",PINK,DARK,19,"d2")
  +pill(570,290,120,"VTA",GOLD,DARK,24,"d2")
  +"".join(f'<g transform="translate({x} {y})"><g class="pop d{dd}"><circle r="8" fill="{GOLD}" class="bob"/></g></g>' for x,y,dd in [(470,215,3),(520,230,3),(610,215,4),(660,235,4)])
  +T(570,225,0,"dopamin",18,GOLD,N,cls="fadeIn d3")
  +T(400,355,0,"sistem hadiah (reward)",22,CREAM,N,cls="fadeIn d4"),year="Ilustrasi, posisi disederhanakan",bg="#2a1d2e",tr="zoom")

# 4 diputus 2010
add("ditolak","Ditolak 2010","Lima tahun kemudian, mereka memindai lima belas orang yang baru diputus tapi masih cinta. Yang aktif adalah area yang juga berperan pada kecanduan kokain.",
  T(400,74,0,"2010",44,GOLD,cls="zoomIn")
  +f'<g transform="translate(210 210)"><g class="pop d1"><path d="M0-8c-10-20-40-8-30 14l30 28 30-28c10-22-20-34-30-14z" transform="scale(2.6)" fill="{MUTED}"/>'
  f'<path d="M-4-30l-14 30 20 8-12 32" stroke="{BG1}" stroke-width="8" fill="none"/></g></g>'
  +T(210,330,0,"15 orang baru diputus",19,CREAM,N,cls="fadeIn d2")
  +brain(540,200,1.0,"d2",glow=((-40,20,BRICK),(40,-10,BRICK),(0,40,GOLD)))
  +f'<g transform="translate(540 330)"><g class="pop d4"><rect x="-150" y="-26" width="300" height="46" rx="10" fill="{BG2}" stroke="{BRICK}" stroke-width="3"/><text y="5" text-anchor="middle" {N} font-size="17" fill="{CREAM}">area mengidam &amp; kecanduan</text></g></g>'
  +card(560,96,"J. of Neurophysiology","Fisher dkk., 2010",rot=3,d="d3"),bg="#2a1d2e",tr="travel")

# 5 catatan jujur + ponsel
add("catatan","Catatan jujur","Catatan jujur: sampelnya kecil, dan cinta bukan narkoba. Tapi ini menjelaskan kenapa kamu terus mengecek ponsel, menunggu kabar darinya.",
  f'<g transform="translate(270 170)"><g class="pop d1"><rect x="-170" y="-90" width="340" height="180" rx="14" fill="{BG2}" stroke="{MUTED}" stroke-width="3"/>'
  f'<text y="-46" text-anchor="middle" {F} font-size="26" fill="{GOLD}">Catatan jujur</text>'
  f'<text y="-4" text-anchor="middle" {N} font-size="19" fill="{CREAM}">• sampel kecil (17 &amp; 15 orang)</text>'
  f'<text y="34" text-anchor="middle" {N} font-size="19" fill="{CREAM}">• cinta ≠ narkoba</text></g></g>'
  +phone(580,190,1.2,"d3",rot=8)
  +person(560,310,TEAL,.7,"shake",cls="pop d3")
  +T(270,320,0,"…cek lagi. cek lagi.",22,MUTED,M,cls="fadeIn d4")
  +lontar(130,372,.5,"lup","peek","d2"),year="Fisher dkk., 2016: “kecanduan alami”",tr="rise")

# 6 CTA teaser video #8
add("CTA","CTA","Lalu zat kimia apa saja yang bermain? Dopamin, oksitosin, serotonin. Kita bongkar besok, jam lima sore, di Kamasastra.",
  T(400,62,0,"BESOK 17.00 WIB",26,GOLD,M,cls="zoomIn")
  +f'<rect x="150" y="86" width="500" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  +T(400,140,0,"Kimia Jatuh Cinta",34,CREAM,cls="fadeIn d1")
  +molecule(250,225,"dopamin",GOLD,"d2")+molecule(400,225,"oksitosin",PINK,"d3")+molecule(550,225,"serotonin",TEAL,"d4")
  +f'<g transform="translate(400 335)"><g class="pop d5"><rect x="-130" y="-26" width="260" height="46" rx="23" fill="{BRICK}"/><text y="5" text-anchor="middle" {N} font-size="20" fill="{CREAM}">🔔 nyalakan lonceng</text></g></g>'
  +lontar(665,372,.65,"point","slideR","d4",flip=True),tr="iris")

open('scenes-short.html','w').write("\n".join(S))
tot=0
for m in re.findall(r'data-text="([^"]*)"',"\n".join(S)):
    t=html.unescape(m); tot+=len(t); print(len(t), t)
print("total",tot)
