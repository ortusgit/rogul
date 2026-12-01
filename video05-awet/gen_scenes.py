import sys, re, html, math; sys.path.insert(0,'../kit')
from kit import *
from texts import TX
TXT = dict(TX)
S=[]; ORDER=[]
def add(sid,title,body,**k):
    ORDER.append(sid); S.append(scene(len(S)+1,sid,title,TXT[sid],body,**k))

# ---------- helper grafis ----------
def bubble(x,y,w,txt,size=20,d="d1",fill=CREAM,col=DARK,tail="l",cls="pop"):
    tl = f'M{-w/2+30} 24l-18 24 34-24z' if tail=="l" else f'M{w/2-30} 24l18 24-34-24z'
    return (f'<g transform="translate({x} {y})"><g class="{cls} {d}"><rect x="{-w/2}" y="-30" width="{w}" height="56" rx="18" fill="{fill}"/>'
            f'<path d="{tl}" fill="{fill}"/><text y="7" text-anchor="middle" {N} font-size="{size}" fill="{col}">{txt}</text></g></g>')
def bolt(x,y,d="d1",s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><g class="blink {d}"><path d="M0-26l-12 26h10l-5 24 18-30h-10l6-20z" fill="{GOLD}"/></g></g>'
def broken(x,y,d="d1",s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><path d="M0-8c-10-20-40-8-30 14l30 28 30-28c10-22-20-34-30-14z" fill="{BRICK}"/>'
            f'<path d="M0-8l-6 12 8 6-6 14" stroke="{BG1}" stroke-width="4" fill="none"/></g></g>')
def face(x,y,s=1,color=CREAM,mood="sneer",cls=""):
    if mood=="sneer":
        eyes=(f'<circle cx="-22" cy="-8" r="13" fill="#fff" stroke="{DARK}" stroke-width="3"/><circle cx="22" cy="-8" r="13" fill="#fff" stroke="{DARK}" stroke-width="3"/>'
              f'<g class="eyeroll"><circle cx="-22" cy="-15" r="6" fill="{DARK}"/><circle cx="22" cy="-15" r="6" fill="{DARK}"/></g>'
              f'<path d="M-36-26l26 4M36-26l-26 4" stroke="{DARK}" stroke-width="4" stroke-linecap="round"/>')
        mouth=f'<path d="M-18 28q14 2 30-10" stroke="{DARK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    elif mood=="sad":
        eyes=f'<g class="eyes"><circle cx="-16" cy="-6" r="5" fill="{DARK}"/><circle cx="16" cy="-6" r="5" fill="{DARK}"/></g>'
        mouth=f'<path d="M-14 26q14-12 28 0" stroke="{DARK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    elif mood=="angry":
        eyes=(f'<g class="eyes"><circle cx="-16" cy="-4" r="5" fill="{DARK}"/><circle cx="16" cy="-4" r="5" fill="{DARK}"/></g>'
              f'<path d="M-30-22l22 10M30-22l-22 10" stroke="{DARK}" stroke-width="5" stroke-linecap="round"/>')
        mouth=f'<path d="M-18 28q18-14 36 0" stroke="{DARK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    else:
        eyes=f'<g class="eyes"><circle cx="-16" cy="-6" r="5" fill="{DARK}"/><circle cx="16" cy="-6" r="5" fill="{DARK}"/></g>'
        mouth=f'<path d="M-16 18q16 14 32 0" stroke="{DARK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s})"><g class="{cls}"><circle r="60" fill="{color}"/>{eyes}{mouth}</g></g>'
def clock(x,y,r=50,d="d1",lab=None):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><circle r="{r}" fill="{CREAM}"/><circle r="{r-8}" fill="none" stroke="{DARK}" stroke-width="4"/>'
            f'<g class="needle" style="transform-origin:0 0"><line y2="{-(r-16)}" stroke="{BRICK}" stroke-width="5" stroke-linecap="round"/></g>'
            f'<circle r="5" fill="{DARK}"/><rect x="-8" y="{-r-14}" width="16" height="12" fill="{CREAM}"/></g></g>'
            + (T(x,y+r+30,0,lab,22,GOLD,M,cls=f"fadeIn {d}") if lab else ""))
