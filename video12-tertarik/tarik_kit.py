"""Helper grafis tema daya tarik (video #12 + Short 17 Des 2026: telepon, feromon).
Menumpuk di atas lim_kit/cinta_kit (phone, chat, face, brain), ph_kit (thermo), kama_kit (stamp, pill), ciuman_kit (bubble)."""
import sys, os
_here = os.path.dirname(os.path.abspath(__file__))
for _p in ('video09-limerence', 'video08-kimia-cinta', 'video10-patah-hati', 'video07-kamasutra', 'video06-ciuman'):
    sys.path.insert(0, os.path.join(_here, '..', _p))
from lim_kit import *
from ph_kit import thermo, RED, broken_heart, calendar
from kama_kit import stamp, pill
from ciuman_kit import bubble
SKIN = "#e8c39e"
GREEN = "#7bc47f"

def handset(x, y, s=1, d="d1", c=TEAL, ring=True):
    """Gagang telepon + gelombang dering."""
    w = "".join(f'<path d="M{40+k*16}-30q14 30 0 60" stroke="{GOLD}" stroke-width="5" fill="none" stroke-linecap="round" opacity="{.9-k*.25}"/>' for k in range(3)) if ring else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="wiggle">'
            f'<path d="M-40-46q-22 0-22 22q0 60 50 90q14 8 28-2l10-14q6-10-4-18l-18-12q-10-6-18 4l-6 8q-24-14-32-40l8-6q10-8 4-18l-12-18q-6-8-16-6z" fill="{c}" stroke="{DARK}" stroke-width="4" stroke-linejoin="round"/>'
            f'</g><g class="fadeIn d2">{w}</g></g></g>')

def soundwave(x, y, w=300, h=60, d="d1", c=GOLD, n=18):
    bars = ""
    import math
    for k in range(n):
        hh = h * (0.3 + 0.7 * abs(math.sin(k * 1.7)))
        bars += f'<rect x="{-w/2 + k*w/n:.0f}" y="{-hh/2:.0f}" width="{w/n*0.55:.0f}" height="{hh:.0f}" rx="4" fill="{c}"/>'
    return f'<g transform="translate({x} {y})"><g class="growUp {d}"><g class="beat">{bars}</g></g></g>'

def mom(x, y, s=1, d="d1", c=PINK):
    return f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">' + person(0, 0, c, 1.0, "bob", skirt=True) + '</g></g>'

def girl(x, y, s=1, d="d1", c=GOLD, sweat_=True):
    sw = f'<path d="M26-30q8 12 0 18q-8-6 0-18z" fill="{SKY}"/>' if sweat_ else ""
    return f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">' + person(0, 0, c, .8, "shake") + sw + '</g></g>'

def nose(x, y, s=1, d="d1", c=SKIN):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="beat">'
            f'<path d="M-6-60q-20 50-34 70q-8 16 10 22q18 6 30 0q18-6 10-22q-14-20-34-70z" fill="{c}" stroke="{DARK}" stroke-width="4"/>'
            f'<ellipse cx="-14" cy="22" rx="6" ry="4" fill="{DARK}"/><ellipse cx="12" cy="22" rx="6" ry="4" fill="{DARK}"/></g></g></g>')

def shirt(x, y, s=1, c=SKY, d="d1", lab=""):
    t = f'<text y="30" text-anchor="middle" {F} font-size="34" fill="{DARK}">{lab}</text>' if lab else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="bob">'
            f'<path d="M-30-60l-50 25 18 38 20-10v92h84v-92l20 10 18-38-50-25q-30 22-60 0z" fill="{c}" stroke="{DARK}" stroke-width="4" stroke-linejoin="round"/>'
            f'{t}</g></g></g>')

def waves(x, y, s=1, c=GOLD, d="d1"):
    w = "".join(f'<path d="M{k*18-18} 0q-10-14 0-28t0-28t0-28" stroke="{c}" stroke-width="5" fill="none" stroke-linecap="round" opacity=".85"/>' for k in range(3))
    return f'<g transform="translate({x} {y}) scale({s})"><g class="fadeIn {d}"><g class="bob">{w}</g></g></g>'

def gene(x, y, c, d="d1"):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}">'
            + "".join(f'<rect x="-22" y="{-40+k*16}" width="44" height="10" rx="5" fill="{c if k%2 else CREAM}"/>' for k in range(6))
            + '</g></g>')

