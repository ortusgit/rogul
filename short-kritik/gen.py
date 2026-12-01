import sys, re, html; sys.path.insert(0,'../kit')
from kit import *
S=[]
def add(*a,**k): S.append(scene(len(S)+1,*a,**k))
def bubble(x,y,w,txt,size=20,d="d1",fill=CREAM,col=DARK,tail="l"):
    tl = f'M{-w/2+30} 24l-18 24 34-24z' if tail=="l" else f'M{w/2-30} 24l18 24-34-24z'
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><rect x="{-w/2}" y="-30" width="{w}" height="56" rx="18" fill="{fill}"/>'
            f'<path d="{tl}" fill="{fill}"/><text y="7" text-anchor="middle" {N} font-size="{size}" fill="{col}">{txt}</text></g></g>')
def plate(x,y,s=1,d="d1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="dropIn {d}">'
            + "".join(f'<ellipse cy="{-k*10}" rx="46" ry="11" fill="{CREAM}" stroke="{MUTED}" stroke-width="3"/>' for k in range(5))
            + '</g></g>')
def target(x,y,lbl,col,d="d1"):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><circle r="46" fill="none" stroke="{col}" stroke-width="6"/>'
            f'<circle r="26" fill="none" stroke="{col}" stroke-width="6"/><circle r="8" fill="{col}"/></g>'
            f'<text y="78" text-anchor="middle" {N} font-size="20" fill="{col}" class="fadeIn {d}">{lbl}</text></g>')

# 1 hook
add("hook","Hook","Kamu selalu lupa! Kamu nggak pernah peduli! Terasa wajar saat kesal, padahal kalimat begini merusak pertengkaran.",
  bubble(300,64,260,"“Kamu SELALU lupa!”",20,"d1",fill=BRICK,col=CREAM)
  +bubble(490,140,300,"“Kamu NGGAK PERNAH peduli!”",18,"d2",fill=BRICK,col=CREAM,tail="r")
  +person(310,190,GOLD,.62,"shake",skirt=True)+person(490,190,TEAL,.62,"bob")
  +f'<g transform="translate(400 350) rotate(-2)"><g class="stampIn d4"><rect x="-130" y="-28" width="260" height="52" rx="10" fill="none" stroke="{GOLD}" stroke-width="5"/><text y="10" text-anchor="middle" {F} font-size="28" fill="{GOLD}">kenal kalimat ini?</text></g></g>'
  +lontar(630,372,.7,"sign","peek","d3",flip=True,sign="!"),tr="zoom")
# 2 keluhan vs kritik
add("beda","Keluhan vs kritik","Psikolog John Gottman membedakan keluhan dan kritik. Keluhan menyoroti perbuatan. Kritik menyerang orangnya.",
  T(400,50,0,"KELUHAN  vs  KRITIK",30,CREAM,cls="zoomIn")
  +f'<line x1="400" y1="80" x2="400" y2="300" stroke="{MUTED}" stroke-width="3" stroke-dasharray="8 8"/>'
  +target(230,170,"→ perbuatan",TEAL,"d1")+target(570,170,"→ orangnya",BRICK,"d2")
  +card(295,300,"The Four Horsemen: Criticism","The Gottman Institute",rot=-2,d="d3"),tr="pan")
# 3 contoh piring
add("contoh","Contoh","Keluhan: piringnya masih numpuk, tolong dicuci, ya. Kritik: kamu memang nggak pernah bisa dipegang omongannya.",
  plate(560,170,1,"d1")
  +bubble(310,70,280,"“Piring numpuk, tolong ya.”",17,"d2",fill=TEAL,col=CREAM)
  +T(310,120,0,"✓ keluhan",22,TEAL,N,cls="fadeIn d2")
  +bubble(490,270,280,"“Kamu nggak bisa dipegang!”",17,"d4",fill=BRICK,col=CREAM,tail="r")
  +T(490,330,0,"✗ kritik",22,BRICK,N,cls="fadeIn d4")
  +lontar(175,372,.7,"lup","slideR","d3"),tr="rise")