def horse(x,y,c,num,lab,d,big=False):
    s=1.25 if big else 1
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="bob">'
            f'<path d="M-46 10q0-26 30-26h34l14-18 10 4-6 20q10 6 10 20v8h-12v26h-10v-26h-44v26h-10v-26q-16-2-16-8z" fill="{c}"/>'
            f'<circle cx="22" cy="-30" r="3" fill="{DARK}"/>'
            f'<rect x="-16" y="-44" width="18" height="30" rx="8" fill="{CREAM}"/><circle cx="-7" cy="-54" r="11" fill="{CREAM}"/></g>'
            f'<text y="78" text-anchor="middle" {F} font-size="22" fill="{CREAM}">{num}</text>'
            f'<text y="100" text-anchor="middle" {N} font-size="16" fill="{c if c!=MUTED else CREAM}">{lab}</text></g></g>')
def phone(x,y,d="d1",rot=0,s=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><g class="pop {d}"><rect x="-22" y="-40" width="44" height="80" rx="8" fill="{DARK}" stroke="{MUTED}" stroke-width="3"/>'
            f'<rect x="-16" y="-30" width="32" height="56" rx="3" fill="{SKY}" opacity=".8"/></g></g>')
def cloud(x,y,d="d3",c="#5a423b",s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="fadeIn {d} floatY"><path d="M-60 10a26 26 0 0 1 24-34a32 32 0 0 1 60 6a22 22 0 0 1 12 40h-84a18 18 0 0 1-12-12z" fill="{c}"/></g></g>')
def coinjar(x,y,n,d="d2",s=1):
    coins="".join(f'<g transform="translate({(-22+(k%3)*22)} {48-(k//3)*16})"><g class="dropIn d{min(8,k+2)}"><ellipse rx="16" ry="7" fill="{GOLD}" stroke="#a8834a" stroke-width="2"/></g></g>' for k in range(n))
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><path d="M-46-30h92v80a14 14 0 0 1-14 14h-64a14 14 0 0 1-14-14z" fill="{SKY}" fill-opacity=".18" stroke="{SKY}" stroke-width="4"/>'
            f'<rect x="-50" y="-40" width="100" height="12" rx="5" fill="{MUTED}"/>{coins}</g></g>')
def bar(x,y,w,h,c,val,lab,d):
    return (f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="6" fill="{c}" class="growUp {d}"/>'
            +T(x+w/2,y-h-14,0,val,34,c,cls=f"fadeIn {d}")+T(x+w/2,y+28,0,lab,18,CREAM,N,cls=f"fadeIn {d}"))
def door(x,y,c,d):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><rect x="-50" y="-80" width="100" height="160" rx="6" fill="{c}"/>'
            f'<circle cx="30" cy="4" r="7" fill="{CREAM}"/></g></g>')
def bird(x,y,d="d2"):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><g class="flap"><ellipse rx="22" ry="15" fill="{GOLD}"/><circle cx="18" cy="-10" r="10" fill="{GOLD}"/>'
            f'<path d="M27-11l10 3-10 3z" fill="{BRICK}"/><circle cx="21" cy="-12" r="2.5" fill="{DARK}"/><path d="M-6-4q-14-16-24-4" fill="#c48a2a"/></g></g></g>')
def plate_stack(x,y,d="d2"):
    return "".join(f'<g transform="translate({x} {y-k*12})"><g class="dropIn d{min(8,k+2)}"><ellipse rx="40" ry="10" fill="{CREAM}" stroke="{MUTED}" stroke-width="3"/></g></g>' for k in range(5))
def board(x,y,w,h,title,lines,d="d1",fs=17):
    t=f'<g transform="translate({x} {y})"><g class="pop {d}"><rect width="{w}" height="{h}" rx="12" fill="{BG2}" stroke="{GOLD}" stroke-width="3"/>'
    t+=f'<text x="{w/2}" y="34" text-anchor="middle" {F} font-size="22" fill="{GOLD}">{title}</text>'
    for k,l in enumerate(lines): t+=f'<text x="20" y="{68+k*26}" {M} font-size="{fs}" fill="{CREAM}">{l}</text>'
    return t+'</g></g>'

# ================= ADEGAN =================
# 1 hook: stopwatch 3 menit + 6 tahun
add("hook","Hook",
  clock(160,170,70,"",None)+T(160,280,0,"3 menit",32,GOLD,cls="fadeIn d1")
  +person(360,170,TEAL,.8,"shake")+person(470,170,GOLD,.8,"shake",skirt=True)+bolt(415,130,"d1")
  +f'<path class="fadeIn d2" d="M540 170h60" stroke="{MUTED}" stroke-width="6" stroke-dasharray="10 8"/><path class="fadeIn d2" d="M600 158l14 12-14 12" fill="{MUTED}"/>'
  +f'<g transform="translate(690 170)"><g class="stampIn d3"><circle r="62" fill="{BG2}" stroke="{GOLD}" stroke-width="5"/><text y="-4" text-anchor="middle" {F} font-size="46" fill="{CREAM}">?</text><text y="34" text-anchor="middle" {M} font-size="13" fill="{GOLD}">6 thn lagi</text></g></g>'
  +T(470,330,0,"bukan soal seberapa sering bertengkar",22,CREAM,N,cls="fadeIn d5"),tr="zoom")
