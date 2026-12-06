import sys, re, html; sys.path.insert(0,'../video07-kamasutra')
from kama_kit import *
S=[]
def add(*a,**k): S.append(scene(len(S)+1,*a,**k))

# ikon sederhana (digambar di sekitar 0,0; r<=50)
HAMMER=f'<g transform="rotate(-35)"><rect x="-5" y="-10" width="10" height="56" rx="4" fill="{LEAF2}"/><rect x="-24" y="-30" width="48" height="22" rx="5" fill="{MUTED}"/></g>'
FLASK=f'<path d="M-10-36h20v22l22 40q4 10-8 10h-48q-12 0-8-10l22-40z" fill="{CREAM}"/><path d="M-22 14h44l6 10q2 8-8 8h-40q-10 0-8-8z" fill="{TEAL}"/><circle cx="-4" cy="20" r="4" fill="{CREAM}"/>'
PUZZLE=f'<text y="22" text-anchor="middle" {F} font-size="64" fill="{GOLD}">?</text><text x="-26" y="-14" text-anchor="middle" {F} font-size="28" fill="{CREAM}">?</text>'
NOTE=f'<path d="M-8 22V-30l30-8v46" stroke="{CREAM}" stroke-width="6" fill="none"/><ellipse cx="-16" cy="24" rx="12" ry="9" fill="{CREAM}"/><ellipse cx="14" cy="10" rx="12" ry="9" fill="{CREAM}"/>'
POT=f'<rect x="-34" y="-6" width="68" height="34" rx="10" fill="{BRICK}"/><rect x="-40" y="-12" width="80" height="10" rx="5" fill="{MUTED}"/><path d="M-12-22q6-10 0-20M8-22q6-10 0-20" stroke="{CREAM}" stroke-width="4" fill="none" class="steam"/>'
BOTTLE=f'<rect x="-8" y="-40" width="16" height="16" rx="3" fill="{GOLD}"/><path d="M-26-22h52q6 0 6 8v40q0 10-10 10h-44q-10 0-10-10v-40q0-8 6-8z" fill="{LOTUS}" opacity=".85"/>'
FLOWER=f'<circle r="10" fill="{GOLD}"/>'+"".join(f'<ellipse transform="rotate({a})" cy="-22" rx="11" ry="16" fill="{LOTUS}"/>' for a in range(0,360,60))+f'<circle r="10" fill="{GOLD}"/>'
HOUSE=f'<path d="M-40 0l40-36 40 36z" fill="{BRICK}"/><rect x="-30" y="0" width="60" height="38" fill="{CREAM}"/><rect x="-8" y="14" width="16" height="24" fill="{LEAF2}"/>'
SWORD=f'<g transform="rotate(40)"><rect x="-4" y="-46" width="8" height="64" rx="3" fill="{MUTED}"/><rect x="-18" y="16" width="36" height="7" rx="3" fill="{GOLD}"/><rect x="-4" y="22" width="8" height="18" rx="3" fill="{LEAF2}"/></g>'
CIPHER=f'<rect x="-40" y="-30" width="80" height="60" rx="8" fill="{LEAF}"/><text y="-4" text-anchor="middle" {M} font-size="18" fill="{DARK}">#@%&amp;</text><text y="20" text-anchor="middle" {M} font-size="18" fill="{DARK}">*?!$</text>'

# 1 hook
add("hook","Hook","Buku cinta paling terkenal di dunia menyuruhmu belajar pertukangan, kimia, dan teka-teki. Serius.",
  T(400,52,0,"KAMASUTRA:",30,GOLD,cls="zoomIn")+T(400,88,0,"belajarlah…",24,CREAM,N,cls="fadeIn d1")
  +icon_circle(230,190,"d1",HAMMER,"pertukangan",58)
  +icon_circle(400,190,"d2",FLASK,"kimia",58)
  +icon_circle(570,190,"d3",PUZZLE,"teka-teki",58)
  +lontar(690,372,.6,"sign","peek","d4",flip=True,sign="!?"),tr="zoom")

# 2 daftar 64
add("daftar","64 seni","Kamasutra bagian pertama memuat enam puluh empat seni yang patut dipelajari, termasuk oleh perempuan.",
  manuscript(250,210,.85,"d1",open_=True)
  +f'<g transform="translate(540 160)"><g class="zoomIn d2"><circle r="92" fill="{GOLD}"/><text y="26" text-anchor="middle" {F} font-size="86" fill="{DARK}">64</text></g></g>'
  +T(540,295,0,"seni (kalā)",28,CREAM,cls="fadeIn d3")
  +T(400,350,0,"Bagian 1, bab 3",20,MUTED,M,cls="fadeIn d4"),year="Kamasutra 1.3",tr="iris")

