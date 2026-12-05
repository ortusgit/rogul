import sys, re, html; sys.path.insert(0,'.')
from kama_kit import *
import importlib.util as _u; _s=_u.spec_from_file_location("texts7","texts.py"); _m=_u.module_from_spec(_s); _s.loader.exec_module(_m); TX=_m.TX
TXT = dict(TX)
S=[]
def add(sid,title,body,**k):
    S.append(scene(len(S)+1,sid,title,TXT[sid],body,**k))
NIGHT="#22182a"
def stars(n=14,seed=3):
    out=""
    for k in range(n):
        x=(k*137+seed*53)%760+20; y=(k*71+seed*29)%160+20
        out+=f'<g transform="translate({x} {y})"><g class="pop d{1+k%6}"><circle r="{2+(k%3)}" fill="{CREAM}" opacity=".85"/></g></g>'
    return out
labels7=["dasar","seks","calon istri","istri","istri orang","kurtisan","ramuan"]

# 1 hook
add("hook","Hook",
  manuscript(400,190,1.35,"d1")
  +T(400,70,0,"KAMASUTRA",60,GOLD,cls="zoomIn d1")
  +stamp(230,320,300,"BUKU SEKS?",BRICK,34,"d3",rot=-7)
  +stamp(560,320,270,"BUKAN CUMA",TEAL,28,"d5",rot=6)
  +lontar(755,372,.55,"sign","peek","d4",sign="?",flip=True),tr="zoom")
# 2 janji
add("janji","Janji isi",
  T(400,60,0,"Di akhir video kamu akan tahu…",26,GOLD,cls="fadeIn")
  +icon_circle(190,175,"d1",scholar(0,-20,.55,"d1"),"siapa penulisnya?",66)
  +icon_circle(400,175,"d2",T(0,24,0,"7",72,GOLD),"isi 7 bagian",66)
  +icon_circle(610,175,"d3",gentleman(0,-20,.55,"d3"),"kenapa salah paham?",66)
  +lontar(80,372,.8,"wave","peek","d4"),tr="pan")
# 3 asal
add("asal","Asal-usul",
  f'<g class="fadeIn d1"><path d="M120 110q90-60 220-40t230 30q40 60-20 120t-120 120q-40 20-60-30t-90-90q-80-20-160-110z" fill="#5a7d4f" opacity=".75"/></g>'
  +f'<g transform="translate(440 160)"><g class="dropIn d2"><path d="M0 0c-14-18-20-26-20-36a20 20 0 0 1 40 0c0 10-6 18-20 36z" fill="{BRICK}"/><circle cy="-36" r="7" fill="{CREAM}"/></g></g>'
  +T(440,200,0,"India utara",22,CREAM,N,cls="fadeIn d2")
  +manuscript(640,300,.5,"d3",open_=True)
  +T(200,300,0,"± abad ke-3 M",34,GOLD,cls="zoomIn d3")
  +T(200,340,0,"Vatsyayana Mallanaga",22,SKY,N,cls="fadeIn d4"),year="Sanskerta",tr="travel")
# 4 kata
add("kata","Kama + Sutra",
  T(250,120,0,"KAMA",60,BRICK,cls="zoomIn d1")+T(250,165,0,"hasrat · cinta · kenikmatan",20,CREAM,N,cls="fadeIn d1")
  +T(400,125,0,"+",50,CREAM,cls="fadeIn d2")
  +T(560,120,0,"SUTRA",60,GOLD,cls="zoomIn d2")+T(560,165,0,"benang · kalimat ringkas",20,CREAM,N,cls="fadeIn d2")
  +f'<path class="fadeIn d3" d="M120 240q70-30 140 0t140 0 140 0 140 0" stroke="{GOLD}" stroke-width="5" fill="none"/>'
  +pill(400,320,460,"≈ rangkuman tentang kenikmatan",TEAL,CREAM,24,"d4")
  +heart(130,240,.6,BRICK,"pop d3"),tr="iris")