# 2 janji isi
add("janji","Janji isi",
  T(400,56,0,"di akhir video, kamu tahu:",28,CREAM,cls="zoomIn")
  +"".join(f'<g transform="translate({250+k*90} 160)"><g class="pop d{k+1}"><rect x="-36" y="-46" width="72" height="92" rx="10" fill="{c}"/><text y="16" text-anchor="middle" {F} font-size="44" fill="{CREAM}">{k+1}</text></g></g>' for k,c in enumerate([TEAL,SKY,BRICK,MUTED]))
  +T(385,250,0,"4 kebiasaan perusak",20,CREAM,N,cls="fadeIn d4")
  +f'<g transform="translate(640 160)"><g class="stampIn d6"><rect x="-70" y="-50" width="140" height="100" rx="14" fill="{GOLD}"/><text y="-8" text-anchor="middle" {N} font-size="18" fill="{DARK}">+ 1 kalimat</text><text y="22" text-anchor="middle" {N} font-size="18" fill="{DARK}">penyelamat</text></g></g>'
  +lontar(110,360,1.3,"wave","slideL","d1"),tr="pan")
# 3 love lab
add("lovelab","Laboratorium Cinta",
  f'<rect width="800" height="380" fill="#22182a"/>'
  +f'<rect x="130" y="60" width="420" height="240" rx="10" fill="{BG2}" stroke="{MUTED}" stroke-width="4"/>'
  +f'<rect x="160" y="200" width="200" height="60" rx="16" fill="#5a423b"/>'
  +person(220,150,TEAL,.7,"bob")+person(300,150,GOLD,.7,"bob",skirt=True)
  +f'<rect x="420" y="90" width="100" height="70" rx="6" fill="{SKY}" opacity=".5"/>'
  +f'<g transform="translate(600 90)"><g class="pop d1"><rect x="-30" y="-18" width="50" height="36" rx="6" fill="{DARK}" stroke="{MUTED}" stroke-width="3"/><circle cx="-5" r="10" fill="{SKY}"/><path d="M20-10l22-10v40l-22-10z" fill="{DARK}"/></g></g>'
  +f'<g transform="translate(160 80)"><g class="blink"><circle r="8" fill="{BRICK}"/></g></g>'
  +f'<polyline class="ecg" points="580,250 620,250 632,220 644,280 656,250 700,250 712,215 724,285 736,250 770,250" fill="none" stroke="{TEAL}" stroke-width="4"/>'
  +T(675,300,0,"detak jantung",18,TEAL,M,cls="fadeIn d2")
  +card(170,318,"Love Lab · Univ. of Washington","Gottman & Levenson, 1980-an",rot=-2,d="d3"),tr="travel")
# 4 studi 3 menit
dots="".join(f'<circle cx="{150+(k%20)*26}" cy="{120+(k//20)*26}" r="9" fill="{BRICK if k in (3,17,22,31,40,46,55,63,70,77,86,91,99,104,110,116,121) else TEAL}" class="pop d{1+k//25}"/>' for k in range(124))
add("tigamenit","124 pasangan",
  T(320,58,0,"124 pasangan pengantin baru",28,CREAM,cls="zoomIn")+dots
  +f'<g transform="translate(400 330)"><g class="fadeIn d5"><circle cx="-180" cy="-6" r="9" fill="{TEAL}"/><text x="-164" {N} font-size="18" fill="{CREAM}">masih bersama</text><circle cx="40" cy="-6" r="9" fill="{BRICK}"/><text x="56" {N} font-size="18" fill="{CREAM}">17 bercerai (6 tahun)</text></g></g>'
  +card(580,14,"Family Process, 1999","Carrère & Gottman",rot=3,d="d4"),tr="zoom")
