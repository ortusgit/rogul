import sys, re, html; sys.path.insert(0,'../kit')
from kit import *
S=[]
def add(*a,**k): S.append(scene(len(S)+1,*a,**k))
def bubble(x,y,w,txt,size=20,d="d1",fill=CREAM,col=DARK,tail="l"):
    tl = f'M{-w/2+30} 24l-18 24 34-24z' if tail=="l" else f'M{w/2-30} 24l18 24-34-24z'
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><rect x="{-w/2}" y="-30" width="{w}" height="56" rx="18" fill="{fill}"/>'
            f'<path d="{tl}" fill="{fill}"/><text y="7" text-anchor="middle" {N} font-size="{size}" fill="{col}">{txt}</text></g></g>')
def wall(x,y,rows=5,cols=2,bw=44,bh=26):
    out=[]
    for r in range(rows):
        for c in range(cols):
            off = (bw/2 if r%2 else 0)
            bx = x - cols*bw/2 + c*bw - off/2
            by = y - (r+1)*bh
            out.append(f'<g transform="translate({bx:.0f} {by:.0f})"><g class="pop d{min(6,r//2+1)}"><rect width="{bw-3}" height="{bh-3}" rx="3" fill="{BRICK}" stroke="{DARK}" stroke-width="2"/></g></g>')
    return "".join(out)
def phone(x,y,d="d1"):
    return (f'<g transform="translate({x} {y}) rotate(12)"><g class="pop {d}"><rect x="-16" y="-28" width="32" height="56" rx="6" fill="{DARK}" stroke="{SKY}" stroke-width="3"/>'
            f'<rect x="-11" y="-21" width="22" height="38" fill="{SKY}" class="glow"/></g></g>')

# 1 hook: diam, buang muka, ponsel
add("hook","Hook","Saat bertengkar, dia tiba-tiba diam, buang muka, sibuk dengan ponsel. Kelihatannya tenang. Padahal tubuhnya sedang panik.",
  bubble(280,64,240,"“Kamu dengar nggak?!”",19,"d1",fill=GOLD)
  +person(270,200,GOLD,.85,"shake",skirt=True)+person(530,200,TEAL,.85,"sway")+phone(575,205,"d2")
  +T(530,90,0,". . .",44,MUTED,cls="fadeIn d2")
  +f'<g transform="translate(565 325)"><g class="pop d4"><rect x="-120" y="-26" width="240" height="44" rx="22" fill="{BRICK}"/><text y="4" text-anchor="middle" {N} font-size="20" fill="{CREAM}">di dalam: PANIK</text></g></g>'
  +lontar(395,372,.65,"sign","peek","d3",sign="?"),tr="zoom")
# 2 stonewalling = membangun tembok
add("tembok","Tembok","Psikolog John Gottman menyebutnya stonewalling, membangun tembok. Pendengar menarik diri dan berhenti merespons.",
  T(400,48,0,"STONEWALLING",34,CREAM,cls="zoomIn")
  +T(400,80,0,"= membangun tembok",20,GOLD,N,cls="fadeIn d1")
  +person(220,240,GOLD,.8,"bob",skirt=True)+person(580,240,TEAL,.8,"bob")
  +wall(400,320,7,2)
  +card(135,100,"Four Horsemen: Stonewalling","The Gottman Institute",rot=-2,d="d4"),tr="pan")
# 3 85% laki-laki
add("persen","85 persen","Di laboratorium cinta Gottman, sekitar delapan puluh lima persen pelaku stonewalling adalah laki-laki.",
  T(400,60,0,"Love Lab · pelaku stonewalling",22,MUTED,M,cls="fadeIn")
  +"".join(person(157+k*54,150,TEAL if k<17 else GOLD,.38,"bob",cls=f"pop d{1+k//4}",skirt=(k>=17)) for k in range(20) if k<10)
  +"".join(person(157+(k-10)*54,245,TEAL if k<17 else GOLD,.38,"bob",cls=f"pop d{1+k//4}",skirt=(k>=17)) for k in range(10,20))
  +T(400,345,0,"±85% laki-laki",34,GOLD,cls="zoomIn d5"),tr="rise")