# 5 trivarga
add("trivarga","3 tujuan hidup",
  three(400,200,78,d0=1)
  +T(150,60,0,"kebajikan",20,TEAL,N,cls="fadeIn d1")+T(650,60,0,"kemakmuran",20,GOLD,N,cls="fadeIn d2")+T(400,360,0,"kenikmatan",20,BRICK,N,cls="fadeIn d3")
  +lontar(720,372,.6,"point","peek","d4",flip=True),year="trivarga",tr="zoom")
# 6 kutipan (+ trivarga)
add("kutipan","Seimbang",
  three(170,200,52,d0=1)
  +T(170,355,0,"dharma · artha · kama",18,CREAM,N,cls="fadeIn d2")
  +f'<g transform="translate(530 170) rotate(-1)"><g class="pop d2"><rect x="-230" y="-100" width="460" height="200" rx="10" fill="{LEAF}" stroke="{LEAF2}" stroke-width="3"/>'
  f'<text y="-45" text-anchor="middle" {F} font-style="italic" font-size="22" fill="{DARK}">"Dalam keadaan apa pun, satu tujuan</text>'
  f'<text y="-12" text-anchor="middle" {F} font-style="italic" font-size="22" fill="{DARK}">tidak boleh merugikan dua lainnya."</text>'
  f'<text y="45" text-anchor="middle" {M} font-size="13" fill="#5a423b">Kamasutra 1.2.1 (parafrasa)</text></g></g>'
  +T(530,320,0,"kebajikan · kemakmuran · kenikmatan",20,GOLD,N,cls="fadeIn d3")
  +lontar(745,372,.6,"lup","peek","d4",flip=True),year="tiga tujuan hidup",tr="rise")
# 7 struktur
add("struktur","7 · 36 · 1.250",
  T(180,130,0,"7",90,GOLD,cls="zoomIn d1")+T(180,170,0,"bagian",22,CREAM,N,cls="fadeIn d1")
  +T(400,130,0,"36",90,GOLD,cls="zoomIn d2")+T(400,170,0,"bab",22,CREAM,N,cls="fadeIn d2")
  +T(620,130,0,"1.250",70,GOLD,cls="zoomIn d3")+T(620,170,0,"ayat",22,CREAM,N,cls="fadeIn d3")
  +T(400,280,0,"berapa bagian soal seks?",34,CREAM,cls="fadeIn d4")
  +lontar(400,372,.75,"sign","pop","d5",sign="?"),tr="pan")
# 8 satu
add("satu","Hanya 1",
  sevenbook(400,300,hi=(2,),d0=1,w=84,h=190,labels=labels7)
  +stamp(400,52,240,"HANYA 1",BRICK,36,"d5",rot=-4),tr="zoom")
# 9 bulan
add("bulan","Cahaya bulan",
  stars(16)+moon(640,80,1.1,"d1")
  +f'<rect x="0" y="300" width="800" height="80" fill="#3a2723"/><rect x="0" y="292" width="800" height="12" fill="#5a423b"/>'
  +person(340,170,TEAL,1,"bob",cls="slideL d2")+person(430,175,GOLD,.95,"bob",skirt=True,cls="slideR d2")
  +bubble(250,80,150,"bintang itu…",18,"d3",fill=CREAM)
  +f'<g class="fadeIn d4"><path d="M380 150l120-90" stroke="{CREAM}" stroke-width="3" stroke-dasharray="6 6"/></g>'
  +lontar(740,372,.55,"wave","peek","d5",flip=True),bg=NIGHT,year="bagian 2, bab 10",tr="travel")
