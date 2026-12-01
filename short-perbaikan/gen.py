import sys, re, html; sys.path.insert(0,'../kit')
from kit import *
S=[]
def add(*a,**k): S.append(scene(len(S)+1,*a,**k))

def bubble(x,y,w,txt,size=20,d="d1",fill=CREAM,col=DARK,tail="l"):
    tl = f'M{-w/2+30} 24l-18 24 34-24z' if tail=="l" else f'M{w/2-30} 24l18 24-34-24z'
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><rect x="{-w/2}" y="-30" width="{w}" height="56" rx="18" fill="{fill}"/>'
            f'<path d="{tl}" fill="{fill}"/><text y="7" text-anchor="middle" {N} font-size="{size}" fill="{col}">{txt}</text></g></g>')

def bolt(x,y,d="d1",s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><g class="blink {d}"><path d="M0-26l-12 26h10l-5 24 18-30h-10l6-20z" fill="{GOLD}"/></g></g>'

def bandage(x,y,d="d3",s=1):
    return (f'<g transform="translate({x} {y}) rotate(-30) scale({s})"><g class="stampIn {d}"><rect x="-60" y="-18" width="120" height="36" rx="18" fill="#e8c9a0"/>'
            f'<rect x="-20" y="-18" width="40" height="36" fill="#d9b78a"/><g fill="#b89668"><circle cx="-10" cy="-6" r="2.5"/><circle cx="10" cy="-6" r="2.5"/><circle cx="-10" cy="6" r="2.5"/><circle cx="10" cy="6" r="2.5"/></g></g></g>')

def BROKEN_HEART(x,y,d="d1",s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><path d="M0-8c-10-20-40-8-30 14l30 28 30-28c10-22-20-34-30-14z" fill="{BRICK}"/>'
            f'<path d="M0-8l-6 12 8 6-6 14" stroke="{BG1}" stroke-width="4" fill="none"/></g></g>')

# 1 hook: satu kalimat — dua jalan
add("hook","Hook","Satu kalimat kecil bisa menentukan, pertengkaranmu berakhir damai atau jadi luka lama. Ilmuwan menyebutnya upaya perbaikan.",
  T(400,52,0,"1 kalimat kecil",34,CREAM,cls="zoomIn")
  +person(300,140,TEAL,.8,"shake")+person(500,140,GOLD,.8,"shake",skirt=True)+bolt(400,120,"d1")
  +f'<path class="fadeIn d2" d="M400 270 L230 330 M400 270 L570 330" stroke="{MUTED}" stroke-width="6" stroke-linecap="round" fill="none"/>'
  +heart(205,330,.8,TEAL,"pop d3")+T(205,372,0,"damai",18,TEAL,N,cls="fadeIn d3")
  +BROKEN_HEART(595,330,"d4")+T(595,372,0,"luka lama",18,BRICK,N,cls="fadeIn d4")
  +lontar(170,250,.8,"none","peek","d2"),tr="zoom")
# 2 Gottman merekam
add("lab","Laboratorium","Psikolog John Gottman puluhan tahun merekam pasangan yang sedang bertengkar, lalu mengikuti nasib pernikahan mereka.",
  f'<rect width="800" height="380" fill="#22182a"/>'
  +f'<rect x="170" y="70" width="460" height="230" rx="14" fill="{BG2}" stroke="{MUTED}" stroke-width="4"/>'
  +person(320,150,TEAL,.7,"bob")+person(480,150,GOLD,.7,"bob",skirt=True)
  +f'<g transform="translate(200 90)"><g class="blink"><circle r="9" fill="{BRICK}"/></g></g>'+T(250,97,0,"REC",18,BRICK,M,anchor="start")
  +f'<polyline class="ecg" points="190,330 260,330 275,300 290,355 305,330 400,330 415,295 430,360 445,330 610,330" fill="none" stroke="{TEAL}" stroke-width="4"/>'
  +card(430,20,"Love Lab · Univ. of Washington","Gottman, 1980-an–2000-an",rot=2,d="d3"),tr="pan")
# 3 contoh kalimat
add("contoh","Contoh","Upaya perbaikan itu sederhana. Maaf, aku tadi kasar. Boleh kita ulang dari awal? Atau sekadar candaan kecil saat suasana tegang.",
  T(400,48,0,"upaya perbaikan",30,GOLD,cls="zoomIn")
  +bubble(400,110,330,"“Maaf, aku tadi kasar.”",22,"d1")
  +bubble(400,190,380,"“Boleh kita ulang dari awal?”",22,"d2",tail="r")
  +bubble(400,270,260,"“Hehe… damai?”",22,"d4",fill=GOLD)
  +bandage(620,330,"d5",.8)+lontar(160,372,.85,"wave","slideL","d3"),tr="rise")
# 4 gagal
add("gagal","Gagal","Menurut Gottman, kalau upaya seperti ini terus gagal, itu penanda masa depan hubungan yang suram.",
  f'<rect width="800" height="380" fill="#1c1420"/>'
  +bubble(300,90,280,"“Maaf ya…”",24,"d1")
  +f'<g transform="translate(490 95)"><g class="stampIn d2"><circle r="46" fill="none" stroke="{BRICK}" stroke-width="9"/><path d="M-32 32L32-32" stroke="{BRICK}" stroke-width="9"/></g></g>'
  +person(300,200,TEAL,.7,"sway")+person(500,200,MUTED,.7,"bob",skirt=True)
  +f'<g transform="translate(640 210)"><g class="fadeIn d3 floatY"><path d="M-60 10a26 26 0 0 1 24-34a32 32 0 0 1 60 6a22 22 0 0 1 12 40h-84a18 18 0 0 1-12-12z" fill="#5a423b"/></g></g>'
  +T(400,350,0,"masa depan suram",24,MUTED,N,cls="fadeIn d4"),tr="pan")
# 5 sambut
add("sambut","Sambut","Kuncinya bukan kalimat yang indah, tapi pasangan yang mau menerimanya. Jadi kalau dia minta maaf duluan, sambut.",
  f'<rect width="800" height="380" fill="#2a3b2e"/>'
  +T(400,52,0,"kuncinya: DITERIMA",30,CREAM,cls="zoomIn")
  +person(290,170,TEAL,.85,"sway")+person(510,170,GOLD,.85,"sway",skirt=True)
  +f'<path class="fadeIn d2" d="M330 230h140" stroke="{CREAM}" stroke-width="16" stroke-linecap="round"/>'
  +heart(400,140,1.2,BRICK,"beat d3")
  +f'<g transform="translate(400 330) rotate(-3)"><g class="stampIn d4"><rect x="-90" y="-26" width="180" height="48" rx="10" fill="{GOLD}"/><text y="9" text-anchor="middle" {F} font-size="26" fill="{DARK}">sambut!</text></g></g>'
  +lontar(660,372,.9,"point","slideR","d3",flip=True),tr="zoom")
# 6 CTA ke video panjang
add("CTA","CTA","Versi lengkapnya: empat kebiasaan yang paling sering mendahului perceraian. Tayang jam lima sore ini, di Kamasastra.",
  T(400,56,0,"HARI INI · 17.00 WIB",24,GOLD,M,cls="zoomIn")
  +f'<rect x="230" y="80" width="340" height="170" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  +"".join(f'<g transform="translate({280+k*80} 150)"><g class="pop d{k+1}"><rect x="-32" y="-40" width="64" height="80" rx="10" fill="{c}"/><text y="14" text-anchor="middle" {F} font-size="38" fill="{CREAM}">{k+1}</text></g></g>' for k,c in enumerate([TEAL,SKY,BRICK,MUTED]))
  +T(400,232,0,"kebiasaan perusak pernikahan",19,CREAM,N,cls="fadeIn d5")
  +T(400,300,0,"Tonton versi lengkap",32,CREAM,cls="fadeIn d5")
  +lontar(640,372,1.0,"point","slideR","d2",flip=True),tr="iris")

open('scenes-short.html','w').write("\n".join(S))
tot=0
for m in re.findall(r'data-text="([^"]*)"',"\n".join(S)):
    t=html.unescape(m); tot+=len(t); print(len(t), t)
print("total",tot)
