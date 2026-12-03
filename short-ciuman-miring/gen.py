import sys, re, html; sys.path.insert(0,'../video06-ciuman')
from ciuman_kit import *
S=[]
def add(*a,**k): S.append(scene(len(S)+1,*a,**k))

# 1 hook
add("hook","Hook","Perhatikan orang berciuman. Sekitar dua dari tiga pasangan memiringkan kepala ke kanan. Kenapa bukan ke kiri?",
  kisspair(400,185,1.05,d="d1",heartd="d2",tilt=18)
  +f'<g class="fadeIn d3"><path d="M470 70q60 10 70 70" stroke="{GOLD}" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M528 128l12 16 10-20z" fill="{GOLD}"/></g>'
  +T(560,60,0,"KANAN?",32,GOLD,cls="zoomIn d3")
  +lontar(165,372,.65,"sign","peek","d4",sign="?"),tr="zoom")
# 2 studi 2003
add("studi","Studi 2003","Tahun dua ribu tiga, psikolog Onur Güntürkün mengamati seratus dua puluh empat pasangan di bandara, stasiun, pantai, dan taman.",
  "".join(f'<g transform="translate({182+k*145} 120)"><g class="pop d{k+1}"><rect x="-65" y="-46" width="130" height="92" rx="14" fill="{BG2}" stroke="{c}" stroke-width="4"/><text y="8" text-anchor="middle" {N} font-size="19" fill="{CREAM}">{t}</text></g></g>' for k,(t,c) in enumerate([("✈ bandara",SKY),("🚉 stasiun",GOLD),("🏖 pantai",TEAL),("🌳 taman",BRICK)]))
  +T(400,250,0,"124 pasangan",44,CREAM,cls="zoomIn d5")
  +T(400,290,0,"AS · Jerman · Turki",20,MUTED,M,cls="fadeIn d5")
  +card(500,300,"Nature 421, 711","Güntürkün, 2003",rot=2,d="d6")
  +lontar(140,372,.6,"lup","peek","d6"),year="2003",tr="pan")
# 3 65%
add("persen","65 persen","Hasilnya: enam puluh lima persen miring ke kanan. Hampir dua kali lipat dibanding yang ke kiri.",
  f'<rect x="190" y="{300-195}" width="150" height="195" rx="8" fill="{GOLD}" class="growUp d1"/>'
  +T(265,90,0,"65%",48,GOLD,cls="fadeIn d1")+T(265,330,0,"kanan →",24,CREAM,N,cls="fadeIn d1")
  +f'<rect x="460" y="{300-105}" width="150" height="105" rx="8" fill="{MUTED}" class="growUp d2"/>'
  +T(535,180,0,"35%",40,MUTED,cls="fadeIn d2")+T(535,330,0,"← kiri",24,CREAM,N,cls="fadeIn d2")
  +f'<rect x="150" y="300" width="500" height="5" fill="{CREAM}"/>'
  +T(400,50,0,"±2× lipat",30,BRICK,cls="stampIn d3"),tr="rise")
# 4 kandungan & bayi
add("bayi","Sejak bayi","Dugaannya: kebiasaan ini terbentuk sejak dalam kandungan. Di minggu terakhir kehamilan dan pada bayi baru lahir, kepala lebih sering menoleh ke kanan.",
  f'<g transform="translate(250 180)"><g class="pop d1"><ellipse rx="110" ry="120" fill="#5a3a35" stroke="{BRICK}" stroke-width="5"/>'
  f'<g transform="rotate(24)"><circle cy="-30" r="38" fill="{CREAM}"/><path d="M-12-34q5-4 10 0M6-34q5-4 10 0" stroke="{DARK}" stroke-width="3" fill="none"/><ellipse cy="40" rx="44" ry="50" fill="{CREAM}"/></g></g></g>'
  +T(250,335,0,"dalam kandungan",20,CREAM,N,cls="fadeIn d1")
  +baby(540,170,1.3,"d3",right=True)
  +f'<g class="fadeIn d4"><path d="M470 110q-30 -30 -10 -60" stroke="{GOLD}" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
  +T(560,335,0,"bayi baru lahir",20,CREAM,N,cls="fadeIn d3")
  +T(560,70,0,"menoleh kanan",24,GOLD,cls="fadeIn d4"),tr="iris")
# 5 Bangladesh
add("bangladesh","Bangladesh","Studi tahun dua ribu tujuh belas di Bangladesh, tempat ciuman jarang tampil di layar, menemukan pola serupa: lebih dari dua pertiga miring ke kanan.",
  person(240,170,TEAL,.9,"bob")+person(330,170,GOLD,.9,"bob",skirt=True)
  +f'<g transform="translate(560 160)"><g class="pop d2"><rect x="-100" y="-60" width="200" height="120" rx="10" fill="{DARK}" stroke="{MUTED}" stroke-width="5"/>'
  f'<path d="M-40-40L40 40M40-40L-40 40" stroke="{BRICK}" stroke-width="10" stroke-linecap="round"/></g></g>'
  +T(560,255,0,"jarang di layar",22,MUTED,N,cls="fadeIn d2")
  +T(400,320,0,"> 2/3 tetap ke kanan",36,GOLD,cls="zoomIn d4")
  +card(500,14,"Scientific Reports","Karim dkk., 2017",rot=-3,d="d3"),year="2017",tr="pan")
# 6 CTA
add("CTA","CTA","Tapi kenapa manusia berciuman sama sekali? Jawabannya di video Kenapa Manusia Berciuman. Kamu tim kanan atau tim kiri?",
  T(400,52,0,"VERSI LENGKAP",24,GOLD,M,cls="zoomIn")
  +f'<rect x="190" y="74" width="420" height="160" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  +T(400,130,0,"Kenapa Manusia",30,CREAM,cls="fadeIn d1")+T(400,170,0,"Berciuman?",30,CREAM,cls="fadeIn d1")
  +lips(400,205,.5,"d2")
  +f'<g transform="translate(290 300)"><g class="pop d3"><rect x="-90" y="-28" width="180" height="48" rx="24" fill="{GOLD}"/><text y="4" text-anchor="middle" {N} font-size="20" fill="{DARK}">← tim kiri</text></g></g>'
  +f'<g transform="translate(510 300)"><g class="pop d4"><rect x="-90" y="-28" width="180" height="48" rx="24" fill="{TEAL}"/><text y="4" text-anchor="middle" {N} font-size="20" fill="{CREAM}">tim kanan →</text></g></g>'
  +lontar(660,372,.75,"point","slideR","d5",flip=True),tr="iris")

open('scenes-short.html','w').write("\n".join(S))
tot=0
for m in re.findall(r'data-text="([^"]*)"',"\n".join(S)):
    t=html.unescape(m); tot+=len(t); print(len(t), t)
print("total",tot)