# 10 bagian1
add("bagian1","Bagian 1",
  pill(130,50,180,"BAGIAN 1",GOLD,DARK,22,"d1")
  +person(400,160,TEAL,1.15,"bob",cls="pop d1")
  +f'<g transform="translate(400 115)"><path d="M-36-22q36-28 72 0" stroke="#5a3a25" stroke-width="8" fill="none"/></g>'
  +bubble(600,110,200,"nagaraka",22,"d2",fill=CREAM,tail="l")
  +leafpage(190,170,220,"d2","tujuan hidup",18,-3)+leafpage(190,240,220,"d3","cara belajar",18,2)+leafpage(190,310,220,"d4","keseharian",18,-2)
  +T(600,300,0,"pria kota terpelajar",22,CREAM,N,cls="fadeIn d4")
  +f'<g class="fadeIn d5"><rect x="440" y="320" width="330" height="44" rx="22" fill="{BG2}" stroke="{GOLD}" stroke-width="2"/><text x="605" y="349" text-anchor="middle" {N} font-size="18" fill="{GOLD}">+ 64 keterampilan: ♪ 💃 🍲 🌸 🦜</text></g>',tr="pan")
# 11 seni
add("seni","64 seni",
  T(400,62,0,"64 keterampilan",40,GOLD,cls="zoomIn")
  +icon_circle(130,170,"d1",T(0,16,0,"♪",54,GOLD),"menyanyi",48)
  +icon_circle(265,170,"d2",T(0,14,0,"💃",44,GOLD),"menari",48)
  +icon_circle(400,170,"d3",T(0,14,0,"🍲",44,GOLD),"memasak",48)
  +icon_circle(535,170,"d4",T(0,14,0,"🌸",44,GOLD),"parfum",48)
  +icon_circle(670,170,"d5",T(0,16,0,"?",54,GOLD),"teka-teki",48)
  +parrot(330,320,.6,"d6")+bubble(450,300,150,"halo, Tuan!",18,"d6",fill=CREAM),tr="rise")
# 12 harian
add("harian","Rutinitas",
  f'<g transform="translate(180 220)"><g class="pop d1"><path d="M-90 0h180v40q0 50-90 50t-90-50z" fill="{SKY}"/><rect x="-100" y="-8" width="200" height="14" rx="7" fill="{CREAM}"/></g></g>'
  +"".join(f'<g transform="translate({150+k*30} 180)"><g class="steam d{1+k}"><circle r="8" fill="{CREAM}" opacity=".5"/></g></g>' for k in range(3))
  +T(180,345,0,"mandi tiap hari",20,CREAM,N,cls="fadeIn d1")
  +f'<g transform="translate(400 220)"><g class="pop d2"><rect x="-10" y="-60" width="20" height="90" rx="6" fill="{MUTED}"/><path d="M-30-60h60l-8-30h-44z" fill="{CREAM}"/></g></g>'
  +T(400,345,0,"rapikan janggut",20,CREAM,N,cls="fadeIn d2")
  +f'<g transform="translate(620 220)"><g class="pop d3"><rect x="-30" y="-40" width="60" height="80" rx="14" fill="{LOTUS}"/><rect x="-10" y="-62" width="20" height="24" fill="{GOLD}"/></g></g>'
  +lotus(670,170,.4,d="d4")
  +T(620,345,0,"wewangian",20,CREAM,N,cls="fadeIn d3")
  +T(400,60,0,"bersih = menarik",30,GOLD,cls="zoomIn d4"),tr="pan")
# 13 gantung1
add("gantung1","Tunggu",
  T(400,120,0,"yang paling mengejutkan…",40,CREAM,cls="zoomIn")
  +T(400,190,0,"nasihat untuk pengantin baru",30,GOLD,cls="fadeIn d2")
  +heart(400,270,1.1,BRICK,"pop d3")
  +lontar(620,372,.9,"sign","pop","d3",sign="!"),bg="#22182a",tr="iris")
