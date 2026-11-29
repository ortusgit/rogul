import sys, re, html; sys.path.insert(0,'../kit')
from kit import *
S=[]
def add(*a,**k): S.append(scene(len(S)+1,*a,**k))

def face(x,y,s=1,color=CREAM,mood="sneer",cls=""):
    """Wajah kartun besar. mood: sneer (mata memutar ke atas + senyum miring) | sad | smile"""
    if mood=="sneer":
        eyes=(f'<circle cx="-22" cy="-8" r="13" fill="#fff" stroke="{DARK}" stroke-width="3"/><circle cx="22" cy="-8" r="13" fill="#fff" stroke="{DARK}" stroke-width="3"/>'
              f'<g class="eyeroll"><circle cx="-22" cy="-15" r="6" fill="{DARK}"/><circle cx="22" cy="-15" r="6" fill="{DARK}"/></g>'
              f'<path d="M-36-26l26 4M36-26l-26 4" stroke="{DARK}" stroke-width="4" stroke-linecap="round"/>')
        mouth=f'<path d="M-18 28q14 2 30-10" stroke="{DARK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    elif mood=="sad":
        eyes=f'<g class="eyes"><circle cx="-16" cy="-6" r="5" fill="{DARK}"/><circle cx="16" cy="-6" r="5" fill="{DARK}"/></g>'
        mouth=f'<path d="M-14 26q14-12 28 0" stroke="{DARK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    else:
        eyes=f'<g class="eyes"><circle cx="-16" cy="-6" r="5" fill="{DARK}"/><circle cx="16" cy="-6" r="5" fill="{DARK}"/></g>'
        mouth=f'<path d="M-16 18q16 14 32 0" stroke="{DARK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s})"><g class="{cls}"><circle r="60" fill="{color}"/>{eyes}{mouth}</g></g>'

def xmark(x,y,lab,icon,d):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><circle r="54" fill="{BG2}" stroke="{MUTED}" stroke-width="4"/>{icon}</g></g>'
            + T(x,y+86,0,lab,20,CREAM,N,cls=f"fadeIn {d}")
            + f'<path class="strike {d}" d="M{x-40} {y+40}L{x+40} {y-40}" stroke="{BRICK}" stroke-width="9" stroke-linecap="round"/>')
BROKEN=f'<g transform="scale(1.3)"><path d="M0-8c-10-20-40-8-30 14l30 28 30-28c10-22-20-34-30-14z" fill="{BRICK}"/><path d="M0-8l-6 12 8 6-6 14" stroke="{BG2}" stroke-width="4" fill="none"/></g>'
RP=f'<text y="14" text-anchor="middle" {F} font-size="40" fill="{GOLD}">Rp</text>' 

# 1 hook
add("hook","Hook","Bukan selingkuh, bukan soal uang. Riset puluhan tahun John Gottman menemukan tanda bahaya terbesar pernikahan terlihat sepele.",
  T(400,58,0,"yang paling berbahaya?",30,CREAM,cls="zoomIn")
  +xmark(200,150,"selingkuh",BROKEN,"d1")+xmark(400,150,"uang",RP,"d2")
  +f'<g transform="translate(600 150)"><g class="stampIn d4"><circle r="58" fill="{BRICK}"/><text y="24" text-anchor="middle" {F} font-size="70" fill="{CREAM}">?</text></g></g>'
  +T(430,300,0,"…justru terlihat sepele",24,GOLD,M,cls="fadeIn d5")
  +lontar(150,372,.85,"none","peek","d3"),tr="zoom")
# 2 apa itu contempt
add("apa","Apa itu contempt","Namanya contempt, rasa merendahkan. Memutar bola mata, sindiran sinis, ejekan, seolah berkata: aku lebih baik darimu.",
  f'<rect width="800" height="380" fill="#3a2723"/>'
  +T(400,54,0,"CONTEMPT",44,BRICK,cls="zoomIn")+T(400,84,0,"rasa merendahkan",17,GOLD,M,cls="fadeIn d1")
  +face(250,215,1.15,CREAM,"sneer","pop d1")
  +f'<g transform="translate(520 175)"><g class="pop d3"><path d="M-110-46h220a14 14 0 0 1 14 14v62a14 14 0 0 1-14 14h-160l-40 30 8-30h-28a14 14 0 0 1-14-14v-62a14 14 0 0 1 14-14z" fill="{CREAM}"/>'
  +f'<text y="-6" text-anchor="middle" {N} font-size="22" fill="{DARK}">"aku lebih baik</text><text y="22" text-anchor="middle" {N} font-size="22" fill="{DARK}">darimu."</text></g></g>'
  +T(400,335,0,"memutar mata · sinis · ejekan",20,CREAM,M,cls="fadeIn d2"),tr="travel")