def spray(x, y, s=1, d="d1", lab="FEROMON", c=PINK, mist=True):
    """Botol parfum semprot berlabel."""
    m = "".join(f'<circle cx="{-70-k*14}" cy="{-92+((k*7)%3-1)*10}" r="{6-k}" fill="{CREAM}" opacity="{.8-k*.15}"/>' for k in range(5)) if mist else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="sway">'
            f'<rect x="-14" y="-110" width="28" height="22" rx="4" fill="{MUTED}" stroke="{DARK}" stroke-width="3"/>'
            f'<rect x="-30" y="-100" width="18" height="10" rx="3" fill="{MUTED}"/>'
            f'<rect x="-8" y="-88" width="16" height="14" fill="{GOLD}"/>'
            f'<path d="M-50-74h100q14 0 14 14v110q0 14-14 14h-100q-14 0-14-14v-110q0-14 14-14z" fill="{c}" opacity=".9" stroke="{DARK}" stroke-width="4"/>'
            f'<rect x="-40" y="-30" width="80" height="34" rx="6" fill="{CREAM}"/>'
            f'<text y="-7" text-anchor="middle" {N} font-size="13" fill="{DARK}">{lab}</text>'
            f'<g class="fadeIn d2">{m}</g></g></g></g>')

def pig(x, y, s=1, d="d1", c="#f2a7b5"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="bob">'
            f'<ellipse cx="0" cy="20" rx="80" ry="52" fill="{c}" stroke="{DARK}" stroke-width="4"/>'
            f'<rect x="-56" y="56" width="18" height="30" rx="6" fill="{c}" stroke="{DARK}" stroke-width="3"/><rect x="38" y="56" width="18" height="30" rx="6" fill="{c}" stroke="{DARK}" stroke-width="3"/>'
            f'<circle cx="-62" cy="-14" r="40" fill="{c}" stroke="{DARK}" stroke-width="4"/>'
            f'<path d="M-90-46l-6-30 26 16zM-44-50l10-28 12 26z" fill="{c}" stroke="{DARK}" stroke-width="3"/>'
            f'<ellipse cx="-88" cy="-6" rx="18" ry="14" fill="#e48a9c" stroke="{DARK}" stroke-width="3"/>'
            f'<circle cx="-94" cy="-6" r="3" fill="{DARK}"/><circle cx="-82" cy="-6" r="3" fill="{DARK}"/>'
            f'<g class="blink"><circle cx="-70" cy="-30" r="4" fill="{DARK}"/><circle cx="-46" cy="-30" r="4" fill="{DARK}"/></g>'
            f'<path d="M80 10q20-10 10 10t14 4" stroke="{DARK}" stroke-width="3" fill="none"/></g></g></g>')

def mugface(x, y, s=1, d="d1", c=CREAM, eye=8, mouth=14, jaw=0, brow=0, tilt=0):
    """Wajah kartun dengan variasi kecil (untuk efek 'wajah rata-rata')."""
    return (f'<g transform="translate({x} {y}) scale({s}) rotate({tilt})"><g class="pop {d}">'
            f'<ellipse rx="{40+jaw}" ry="50" fill="{c}" stroke="{DARK}" stroke-width="3"/>'
            f'<circle cx="{-14-brow}" cy="-8" r="{eye/2}" fill="{DARK}"/><circle cx="{14+brow}" cy="-8" r="{eye/2}" fill="{DARK}"/>'
            f'<path d="M-4 4q4 10 8 0" stroke="{DARK}" stroke-width="2" fill="none"/>'
            f'<path d="M{-mouth} 24q{mouth} 10 {mouth*2} 0" stroke="{DARK}" stroke-width="3" fill="none" stroke-linecap="round"/></g></g>')

def door(x, y, s=1, d="d1", c=BRICK, num="", lit=False):
    g = f'<rect x="-30" y="-60" width="60" height="110" fill="{GOLD}" opacity=".35" class="glow"/>' if lit else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">{g}<rect x="-26" y="-56" width="52" height="102" rx="4" fill="{c}" stroke="{DARK}" stroke-width="3"/>'
            f'<circle cx="14" cy="0" r="4" fill="{GOLD}"/><text y="-30" text-anchor="middle" {M} font-size="14" fill="{CREAM}">{num}</text></g></g>')

def seat(x, y, c=MUTED, d="d1", s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="fadeIn {d}"><circle cy="-14" r="10" fill="{c}"/><rect x="-12" y="-2" width="24" height="22" rx="8" fill="{c}"/></g></g>')

def speeddate(x, y, s=1, d="d1"):
    """Meja kencan kilat + jam pasir."""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">' + person(-80, -30, TEAL, .7, "bob") + person(80, -30, PINK, .7, "bob", skirt=True)
            + f'<rect x="-70" y="30" width="140" height="14" rx="4" fill="{GOLD}"/><rect x="-6" y="44" width="12" height="50" fill="{GOLD}"/>'
            + f'<g transform="translate(0 0)"><g class="spinSlow"><path d="M-12-20h24l-24 40h24z" fill="none" stroke="{CREAM}" stroke-width="3"/></g></g></g></g>')