# 14 bagian3
add("bagian3","Bagian 3",
  pill(130,50,180,"BAGIAN 3",GOLD,DARK,22,"d1")
  +person(260,190,TEAL,1.05,"bob",cls="slideL d1")+person(540,190,GOLD,1.05,"bob",skirt=True,cls="slideR d1")
  +f'<g transform="translate(330 200)"><g class="pop d2"><path d="M0 0c-6-10-30-10-20 10l20 18 20-18c10-20-14-20-20-10z" fill="{BRICK}"/></g></g>'
  +bubble(400,95,300,"mencari · melamar · memperlakukan",17,"d3",fill=CREAM)
  +lotus(400,340,.6,d="d4"),tr="travel")
# 15 tigamalam
add("tigamalam","3 malam",
  stars(12,5)+moon(180,80,.75,"d1")+moon(400,64,.75,"d2")+moon(620,80,.75,"d3")
  +f'<rect x="200" y="290" width="400" height="22" rx="8" fill="#7a5638" class="fadeIn d2"/>'
  +person(330,180,TEAL,.95,"bob",cls="slideL d3")+person(470,180,GOLD,.95,"bob",skirt=True,cls="slideR d3")
  +bubble(250,150,140,"cerita…",18,"d4",fill=CREAM)+bubble(560,150,140,"kamu?",18,"d5",fill=CREAM,tail="r")
  +pill(400,355,380,"3 malam: kenalan dulu, tanpa seks",GOLD,DARK,20,"d5"),bg=NIGHT,year="bagian 3, bab 2",tr="zoom")
# 16 lembut
add("lembut","Awal yang lembut",
  f'<g transform="translate(400 160) rotate(1)"><g class="pop d1"><rect x="-250" y="-100" width="500" height="200" rx="10" fill="{LEAF}" stroke="{LEAF2}" stroke-width="3"/>'
  f'<text y="-40" text-anchor="middle" {F} font-style="italic" font-size="25" fill="{DARK}">"Perempuan butuh awal yang lembut."</text>'
  f'<text y="5" text-anchor="middle" {N} font-size="19" fill="{DARK}">didekati dengan paksa → bisa membenci hubungan</text>'
  f'<text y="60" text-anchor="middle" {M} font-size="13" fill="#5a423b">Kamasutra 3.2 (terj. Burton 1883, parafrasa)</text></g></g>'
  +stamp(400,330,240,"TANPA PAKSA",TEAL,30,"d3",rot=-3)
  +lontar(700,372,.65,"lup","peek","d3",flip=True),tr="rise")
# 17 subscribe
add("subscribe","Subscribe",subscribe_scene(TXT["subscribe"])[3],tr="iris")
# 18 bagian4
add("bagian4","Bagian 4",
  pill(130,50,180,"BAGIAN 4",GOLD,DARK,22,"d1")
  +f'<g transform="translate(400 210)"><g class="pop d1"><path d="M-120 0l120-90 120 90z" fill="{BRICK}"/><rect x="-95" y="0" width="190" height="120" fill="{LEAF}"/><rect x="-20" y="50" width="40" height="70" fill="#7a5638"/></g></g>'
  +person(220,200,GOLD,.9,"bob",skirt=True,cls="pop d2")
  +f'<g transform="translate(590 200)"><g class="pop d3"><circle r="34" fill="{GOLD}"/><text y="12" text-anchor="middle" {F} font-size="34" fill="{DARK}">₹</text></g></g>'
  +T(590,260,0,"keuangan",20,CREAM,N,cls="fadeIn d3")
  +pill(400,355,360,"janda boleh menikah lagi",TEAL,CREAM,22,"d4"),tr="pan")
