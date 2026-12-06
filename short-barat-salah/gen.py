import sys, re, html; sys.path.insert(0,'../video07-kamasutra')
from kama_kit import *
S=[]
def add(*a,**k): S.append(scene(len(S)+1,*a,**k))

def book(x,y,s=1,d="d1",title="KAMA SUTRA",c="#6b2f2a",cls="pop"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="{cls} {d}"><rect x="-70" y="-95" width="140" height="190" rx="8" fill="{c}" stroke="{GOLD}" stroke-width="4"/>'
            f'<rect x="-56" y="-80" width="112" height="160" rx="4" fill="none" stroke="{GOLD}" stroke-width="2"/>'
            f'<text y="-20" text-anchor="middle" {F} font-size="20" fill="{GOLD}">{title.split()[0]}</text>'
            f'<text y="8" text-anchor="middle" {F} font-size="20" fill="{GOLD}">{" ".join(title.split()[1:])}</text>'
            f'<text y="58" text-anchor="middle" {M} font-size="12" fill="{CREAM}">1883</text></g></g>')

def press(x,y,s=1,d="d1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><rect x="-90" y="-10" width="180" height="40" rx="6" fill="#4a3a30"/>'
            f'<rect x="-70" y="-120" width="16" height="115" fill="#4a3a30"/><rect x="54" y="-120" width="16" height="115" fill="#4a3a30"/>'
            f'<rect x="-80" y="-130" width="160" height="18" rx="4" fill="#5d4a3d"/>'
            f'<g class="bob"><rect x="-50" y="-80" width="100" height="26" rx="4" fill="{MUTED}"/></g>'
            f'<rect x="-60" y="-14" width="120" height="8" fill="{CREAM}"/></g></g>')

# 1 hook
add("hook","Hook","Kenapa dunia Barat mengira Kamasutra cuma buku posisi seks? Gara-gara sebuah penerbit palsu.",
  book(270,190,1.0,"d1")
  +f'<g transform="translate(270 190)"><g class="pop d2"><circle r="80" fill="none" stroke="{BRICK}" stroke-width="10"/><path d="M-56-56L56 56" stroke="{BRICK}" stroke-width="10"/></g></g>'
  +T(560,140,0,"“buku seks”?",34,CREAM,cls="fadeIn d2")
  +stamp(560,250,280,"PENERBIT PALSU",BRICK,28,"d3")
  +lontar(700,372,.6,"sign","peek","d4",flip=True,sign="?!"),tr="zoom")

# 2 1883 Kama Shastra Society
add("society","Kama Shastra Society","Tahun seribu delapan ratus delapan puluh tiga, terjemahan Inggrisnya dicetak oleh Kama Shastra Society, perkumpulan rekaan.",
  T(220,110,0,"1883",50,GOLD,cls="zoomIn")
  +press(220,280,1.0,"d1")
  +f'<g transform="translate(540 200)"><g class="pop d2"><rect x="-170" y="-50" width="340" height="110" rx="10" fill="{LEAF}" stroke="{LEAF2}" stroke-width="3"/>'
  f'<text y="-10" text-anchor="middle" {F} font-size="24" fill="{DARK}">The Kama Shastra Society</text>'
  f'<text y="22" text-anchor="middle" {M} font-size="15" fill="#5a423b">of London and Benares</text>'
  f'<text y="46" text-anchor="middle" {M} font-size="13" fill="#5a423b">for private circulation only</text></g></g>'
  +stamp(560,320,190,"REKAAN",BRICK,26,"d4",rot=-8),year="sampul asli (parafrasa)",tr="iris")

# 3 hukum victoria
add("hukum","Hukum Victoria","Hukum kesusilaan Inggris zaman Victoria sangat ketat; pencetaknya bisa dipenjara. Jadi buku ini beredar diam-diam.",
  gentleman(200,170,1.0,"d1")
  +f'<g transform="translate(400 170)"><g class="pop d2"><rect x="-80" y="-80" width="160" height="160" rx="8" fill="none" stroke="{MUTED}" stroke-width="6"/>'
  +"".join(f'<rect x="{-60+k*30}" y="-80" width="8" height="160" fill="{MUTED}"/>' for k in range(5))
  +f'<text y="112" text-anchor="middle" {N} font-size="20" fill="{CREAM}">risiko penjara</text></g></g>'
  +book(620,190,.8,"d3")+f'<g transform="translate(620 190)"><g class="pop d4"><rect x="-105" y="-30" width="210" height="60" rx="8" fill="{DARK}" opacity=".9"/><text y="8" text-anchor="middle" {M} font-size="17" fill="{GOLD}">kalangan terbatas</text></g></g>'
  +T(400,360,0,"Inggris, akhir abad ke-19",18,MUTED,M,cls="fadeIn d4"),year="Ilustrasi",tr="pan")