# 4 flooding: jantung >100 bpm
add("banjir","Kebanjiran","Penyebabnya sering kebanjiran emosi. Jantung bisa berdetak di atas seratus kali per menit, hormon stres membanjiri tubuh.",
  f'<rect width="800" height="380" fill="#3a2723"/>'
  +heart(210,200,1.6,BRICK,"beat")
  +f'<path class="ecg" d="M320 200h50l15-50 20 100 18-80 14 30h50l15-50 20 100 18-80 14 30h50" fill="none" stroke="{BRICK}" stroke-width="5" stroke-linejoin="round"/>'
  +T(560,80,0,">100",58,GOLD,cls="zoomIn d1")+T(560,110,0,"detak/menit",20,CREAM,N,cls="fadeIn d1")
  +f'<g class="fill d3"><rect x="0" y="290" width="800" height="90" fill="{SKY}" opacity=".35"/></g>'
  +T(400,340,0,"hormon stres membanjir",24,CREAM,N,cls="fadeIn d3"),tr="zoom")
# 5 jeda 20 menit
add("jeda","Jeda","Solusinya bukan memaksa terus bicara. Minta jeda minimal dua puluh menit, tenangkan diri, lalu kembali bicara.",
  f'<g transform="translate(250 170)"><circle r="96" fill="{BG2}" stroke="{TEAL}" stroke-width="7"/>'
  +f'<path d="M0 0V-70" stroke="{CREAM}" stroke-width="6" stroke-linecap="round"/><path d="M0 0L40 0" stroke="{CREAM}" stroke-width="6" stroke-linecap="round"/><path class="fadeIn d1" d="M0-80A80 80 0 0 1 80 0" fill="none" stroke="{GOLD}" stroke-width="10"/><circle r="9" fill="{GOLD}"/></g>'
  +T(250,310,0,"min. 20 menit",28,TEAL,cls="fadeIn d1")
  +bubble(520,80,240,"“Aku butuh jeda.”",19,"d1",fill=TEAL,col=CREAM,tail="r")
  +T(520,160,0,"1. minta jeda",22,CREAM,N,"middle","fadeIn d2")
  +T(520,205,0,"2. tenangkan diri",22,CREAM,N,"middle","fadeIn d3")
  +T(520,250,0,"3. kembali bicara",22,GOLD,N,"middle","fadeIn d4")
  +lontar(640,372,.7,"wave","peek","d5",flip=True),tr="iris")
# 6 CTA
add("CTA","CTA","Stonewalling adalah tanda bahaya keempat. Tiga lainnya ada di video Konflik Rumah Tangga Itu Normal. Kamu tipe yang diam, atau yang mengejar?",
  T(400,52,0,"VERSI LENGKAP",24,GOLD,M,cls="zoomIn")
  +f'<rect x="200" y="74" width="400" height="190" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  +T(400,120,0,"Konflik Rumah Tangga",26,CREAM,cls="fadeIn d1")+T(400,152,0,"itu Normal…",22,CREAM,cls="fadeIn d1")
  +"".join(f'<g transform="translate({280+k*80} 210)"><g class="pop d{k+2}"><rect x="-28" y="-30" width="56" height="60" rx="8" fill="{c}" {"stroke=\"#f4ecd8\" stroke-width=\"4\"" if k==3 else ""}/><text y="12" text-anchor="middle" {F} font-size="30" fill="{CREAM}">{k+1}</text></g></g>' for k,c in enumerate([MUTED,MUTED,MUTED,BRICK]))
  +f'<g transform="translate(400 320)"><g class="pop d6"><rect x="-170" y="-26" width="340" height="44" rx="22" fill="{GOLD}"/><text y="4" text-anchor="middle" {N} font-size="19" fill="{DARK}">diam atau mengejar? ↓</text></g></g>'
  +lontar(635,372,.85,"point","slideR","d2",flip=True),tr="iris")

open('scenes-short.html','w').write("\n".join(S))
tot=0
for m in re.findall(r'data-text="([^"]*)"',"\n".join(S)):
    t=html.unescape(m); tot+=len(t); print(len(t), t)
print("total",tot)