# 19 bagian56
add("bagian56","Bagian 5 & 6",
  pill(200,50,240,"BAGIAN 5",GOLD,DARK,22,"d1")+pill(600,50,240,"BAGIAN 6",GOLD,DARK,22,"d3")
  +person(150,190,TEAL,.85,"bob",cls="pop d1")+person(270,190,GOLD,.85,"bob",skirt=True,cls="pop d1")
  +stamp(210,335,180,"JAUHI",BRICK,30,"d2",rot=-6)
  +f'<path d="M400 90v260" stroke="{MUTED}" stroke-width="3" stroke-dasharray="8 8"/>'
  +"".join(person(520+k*80,190,c,.8,"bob",skirt=True,cls=f"pop d{3+k}") for k,c in enumerate([BRICK,GOLD,TEAL]))
  +T(600,330,0,"para kurtisan",22,CREAM,N,cls="fadeIn d4"),tr="zoom")
# 20 bagian7
add("bagian7","Bagian 7",
  pill(130,50,180,"BAGIAN 7",GOLD,DARK,22,"d1")
  +f'<g transform="translate(330 220)"><g class="pop d1"><path d="M-40-70h80l-10 30q60 30 40 100h-140q-20-70 40-100z" fill="#5a7d4f"/><rect x="-46" y="-86" width="92" height="20" rx="6" fill="{MUTED}"/></g></g>'
  +"".join(f'<g transform="translate({300+k*30} 120)"><g class="steam d{1+k}"><circle r="10" fill="{SKY}" opacity=".5"/></g></g>' for k in range(3))
  +f'<g transform="translate(520 200)"><g class="pop d2"><circle r="40" fill="{GOLD}"/><circle r="22" fill="{BRICK}"/><path d="M0-40v-30" stroke="{CREAM}" stroke-width="4"/></g></g>'
  +stamp(560,320,320,"CATATAN SEJARAH",BRICK,26,"d3",rot=4),tr="iris")
# 21 gantung2
add("gantung2","Lalu kenapa?",
  sevenbook(400,250,hi=(2,),d0=1,w=60,h=140,dim_others=True)
  +T(400,60,0,"kenapa cuma ingat posisi?",36,CREAM,cls="zoomIn d2")
  +f'<g class="fadeIn d4"><rect x="230" y="285" width="340" height="50" rx="10" fill="{DARK}"/><text x="400" y="318" text-anchor="middle" {M} font-size="20" fill="{GOLD}">penerbitan rahasia · Inggris</text></g>'
  +lontar(700,372,.7,"lup","peek","d4",flip=True),bg="#1f1a24",tr="travel")
# 22 burton
add("burton","1883",
  gentleman(250,170,1.15,"d1")
  +T(250,350,0,"Richard Burton",24,CREAM,N,cls="fadeIn d1")
  +T(560,110,0,"1883",80,GOLD,cls="zoomIn d2")
  +f'<g transform="translate(560 220)"><g class="pop d3"><rect x="-80" y="-50" width="160" height="110" rx="6" fill="#7a2e22"/><text y="0" text-anchor="middle" {F} font-size="22" fill="{GOLD}">KAMA</text><text y="28" text-anchor="middle" {F} font-size="22" fill="{GOLD}">SUTRA</text></g></g>'
  +T(560,320,0,"terjemahan Inggris pertama",22,CREAM,N,cls="fadeIn d4")
  +stamp(600,180,300,"private circulation only",BRICK,18,"d5",rot=-8),year="Ilustrasi",bg="#2a2420",tr="pan")
# 23 sarjana
add("sarjana","Penerjemah",
  scholar(170,170,1,"d1")+scholar(330,170,1,"d2",c=TEAL,turban=CREAM)
  +T(170,345,0,"B. L. Indraji",20,CREAM,N,cls="fadeIn d1")+T(330,345,0,"S. P. Bhide",20,CREAM,N,cls="fadeIn d2")
  +gentleman(505,180,.85,"d3",c="#3a5a3a",hat=False)+T(505,345,0,"F. Arbuthnot",18,CREAM,N,cls="fadeIn d3")
  +gentleman(690,180,.85,"d4")+T(690,345,0,"Burton (penyunting)",18,GOLD,N,cls="fadeIn d4")
  +T(250,50,0,"penerjemah",26,GOLD,M,cls="fadeIn d2"),year="Ilustrasi",tr="rise")
