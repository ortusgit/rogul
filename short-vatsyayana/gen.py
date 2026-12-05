import sys, re, html; sys.path.insert(0,'../video07-kamasutra')
from kama_kit import *
S=[]
def add(*a,**k): S.append(scene(len(S)+1,*a,**k))

# 1 hook
add("hook","Hook","Penulis buku cinta paling terkenal di dunia mengaku menulisnya sambil hidup sebagai pelajar agama. Siapa dia?",
  scholar(400,150,1.25,"d1")
  +manuscript(400,330,.55,"d2")
  +T(400,50,0,"PENULIS KAMASUTRA",26,GOLD,M,cls="zoomIn d1")
  +lontar(170,372,.7,"sign","peek","d3",sign="?"),year="Ilustrasi",tr="zoom")

# 2 nama
add("nama","Vatsyayana","Namanya Vatsyayana Mallanaga. Hidupnya nyaris tak tercatat, selain namanya di dalam Kamasutra.",
  T(400,90,0,"Vatsyayana",52,GOLD,cls="zoomIn")+T(400,135,0,"Mallanaga",30,CREAM,cls="fadeIn d1")
  +f'<g transform="translate(400 250)"><g class="pop d2"><circle r="80" fill="{BG2}" stroke="{MUTED}" stroke-width="4" stroke-dasharray="10 8"/>'
  f'<text y="24" text-anchor="middle" {F} font-size="80" fill="{MUTED}">?</text></g></g>'
  +T(400,365,0,"biografi: hampir kosong",22,MUTED,N,cls="fadeIn d3"),tr="iris")

# 3 tempat & waktu
add("tempat","Pataliputra","Ia diduga hidup di India utara, mungkin di Pataliputra, kota yang kini bernama Patna, sekitar abad ketiga Masehi.",
  f'<g class="fadeIn d1"><path d="M150 120q80-60 200-40t220 30q40 60-20 120t-120 120q-40 20-60-30t-90-90q-80-20-130-110z" fill="#5a7d4f" opacity=".8"/></g>'
  +f'<g transform="translate(470 170)"><g class="dropIn d2"><path d="M0 0c-14-18-20-26-20-36a20 20 0 0 1 40 0c0 10-6 18-20 36z" fill="{BRICK}"/><circle cy="-36" r="7" fill="{CREAM}"/></g></g>'
  +T(470,230,0,"Pataliputra",28,CREAM,cls="fadeIn d3")+T(470,262,0,"(kini Patna)",20,MUTED,N,cls="fadeIn d3")
  +T(400,350,0,"± abad ke-3 Masehi",30,GOLD,cls="zoomIn d4"),year="peta ilustrasi",tr="travel")

# 4 perangkum
add("rangkum","Perangkum","Ia bukan penemu. Menurut tradisi, ilmu ini dulu seratus ribu bab, lalu disusutkan berkali-kali. Vatsyayana meringkasnya lagi.",
  pill(250,110,220,"100.000 bab",MUTED,DARK,24,"d1")
  +pill(400,190,220,"150 bab",GOLD,DARK,24,"d2")
  +pill(560,270,170,"36 bab",BRICK,CREAM,26,"d3")
  +arrowh(290,140,340,170,CREAM,"d2",4)+arrowh(470,215,520,250,CREAM,"d3",4)
  +T(560,330,0,"versi Vatsyayana",20,CREAM,N,cls="fadeIn d4")
  +lontar(150,372,.65,"lup","peek","d4"),tr="pan")

# 5 kurtisan
add("kurtisan","Pesanan kurtisan","Satu bagian sumbernya bahkan konon ditulis atas permintaan para kurtisan, perempuan penghibur kelas atas di Pataliputra.",
  "".join(person(250+k*150,175,c,.95,"bob",skirt=True,cls=f"pop d{k+1}") for k,c in enumerate([BRICK,GOLD,TEAL]))
  +leafpage(430,75,300,"d4","bagian 6: para kurtisan",20)
  +T(400,355,0,"menurut tradisi teks",20,MUTED,M,cls="fadeIn d5"),year="Ilustrasi",tr="rise")

# 6 penutup buku
add("selibat","Renungan","Di akhir bukunya ia menulis: buku ini disusun saat ia hidup sebagai pelajar agama, bukan sekadar untuk memuaskan nafsu.",
  f'<g transform="translate(400 160) rotate(-1)"><g class="pop d1"><rect x="-230" y="-100" width="460" height="200" rx="10" fill="{LEAF}" stroke="{LEAF2}" stroke-width="3"/>'
  f'<text y="-50" text-anchor="middle" {F} font-style="italic" font-size="24" fill="{DARK}">"…bukan sekadar alat</text>'
  f'<text y="-15" text-anchor="middle" {F} font-style="italic" font-size="24" fill="{DARK}">untuk memuaskan hasrat."</text>'
  f'<text y="40" text-anchor="middle" {M} font-size="14" fill="#5a423b">Kamasutra, ayat penutup (terj. Burton 1883)</text></g></g>'
  +lotus(400,330,.6,d="d3")
  +lontar(670,372,.65,"lup","peek","d3",flip=True),tr="zoom")

# 7 CTA
add("CTA","CTA","Lalu apa isi buku itu? Tonton versi lengkapnya: Kamasutra yang sebenarnya.",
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
