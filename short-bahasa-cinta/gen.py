import sys, re, html; sys.path.insert(0,'../kit')
from kit import *
S=[]
def add(*a,**k): S.append(scene(len(S)+1,*a,**k))
# ikon lima "bahasa cinta"
def ico(kind):
    if kind=="sentuh":  # dua tangan
        return (f'<rect x="-16" y="-6" width="32" height="30" rx="10" fill="{CREAM}"/>'
                + "".join(f'<rect x="{x}" y="-28" width="7" height="28" rx="3.5" fill="{CREAM}"/>' for x in (-16,-7,2,11))
                + f'<rect x="12" y="0" width="22" height="8" rx="4" fill="{CREAM}" transform="rotate(-35 14 4)"/>')
    if kind=="puji":    # gelembung bicara
        return f'<path d="M-30-20h60a8 8 0 0 1 8 8v26a8 8 0 0 1-8 8h-34l-14 12v-12h-12a8 8 0 0 1-8-8v-26a8 8 0 0 1 8-8z" fill="{CREAM}"/><path d="M-16-2h32M-16 8h20" stroke="{DARK}" stroke-width="4" stroke-linecap="round"/>'
    if kind=="hadiah":
        return f'<rect x="-26" y="-12" width="52" height="38" rx="4" fill="{BRICK}"/><rect x="-30" y="-22" width="60" height="14" rx="3" fill="{BRICK}"/><path d="M0-22v48" stroke="{GOLD}" stroke-width="7"/><path d="M0-22c-12-16-26-6-12 0M0-22c12-16 26-6 12 0" stroke="{GOLD}" stroke-width="5" fill="none"/>'
    if kind=="waktu":
        return f'<circle r="28" fill="{CREAM}"/><path d="M0-16v16l12 8" stroke="{DARK}" stroke-width="5" stroke-linecap="round" fill="none"/>'
    if kind=="bantu":   # piring & spatula
        return (f'<path d="M-26-4h52v14a20 20 0 0 1-20 20h-12a20 20 0 0 1-20-20z" fill="{CREAM}"/><rect x="-32" y="-10" width="64" height="8" rx="4" fill="{GOLD}"/>'
                f'<path d="M-10-18c-6-8 6-10 0-18M6-18c-6-8 6-10 0-18" stroke="{CREAM}" stroke-width="3" fill="none" stroke-linecap="round"/>')
LANG=[("sentuh","Sentuhan"),("puji","Pujian"),("hadiah","Hadiah"),("waktu","Waktu bersama"),("bantu","Bantuan")]
def ring(xs,y,r=44,lab=True,dd=True,col=BG2):
    out=""
    for k,((kind,name),x) in enumerate(zip(LANG,xs)):
        d=f"d{min(5,k+1)}" if dd else ""
        out+=f'<g transform="translate({x} {y})"><g class="pop {d}"><circle r="{r}" fill="{col}" stroke="{GOLD}" stroke-width="4"/>{ico(kind)}</g></g>'
        if lab: out+=T(x,y+r+24,0,name,16,CREAM,N,cls=f"fadeIn {d}")
    return out
XS=[160,280,400,520,640]
# 1 hook
add("hook","Hook","Sentuhan, pujian, hadiah, waktu bersama, atau bantuan. Apa bahasa cintamu? Ternyata, ilmuwan bilang teori ini nyaris tanpa bukti.",
  T(400,62,0,"5 bahasa cinta",40,CREAM,cls="zoomIn")+ring(XS,175,40)
  +f'<g transform="translate(400 300)"><g class="stampIn d5"><rect x="-150" y="-34" width="300" height="62" rx="10" fill="none" stroke="{BRICK}" stroke-width="7"/><text y="10" text-anchor="middle" {F} font-size="30" fill="{BRICK}">terbukti?</text></g></g>',
  tr="zoom")
# 2 asal buku
add("buku","Asal teori","Teori ini lahir dari buku konselor pernikahan Gary Chapman, tahun seribu sembilan ratus sembilan puluh dua, dan laris jutaan eksemplar.",
  f'<rect width="800" height="380" fill="#3a2723"/>'
  +f'<g transform="translate(300 190) rotate(-5)"><g class="zoomIn"><rect x="-95" y="-130" width="190" height="260" rx="8" fill="{BRICK}"/><rect x="-95" y="-130" width="20" height="260" fill="#8f3e2c"/>'
  +f'<text y="-60" text-anchor="middle" {F} font-size="58" fill="{CREAM}">5</text><text y="-10" text-anchor="middle" {N} font-size="20" fill="{CREAM}">bahasa</text><text y="16" text-anchor="middle" {N} font-size="20" fill="{CREAM}">cinta</text>'
  +f'<g transform="translate(0 70)">{heart(0,0,.9,GOLD)}</g></g></g>'
  +T(560,120,0,"Gary Chapman",28,CREAM,cls="fadeIn d1")+T(560,155,0,"konselor pernikahan",16,GOLD,M,cls="fadeIn d1")
  +f'<g transform="translate(560 215)"><g class="pop d2"><rect x="-70" y="-28" width="140" height="50" rx="12" fill="{GOLD}"/><text y="8" text-anchor="middle" {N} font-size="26" fill="{DARK}">1992</text></g></g>'
  +T(560,285,0,"laris jutaan eksemplar",18,CREAM,M,cls="fadeIn d3")
  +lontar(665,372,.9,"lup","peek","d3",flip=True),tr="travel")
