"""Helper grafis tema limerence (video #9 + Short 10 Des 2026). Menumpuk di atas cinta_kit."""
import sys, os
_here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_here, '..', 'video08-kimia-cinta'))
from cinta_kit import *
import math

def profile(x, y, s=1, d="d1", rot=0, name="dia", views="27×"):
    """Ponsel menampilkan profil medsos + penghitung 'kamu lihat'."""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><g class="pop {d}">'
            f'<rect x="-75" y="-130" width="150" height="260" rx="20" fill="{DARK}" stroke="{SKY}" stroke-width="5"/>'
            f'<rect x="-63" y="-112" width="126" height="216" rx="6" fill="{CREAM}"/>'
            f'<circle cy="-70" r="30" fill="{PINK}"/>' + person(0, -78, PINK, .42, "", skirt=True) +
            f'<text y="-24" text-anchor="middle" {N} font-size="16" fill="{DARK}">@{name}</text>'
            + "".join(f'<rect x="{-56+k*38}" y="-8" width="34" height="34" fill="{c}"/>' for k, c in enumerate((SKY, GOLD, TEAL)))
            + "".join(f'<rect x="{-56+k*38}" y="30" width="34" height="34" fill="{c}"/>' for k, c in enumerate((PINK, LEAF, SKY)))
            + f'<text y="92" text-anchor="middle" {M} font-size="11" fill="{MUTED}">tidak ada post baru</text></g></g>')

def counter_badge(x, y, txt, d="d2", c=BRICK):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><g class="beat"><circle r="40" fill="{c}"/>'
            f'<text y="12" text-anchor="middle" {F} font-size="32" fill="{CREAM}">{txt}</text></g></g></g>')

def moodline(x, y, w=520, h=90, d="d1", c=GOLD, n=4):
    """Garis naik-turun ala rollercoaster."""
    pts = " ".join(f"{x-w/2+w*k/(n*8):.0f},{y-h*math.sin(k*math.pi/8*1.0)*(1 if (k//8)%2==0 else 1.0):.0f}" for k in range(n*8+1))
    return (f'<g class="fadeIn {d}"><polyline points="{pts}" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" class="ecg"/></g>')

def face(x, y, s=1, mood="happy", d="d1", c=CREAM):
    m = {"happy": f'<path d="M-14 10q14 14 28 0" stroke="{DARK}" stroke-width="4" fill="none" stroke-linecap="round"/>',
         "sad": f'<path d="M-14 18q14-14 28 0" stroke="{DARK}" stroke-width="4" fill="none" stroke-linecap="round"/>',
         "o": f'<circle cy="14" r="7" fill="{DARK}"/>'}[mood]
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><circle r="34" fill="{c}" stroke="{DARK}" stroke-width="3"/>'
            f'<circle cx="-11" cy="-6" r="4" fill="{DARK}"/><circle cx="11" cy="-6" r="4" fill="{DARK}"/>{m}</g></g>')

def qperson(x, y, s=1, c=TEAL, d="d1", q="?"):
    """Orang dengan gelembung tanda tanya (perasaannya tak diketahui)."""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">' + person(0, 0, c, 1.0, "bob")
            + f'<g transform="translate(46 -110)"><g class="bob"><circle r="30" fill="{CREAM}"/>'
            f'<text y="14" text-anchor="middle" {F} font-size="40" fill="{BRICK}">{q}</text></g></g></g></g>')

def crystal(x, y, s=1, d="d1", c=SKY):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="glow">'
            f'<path d="M0-70L44-24L0 70L-44-24z" fill="{c}" stroke="{CREAM}" stroke-width="4"/>'
            f'<path d="M-44-24h88M0-70L-16-24L0 70L16-24z" stroke="{CREAM}" stroke-width="3" fill="none" opacity=".7"/></g></g></g>')

def flame(x, y, s=1, d="d1", dim=False):
    o = ' opacity=".35"' if dim else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="bob"{o}>'
            f'<path d="M0-80q40 40 30 80q-10 30-30 30t-30-30q-10-40 30-80z" fill="{BRICK}"/>'
            f'<path d="M0-30q18 20 12 44q-4 14-12 14t-12-14q-6-24 12-44z" fill="{GOLD}"/></g></g></g>')

def crack_heart(x, y, s=1, d="d1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">' + heart(0, 0, 1.6, BRICK, "beat")
            + f'<path d="M0-22l-8 14l10 8l-10 12l6 14" stroke="{DARK}" stroke-width="5" fill="none" stroke-linejoin="round"/></g></g>')

def blockbtn(x, y, txt="BISUKAN", d="d2", c=BRICK):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><rect x="-90" y="-26" width="180" height="52" rx="26" fill="{c}"/>'
            f'<circle cx="-58" cy="0" r="14" fill="none" stroke="{CREAM}" stroke-width="4"/><path d="M-68 10l20-20" stroke="{CREAM}" stroke-width="4"/>'
            f'<text x="14" y="8" text-anchor="middle" {N} font-size="22" fill="{CREAM}">{txt}</text></g></g>')

def digi(x, y, txt="02.00", d="d1"):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><rect x="-80" y="-34" width="160" height="68" rx="12" fill="{DARK}" stroke="{MUTED}" stroke-width="4"/>'
            f'<text y="18" text-anchor="middle" {M} font-size="44" fill="{BRICK}" class="glow">{txt}</text></g></g>')
