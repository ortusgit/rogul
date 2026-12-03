import sys, re, html; sys.path.insert(0,'.')
from ciuman_kit import *
from texts import TX
TXT = dict(TX)
S=[]
def add(sid,title,body,**k):
    S.append(scene(len(S)+1,sid,title,TXT[sid],body,**k))
def pill(x,y,w,txt,fill=GOLD,col=DARK,size=24,d="d3",cls="zoomIn"):
    return (f'<g transform="translate({x} {y})"><g class="{cls} {d}"><rect x="{-w/2}" y="-30" width="{w}" height="52" rx="26" fill="{fill}"/>'
            f'<text y="5" text-anchor="middle" {F} font-size="{size}" fill="{col}">{txt}</text></g></g>')
def stamp(x,y,w,txt,c=BRICK,size=34,d="d3",rot=-6):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><g class="stampIn {d}"><rect x="{-w/2}" y="-36" width="{w}" height="64" rx="10" fill="none" stroke="{c}" stroke-width="7"/>'
            f'<text y="10" text-anchor="middle" {F} font-size="{size}" fill="{c}">{txt}</text></g></g>')
def tree():
    # pohon keluarga primata sederhana
    br = [("manusia",120),("simpanse",230),("bonobo",340),("gorila",450),("orangutan",560),("gibbon",670)]
    out=[f'<g class="fadeIn d1"><path d="M395 330V270M200 270H600" stroke="{MUTED}" stroke-width="5" fill="none"/></g>']
    for k,(n,x) in enumerate(br):
        c = GOLD if n in ("manusia","simpanse","bonobo","orangutan") else MUTED
        out.append(f'<g class="fadeIn d{min(6,k+1)}"><path d="M{x} 110V{200+abs(395-x)//10}H395" stroke="{MUTED}" stroke-width="4" fill="none"/>'
                   f'<circle cx="{x}" cy="100" r="16" fill="{c}"/><text x="{x}" y="76" text-anchor="middle" {N} font-size="17" fill="{CREAM}">{n}</text></g>')
    return "".join(out)

# 1 hook
add("hook","Hook",
  kisspair(400,190,1.2,d="d1",heartd="d2")
  +"".join(germ(250+k*75,320-(k%2)*30,.9,[TEAL,SKY,GOLD][k%3],f"d{min(6,k+2)}") for k in range(5))
  +stamp(620,90,220,"JIJIK?",d="d3",rot=8)+stamp(170,90,220,"CINTA?",TEAL,d="d4",rot=-8),tr="zoom")
# 2 janji
ic=lambda x,d,body,lab: f'<g transform="translate({x} 170)"><g class="pop {d}"><circle r="70" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>{body}</g></g>'+T(x,282,0,lab,22,CREAM,N,cls=f"fadeIn {d}")
add("janji","Janji isi",
  ic(190,"d1",ape(0,-14,.55,anim="none"),"kera berciuman?")
  +ic(400,"d2",tablet(0,0,.6),"ciuman pertama")
  +ic(610,"d3",T(0,18,0,"?",70,GOLD),"kenapa kita?")
  +T(400,60,0,"Di akhir video kamu akan tahu…",26,GOLD,cls="fadeIn")
  +lontar(80,372,.8,"wave","peek","d4"),tr="pan")
# 3 definisi
add("definisi","Definisi",
  T(400,60,0,"CIUMAN =",34,GOLD,M,cls="zoomIn")
  +"".join(f'<g transform="translate(400 {125+k*62})"><g class="slideL d{k+1}"><rect x="-260" y="-26" width="520" height="48" rx="12" fill="{BG2}"/><text x="-235" y="7" {N} font-size="22" fill="{CREAM}">{t}</text></g></g>' for k,t in enumerate(["✓ mulut ke mulut","✓ tidak agresif","✗ tanpa memindahkan makanan"]))
  +card(560,300,"Evolution and Human Behavior","Brindle, Talbot & West, 2025",rot=-2,d="d4")
  +lontar(90,372,.75,"lup","peek","d3"),year="2025",tr="rise")
