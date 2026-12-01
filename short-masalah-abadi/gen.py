import sys, re, html, math; sys.path.insert(0,'../kit')
from kit import *
S=[]
def add(*a,**k): S.append(scene(len(S)+1,*a,**k))
def bubble(x,y,w,txt,size=20,d="d1",fill=CREAM,col=DARK,tail="l"):
    tl = f'M{-w/2+30} 24l-18 24 34-24z' if tail=="l" else f'M{w/2-30} 24l18 24-34-24z'
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><rect x="{-w/2}" y="-30" width="{w}" height="56" rx="18" fill="{fill}"/>'
            f'<path d="{tl}" fill="{fill}"/><text y="7" text-anchor="middle" {N} font-size="{size}" fill="{col}">{txt}</text></g></g>')
def bolt(x,y,d="d1"):
    return f'<g transform="translate({x} {y})"><g class="blink {d}"><path d="M0-26l-12 26h10l-5 24 18-30h-10l6-20z" fill="{GOLD}"/></g></g>'
def sneer(x,y,s=1,cls=""):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="{cls}"><circle r="60" fill="{CREAM}"/>'
            f'<circle cx="-22" cy="-8" r="13" fill="#fff" stroke="{DARK}" stroke-width="3"/><circle cx="22" cy="-8" r="13" fill="#fff" stroke="{DARK}" stroke-width="3"/>'
            f'<g class="eyeroll"><circle cx="-22" cy="-15" r="6" fill="{DARK}"/><circle cx="22" cy="-15" r="6" fill="{DARK}"/></g>'
            f'<path d="M-36-26l26 4M36-26l-26 4" stroke="{DARK}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M-18 28q14 2 30-10" stroke="{DARK}" stroke-width="5" fill="none" stroke-linecap="round"/></g></g>')

# 1 hook: ribut hal yang sama bertahun-tahun
add("hook","Hook","Kalau kalian terus bertengkar soal hal yang sama, bertahun-tahun, ada kabar baik dari sains: itu normal.",
  T(400,52,0,"ribut soal yang SAMA?",32,CREAM,cls="zoomIn")
  +"".join(f'<g transform="translate({190+k*140} 120)"><g class="pop d{k+1}"><rect x="-56" y="-24" width="112" height="44" rx="8" fill="{BG2}" stroke="{MUTED}" stroke-width="3"/><text y="6" text-anchor="middle" {M} font-size="18" fill="{GOLD}">{y}</text></g></g>' for k,y in enumerate(["thn 1","thn 3","thn 7","thn 10"]))
  +person(320,175,TEAL,.7,"shake")+person(480,175,GOLD,.7,"shake",skirt=True)+bolt(400,160,"d2")
  +f'<g transform="translate(400 345) rotate(-3)"><g class="stampIn d5"><rect x="-100" y="-28" width="200" height="52" rx="10" fill="{TEAL}"/><text y="10" text-anchor="middle" {F} font-size="30" fill="{CREAM}">normal!</text></g></g>'
  +lontar(660,372,.85,"sign","peek","d4",flip=True,sign="!"),tr="zoom")
# 2 69%
r=80; circ=2*math.pi*r; dash=circ*0.69
add("persen","69 persen","Menurut psikolog John Gottman, sekitar enam puluh sembilan persen konflik pasangan adalah masalah abadi. Tidak akan pernah benar-benar selesai.",
  f'<g transform="translate(400 150) rotate(-90)"><circle r="{r}" fill="none" stroke="{BG2}" stroke-width="34"/>'
  +f'<circle class="fadeIn d1" r="{r}" fill="none" stroke="{BRICK}" stroke-width="34" stroke-dasharray="{dash:.1f} {circ:.1f}"/></g>'
  +T(400,166,0,"69%",50,CREAM,cls="zoomIn")
  +T(400,290,0,"MASALAH ABADI",40,BRICK,cls="fadeIn d2")
  +card(300,318,"The Seven Principles…","Gottman & Silver, 1999",rot=-2,d="d3"),tr="pan")
