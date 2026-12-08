"""Helper grafis tema kimia cinta (video #8 + Short 7-8 Des 2026). Menumpuk di atas kama_kit/ciuman_kit/kit."""
import sys, os
_here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_here, '..', 'video07-kamasutra'))
from kama_kit import *

PINK, VIOLET, NIGHT = "#e07a8a", "#8a6bbf", "#2a1d2e"

def brain(x, y, s=1, d="d1", glow=(), c="#e9a6b0"):
    """Otak kartun tampak samping; glow: daftar titik (dx,dy,warna) yang berdenyut."""
    folds = ('<path d="M-70-10q20-30 50-10M-40 30q30-20 60 0M10-40q20 20 50 0M-90 20q10 20 30 10M30 40q20-10 40 10" '
             'stroke="#c07a86" stroke-width="5" fill="none" stroke-linecap="round"/>')
    g = "".join(f'<circle cx="{dx}" cy="{dy}" r="16" fill="{gc}" class="glow"/><circle cx="{dx}" cy="{dy}" r="30" fill="{gc}" opacity=".3" class="beat"/>' for dx, dy, gc in glow)
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<path d="M-110 10q-10-80 70-95q60-15 110 20q50 30 30 80q-10 35-60 40q-30 4-50-6q-20 20-50 10q-50-10-50-49z" fill="{c}" stroke="#c07a86" stroke-width="5"/>'
            f'<path d="M10 60q10 30 0 50" stroke="#c07a86" stroke-width="14" fill="none" stroke-linecap="round"/>{folds}{g}</g></g>')

def mri(x, y, s=1, d="d1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<rect x="-120" y="-110" width="240" height="200" rx="40" fill="#cfd8dc" stroke="{MUTED}" stroke-width="4"/>'
            f'<circle cy="-15" r="62" fill="{BG1}" stroke="#90a4ae" stroke-width="8"/>'
            f'<rect x="-170" y="10" width="340" height="22" rx="8" fill="{CREAM}"/>'
            f'<circle cx="-10" cy="-2" r="14" fill="{CREAM}"/><rect x="-150" y="0" width="120" height="14" rx="7" fill="{TEAL}"/>'
            f'<circle cx="95" cy="-85" r="6" fill="{TEAL}" class="glow"/></g></g>')

def phone(x, y, s=1, d="d1", rot=10, txt="♥ 1 pesan", glow=True):
    gl = ' class="glow"' if glow else ""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><g class="pop {d}"><rect x="-40" y="-70" width="80" height="140" rx="12" fill="{DARK}" stroke="{SKY}" stroke-width="4"/>'
            f'<rect x="-32" y="-56" width="64" height="104" fill="{SKY}"{gl}/>'
            f'<rect x="-28" y="-40" width="56" height="22" rx="6" fill="{CREAM}"/><text y="-24" text-anchor="middle" {N} font-size="10" fill="{DARK}">{txt}</text></g></g>')

def photo(x, y, s=1, d="d1", rot=-6, lab="dia ♥"):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><g class="pop {d}"><rect x="-50" y="-60" width="100" height="120" rx="4" fill="{CREAM}"/>'
            f'<rect x="-40" y="-50" width="80" height="80" fill="{SKY}"/>' + person(0, -12, PINK, .55, "", skirt=True) +
            f'<text y="50" text-anchor="middle" {N} font-size="12" fill="{DARK}">{lab}</text></g></g>')

def molecule(x, y, lab, c, d="d1", s=1, size=17):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="bob">'
            f'<path d="M-30 0L0-20L30 0L0 22z" stroke="{c}" stroke-width="5" fill="none"/>'
            + "".join(f'<circle cx="{a}" cy="{b}" r="9" fill="{c}"/>' for a, b in [(-30, 0), (0, -20), (30, 0), (0, 22)])
            + f'</g><text y="58" text-anchor="middle" {N} font-size="{size}" fill="{CREAM}">{lab}</text></g></g>')