# 4 kera
add("kera","Kera berciuman",
  ape(190,170,.95,d="d1")+ape(330,170,.95,"#4a3a30",d="d2")+ape(560,170,1.0,"#b5672f",d="d3")
  +heart(260,105,.7,BRICK,"pop d2")
  +T(260,320,0,"simpanse · bonobo",22,CREAM,N,cls="fadeIn d2")+T(560,320,0,"orangutan",22,CREAM,N,cls="fadeIn d3")
  +f'<path d="M0 360h800v20H0z" fill="#3d5a3a"/>',bg="#24301f",tr="travel")
# 5 pohon + 10 juta
add("pohon","Pohon keluarga",
  tree()+pill(400,350,330,"model × 10.000.000",TEAL,CREAM,24,"d6")
  +lontar(735,372,.6,"point","peek","d5",flip=True),tr="pan")
# 6 21,5-16,9 juta
add("jutatahun","21 juta tahun",
  f'<rect x="80" y="200" width="640" height="10" rx="5" fill="{MUTED}"/>'
  +"".join(f'<g class="fadeIn d{min(6,k+1)}"><rect x="{x-2}" y="188" width="4" height="34" fill="{CREAM}"/><text x="{x}" y="250" text-anchor="middle" {M} font-size="16" fill="{MUTED}">{t}</text></g>' for k,(x,t) in enumerate([(110,"25 jt"),(226,"20 jt"),(342,"15 jt"),(458,"10 jt"),(574,"5 jt"),(690,"kini")]))
  +f'<rect x="191" y="180" width="107" height="50" rx="8" fill="{GOLD}" opacity=".55" class="fadeIn d3"/>'
  +T(245,160,0,"21,5–16,9 jt",28,GOLD,cls="zoomIn d3")
  +ape(245,60,.5,d="d4")+heart(298,40,.5,BRICK,"pop d5")
  +person(690,120,TEAL,.5,"bob",cls="pop d5")
  +T(400,330,0,"leluhur kera besar sudah berciuman?",26,CREAM,cls="fadeIn d5"),year="± 21 juta tahun lalu",tr="zoom")
# 7 neanderthal
add("neanderthal","Neanderthal",
  person(270,170,"#8a6440",1,"bob",head="#e0c9a6")+person(530,170,TEAL,1,"bob",skirt=True)
  +f'<g transform="translate(270 140)"><path d="M-36-30q36-22 72 0" stroke="#5a3a25" stroke-width="10" fill="none"/></g>'
  +"".join(germ(360+k*40,110+(k%2)*30,.8,[TEAL,SKY,GOLD][k%3],f"d{k+2}") for k in range(3))
  +T(270,350,0,"Neanderthal",22,CREAM,N,cls="fadeIn d1")+T(530,350,0,"Homo sapiens",22,CREAM,N,cls="fadeIn d1")
  +T(400,60,0,"mikroba mulut yang sama",26,GOLD,cls="fadeIn d3"),year="Ilustrasi",bg="#2a2420",tr="pan")
# 8 tunggu (pertanyaan menggantung ±25%)
add("tunggu","Tunggu dulu",
  T(400,120,0,"NALURI?",64,CREAM,cls="zoomIn")
  +f'<path class="strike d2" d="M250 100 L550 100" stroke="{BRICK}" stroke-width="10" stroke-linecap="round"/>'
  +T(400,220,0,"tunggu dulu…",40,GOLD,cls="fadeIn d3")
  +lontar(400,372,1.1,"sign","pop","d3",sign="!"),bg="#22182a",tr="iris")
# 9 survei 168
add("survei","168 budaya",
  globe(260,190,130,"d1")
  +"".join(f'<g transform="translate({190+(k%6)*28} {140+(k//6)*28})"><g class="pop d{min(6,2+k//4)}"><circle r="6" fill="{CREAM}"/></g></g>' for k,_ in enumerate(range(18)))
  +T(560,150,0,"168",86,GOLD,cls="zoomIn d2")+T(560,195,0,"budaya diperiksa",24,CREAM,N,cls="fadeIn d2")
  +card(460,240,"American Anthropologist","Jankowiak, Volsche & Garcia, 2015",rot=-2,d="d4"),year="2015",tr="travel")
# 10 46%
add("persen","46 persen",
  dotgrid(80,70,168,77,cols=14,gap=24,r=8)
  +T(600,150,0,"46%",90,GOLD,cls="zoomIn d5")+T(600,195,0,"ciuman romantis",24,CREAM,N,cls="fadeIn d5")
  +T(600,260,0,"54% tidak tercatat",24,MUTED,N,cls="fadeIn d6"),tr="rise")
