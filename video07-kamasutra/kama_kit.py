"""Helper grafis topik Kamasutra (video #7 + Short 5-7 Des 2026)."""
import sys, os
_here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_here, '..', 'video06-ciuman'))
from ciuman_kit import *

LEAF, LEAF2, STRING = "#d9b77a", "#a8834a", "#b5523b"
SAFFRON, LOTUS = "#e08a3c", "#e07a8a"

def manuscript(x, y, s=1, d="d1", n=6, open_=False):
    """Naskah daun lontar diikat tali (gaya India kuno)."""
    leaves = "".join(f'<rect x="-150" y="{-30+k*8}" width="300" height="34" rx="10" fill="{LEAF if k%2==0 else "#cfa868"}" stroke="{LEAF2}" stroke-width="2"/>' for k in range(n))
    lines = "".join(f'<path d="M-130 {-18+j*9}h{220-(j%2)*40}" stroke="#6b4a2a" stroke-width="2" stroke-dasharray="6 4"/>' for j in range(3)) if open_ else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">{leaves}{lines}'
            f'<circle cx="-70" cy="{-14+n*4}" r="5" fill="{DARK}"/><circle cx="70" cy="{-14+n*4}" r="5" fill="{DARK}"/>'
            f'<path d="M-70 {-14+n*4}q-20 50-40 60M70 {-14+n*4}q20 50 40 60" stroke="{STRING}" stroke-width="4" fill="none"/>'
            f'<rect x="-160" y="{-40}" width="320" height="10" rx="5" fill="#7a5638"/><rect x="-160" y="{-4+n*8}" width="320" height="10" rx="5" fill="#7a5638"/></g></g>')

def leafpage(x, y, w=300, d="d1", txt="", size=18, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><g class="pop {d}"><rect x="{-w/2}" y="-26" width="{w}" height="52" rx="14" fill="{LEAF}" stroke="{LEAF2}" stroke-width="2"/>'
            f'<circle cx="{-w/2+24}" cy="0" r="4" fill="{DARK}"/><circle cx="{w/2-24}" cy="0" r="4" fill="{DARK}"/>'
            f'<text y="7" text-anchor="middle" {N} font-size="{size}" fill="{DARK}">{txt}</text></g></g>')

def lotus(x, y, s=1, c=LOTUS, d="d1", cls="pop"):
    pet = "".join(f'<path transform="rotate({a})" d="M0 0q-16-30 0-60q16 30 0 60z" fill="{c}" opacity="{.75 if a%60 else 1}"/>' for a in (-60, -30, 0, 30, 60))
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="{cls} {d}">{pet}'
            f'<ellipse cy="4" rx="40" ry="9" fill="#5a7d4f"/></g></g>')

def parrot(x, y, s=1, d="d1", flip=False):
    fx = "scale(-1 1)" if flip else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="bob"><g transform="{fx}">'
            f'<ellipse cy="10" rx="26" ry="38" fill="#4caf50"/><circle cy="-30" r="20" fill="#4caf50"/>'
            f'<path d="M14-34q18 2 14 18q-8-8-14-6z" fill="{GOLD}"/><circle cx="6" cy="-34" r="4" fill="{DARK}"/>'
            f'<path d="M-20 30l-14 40 22-26z" fill="#2e7d32"/><path d="M-6 46v14M6 46v14" stroke="{GOLD}" stroke-width="4"/></g></g></g></g>')

def three(x, y, r=70, labels=("dharma", "artha", "kama"), d0=1, colors=(TEAL, GOLD, BRICK)):
    pos = [(-r*1.05, r*.55), (r*1.05, r*.55), (0, -r*.75)]
    out = ""
    for k, ((dx, dy), lab, c) in enumerate(zip(pos, labels, colors)):
        out += (f'<g transform="translate({x+dx} {y+dy})"><g class="pop d{d0+k}"><circle r="{r}" fill="{c}" opacity=".8"/>'
                f'<text y="8" text-anchor="middle" {F} font-size="26" fill="{CREAM}">{lab}</text></g></g>')
    return out

