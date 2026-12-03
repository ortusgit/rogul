"""Helper grafis topik ciuman (video #6 + Short 3 Des 2026)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'kit'))
from kit import *

def bubble(x,y,w,txt,size=20,d="d1",fill=CREAM,col=DARK,tail="l",cls="pop"):
    tl = f'M{-w/2+30} 24l-18 24 34-24z' if tail=="l" else f'M{w/2-30} 24l18 24-34-24z'
    return (f'<g transform="translate({x} {y})"><g class="{cls} {d}"><rect x="{-w/2}" y="-30" width="{w}" height="56" rx="18" fill="{fill}"/>'
            f'<path d="{tl}" fill="{fill}"/><text y="7" text-anchor="middle" {N} font-size="{size}" fill="{col}">{txt}</text></g></g>')

def kisspair(x,y,s=1,c1=TEAL,c2=GOLD,tilt=14,d="d1",heartd="d2",right=True):
    """Dua tokoh saling mendekat, kepala miring; hati kecil muncul di antara mereka."""
    t = tilt if right else -tilt
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<g transform="translate(-40 0) rotate({t})"><g class="slideL {d}">{person(0,0,c1,1,"bob")}</g></g>'
            f'<g transform="translate(40 0) rotate({t})"><g class="slideR {d}">{person(0,0,c2,1,"bob",skirt=True)}</g></g>'
            f'{heart(0,-62,.7,BRICK,"pop "+heartd)}</g>')

def ape(x,y,s=1,c="#6b4a35",d="d1",anim="bob"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="{anim}">'
            f'<rect x="-36" y="30" width="72" height="96" rx="30" fill="{c}"/>'
            f'<circle cx="-34" cy="-4" r="13" fill="{c}"/><circle cx="34" cy="-4" r="13" fill="{c}"/>'
            f'<circle cx="-34" cy="-4" r="7" fill="#c9a27e"/><circle cx="34" cy="-4" r="7" fill="#c9a27e"/>'
            f'<circle r="34" fill="{c}"/><ellipse cy="8" rx="24" ry="22" fill="#c9a27e"/>'
            f'<g class="eyes"><circle cx="-10" cy="-6" r="4" fill="{DARK}"/><circle cx="10" cy="-6" r="4" fill="{DARK}"/></g>'
            f'<ellipse cy="18" rx="10" ry="5" fill="#8a5a44"/></g></g></g>')

def globe(x,y,r=120,d="d1"):
    land = (f'<path d="M-80-40q20-30 50-20t30 30-30 40-40 10-10-60z" fill="#5a7d4f"/>'
            f'<path d="M10-70q40-10 60 20t-10 50-40-10-10-60z" fill="#5a7d4f"/>'
            f'<path d="M20 20q30-10 40 20t-20 40-30-30z" fill="#5a7d4f"/>'
            f'<path d="M-60 40q20-10 30 10t-10 30-25-20z" fill="#5a7d4f"/>')
    return (f'<g transform="translate({x} {y}) scale({r/100})"><g class="pop {d}"><circle r="100" fill="#2d5a73"/>{land}'
            f'<circle r="100" fill="none" stroke="{CREAM}" stroke-width="3" opacity=".5"/></g></g>')

def dotgrid(x0,y0,n,on,cols=12,gap=26,r=9,c_on=GOLD,c_off="#5a423b"):
    out=[]
    for k in range(n):
        cx=x0+(k%cols)*gap; cy=y0+(k//cols)*gap
        out.append(f'<g transform="translate({cx} {cy})"><g class="pop d{min(8,1+k*8//n)}"><circle r="{r}" fill="{c_on if k<on else c_off}"/></g></g>')
    return "".join(out)

def tablet(x,y,s=1,d="d1",rot=-4):
    wedges="".join(f'<path d="M{-50+(k%6)*20} {-40+(k//6)*18}l10 4-10 4z" fill="#7a5638"/>' for k in range(30))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><g class="pop {d}">'
            f'<rect x="-70" y="-60" width="140" height="120" rx="22" fill="#c89a6a" stroke="#8a6440" stroke-width="4"/>{wedges}</g></g>')

def lips(x,y,s=1,d="d1",c=BRICK):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<path d="M-50 0q25-30 50-10q25-20 50 10q-25 34-50 34t-50-34z" fill="{c}"/>'
            f'<path d="M-50 0q50 10 100 0" stroke="#7a2e22" stroke-width="4" fill="none"/></g></g>')

def germ(x,y,s=1,c=TEAL,d="d1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="wiggle">'
            f'<ellipse rx="16" ry="10" fill="{c}"/><circle cx="-5" cy="-2" r="2.5" fill="{DARK}"/><circle cx="5" cy="-2" r="2.5" fill="{DARK}"/>'
            f'<path d="M-16 0l-8 4M16 0l8-4M0 10l0 8" stroke="{c}" stroke-width="3"/></g></g></g>')

def arrowh(x1,y1,x2,y2,c=GOLD,d="d2",w=6):
    return (f'<g class="fadeIn {d}"><path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<circle cx="{x2}" cy="{y2}" r="{w+2}" fill="{c}"/></g>')

def headtilt(x,y,s=1,right=True,c=TEAL,d="d1"):
    """Kepala dengan panah kemiringan (untuk Short kepala miring)."""
    a = 22 if right else -22
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g transform="rotate({a})">'
            f'<circle r="44" fill="{CREAM}"/><g class="eyes"><circle cx="-14" cy="-4" r="5" fill="{DARK}"/><circle cx="14" cy="-4" r="5" fill="{DARK}"/></g>'
            f'<ellipse cy="18" rx="9" ry="7" fill="{BRICK}"/><rect x="-30" y="44" width="60" height="70" rx="24" fill="{c}"/></g></g></g>')

def baby(x,y,s=1,d="d1",right=True):
    a = 30 if right else -30
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<ellipse cx="0" cy="40" rx="70" ry="34" fill="#e8d6b8"/>'
            f'<g transform="translate(-30 22) rotate({a})"><circle r="28" fill="{CREAM}"/><path d="M-10 -2q4 -4 8 0M4 -2q4 -4 8 0" stroke="{DARK}" stroke-width="3" fill="none"/></g>'
            f'<rect x="-6" y="16" width="70" height="40" rx="18" fill="{SKY}"/></g></g>')