# 11 jijik
add("jijik","Menjijikkan",
  kisspair(200,200,.85,d="d1",heartd="d2")
  +person(430,200,"#7a5638",.8,"shake")+person(530,210,"#6b4a35",.7,"shake",skirt=True)+person(630,200,"#8a6440",.75,"shake")
  +bubble(470,70,200,"“Iih, jorok!”",22,"d2",fill=CREAM,tail="l")
  +bubble(640,110,190,"“Konyol!”",22,"d4",fill=GOLD,tail="r")
  +T(530,345,0,"Thonga · Mehinaku · Trobriand",20,GOLD,M,cls="fadeIn d3"),year="Ilustrasi",tr="pan")
# 12 arktik
add("arktik","Arktik",
  f'<path d="M0 300q200-40 400 0t400 0v80H0z" fill="#dfe8ee"/>'
  +f'<g class="pop d1"><path d="M110 300a70 60 0 0 1 140 0z" fill="#f4f8fb" stroke="#9fb4c2" stroke-width="3"/><path d="M165 300v-26a15 15 0 0 1 30 0v26z" fill="#9fb4c2"/></g>'
  +person(360,215,BRICK,.75,"bob",cls="pop d2")+person(430,215,SKY,.75,"bob",cls="pop d2",skirt=True)+heart(395,150,.6,BRICK,"pop d3")
  +T(620,140,0,"9 / 11",64,DARK,cls="zoomIn d3")+T(620,185,0,"masyarakat Arktik berciuman",20,DARK,N,cls="fadeIn d3")
  +f'<circle cx="700" cy="60" r="24" fill="{GOLD}" class="fadeIn"/>',bg="#7fa7c4",tr="travel")
# 13 kelas
add("kelas","Kelas sosial",
  f'<g class="pop d1"><rect x="90" y="90" width="270" height="220" rx="16" fill="{BG2}"/></g>'
  +person(180,180,MUTED,.6,"bob",cls="pop d1")+person(270,180,MUTED,.6,"bob",cls="pop d1",skirt=True)
  +T(225,345,0,"setara",22,CREAM,N,cls="fadeIn d1")+T(225,80,0,"jarang",26,MUTED,cls="fadeIn d2")
  +f'<g class="pop d2"><rect x="440" y="90" width="270" height="220" rx="16" fill="{BG2}"/></g>'
  +f'<path class="fadeIn d3" d="M480 290h190l-30-60h-130zM510 230h130l-25-50h-80zM535 180h80l-40-60z" fill="{GOLD}" stroke="{BG2}" stroke-width="4"/>'
  +heart(660,120,.7,BRICK,"pop d5")
  +T(575,345,0,"berkelas sosial",22,CREAM,N,cls="fadeIn d3")+T(575,80,0,"biasanya ya",26,GOLD,cls="fadeIn d4"),tr="rise")
# 14 subscribe
sid,stitle,_,sbody = subscribe_scene("")
add("subscribe","Subscribe",sbody+T(470,300,0,"fakta tabu berikutnya ↓",22,MUTED,N,cls="fadeIn d3"),tr="iris")
# 15 sejarah (South Asia)
add("sejarah","Teks Asia Selatan",
  f'<g transform="translate(400 180)"><g class="pop d1"><rect x="-230" y="-70" width="460" height="140" rx="12" fill="#e8d6b0"/>'
  +"".join(f'<rect x="-200" y="{-48+k*22}" width="{380-(k%3)*60}" height="6" rx="3" fill="#a88a5a"/>' for k in range(5))+'</g></g>'
  +T(400,320,0,"± 3.500 tahun lalu?",34,GOLD,cls="zoomIn d2")
  +T(400,60,0,"dulu dianggap yang tertua",24,MUTED,N,cls="fadeIn d2")
  +lontar(700,372,.7,"lup","peek","d3",flip=True),year="± 1500 SM",tr="travel")