# 3 wajar
add("wajar","Yang wajar","Ada yang wajar: menyanyi, menari, memasak, membuat parfum, merangkai bunga.",
  T(400,50,0,"YANG WAJAR",26,TEAL,M,cls="zoomIn")
  +icon_circle(170,150,"d1",NOTE,"menyanyi",50)
  +icon_circle(400,150,"d2",POT,"memasak",50)
  +icon_circle(630,150,"d3",BOTTLE,"parfum",50)
  +icon_circle(285,280,"d4",FLOWER,"merangkai bunga",48,ly=355)
  +f'<g transform="translate(515 240)"><g class="pop d4">{person(0,0,LOTUS,.7,"wiggle",skirt=True)}</g></g>'+T(515,355,0,"menari",20,CREAM,N,cls="fadeIn d4"),tr="pan")

# 4 tak terduga
add("kejutan","Tak terduga","Ada yang tak terduga: arsitektur, ilmu pedang, sandi rahasia, sampai mengajari burung beo bicara.",
  T(400,50,0,"YANG TAK TERDUGA",26,BRICK,M,cls="zoomIn")
  +icon_circle(170,150,"d1",HOUSE,"arsitektur",50)
  +icon_circle(400,150,"d2",SWORD,"ilmu pedang",50)
  +icon_circle(630,150,"d3",CIPHER,"sandi rahasia",50)
  +parrot(400,300,1.0,"d4")+bubble(560,262,180,"halo, sayang!",19,"d5")
  +T(400,372,0,"no. 42: mengajari burung bicara",18,MUTED,M,cls="fadeIn d5"),tr="rise")

# 5 mandiri
add("mandiri","Bisa mandiri","Untuk apa? Kata teksnya, perempuan yang menguasainya bisa menghidupi diri sendiri, bahkan di negeri asing.",
  globe(570,160,105,"d2")
  +f'<g transform="translate(250 165)"><g class="slideL d1">{person(0,0,BRICK,1.0,"bob",skirt=True)}</g></g>'
  +f'<g transform="translate(330 110)"><g class="pop d3"><circle r="26" fill="{GOLD}"/><text y="9" text-anchor="middle" {F} font-size="26" fill="{DARK}">$</text></g></g>'
  +leafpage(400,300,420,"d4","“…menghidupi dirinya sendiri”",18)
  +T(400,368,0,"Kamasutra 1.3 (terj. Burton 1883)",16,MUTED,M,cls="fadeIn d4"),year="Ilustrasi",tr="travel")

# 6 pria
add("pria","Pria","Pria yang menguasainya, cepat memikat hati. Daya tarik versi Kamasutra: wawasan dan keterampilan.",
  kisspair(260,220,1.0,TEAL,LOTUS,6,"d1","d2")
  +pill(570,130,280,"wawasan",GOLD,DARK,28,"d3")+pill(570,215,280,"keterampilan",TEAL,CREAM,28,"d4")
  +T(570,290,0,"> sekadar penampilan",22,CREAM,N,cls="fadeIn d5")
  +lontar(700,372,.6,"lup","peek","d5",flip=True),tr="zoom")

# 7 CTA
add("CTA","CTA","Kamu jago yang mana? Tulis di komentar, lalu tonton versi lengkapnya: Kamasutra yang sebenarnya.",
  bubble(400,46,360,"aku jago …",22,"d0")
  +f'<rect x="170" y="90" width="460" height="150" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  +T(400,140,0,"VERSI LENGKAP",20,GOLD,M,cls="fadeIn d1")
  +T(400,180,0,"Kamasutra yang",30,CREAM,cls="fadeIn d1")+T(400,218,0,"Sebenarnya",30,CREAM,cls="fadeIn d1")
  +f'<g transform="translate(400 296)"><g class="pop d3"><rect x="-130" y="-28" width="260" height="48" rx="24" fill="{TEAL}"/><text y="4" text-anchor="middle" {N} font-size="21" fill="{CREAM}">tonton sekarang ▶</text></g></g>'
  +lontar(660,372,.75,"point","slideR","d4",flip=True),tr="iris")

open('scenes-short.html','w').write("\n".join(S))
tot=0
for m in re.findall(r'data-text="([^"]*)"',"\n".join(S)):
    t=html.unescape(m); tot+=len(t); print(len(t), t)
print("total",tot)