# 5 harsh startup
add("kasar","Awal yang kasar",
  f'<rect width="800" height="380" fill="#2a1a1a"/>'
  +face(250,170,1.1,CREAM,"angry","zoomIn")
  +f'<g transform="translate(250 170)"><g class="steam"><path d="M-40-80q-10-20 0-34M0-90q-10-20 0-34M40-80q-10-20 0-34" stroke="{MUTED}" stroke-width="5" fill="none" stroke-linecap="round"/></g></g>'
  +f'<g transform="translate(560 140)"><g class="stampIn d2"><rect x="-170" y="-40" width="340" height="80" rx="12" fill="none" stroke="{BRICK}" stroke-width="7"/><text y="12" text-anchor="middle" {F} font-size="32" fill="{BRICK}">HARSH STARTUP</text></g></g>'
  +T(560,230,0,"awal yang kasar",26,CREAM,N,cls="fadeIn d3")
  +lontar(700,360,1.0,"lup","peek","d4"),tr="pan")
# 6 dua pintu
add("duapintu","Dua pintu",
  door(220,190,BRICK,"d1")+door(580,190,TEAL,"d3")
  +bubble(220,70,330,"“Kamu nggak pernah peduli!”",19,"d1")
  +bubble(580,70,360,"“Aku capek, bisa bantu cuci piring?”",17,"d3",tail="r")
  +f'<g transform="translate(220 190)"><g class="shake d2"><path d="M-30-20l60 40M30-20l-60 40" stroke="{CREAM}" stroke-width="6" stroke-linecap="round" opacity=".7"/></g></g>'
  +heart(580,190,1.0,CREAM,"beat d4")
  +T(400,330,0,"isinya sama · pintunya beda",24,GOLD,N,cls="fadeIn d5"),tr="pan")
# 7 rasio 5:1
hearts="".join(heart(150+k*62,170,.9,cls=f"pop d{min(5,k+1)}") for k in range(5))
add("rasio","Rasio 5:1",
  T(400,90,0,"5 : 1",80,CREAM,cls="zoomIn")
  +f'<rect x="120" y="250" width="560" height="10" rx="5" fill="{MUTED}"/><path d="M400 260 l-30 60h60z" fill="{MUTED}"/>'
  +hearts+cloud(600,175,"d5",s=.9)
  +lontar(720,360,1.0,"sign","peek","d5",sign="5:1")
  +card(40,300,"What Predicts Divorce?","Gottman, 1994",rot=-3,d="d4"),tr="zoom")
# 8 tabungan
ic=lambda x,d,body,lab: f'<g transform="translate({x} 150)"><g class="pop {d}"><circle r="52" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>{body}</g></g>'+T(x,232,0,lab,18,CREAM,N,cls=f"fadeIn {d}")
add("tabungan","Tabungan",
  ic(110,"d1",f'<circle cy="-6" r="20" fill="{CREAM}"/><path d="M-12 22q12 10 24 0" stroke="{CREAM}" stroke-width="6" fill="none"/>',"mengangguk")
  +ic(250,"d2",f'<circle r="30" fill="{GOLD}"/><path d="M-16 4a16 16 0 0 0 32 0z" fill="{DARK}"/><path d="M-16-10l7 4M16-10l-7 4" stroke="{DARK}" stroke-width="4"/>',"bercanda")
  +ic(390,"d3",f'<path d="M-34 8h26l8-8 8 8h26" stroke="{CREAM}" stroke-width="14" stroke-linecap="round" fill="none"/>',"sentuh tangan")
  +ic(530,"d4",f'<text y="12" text-anchor="middle" {N} font-size="34" fill="{CREAM}">“…”</text>',"“aku paham”")
  +coinjar(680,190,9,"d5",1.1)+T(680,300,0,"tabungan",22,GOLD,N,cls="fadeIn d6"),tr="rise")
# 9 empat penunggang kuda
add("kuda","Empat penunggang kuda",
  f'<rect width="800" height="380" fill="#1c1420"/>'
  +f'<circle cx="400" cy="380" r="200" fill="{BRICK}" opacity=".25"/>'
  +T(400,56,0,"4 penunggang kuda kiamat",32,CREAM,cls="zoomIn")
  +horse(130,200,TEAL,"1","kritik","d1")+horse(310,200,SKY,"2","defensif","d2")
  +horse(490,200,BRICK,"3","contempt","d3")+horse(670,200,MUTED,"4","membisu","d4"),tr="travel")