# 4 kata selalu / nggak pernah -> cap permanen -> membela diri
add("cap","Cap permanen","Kata selalu dan nggak pernah mengubah satu kejadian jadi cap permanen. Pasangan langsung membela diri.",
  T(260,60,0,"SELALU",34,GOLD,cls="zoomIn")+T(540,60,0,"NGGAK PERNAH",30,GOLD,cls="zoomIn d1")
  +f'<g transform="translate(270 200) rotate(-8)"><g class="stampIn d2"><rect x="-120" y="-40" width="240" height="76" rx="10" fill="none" stroke="{BRICK}" stroke-width="7"/><text y="14" text-anchor="middle" {F} font-size="34" fill="{BRICK}">CAP SEUMUR</text></g></g>'
  +person(580,200,TEAL,.8,"shake")
  +f'<g transform="translate(580 200)"><g class="pop d4"><path d="M-62-70l44 16v36q0 44-44 64q-44-20-44-64v-36z" fill="{SKY}" opacity=".9" stroke="{CREAM}" stroke-width="3"/></g></g>'
  +T(580,340,0,"membela diri",24,SKY,N,cls="fadeIn d4"),tr="zoom")
# 5 tiga menit 96% + mulai dengan lembut
add("tigamenit","3 menit","Menurut Gottman, tiga menit pertama menentukan arah pertengkaran, sembilan puluh enam persen dari waktu itu. Jadi, mulai dengan perasaan, bukan tuduhan.",
  f'<g transform="translate(240 150)"><circle r="92" fill="{BG2}" stroke="{GOLD}" stroke-width="6"/>'
  +f'<path d="M0 0V-70" stroke="{CREAM}" stroke-width="6" stroke-linecap="round"/><path d="M0 0L52 30" stroke="{BRICK}" stroke-width="5" stroke-linecap="round"/><path class="fadeIn d1" d="M0-80A80 80 0 0 1 69 40" fill="none" stroke="{BRICK}" stroke-width="10" opacity=".6"/><circle r="8" fill="{GOLD}"/></g>'
  +T(240,282,0,"3 menit pertama",24,CREAM,N,cls="fadeIn d1")
  +T(530,140,0,"96%",80,GOLD,cls="zoomIn d2")
  +T(530,190,0,"menentukan arahnya",22,CREAM,N,cls="fadeIn d3")
  +f'<g transform="translate(510 270)"><g class="pop d4"><rect x="-140" y="-30" width="280" height="56" rx="28" fill="{TEAL}"/><text y="8" text-anchor="middle" {N} font-size="18" fill="{CREAM}">“Aku capek, tolong bantu ya”</text></g></g>'
  +T(510,340,0,"perasaan, bukan tuduhan",20,TEAL,N,cls="fadeIn d5"),tr="iris")
# 6 CTA
add("CTA","CTA","Kritik adalah tanda bahaya pertama dari empat. Versi lengkapnya ada di video Konflik Rumah Tangga Itu Normal. Kritik apa yang paling sering kamu dengar?",
  T(400,52,0,"VERSI LENGKAP",24,GOLD,M,cls="zoomIn")
  +f'<rect x="200" y="74" width="400" height="190" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  +T(400,120,0,"Konflik Rumah Tangga",26,CREAM,cls="fadeIn d1")+T(400,152,0,"itu Normal…",22,CREAM,cls="fadeIn d1")
  +"".join(f'<g transform="translate({280+k*80} 210)"><g class="pop d{k+2}"><rect x="-28" y="-30" width="56" height="60" rx="8" fill="{c}" {"stroke=\"#f4ecd8\" stroke-width=\"4\"" if k==0 else ""}/><text y="12" text-anchor="middle" {F} font-size="30" fill="{CREAM}">{k+1}</text></g></g>' for k,c in enumerate([BRICK,MUTED,MUTED,MUTED]))
  +f'<g transform="translate(400 320)"><g class="pop d6"><rect x="-170" y="-26" width="340" height="44" rx="22" fill="{GOLD}"/><text y="4" text-anchor="middle" {N} font-size="19" fill="{DARK}">kritik favoritmu? ↓ komentar</text></g></g>'
  +lontar(635,372,.85,"point","slideR","d2",flip=True),tr="iris")

open('scenes-short.html','w').write("\n".join(S))
tot=0
for m in re.findall(r'data-text="([^"]*)"',"\n".join(S)):
    t=html.unescape(m); tot+=len(t); print(len(t), t)
print("total",tot)