# 3 rapi vs santai, hemat vs spontan
add("beda","Beda","Yang satu suka rapi, yang lain santai. Yang satu hemat, yang lain spontan. Akarnya perbedaan kepribadian dan kebutuhan.",
  T(250,56,0,"rapi",28,TEAL,cls="zoomIn")+T(550,56,0,"santai",28,GOLD,cls="zoomIn d1")
  +person(250,140,TEAL,.75,"bob")+person(550,140,GOLD,.75,"bob",skirt=True)
  +f'<line x1="400" y1="40" x2="400" y2="270" stroke="{MUTED}" stroke-width="3" stroke-dasharray="8 8"/>'
  +T(250,300,0,"hemat",26,TEAL,N,cls="fadeIn d3")+T(550,300,0,"spontan",26,GOLD,N,cls="fadeIn d4")
  +T(400,350,0,"kepribadian · kebutuhan",19,CREAM,M,cls="fadeIn d5"),tr="rise")
# 4 bicarakan sambil bercanda
add("tawa","Bercanda","Pasangan yang awet tidak menghapus perbedaan itu. Mereka membicarakannya dengan tenang, bahkan sambil bercanda.",
  f'<rect width="800" height="380" fill="#2a3b2e"/>'
  +person(270,170,TEAL,.85,"sway")+person(530,170,GOLD,.85,"sway",skirt=True)
  +bubble(260,70,200,"“Rapi dikit?”",19,"d1")+bubble(540,70,220,"“Hehe, besok!”",19,"d2",fill=GOLD,tail="r")
  +f'<g transform="translate(400 160)"><g class="pop d3"><circle r="38" fill="{GOLD}"/><path d="M-19 4a19 19 0 0 0 38 0z" fill="{DARK}"/><path d="M-17-10l8 4M17-10l-8 4" stroke="{DARK}" stroke-width="4"/></g></g>'
  +T(400,340,0,"tenang · sambil bercanda",24,CREAM,N,cls="fadeIn d4"),tr="zoom")
# 5 bahaya: macet jadi merendahkan
add("bahaya","Bahaya","Bahaya muncul saat pembicaraan macet, lalu berubah jadi sindiran dan saling merendahkan.",
  f'<rect width="800" height="380" fill="#3a2723"/>'
  +f'<g transform="translate(400 70)"><g class="stampIn"><rect x="-110" y="-28" width="220" height="52" rx="10" fill="none" stroke="{BRICK}" stroke-width="6"/><text y="10" text-anchor="middle" {F} font-size="28" fill="{BRICK}">MACET</text></g></g>'
  +sneer(280,210,1.0,"pop d1")
  +bubble(520,180,240,"“Terserah kamu deh.”",19,"d2",fill=BRICK,col=CREAM)
  +T(400,340,0,"sindiran · merendahkan",22,GOLD,N,cls="fadeIn d3"),tr="pan")
# 6 CTA ke video panjang
add("CTA","CTA","Empat tanda bahaya itu sudah dibahas lengkap di video Kamasastra hari ini. Tonton versi lengkapnya, lalu tulis: kalian paling sering ribut soal apa?",
  T(400,52,0,"VERSI LENGKAP",24,GOLD,M,cls="zoomIn")
  +f'<rect x="200" y="74" width="400" height="190" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  +T(400,120,0,"Konflik Rumah Tangga",26,CREAM,cls="fadeIn d1")+T(400,152,0,"itu Normal…",22,CREAM,cls="fadeIn d1")
  +"".join(f'<g transform="translate({280+k*80} 210)"><g class="pop d{k+2}"><rect x="-28" y="-30" width="56" height="60" rx="8" fill="{c}"/><text y="12" text-anchor="middle" {F} font-size="30" fill="{CREAM}">{k+1}</text></g></g>' for k,c in enumerate([TEAL,SKY,BRICK,MUTED]))
  +f'<g transform="translate(400 320)"><g class="pop d6"><rect x="-170" y="-26" width="340" height="44" rx="22" fill="{GOLD}"/><text y="4" text-anchor="middle" {N} font-size="19" fill="{DARK}">ributnya soal apa? ↓ komentar</text></g></g>'
  +lontar(670,372,.9,"point","slideR","d2",flip=True),tr="iris")

open('scenes-short.html','w').write("\n".join(S))
tot=0
for m in re.findall(r'data-text="([^"]*)"',"\n".join(S)):
    t=html.unescape(m); tot+=len(t); print(len(t), t)
print("total",tot)