# 10 kritik
add("kritik","Kritik",
  horse(120,170,TEAL,"1","kritik","",big=True)
  +face(400,170,1.0,CREAM,"angry","pop d1")
  +bubble(620,110,260,"“Kamu selalu egois!”",20,"d2",fill=BRICK,col=CREAM,tail="l")
  +bubble(620,230,280,"“Kamu memang pemalas!”",20,"d3",fill=BRICK,col=CREAM,tail="l")
  +T(500,330,0,"menyerang KARAKTER",26,GOLD,N,cls="fadeIn d4"),tr="pan")
# 11 keluhan vs kritik
add("keluhan","Keluhan vs kritik",
  f'<line x1="400" y1="40" x2="400" y2="340" stroke="{MUTED}" stroke-width="3" stroke-dasharray="8 8"/>'
  +T(200,60,0,"KELUHAN",30,TEAL,cls="zoomIn")+T(600,60,0,"KRITIK",30,BRICK,cls="zoomIn d2")
  +plate_stack(200,250,"d1")
  +bubble(200,130,330,"“Aku kesal piringnya numpuk.”",17,"d1")
  +face(600,220,.9,CREAM,"sad","pop d2")
  +bubble(600,120,240,"“Kamu memang jorok!”",19,"d3",fill=BRICK,col=CREAM,tail="r")
  +T(200,330,0,"membahas kejadian",20,TEAL,N,cls="fadeIn d4")+T(600,330,0,"menyerang orangnya",20,BRICK,N,cls="fadeIn d4"),tr="rise")
# 12 defensif
add("defensif","Defensif",
  horse(120,170,SKY,"2","defensif","",big=True)
  +person(380,170,TEAL,.9,"sway")
  +f'<g transform="translate(450 215) scale(.8)"><g class="pop d1"><path d="M-40-40h80v40q0 40-40 56q-40-16-40-56z" fill="{SKY}" stroke="{CREAM}" stroke-width="4"/></g></g>'
  +f'<g transform="translate(600 160)"><g class="pop d2"><path d="M-50 0h80" stroke="{BRICK}" stroke-width="10" stroke-linecap="round"/><path d="M-62 0l22-18v36z" fill="{BRICK}"/></g></g>'
  +bubble(590,80,300,"“Bukan aku, tapi KAMU!”",20,"d3",tail="l")
  +T(500,320,0,"membalikkan tuduhan",24,GOLD,N,cls="fadeIn d4"),tr="pan")
# 13 subscribe (singkat, tengah)
sid,stitle,_,sbody = subscribe_scene("")
add("subscribe","Subscribe",sbody+T(470,300,0,"tersindir? hampir semua orang pernah",20,MUTED,N,cls="fadeIn d3"),tr="iris")
# 14 contempt
add("contempt","Contempt",
  f'<rect width="800" height="380" fill="#3a2723"/>'
  +horse(110,200,BRICK,"3","contempt","",big=True)
  +face(360,190,1.15,CREAM,"sneer","pop d1")
  +T(600,90,0,"CONTEMPT",46,BRICK,cls="zoomIn d1")+T(600,122,0,"rasa merendahkan",18,GOLD,M,cls="fadeIn d2")
  +f'<g transform="translate(600 210) rotate(-4)"><g class="stampIn d4"><rect x="-130" y="-34" width="260" height="62" rx="10" fill="none" stroke="{GOLD}" stroke-width="6"/><text y="10" text-anchor="middle" {F} font-size="24" fill="{GOLD}">peramal cerai terkuat</text></g></g>'
  +T(590,300,0,"sinis · ejekan · memutar mata",15,CREAM,M,cls="fadeIn d3"),tr="zoom")
# 15 infeksi
virus="".join(f'<g transform="translate({x} {y})"><g class="pop d{d} floatY"><circle r="13" fill="#8fae5d"/>'
              +"".join(f'<circle cx="{17*math.cos(a*0.785):.1f}" cy="{17*math.sin(a*0.785):.1f}" r="4" fill="#8fae5d"/>' for a in range(8))
              +'</g></g>' for x,y,d in [(590,90,3),(680,150,4),(620,230,5)])