# 3 empat penunggang kuda
H=[("kritik",TEAL),("defensif",SKY),("contempt",BRICK),("menghindar",MUTED)]
cards=""
for k,(lab,c) in enumerate(H):
    x=166+k*156; big=(lab=="contempt")
    w,h=(146,150) if big else (122,116)
    cards+=(f'<g transform="translate({x} 175)"><g class="pop d{k+1}"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="14" fill="{c if big else BG2}" stroke="{c}" stroke-width="5"/>'
            f'<text y="-8" text-anchor="middle" {F} font-size="{40 if big else 32}" fill="{CREAM}">{k+1}</text>'
            f'<text y="30" text-anchor="middle" {N} font-size="{19 if big else 15}" fill="{CREAM}">{lab}</text></g></g>')
add("riset","Empat pola","Dari empat pola beracun yang Gottman amati pada pasangan yang bertengkar, contempt disebutnya peramal perceraian nomor satu.",
  T(400,56,0,"4 pola beracun",32,CREAM,cls="zoomIn")+cards
  +f'<g transform="translate(520 300) rotate(-5)"><g class="stampIn d5"><rect x="-120" y="-26" width="240" height="48" rx="8" fill="none" stroke="{GOLD}" stroke-width="5"/><text y="9" text-anchor="middle" {F} font-size="22" fill="{GOLD}">peramal cerai #1</text></g></g>'
  +card(110,290,"What Predicts Divorce?","Gottman · 1994",rot=-3,d="d4"),tr="pan")
# 4 sakit
virus="".join(f'<g transform="translate({x} {y})"><g class="pop d{d} floatY"><circle r="13" fill="#8fae5d"/>'
              +"".join(f'<circle cx="{17*__import__("math").cos(a*0.785):.1f}" cy="{17*__import__("math").sin(a*0.785):.1f}" r="4" fill="#8fae5d"/>' for a in range(8))
              +'</g></g>' for x,y,d in [(560,90,3),(650,140,4),(600,220,5)])
add("sakit","Sampai sakit","Bahkan, makin sering suami memasang wajah menghina saat bertengkar, makin sering istrinya sakit infeksi dalam empat tahun berikutnya.",
  f'<rect width="800" height="380" fill="#22182a"/>'
  +face(210,170,.95,CREAM,"sneer","zoomIn")
  +f'<rect x="160" y="235" width="100" height="100" rx="30" fill="{TEAL}"/>'
  +face(470,170,.85,CREAM,"sad","pop d2")
  +f'<path d="M412 240h116l14 100h-144z" fill="{GOLD}"/>'
  +f'<g transform="translate(520 205) rotate(30)"><g class="pop d3"><rect x="-5" y="-40" width="10" height="44" rx="5" fill="#fff"/><circle cy="8" r="9" fill="{BRICK}"/></g></g>'
  +virus
  +f'<g transform="translate(610 305)"><g class="stampIn d4"><rect x="-70" y="-30" width="140" height="56" rx="10" fill="{BRICK}"/><text y="10" text-anchor="middle" {N} font-size="26" fill="{CREAM}">4 tahun</text></g></g>'
    +lontar(330,372,.8,"lup","peek","d4"),tr="rise")
# 5 penawar
add("penawar","Penawar","Penawarnya: budaya menghargai. Tangkap saat pasangan berbuat baik, lalu ucapkan terima kasih.",
  f'<rect width="800" height="380" fill="#2a3b2e"/>'
  +T(400,56,0,"penawarnya: menghargai",30,CREAM,cls="zoomIn")
  +person(260,170,TEAL,.85,"sway")+person(540,170,GOLD,.85,"sway",skirt=True)
  +heart(400,180,1.4,BRICK,"beat")
  +f'<g transform="translate(330 120)"><g class="pop d2"><rect x="-80" y="-26" width="160" height="44" rx="14" fill="{CREAM}"/><text y="4" text-anchor="middle" {N} font-size="20" fill="{DARK}">terima kasih!</text></g></g>'
  +lontar(650,372,.95,"point","slideR","d3",flip=True),tr="zoom")
# 6 CTA (teaser video #5)
add("CTA","CTA","Besok, Kamasastra bahas empat penunggang kuda perusak pernikahan. Ikuti biar tak ketinggalan.",
  T(400,60,0,"BESOK · 17.00 WIB",26,GOLD,M,cls="zoomIn")
  +T(400,120,0,"4 penunggang kuda",40,CREAM,cls="fadeIn d1")
  +T(400,158,0,"perusak pernikahan",24,BRICK,N,cls="fadeIn d2")
  +f'<g class="press"><rect x="290" y="210" width="220" height="60" rx="30" fill="{BRICK}"/><text x="400" y="249" text-anchor="middle" {N} font-size="26" fill="{CREAM}">SUBSCRIBE</text></g>'
  +f'<g transform="translate(560 225)"><g class="wiggle"><path d="M-16 8a16 16 0 0 1 32 0v12l6 8h-44l6-8z" fill="{GOLD}"/><circle cy="32" r="5" fill="{GOLD}"/></g></g>'
  +lontar(180,372,1.0,"wave","slideL","d1"),tr="iris")
open('scenes-short.html','w').write("\n".join(S))
tot=0
for m in re.findall(r'data-text="([^"]*)"',"\n".join(S)):
    t=html.unescape(m); tot+=len(t); print(len(t), t)
print("total",tot)