# 16 tablet
add("tablet","Lempeng Mesopotamia",
  tablet(250,180,1.6,"d1")
  +T(560,140,0,"± 4.500",64,GOLD,cls="zoomIn d2")+T(560,185,0,"tahun lalu",26,CREAM,N,cls="fadeIn d2")
  +card(450,240,"Science","Arbøll & Rasmussen, 2023",rot=-2,d="d3")
  +stamp(250,330,240,"+1.000 TAHUN",BRICK,26,"d4",rot=-4),year="± 2500 SM",bg="#3a2a1c",tr="zoom")
# 17 mesopotamia
add("mesopotamia","Romantis & keluarga",
  f'<path d="M0 300h800v80H0z" fill="#8a6a40"/>'
  +f'<g class="fadeIn d1"><path d="M560 300v-140h40v-30h40v-30h40v200z" fill="#b08850"/><path d="M560 160h160" stroke="#7a5a30" stroke-width="4"/></g>'
  +kisspair(170,220,.7,d="d1",heartd="d2")
  +person(330,225,GOLD,.6,"bob",cls="pop d3")+child(385,240,TEAL,"bob","pop d3")
  +T(170,345,0,"romantis",20,CREAM,N,cls="fadeIn d2")+T(355,345,0,"keluarga",20,CREAM,N,cls="fadeIn d3")
  +T(400,60,0,"tidak lahir di satu tempat?",26,GOLD,cls="fadeIn d4"),year="Ilustrasi",bg="#c8904f",tr="pan")
# 18 herpes
add("herpes","bu'shanu",
  tablet(200,170,1.1,"d1",rot=4)
  +f'<g transform="translate(470 170)"><g class="pop d2"><circle r="70" fill="{CREAM}"/>'
  f'<g class="eyes"><circle cx="-22" cy="-16" r="6" fill="{DARK}"/><circle cx="22" cy="-16" r="6" fill="{DARK}"/></g>'
  f'<path d="M-24 28q24 -12 48 0" stroke="{DARK}" stroke-width="5" fill="none"/><circle cx="24" cy="34" r="8" fill="{BRICK}" class="blink"/></g></g>'
  +T(470,290,0,"bu'shanu ≈ herpes?",28,GOLD,cls="fadeIn d3")
  +stamp(640,80,200,"JANGAN MENTAH",BRICK,20,"d4",rot=6)
  +lontar(700,372,.65,"sign","peek","d4",sign="!",flip=True),tr="rise")
# 19 kenapa (pertanyaan menggantung ±60%)
add("kenapa","Kenapa?",
  T(400,130,0,"KENAPA KITA",56,CREAM,cls="zoomIn")+T(400,200,0,"BERCIUMAN?",56,GOLD,cls="zoomIn d1")
  +"".join(f'<g transform="translate({220+k*180} 290)"><g class="pop d{k+2}"><circle r="34" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/><text y="12" text-anchor="middle" {F} font-size="34" fill="{GOLD}">{k+1}</text></g></g>' for k in range(3))
  +f'<g transform="translate(580 290)"><g class="fadeIn d5"><text x="40" y="-30" {N} font-size="18" fill="{BRICK}">agak jorok!</text></g></g>',bg="#22182a",tr="iris")
# 20 menilai
add("menilai","Teori 1: menilai",
  T(400,50,0,"TEORI 1 · menilai pasangan",26,GOLD,M,cls="fadeIn")
  +person(230,190,GOLD,.95,"bob",skirt=True)+person(360,190,TEAL,.95,"bob")
  +f'<g transform="translate(300 115)"><g class="pop d2"><circle r="28" fill="none" stroke="{GOLD}" stroke-width="5"/><path d="M20 20l20 20" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/></g></g>'
  +T(590,140,0,"± 900",56,CREAM,cls="zoomIn d2")+T(590,180,0,"responden",22,MUTED,N,cls="fadeIn d2")
  +pill(590,250,250,"♀ lebih penting",BRICK,CREAM,22,"d3")
  +card(470,300,"Archives of Sexual Behavior","Wlodarski & Dunbar, 2013",rot=-2,d="d4"),tr="pan")