# 4 dibajak
add("bajak","Dibajak","Hasilnya, ia jadi salah satu buku yang paling banyak dibajak. Buku terlarang yang dibisikkan, cepat dicap cabul.",
  "".join(book(150+k*120,150,.55,f"d{k+1}",c=["#6b2f2a","#4a3a5a","#2f4a3a","#5a4a2a","#3a3a3a"][k]) for k in range(5))
  +T(400,58,0,"EDISI BAJAKAN",24,GOLD,M,cls="zoomIn")
  +"".join(f'<g transform="translate({x} 300)"><g class="pop d{k+3}">{person(0,0,c,.7,"bob")}</g></g>' for k,(x,c) in enumerate([(230,TEAL),(330,GOLD),(470,BRICK)]))
  +bubble(400,240,150,"psst…",20,"d4")
  +stamp(620,300,160,"CABUL?",BRICK,30,"d5"),tr="rise")

# 5 seperlima & tanpa gambar
add("seperlima","Seperlima","Padahal hanya sekitar seperlima isinya soal seks. Dan teks aslinya tidak bergambar sama sekali.",
  f'<g transform="translate(240 190)"><g class="pop d1"><circle r="110" fill="{TEAL}"/>'
  f'<path d="M0 0L0-110A110 110 0 0 1 104.6-34z" fill="{BRICK}"/></g></g>'
  +T(330,100,0,"±1/5",30,CREAM,cls="fadeIn d2")+T(240,340,0,"isi soal seks",20,CREAM,N,cls="fadeIn d2")
  +f'<g transform="translate(570 180)"><g class="pop d3"><rect x="-120" y="-120" width="240" height="220" rx="10" fill="{LEAF}" stroke="{LEAF2}" stroke-width="3"/>'
  +"".join(f'<rect x="-95" y="{-95+k*26}" width="{190 - (k%3)*30}" height="9" rx="4" fill="#a8834a"/>' for k in range(7))
  +'</g></g>'
  +T(570,340,0,"teks asli: tanpa gambar",20,CREAM,N,cls="fadeIn d4")
  +lontar(115,372,.5,"lup","peek","d4"),year="Ilustrasi",tr="zoom")

# 6 1960an
add("enampuluhan","1960-an","Larangannya di Inggris baru berakhir awal tahun enam puluhan, tepat di era revolusi seksual. Citranya pun terkunci: buku seks.",
  T(400,62,0,"1962–1963",44,GOLD,cls="zoomIn")
  +book(250,210,.9,"d1",c="#b5523b")
  +f'<g transform="translate(250 210)"><g class="pop d2"><rect x="-80" y="96" width="160" height="34" rx="17" fill="{TEAL}"/><text y="120" text-anchor="middle" {N} font-size="17" fill="{CREAM}">terbit resmi</text></g></g>'
  +"".join(f'<g transform="translate({x} {y}) rotate({r})"><g class="pop d{d}"><circle r="22" fill="{c}"/><path d="M0-14v28M-14 0h28M-10-10l20 20M10-10l-20 20" stroke="{CREAM}" stroke-width="3"/></g></g>' for x,y,r,c,d in [(480,140,0,LOTUS,3),(620,120,20,GOLD,3),(540,195,-10,TEAL,4),(690,200,10,BRICK,4)])
  +T(590,300,0,"era “revolusi seksual”",22,CREAM,N,cls="fadeIn d4")
  +stamp(590,350,200,"CAP: BUKU SEKS",BRICK,19,"d5",rot=-2),tr="travel")

# 7 CTA
add("CTA","CTA","Isi aslinya jauh lebih luas. Tonton versi lengkapnya: Kamasutra yang sebenarnya.",
  T(400,52,0,"VERSI LENGKAP",24,GOLD,M,cls="zoomIn")
  +f'<rect x="170" y="74" width="460" height="160" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  +T(400,135,0,"Kamasutra yang",32,CREAM,cls="fadeIn d1")+T(400,178,0,"Sebenarnya",32,CREAM,cls="fadeIn d1")
  +lotus(400,226,.45,d="d2")
  +f'<g transform="translate(400 300)"><g class="pop d3"><rect x="-130" y="-28" width="260" height="48" rx="24" fill="{TEAL}"/><text y="4" text-anchor="middle" {N} font-size="21" fill="{CREAM}">tonton sekarang ▶</text></g></g>'
  +lontar(660,372,.75,"point","slideR","d4",flip=True),tr="iris")

open('scenes-short.html','w').write("\n".join(S))
tot=0
for m in re.findall(r'data-text="([^"]*)"',"\n".join(S)):
    t=html.unescape(m); tot+=len(t); print(len(t), t)
print("total",tot)