add("infeksi","Sampai sakit",
  f'<rect width="800" height="380" fill="#22182a"/>'
  +face(210,170,.95,CREAM,"sneer","zoomIn")+f'<rect x="160" y="235" width="100" height="100" rx="30" fill="{TEAL}"/>'
  +face(470,170,.85,CREAM,"sad","pop d2")+f'<path d="M412 240h116l14 100h-144z" fill="{GOLD}"/>'
  +f'<g transform="translate(520 205) rotate(30)"><g class="pop d3"><rect x="-5" y="-40" width="10" height="44" rx="5" fill="#fff"/><circle cy="8" r="9" fill="{BRICK}"/></g></g>'
  +virus+f'<g transform="translate(660 310)"><g class="stampIn d4"><rect x="-74" y="-30" width="148" height="56" rx="10" fill="{BRICK}"/><text y="10" text-anchor="middle" {N} font-size="24" fill="{CREAM}">4 tahun</text></g></g>'
  +lontar(90,372,.8,"lup","peek","d4"),tr="rise")
# 16 membisu
add("membisu","Membisu",
  horse(110,190,MUTED,"4","membisu","",big=True)
  +person(330,170,GOLD,.85,"bob",skirt=True)
  +bubble(330,70,220,"“Halo? Dengar?”",19,"d1")
  +f'<g transform="translate(520 170)"><g class="slideR d2"><circle r="32" fill="{CREAM}"/><rect x="-32" y="36" width="64" height="104" rx="26" fill="{TEAL}"/>'
  +f'<path d="M-12 14h24" stroke="{DARK}" stroke-width="3"/><circle cx="-10" cy="-2" r="4" fill="{DARK}"/><circle cx="10" cy="-2" r="4" fill="{DARK}"/></g></g>'
  +phone(560,230,"d2",-10,.8)
  +f'<rect class="fadeIn d3" x="640" y="40" width="110" height="250" rx="6" fill="#5a423b"/><circle class="fadeIn d3" cx="730" cy="170" r="7" fill="{CREAM}"/>'
  +T(480,340,0,"menutup diri · pergi tanpa kata",22,CREAM,N,cls="fadeIn d4"),tr="pan")
# 17 banjir emosi
add("banjir","Kebanjiran",
  f'<rect width="800" height="380" fill="#16202a"/>'
  +f'<rect class="growUp d1" x="0" y="290" width="800" height="90" fill="{SKY}" opacity=".35"/>'
  +person(220,150,TEAL,.9,"shake")
  +f'<g transform="translate(520 140)"><g class="pop d1"><rect x="-140" y="-70" width="280" height="140" rx="14" fill="{DARK}" stroke="{MUTED}" stroke-width="4"/>'
  +f'<polyline class="ecg" points="-120,10 -80,10 -66,-40 -52,50 -38,10 0,10 12,-50 24,56 36,10 70,10 82,-46 94,52 106,10 120,10" fill="none" stroke="{BRICK}" stroke-width="5"/></g></g>'
  +T(520,260,0,"> 100 detak/menit",34,BRICK,cls="fadeIn d3")
  +heart(220,120,.6,BRICK,"beat d2")+lontar(680,372,.9,"lup","peek","d4"),tr="rise")
# 18 jeda 20 menit
add("jeda","Jeda 20 menit",
  f'<rect width="800" height="380" fill="#2a3b2e"/>'
  +T(400,58,0,"penawarnya: jeda",32,CREAM,cls="zoomIn")
  +clock(400,180,74,"d1")+T(400,300,0,"± 20 menit",34,GOLD,cls="fadeIn d2")
  +person(170,170,TEAL,.8,"sway")+person(630,170,GOLD,.8,"sway",skirt=True)
  +f'<g class="fadeIn d3"><path d="M120 110q12-14 24 0M150 100q12-14 24 0" stroke="{CREAM}" stroke-width="3" fill="none"/></g>'
  +lontar(740,372,.8,"none","peek","d4",flip=True),tr="iris")
# 19 pertanyaan menggantung: masalah abadi
add("abadi","Temuan aneh",
  f'<rect width="800" height="380" fill="#1c1420"/>'
  +T(400,70,0,"tapi ada yang lebih aneh…",30,GOLD,cls="zoomIn")
  +person(300,170,TEAL,.85,"shake")+person(500,170,GOLD,.85,"shake",skirt=True)+bolt(400,140,"d1")
  +f'<g transform="translate(400 300)"><g class="pop d2"><text text-anchor="middle" {F} font-size="70" fill="{BRICK}" y="24">∞</text></g></g>'
  +lontar(680,372,1.0,"sign","peek","d3",sign="?"),tr="zoom")