# 21 ciuman pertama
add("pertama","Tes rasa",
  kisspair(260,190,1,d="d1",heartd="d2")
  +f'<g transform="translate(560 170)"><g class="pop d2"><rect x="-120" y="-90" width="240" height="180" rx="14" fill="{CREAM}"/>'
  +f'<text y="-50" text-anchor="middle" {F} font-size="22" fill="{DARK}">ciuman pertama</text>'
  +f'<text x="-90" y="0" {N} font-size="22" fill="{TEAL}">☑ lanjut</text><text x="-90" y="45" {N} font-size="22" fill="{BRICK}">☐ ilfil</text></g></g>'
  +lontar(720,372,.6,"point","peek","d3",flip=True),tr="zoom")
# 22 merekat
add("merekat","Teori 2: merekatkan",
  T(400,50,0,"TEORI 2 · merekatkan hubungan",26,GOLD,M,cls="fadeIn")
  +f'<rect x="200" y="{300-180}" width="130" height="180" rx="8" fill="{GOLD}" class="growUp d1"/>'
  +T(265,350,0,"kualitas ciuman",20,CREAM,N,cls="fadeIn d1")+T(265,105,0,"berkaitan ✓",24,GOLD,cls="fadeIn d2")
  +f'<rect x="470" y="{300-40}" width="130" height="40" rx="8" fill="{MUTED}" class="growUp d2"/>'
  +T(535,350,0,"frekuensi seks",20,CREAM,N,cls="fadeIn d2")+T(535,235,0,"tidak ✗",24,MUTED,cls="fadeIn d3")
  +f'<rect x="160" y="300" width="480" height="5" fill="{CREAM}"/>'
  +heart(700,130,.9,BRICK,"beat"),tr="rise")
# 23 hormon
add("hormon","Hormon",
  T(400,50,0,"15 pasangan · Lafayette College",22,MUTED,M,cls="fadeIn")
  +f'<g transform="translate(250 190)"><g class="pop d1"><rect x="-120" y="-90" width="240" height="180" rx="16" fill="{BG2}"/>'
  +f'<text y="-50" text-anchor="middle" {F} font-size="26" fill="{CREAM}">kortisol</text><text y="30" text-anchor="middle" {F} font-size="64" fill="{TEAL}">↓</text>'
  +f'<text y="75" text-anchor="middle" {N} font-size="18" fill="{MUTED}">pria &amp; wanita</text></g></g>'
  +f'<g transform="translate(550 190)"><g class="pop d3"><rect x="-120" y="-90" width="240" height="180" rx="16" fill="{BG2}"/>'
  +f'<text y="-50" text-anchor="middle" {F} font-size="26" fill="{CREAM}">oksitosin</text><text y="30" text-anchor="middle" {F} font-size="64" fill="{GOLD}">↑</text>'
  +f'<text y="75" text-anchor="middle" {N} font-size="18" fill="{MUTED}">hanya pria</text></g></g>'
  +lontar(400,372,.6,"lup","peek","d4"),year="2009",tr="pan")
# 24 suap
add("suap","Teori 3: menyuap",
  T(400,50,0,"TEORI 3 · dugaan",26,GOLD,M,cls="fadeIn")
  +person(270,200,GOLD,1,"bob",skirt=True)+child(420,230,SKY,"bob","pop d2")
  +f'<g class="fadeIn d2"><path d="M300 170q50-30 100 30" stroke="{GOLD}" stroke-width="5" fill="none" stroke-dasharray="8 8"/><circle cx="350" cy="150" r="9" fill="#c9a27e"/></g>'
  +stamp(620,140,230,"BELUM TERBUKTI",BRICK,24,"d4",rot=8)
  +lontar(640,372,.6,"sign","peek","d3",sign="?",flip=True),year="Ilustrasi",tr="iris")
# 25 bakteri
add("bakteri","80 juta bakteri",
  lips(400,190,1.6,"d1")
  +"".join(germ(160+(k*97)%500,90+(k*53)%220,.9,[TEAL,SKY,GOLD,BRICK][k%4],f"d{min(7,1+k//2)}") for k in range(12))
  +pill(400,330,420,"± 80 juta bakteri / 10 detik",GOLD,DARK,24,"d4")
  +card(560,10,"Microbiome 2, 41","Kort dkk., 2014",rot=3,d="d5"),tr="zoom")