# 3 tinjauan ilmiah
add("tinjau","Diuji ilmuwan","Tahun dua ribu dua puluh empat, psikolog Emily Impett dan rekan meninjau penelitian yang ada. Klaim utama Chapman tidak didukung data.",
  f'<rect width="800" height="380" fill="#2f201c"/>'
  +f'<g transform="translate(400 80)"><g class="zoomIn"><rect x="-210" y="-42" width="420" height="78" rx="4" fill="{CREAM}"/><rect x="-210" y="-42" width="420" height="8" fill="{BRICK}"/>'
  +f'<text y="-6" text-anchor="middle" font-family="Fraunces,serif" font-style="italic" font-weight="600" font-size="19" fill="{DARK}">Current Directions in Psychological Science</text>'
  +f'<text y="22" text-anchor="middle" {M} font-size="14" fill="#5a423b">Impett, Park &amp; Muise · 2024</text></g></g>'
  +f'<g transform="translate(400 225)"><g class="pop d2"><circle r="62" fill="{BRICK}"/><path d="M-26-26l52 52M26-26l-52 52" stroke="{CREAM}" stroke-width="12" stroke-linecap="round"/></g></g>'
  +T(400,330,0,"klaim utama tidak didukung data",22,GOLD,M,cls="fadeIn d3")
  +lontar(560,290,.9,"sign","pop","d2",sign="!"),tr="pan")
# 4 temuan
add("temuan","Temuan","Kebanyakan orang tidak punya satu bahasa utama, kita menghargai kelimanya. Dan pasangan yang bahasa cintanya cocok tidak terbukti lebih bahagia.",
  T(400,50,0,"bukan satu, tapi kelimanya",28,CREAM,cls="zoomIn")
  +ring(XS,130,36,lab=False)
  +"".join(heart(x,82,.45,BRICK,f"pop d{min(5,k+2)}") for k,x in enumerate(XS))
  +person(190,230,TEAL,.55,"sway")+person(610,230,GOLD,.55,"sway",skirt=True)
  +f'<g transform="translate(400 270)"><g class="pop d3"><text y="0" text-anchor="middle" {F} font-size="40" fill="{CREAM}">cocok</text><text y="44" text-anchor="middle" {F} font-size="40" fill="{BRICK}">≠ lebih bahagia</text></g></g>',
  tr="rise")
# 5 gizi seimbang
plate=f'<circle r="120" fill="{CREAM}"/><circle r="104" fill="none" stroke="{MUTED}" stroke-width="3"/>'
cols=[TEAL,GOLD,BRICK,SKY,"#8fae5d"]
import math
seg=""
for k,c in enumerate(cols):
    a0=-90+k*72; a1=a0+72
    p=lambda a:(98*math.cos(math.radians(a)),98*math.sin(math.radians(a)))
    (x0,y0),(x1,y1)=p(a0),p(a1)
    seg+=f'<path class="pop d{k+1}" d="M0 0L{x0:.1f} {y0:.1f}A98 98 0 0 1 {x1:.1f} {y1:.1f}z" fill="{c}" stroke="{CREAM}" stroke-width="4"/>'
add("gizi","Gizi seimbang","Peneliti mengusulkan perumpamaan baru: cinta itu seperti gizi seimbang. Hubungan butuh semua nutrisinya, bukan cuma satu menu favorit.",
  f'<rect width="800" height="380" fill="#2a3b2e"/>'
  +f'<g transform="translate(300 200)"><g class="zoomIn">{plate}{seg}</g></g>'
  +f'<path d="M140 90v220M128 90v40M152 90v40M128 130h24" stroke="{MUTED}" stroke-width="6" stroke-linecap="round" fill="none"/>'
  +T(560,140,0,"gizi seimbang",34,CREAM,cls="fadeIn d1")
  +T(560,180,0,"semua nutrisi cinta",17,GOLD,M,cls="fadeIn d2")
  +lontar(600,350,1.0,"point","slideR","d3",flip=True),tr="zoom")
# 6 CTA
add("CTA","CTA","Jadi, apa yang paling bikin kamu merasa dicintai? Tulis di komentar, dan ikuti Kamasastra.",
  T(400,62,0,"Kamu merasa dicintai saat...",28,CREAM,cls="zoomIn")
  +f'<g transform="translate(400 180)"><g class="pop d1"><path d="M-170-60h340a16 16 0 0 1 16 16v86a16 16 0 0 1-16 16h-250l-36 30v-30h-54a16 16 0 0 1-16-16v-86a16 16 0 0 1 16-16z" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  +f'<text y="8" text-anchor="middle" {N} font-size="30" fill="{GOLD}" class="blink">tulis di komentar</text></g></g>'
  +f'<g class="press"><rect x="290" y="285" width="220" height="56" rx="28" fill="{BRICK}"/><text x="400" y="322" text-anchor="middle" {N} font-size="24" fill="{CREAM}">SUBSCRIBE</text></g>'
  +lontar(668,372,1.0,"wave","slideR","d1",flip=True),tr="iris")
open('scenes-short.html','w').write("\n".join(S))
tot=0
for m in re.findall(r'data-text="([^"]*)"',"\n".join(S)):
    t=html.unescape(m); tot+=len(t); print(len(t), t)
print("total",tot)
