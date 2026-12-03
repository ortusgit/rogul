import sys, re, html; sys.path.insert(0,'../video06-ciuman')
from ciuman_kit import *
S=[]
def add(*a,**k): S.append(scene(len(S)+1,*a,**k))

# 1 hook
add("hook","Hook","Kamu kira berciuman itu naluri semua manusia? Ternyata, di lebih dari separuh budaya dunia, ciuman romantis tidak tercatat.",
  kisspair(400,175,1.05,d="d1",heartd="d2")
  +f'<g transform="translate(400 300)"><g class="stampIn d3"><rect x="-150" y="-34" width="300" height="60" rx="10" fill="none" stroke="{BRICK}" stroke-width="7"/><text y="10" text-anchor="middle" {F} font-size="34" fill="{BRICK}">BUKAN NALURI?</text></g></g>'
  +lontar(640,372,.65,"sign","peek","d4",sign="?",flip=True),tr="zoom")
# 2 168 budaya, 46%
add("persen","46 persen","Tahun dua ribu lima belas, antropolog memeriksa seratus enam puluh delapan budaya. Ciuman romantis hanya ada di empat puluh enam persen.",
  T(300,50,0,"168 budaya diperiksa",24,MUTED,M,cls="fadeIn")
  +dotgrid(257,90,168,77,cols=12,gap=26,r=9)
  +f'<g transform="translate(400 330)"><g class="zoomIn d7"><rect x="-150" y="-34" width="300" height="56" rx="28" fill="{GOLD}"/><text y="6" text-anchor="middle" {F} font-size="30" fill="{DARK}">46% berciuman</text></g></g>'
  +card(500,16,"American Anthropologist","Jankowiak dkk., 2015",rot=3,d="d2"),tr="rise")
# 3 Thonga: menjijikkan
add("thonga","Menjijikkan","Suku Thonga di Afrika selatan menganggap ciuman orang Eropa menjijikkan. Di Trobriand, ciuman dianggap konyol.",
  kisspair(250,190,.85,d="d1",heartd="d2")
  +person(560,200,"#7a5638",.85,"shake")
  +bubble(590,70,200,"“Iih, jorok!”",22,"d2",fill=CREAM,tail="r")
  +T(560,345,0,"Thonga · ±1890",22,GOLD,M,cls="fadeIn d3")
  +lontar(120,372,.6,"lup","peek","d4"),year="Ilustrasi",tr="pan")
# 4 pola: kelas sosial
add("kelas","Kelas sosial","Polanya: pemburu-peramu yang setara jarang berciuman. Masyarakat berkelas sosial rumit, biasanya berciuman.",
  f'<g class="pop d1"><rect x="110" y="110" width="250" height="200" rx="16" fill="{BG2}"/></g>'
  +person(190,190,MUTED,.6,"bob",cls="pop d1")+person(280,190,MUTED,.6,"bob",cls="pop d1",skirt=True)
  +T(235,350,0,"pemburu-peramu",20,CREAM,N,cls="fadeIn d1")+T(235,100,0,"jarang",26,MUTED,cls="fadeIn d2")
  +f'<g class="pop d3"><rect x="440" y="110" width="250" height="200" rx="16" fill="{BG2}"/></g>'
  +"".join(f'<rect x="{475+k*60}" y="{280-k*45}" width="50" height="{30+k*45}" rx="4" fill="{GOLD}" class="growUp d{3+k}"/>' for k in range(3))
  +heart(640,140,.8,BRICK,"pop d6")
  +T(565,350,0,"berkelas sosial",20,CREAM,N,cls="fadeIn d3")+T(565,100,0,"biasanya ya",26,GOLD,cls="fadeIn d5"),tr="rise")
# 5 kera besar
add("kera","Kera besar","Tapi simpanse dan bonobo juga berciuman. Studi Oxford menduga, akarnya sudah ada sejak sekitar dua puluh satu juta tahun lalu.",
  ape(300,170,1.1,d="d1")+ape(500,170,1.1,"#4a3a30",d="d1")+heart(400,110,.8,BRICK,"pop d2")
  +f'<g transform="translate(400 330)"><g class="zoomIn d3"><rect x="-190" y="-32" width="380" height="54" rx="27" fill="{GOLD}"/><text y="6" text-anchor="middle" {F} font-size="28" fill="{DARK}">±21 juta tahun lalu</text></g></g>'
  +card(500,16,"Evolution and Human Behavior","Brindle dkk., 2025",rot=3,d="d4"),tr="iris")
# 6 CTA
add("CTA","CTA","Jadi, naluri atau budaya? Jawabannya di video Kenapa Manusia Berciuman, jam lima sore ini. Tebakanmu yang mana?",
  T(400,52,0,"VERSI LENGKAP · 17.00 WIB",24,GOLD,M,cls="zoomIn")
  +f'<rect x="190" y="74" width="420" height="190" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  +T(400,122,0,"Kenapa Manusia",30,CREAM,cls="fadeIn d1")+T(400,160,0,"Berciuman?",30,CREAM,cls="fadeIn d1")
  +lips(400,215,.7,"d2")
  +f'<g transform="translate(400 322)"><g class="pop d4"><rect x="-180" y="-26" width="360" height="44" rx="22" fill="{GOLD}"/><text y="4" text-anchor="middle" {N} font-size="19" fill="{DARK}">naluri atau budaya? ↓</text></g></g>'
  +lontar(650,372,.8,"point","slideR","d3",flip=True),tr="iris")

open('scenes-short.html','w').write("\n".join(S))
tot=0
for m in re.findall(r'data-text="([^"]*)"',"\n".join(S)):
    t=html.unescape(m); tot+=len(t); print(len(t), t)
print("total",tot)