# 26 miring
add("miring","Miring ke kanan",
  kisspair(260,190,1.05,d="d1",heartd="d2",tilt=20)
  +T(560,150,0,"± 2/3",70,GOLD,cls="zoomIn d2")+T(560,195,0,"miring ke kanan",24,CREAM,N,cls="fadeIn d2")
  +baby(560,280,.7,"d3")
  +card(80,10,"Nature 421, 711","Güntürkün, 2003",rot=-3,d="d4"),tr="pan")
# 27 jawaban
add("jawaban","Keduanya",
  f'<g transform="translate(220 170)"><g class="pop d1"><circle r="100" fill="{BG2}" stroke="{TEAL}" stroke-width="5"/></g></g>'
  +ape(220,140,.7,d="d1")+T(220,310,0,"biologi",26,TEAL,cls="fadeIn d1")
  +f'<g transform="translate(580 170)"><g class="pop d2"><circle r="100" fill="{BG2}" stroke="{GOLD}" stroke-width="5"/></g></g>'
  +globe(580,170,70,"d2")+T(580,310,0,"budaya",26,GOLD,cls="fadeIn d2")
  +T(400,185,0,"+",64,CREAM,cls="zoomIn d3")
  +T(400,60,0,"KEDUANYA",40,CREAM,cls="stampIn d4"),tr="iris")
# 28 catatan
add("catatan","Catatan jujur",
  f'<g transform="translate(400 180) rotate(-2)"><g class="pop"><rect x="-260" y="-120" width="520" height="240" rx="6" fill="{CREAM}"/>'
  f'<text x="-230" y="-75" {F} font-size="28" fill="{BRICK}">Catatan jujur</text>'
  f'<text x="-230" y="-25" {N} font-size="19" fill="{DARK}">• data etnografi banyak dari awal abad ke-20</text>'
  f'<text x="-230" y="15" {N} font-size="19" fill="{DARK}">• model evolusi: data primata masih terbatas</text>'
  f'<text x="-230" y="55" {N} font-size="19" fill="{DARK}">• teori "menyuap": belum terbukti</text>'
  f'<text x="-230" y="95" {M} font-size="14" fill="#5a423b">naskah DRAF · menunggu tinjauan ahli</text></g></g>'
  +lontar(700,372,.7,"lup","peek","d2",flip=True),tr="rise")
# 29 pustaka
refs=[("Brindle dkk. 2025","Evolution and Human Behavior"),("Jankowiak dkk. 2015","American Anthropologist"),("Arbøll & Rasmussen 2023","Science"),
      ("Wlodarski & Dunbar 2013","Arch. Sexual Behavior"),("Kort dkk. 2014","Microbiome"),("Güntürkün 2003","Nature")]
add("pustaka","Daftar pustaka",
  T(400,45,0,"Daftar Pustaka",30,GOLD,cls="fadeIn")
  +"".join(card(70+(k%3)*230,80+(k//3)*120,j,a,rot=(-2 if k%2 else 2),d=f"d{k+1}") for k,(a,j) in enumerate(refs))
  +T(400,340,0,"lengkap di deskripsi ↓",22,CREAM,N,cls="fadeIn d6"),tr="pan")
# 30 komentar
add("komentar","Komentar",
  bubble(300,110,340,"Di keluargaku: biasa 😊",22,"d1",fill=CREAM)
  +bubble(500,210,340,"Di keluargaku: tabu 🙈",22,"d2",fill=GOLD,tail="r")
  +T(400,320,0,"tulis di kolom komentar ↓",26,CREAM,cls="fadeIn d3")
  +lontar(110,372,.8,"point","peek","d3"),tr="zoom")
# 31 penutup (ruang layar akhir)
add("penutup","Penutup",
  T(400,60,0,"SABTU 17.00 WIB",24,GOLD,M,cls="fadeIn")
  +T(400,115,0,"Kamasutra: bukan buku posisi",34,CREAM,cls="zoomIn d1")
  +f'<g class="fadeIn d3"><rect x="90" y="160" width="300" height="170" rx="12" fill="none" stroke="{MUTED}" stroke-width="3" stroke-dasharray="10 8"/>'
  f'<rect x="440" y="160" width="270" height="170" rx="12" fill="none" stroke="{MUTED}" stroke-width="3" stroke-dasharray="10 8"/></g>'
  +lontar(745,372,.7,"wave","peek","d2",flip=True),tr="iris")

open('scenes.html','w').write("\n".join(S))
print(len(S),"adegan")