# 20 69 persen
r=80; circ=2*math.pi*r; dash=circ*0.69
add("enampuluh","69 persen",
  f'<g transform="translate(250 190) rotate(-90)"><circle r="{r}" fill="none" stroke="{BG2}" stroke-width="34"/>'
  +f'<circle class="fadeIn d1" r="{r}" fill="none" stroke="{BRICK}" stroke-width="34" stroke-dasharray="{dash:.1f} {circ:.1f}"/></g>'
  +T(250,206,0,"69%",50,CREAM,cls="zoomIn")
  +T(560,120,0,"konflik pasangan =",26,CREAM,N,cls="fadeIn d2")
  +T(560,175,0,"MASALAH ABADI",40,BRICK,cls="fadeIn d3")
  +T(560,230,0,"kepribadian · kebutuhan",20,GOLD,M,cls="fadeIn d4")
  +card(450,280,"The Seven Principles…","Gottman & Silver, 1999",rot=-2,d="d5"),tr="pan")
# 21 beda tapi tertawa
add("beda","Beda tapi tertawa",
  T(200,56,0,"rapi",30,TEAL,cls="zoomIn")+T(600,56,0,"santai",30,GOLD,cls="zoomIn d1")
  +person(200,150,TEAL,.85,"bob")+person(600,150,GOLD,.85,"bob",skirt=True)
  +f'<g class="pop d2"><rect x="130" y="290" width="140" height="16" rx="4" fill="{MUTED}"/><rect x="140" y="270" width="120" height="20" rx="4" fill="{SKY}"/></g>'
  +f'<g class="pop d2"><rect x="540" y="300" width="50" height="14" rx="4" fill="{BRICK}" transform="rotate(-12 565 307)"/><rect x="600" y="296" width="44" height="16" rx="4" fill="{SKY}" transform="rotate(14 622 304)"/></g>'
  +f'<g transform="translate(400 160)"><g class="pop d4"><circle r="44" fill="{GOLD}"/><path d="M-22 4a22 22 0 0 0 44 0z" fill="{DARK}"/><path d="M-20-12l9 5M20-12l-9 5" stroke="{DARK}" stroke-width="4"/></g></g>'
  +T(400,240,0,"haha!",26,CREAM,N,cls="fadeIn d5"),tr="pan")
# 22 ajakan terhubung (bids)
add("ajakan","Ajakan terhubung",
  f'<rect x="80" y="50" width="200" height="160" rx="8" fill="{SKY}" opacity=".35" stroke="{CREAM}" stroke-width="6"/><line x1="180" y1="50" x2="180" y2="210" stroke="{CREAM}" stroke-width="5"/>'
  +bird(150,130,"d1")
  +person(380,170,GOLD,.85,"bob",skirt=True)
  +bubble(400,70,300,"“Lihat, ada burung bagus!”",19,"d1",tail="l")
  +person(600,170,TEAL,.85,"sway")
  +f'<g transform="translate(600 330)"><g class="fadeIn d3"><rect x="-110" y="-22" width="100" height="40" rx="10" fill="{TEAL}"/><text x="-60" y="6" text-anchor="middle" {N} font-size="18" fill="{CREAM}">menoleh</text>'
  +f'<rect x="10" y="-22" width="110" height="40" rx="10" fill="{MUTED}"/><text x="65" y="6" text-anchor="middle" {N} font-size="18" fill="{DARK}">abaikan</text></g></g>'
  +lontar(740,372,.8,"point","peek","d4",flip=True),tr="travel")
# 23 86 vs 33
add("delapanenam","86 vs 33",
  f'<line x1="200" y1="300" x2="600" y2="300" stroke="{MUTED}" stroke-width="4"/>'
  +bar(250,300,110,170,TEAL,"86%","tetap bersama","d1")+bar(440,300,110,80,BRICK,"33%","bercerai","d3")
  +T(330,50,0,"seberapa sering menoleh?",26,CREAM,cls="zoomIn")
  +card(570,300,"Gottman Institute","pengantin baru, 6 tahun",rot=2,d="d4")
  +lontar(690,230,1.0,"lup","peek","d4"),tr="rise")
# 24 menabung
add("menabung","Menabung",
  person(220,160,TEAL,.85,"bob")+phone(300,250,"d1",-30,.8)
  +f'<path class="fadeIn d2" d="M320 220q60 60 120 40" stroke="{MUTED}" stroke-width="4" fill="none" stroke-dasharray="8 6"/>'
  +f'<g transform="translate(470 250)"><g class="pop d2"><rect x="-40" y="-8" width="80" height="16" rx="6" fill="#5a423b"/></g></g>'
  +coinjar(600,180,12,"d3",1.2)+T(600,310,0,"rekening hubungan",22,GOLD,N,cls="fadeIn d4"),tr="pan")