# 24 rahasia
add("rahasia","Dicetak diam-diam",
  f'<g transform="translate(300 200) rotate(-4)"><g class="pop d1"><rect x="-130" y="-120" width="260" height="230" rx="8" fill="#7a2e22" stroke="{GOLD}" stroke-width="4"/>'
  f'<text y="-60" text-anchor="middle" {F} font-size="24" fill="{GOLD}">The Kama Sutra</text>'
  f'<text y="-10" text-anchor="middle" {M} font-size="13" fill="{CREAM}">Kama Shastra Society</text>'
  f'<text y="40" text-anchor="middle" {M} font-size="13" fill="{CREAM}">for private circulation only</text></g></g>'
  +stamp(560,130,260,"TERLARANG",BRICK,36,"d3",rot=8)
  +f'<g transform="translate(580 270)"><g class="pop d4"><path d="M-30 20q0-50 30-50t30 50z" fill="none" stroke="{MUTED}" stroke-width="8"/><rect x="-44" y="18" width="88" height="66" rx="10" fill="{GOLD}"/></g></g>'
  +T(300,355,0,"1883 · London",20,MUTED,M,cls="fadeIn d2"),year="Ilustrasi",bg="#1f1a24",tr="zoom")
# 25 suara
add("suara","Suara perempuan",
  person(200,180,GOLD,1.05,"bob",skirt=True,cls="pop d1")
  +bubble(200,70,180,"Berhenti!",26,"d1",fill=CREAM)
  +arrowh(310,150,420,150,CREAM,"d2",5)
  +f'<g transform="translate(600 150)"><g class="pop d3"><rect x="-170" y="-70" width="340" height="140" rx="16" fill="{MUTED}" opacity=".85"/>'
  f'<text y="-30" text-anchor="middle" {N} font-size="15" fill="{DARK}">"She continually utters words</text>'
  f'<text y="-6" text-anchor="middle" {N} font-size="15" fill="{DARK}">expressive of prohibition,</text>'
  f'<text y="18" text-anchor="middle" {N} font-size="15" fill="{DARK}">sufficiency, or desire</text>'
  f'<text y="42" text-anchor="middle" {N} font-size="15" fill="{DARK}">of liberation…"</text></g></g>'
  +card(470,270,"Redeeming the Kamasutra","Doniger, 2016",rot=-2,d="d4"),tr="pan")
# 26 penulis
add("penulis","Penulisnya",
  scholar(260,170,1.2,"d1")
  +manuscript(260,340,.55,"d2")
  +f'<g transform="translate(560 170) rotate(1)"><g class="pop d2"><rect x="-200" y="-90" width="400" height="180" rx="10" fill="{LEAF}" stroke="{LEAF2}" stroke-width="3"/>'
  f'<text y="-30" text-anchor="middle" {F} font-style="italic" font-size="21" fill="{DARK}">"…disusun saat hidup sebagai</text>'
  f'<text y="0" text-anchor="middle" {F} font-style="italic" font-size="21" fill="{DARK}">pelajar agama, dalam renungan"</text>'
  f'<text y="50" text-anchor="middle" {M} font-size="13" fill="#5a423b">ayat penutup (terj. Burton, parafrasa)</text></g></g>'
  +lotus(560,320,.55,d="d4"),year="Ilustrasi",tr="travel")
# 27 jawaban
add("jawaban","Seni hidup",
  T(400,60,0,"SENI HIDUP",46,GOLD,cls="stampIn")
  +icon_circle(200,190,"d1",heart(0,8,1.1,BRICK,"beat"),"mencintai",66)
  +icon_circle(400,190,"d2",f'<path d="M-40 10l40-34 40 34v34h-80z" fill="{LEAF}"/>',"berumah tangga",66)
  +icon_circle(600,190,"d3",lotus(0,22,.7,d="d3"),"menikmati hidup",66)
  +T(400,350,0,"tanpa merusak kebajikan & penghidupan",22,CREAM,N,cls="fadeIn d4"),tr="zoom")