def butterfly(x, y, s=1, c=PINK, d="d1", cls="floatY"):
    w = f'<path d="M0 0q-30-34-44-10q-6 22 44 10zM0 0q-26 26-36 14q-4-16 36-14z" fill="{c}"/>'
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="{cls}">'
            f'<g class="flap">{w}</g><g transform="scale(-1 1)"><g class="flap">{w}</g></g>'
            f'<rect x="-3" y="-14" width="6" height="28" rx="3" fill="{DARK}"/></g></g></g>')

def stomach(x, y, s=1, d="d1", c="#e9a6b0"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<path d="M-20-80q0 40 10 50q-60 0-70 60q-6 60 60 64q70 4 90-50q14-44-30-74" fill="{c}" stroke="#c07a86" stroke-width="6"/>'
            f'<path d="M50-30q30-10 34-40" stroke="#c07a86" stroke-width="12" fill="none" stroke-linecap="round"/></g></g>')

def bar(x, y, h, w, c, lab, d="d1", val=""):
    """Batang tumbuh dari bawah (y = garis dasar)."""
    return (f'<g transform="translate({x} {y})"><g class="growUp {d}"><rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="8" fill="{c}"/></g>'
            f'<text y="28" text-anchor="middle" {N} font-size="17" fill="{CREAM}">{lab}</text>'
            + (f'<text y="{-h-12}" text-anchor="middle" {F} font-size="24" fill="{c}" class="fadeIn {d}">{val}</text>' if val else "") + '</g>')

def chat(x, y, w, txt, meta, d="d1", mine=False, size=16):
    fill = TEAL if mine else CREAM
    col = CREAM if mine else DARK
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><rect x="{-w/2}" y="-22" width="{w}" height="44" rx="16" fill="{fill}"/>'
            f'<text x="{-w/2+16}" y="6" {N} font-size="{size}" fill="{col}">{txt}</text>'
            f'<text x="{w/2-12}" y="16" text-anchor="end" {M} font-size="10" fill="{col}" opacity=".8">{meta}</text></g></g>')

def sweat(x, y, d="d2"):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><g class="tear"><path d="M0-12q8 12 0 18q-8-6 0-18z" fill="{SKY}"/></g></g></g>')

def bridge(x, y, s=1, d="d1", sway=True):
    """Jembatan gantung di atas jurang."""
    cls = "sway" if sway else ""
    planks = "".join(f'<rect x="{-190+k*20}" y="{8+abs(k-9.5)*-1.6+15}" width="16" height="8" fill="#a8834a"/>' for k in range(20))
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<path d="M-260 0v260h70v-260zM190 0v260h70v-260z" fill="#5a423b"/>'
            f'<path d="M-200 0v-60M200 0v-60" stroke="{DARK}" stroke-width="8"/>'
            f'<g class="{cls}"><path d="M-200-60q200 90 400 0" stroke="{CREAM}" stroke-width="3" fill="none"/>{planks}'
            f'<path d="M-200 8q200 40 400 0" stroke="{CREAM}" stroke-width="3" fill="none"/></g>'
            f'<path d="M-190 250q190-20 380 0" stroke="{SKY}" stroke-width="10" fill="none"/></g></g>')

def gauge(x, y, lab, pct, c=GOLD, d="d1", w=220):
    return (f'<g transform="translate({x} {y})"><g class="fadeIn {d}"><rect x="{-w/2}" y="-14" width="{w}" height="28" rx="14" fill="{BG2}" stroke="{MUTED}" stroke-width="2"/>'
            f'<rect class="fill" x="{-w/2}" y="-14" width="{w*pct}" height="28" rx="14" fill="{c}"/>'
            f'<text y="-24" text-anchor="middle" {N} font-size="16" fill="{CREAM}">{lab}</text></g></g>')

def house(x, y, s=1, d="d1", c=LEAF):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><path d="M-60 0l60-52 60 52v56h-120z" fill="{c}"/>'
            f'<path d="M-72 4l72-64 72 64" stroke="{BRICK}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<rect x="-14" y="18" width="28" height="38" fill="{BG2}"/></g></g>')