# 25 upaya perbaikan (jawaban janji)
add("perbaikan","Upaya perbaikan",
  f'<rect width="800" height="380" fill="#2a3b2e"/>'
  +T(400,52,0,"kalimat penyelamat: UPAYA PERBAIKAN",26,GOLD,cls="zoomIn")
  +bubble(260,130,300,"“Maaf, aku tadi kasar.”",20,"d1")
  +bubble(540,210,340,"“Boleh kita ulang dari awal?”",20,"d2",tail="r")
  +f'<g transform="translate(640 120) rotate(-30)"><g class="stampIn d3"><rect x="-60" y="-18" width="120" height="36" rx="18" fill="#e8c9a0"/><rect x="-20" y="-18" width="40" height="36" fill="#d9b78a"/></g></g>'
  +T(340,300,0,"gagal terus = tanda bahaya",22,BRICK,N,cls="fadeIn d5")
  +lontar(110,372,1.0,"wave","slideL","d2"),tr="iris")
# 26 diterima
add("diterima","Diterima",
  person(290,170,TEAL,.85,"sway")+person(510,170,GOLD,.85,"sway",skirt=True)
  +f'<path class="fadeIn d1" d="M330 230h140" stroke="{CREAM}" stroke-width="16" stroke-linecap="round"/>'
  +heart(400,130,1.2,BRICK,"beat d2")
  +coinjar(680,190,10,"d3",.9)+T(680,290,0,"5 : 1",26,GOLD,cls="fadeIn d4")
  +f'<g transform="translate(400 330) rotate(-3)"><g class="stampIn d4"><rect x="-90" y="-26" width="180" height="48" rx="10" fill="{GOLD}"/><text y="9" text-anchor="middle" {F} font-size="26" fill="{DARK}">diterima</text></g></g>',tr="zoom")
# 27 catatan jujur
add("catatan","Catatan jujur",
  board(70,40,480,240,"Catatan jujur",["banyak angka dari Gottman sendiri","sampel: pasangan Amerika","akurasi ramalan cerai: dikritik","→ temuan menarik, bukan kata akhir"],"d1")
  +lontar(670,360,1.4,"lup","peek","d2"),tr="pan")
# 28 pustaka
add("pustaka","Daftar pustaka",
  T(400,50,0,"Daftar pustaka",30,CREAM,cls="zoomIn")
  +card(70,80,"Family Process 38(3)","Carrère & Gottman, 1999",rot=-2,d="d1")
  +card(310,90,"What Predicts Divorce?","Gottman, 1994",rot=2,d="d2")
  +card(540,80,"Seven Principles","Gottman & Silver, 1999",rot=-1,d="d3")
  +card(150,180,"Gottman Institute (blog)","Turn toward / 6 things",rot=1,d="d4")
  +card(420,190,"JPSP 63(2)","Gottman & Levenson, 1992",rot=-2,d="d5")
  +lontar(700,370,.9,"point","peek","d5",flip=True),tr="rise")
# 29 komentar
add("komentar","Komentar",
  T(400,56,0,"yang paling sering muncul?",28,CREAM,cls="zoomIn")
  +horse(130,190,TEAL,"1","kritik","d1")+horse(310,190,SKY,"2","defensif","d2")
  +horse(490,190,BRICK,"3","contempt","d3")+horse(670,190,MUTED,"4","membisu","d4")
  +f'<g transform="translate(400 340)"><g class="pop d5"><rect x="-150" y="-26" width="300" height="44" rx="22" fill="{GOLD}"/><text y="4" text-anchor="middle" {N} font-size="20" fill="{DARK}">tulis di komentar ↓</text></g></g>',tr="pan")
# 30 penutup + ruang layar akhir (kanan dikosongkan)
add("penutup","Penutup",
  T(200,70,0,"KAMIS · 17.00",24,GOLD,M,cls="zoomIn")
  +T(200,120,0,"Kenapa manusia",30,CREAM,cls="fadeIn d1")+T(200,160,0,"berciuman?",36,BRICK,cls="fadeIn d1")
  +heart(150,240,.9,BRICK,"beat d2")+heart(250,240,.9,GOLD,"beat d3")
  +lontar(200,372,1.0,"wave","slideL","d2"),tr="iris")

open('scenes.html','w').write("\n".join(S))
if __name__=="__main__":
    assert ORDER==[i for i,_ in TX], (ORDER,[i for i,_ in TX])
    print(len(S),"adegan")