# 28 catatan
add("catatan","Catatan jujur",
  f'<g transform="translate(400 180) rotate(-2)"><g class="pop"><rect x="-270" y="-120" width="540" height="240" rx="6" fill="{CREAM}"/>'
  f'<text x="-240" y="-75" {F} font-size="28" fill="{BRICK}">Catatan jujur</text>'
  f'<text x="-240" y="-25" {N} font-size="19" fill="{DARK}">• tanggal & penulis tidak pasti</text>'
  f'<text x="-240" y="15" {N} font-size="19" fill="{DARK}">• tiap terjemahan bisa beda makna</text>'
  f'<text x="-240" y="55" {N} font-size="19" fill="{DARK}">• banyak isi mencerminkan nilai zamannya</text>'
  f'<text x="-240" y="95" {M} font-size="14" fill="#5a423b">naskah DRAF · menunggu tinjauan ahli</text></g></g>'
  +lontar(710,372,.7,"lup","peek","d2",flip=True),tr="rise")
# 29 pustaka
refs=[("Vatsyayana, terj. Burton 1883","The Kama Sutra (Gutenberg)"),("Doniger & Kakar 2002","Kamasutra, Oxford World's Classics"),("Britannica","Kamasutra"),
      ("Doniger 2016","Redeeming the Kamasutra"),("Wikipedia","Kama Sutra"),("Psychology Today 2024","An Outline of the Kama Sutra")]
add("pustaka","Daftar pustaka",
  T(400,45,0,"Daftar Pustaka",30,GOLD,cls="fadeIn")
  +"".join(card(70+(k%3)*230,80+(k//3)*120,j,a,rot=(-2 if k%2 else 2),d=f"d{k+1}") for k,(a,j) in enumerate(refs))
  +T(400,340,0,"lengkap di deskripsi ↓",22,CREAM,N,cls="fadeIn d6"),tr="pan")
# 30 komentar
add("komentar","Komentar",
  bubble(290,110,360,"3 malam kenalan dulu 🌙",21,"d1",fill=CREAM)
  +bubble(510,210,360,"64 keterampilan 🎵",21,"d2",fill=GOLD,tail="r")
  +T(400,320,0,"tulis di kolom komentar ↓",26,CREAM,cls="fadeIn d3")
  +lontar(110,372,.8,"point","peek","d3"),tr="zoom")
# 31 penutup (ruang layar akhir)
add("penutup","Penutup",
  T(400,50,0,"SELASA 17.00 WIB",24,GOLD,M,cls="fadeIn")
  +T(400,100,0,"Kimia jatuh cinta: dopamin → oksitosin",30,CREAM,cls="zoomIn d1")
  +T(400,140,0,"sambil menunggu: tonton Sejarah Ciuman ↓",20,MUTED,N,cls="fadeIn d2")
  +f'<g class="fadeIn d3"><rect x="90" y="165" width="300" height="170" rx="12" fill="none" stroke="{MUTED}" stroke-width="3" stroke-dasharray="10 8"/>'
  f'<rect x="440" y="165" width="270" height="170" rx="12" fill="none" stroke="{MUTED}" stroke-width="3" stroke-dasharray="10 8"/></g>'
  +lontar(745,372,.7,"wave","peek","d2",flip=True),tr="iris")

import os
AV={f[:-4] for f in os.listdir('audio_by')} if os.path.isdir('audio_by') else None
if os.environ.get('FILTER') and AV: S=[x for x in S if re.search(r'data-id="([^"]+)"',x).group(1) in AV]
open('scenes.html','w').write("\n".join(S))
print(len(S),"adegan")