def sevenbook(x, y, hi=(), d0=1, w=74, h=170, labels=None, dim_others=True):
    """Tujuh 'jilid' berdiri sejajar; jilid di hi disorot."""
    out = ""
    for k in range(7):
        bx = x + (k - 3) * (w + 10)
        on = (k + 1) in hi
        c = GOLD if on else ("#5a423b" if (hi and dim_others) else LEAF)
        out += (f'<g transform="translate({bx} {y})"><g class="growUp d{min(8, d0+k//2)}"><rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="8" fill="{c}" stroke="{LEAF2}" stroke-width="2"/>'
                f'<text y="{-h+40}" text-anchor="middle" {F} font-size="30" fill="{DARK}">{k+1}</text>'
                + (f'<text y="-20" text-anchor="middle" {N} font-size="13" fill="{DARK}">{labels[k]}</text>' if labels else "")
                + '</g></g>')
    return out

def gentleman(x, y, s=1, d="d1", c="#2d4a6b", hat=True):
    """Pria Victoria (Burton) berkumis, kartun."""
    h = f'<rect x="-30" y="-62" width="60" height="30" rx="4" fill="{DARK}"/><rect x="-42" y="-36" width="84" height="8" rx="4" fill="{DARK}"/>' if hat else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="bob">'
            f'<circle r="32" fill="{CREAM}"/><rect x="-32" y="36" width="64" height="104" rx="22" fill="{c}"/>'
            f'<g class="eyes"><circle cx="-10" cy="-4" r="4" fill="{DARK}"/><circle cx="10" cy="-4" r="4" fill="{DARK}"/></g>'
            f'<path d="M-18 12q9-8 18 0q9-8 18 0" stroke="#5a3a25" stroke-width="6" fill="none" stroke-linecap="round"/>{h}</g></g></g>')

def scholar(x, y, s=1, d="d1", c=SAFFRON, turban=GOLD):
    """Sarjana India (kartun, rekaan)."""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="bob">'
            f'<circle r="32" fill="#c99a6e"/><path d="M-34-8q0-36 34-36t34 36q-34-14-68 0z" fill="{turban}"/>'
            f'<rect x="-32" y="36" width="64" height="104" rx="22" fill="{c}"/>'
            f'<g class="eyes"><circle cx="-10" cy="2" r="4" fill="{DARK}"/><circle cx="10" cy="2" r="4" fill="{DARK}"/></g>'
            f'<path d="M-8 16q8 6 16 0" stroke="{DARK}" stroke-width="3" fill="none"/></g></g></g>')

def stamp(x, y, w, txt, c=BRICK, size=34, d="d3", rot=-6):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><g class="stampIn {d}"><rect x="{-w/2}" y="-36" width="{w}" height="64" rx="10" fill="none" stroke="{c}" stroke-width="7"/>'
            f'<text y="10" text-anchor="middle" {F} font-size="{size}" fill="{c}">{txt}</text></g></g>')

def pill(x, y, w, txt, fill=GOLD, col=DARK, size=24, d="d3", cls="zoomIn"):
    return (f'<g transform="translate({x} {y})"><g class="{cls} {d}"><rect x="{-w/2}" y="-30" width="{w}" height="52" rx="26" fill="{fill}"/>'
            f'<text y="5" text-anchor="middle" {F} font-size="{size}" fill="{col}">{txt}</text></g></g>')

def icon_circle(x, y, d, body, lab, r=62, ly=None):
    ly = ly if ly is not None else y + r + 34
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><circle r="{r}" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>{body}</g></g>'
            + T(x, ly, 0, lab, 20, CREAM, N, cls=f"fadeIn {d}"))

def bed(x, y, s=1, d="d1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><rect x="-150" y="-10" width="300" height="30" rx="8" fill="#7a5638"/>'
            f'<rect x="-140" y="-34" width="280" height="28" rx="12" fill="{CREAM}"/><rect x="-150" y="-70" width="20" height="90" rx="6" fill="#7a5638"/>'
            f'<rect x="130" y="-50" width="20" height="70" rx="6" fill="#7a5638"/></g></g>')

def moon(x, y, s=1, d="d1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><circle r="30" fill="{CREAM}"/><circle cx="12" cy="-8" r="26" fill="#22182a"/></g></g>')
