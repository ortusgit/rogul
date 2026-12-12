"""Helper grafis tema patah hati (video #10 + Short 12 Des 2026). Menumpuk di atas lim_kit (video #9)."""
import sys, os
_here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_here, '..', 'video09-limerence'))
from lim_kit import *
sys.path.insert(0, os.path.join(_here, '..', 'video06-ciuman'))
from ciuman_kit import bubble, arrowh, globe

RED = "#d9534f"

def chest_person(x, y, s=1, c=TEAL, d="d1", pain=True):
    """Orang memegang dada, dengan kilat nyeri berdenyut."""
    z = (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">' + person(0, 0, c, 1.0, "bob")
         + f'<path d="M-30 -40q30 10 30 30" stroke="{CREAM}" stroke-width="12" fill="none" stroke-linecap="round"/>')
    if pain:
        z += (f'<g class="beat"><path d="M10-75l14-10l-4 14l16-4l-12 12" stroke="{RED}" stroke-width="5" fill="none" stroke-linejoin="round"/>'
              f'<path d="M-40-80l-14-12l2 16l-16-2l12 10" stroke="{RED}" stroke-width="5" fill="none" stroke-linejoin="round"/></g>')
    return z + '</g></g>'

def broken_heart(x, y, s=1, d="d1", c=BRICK, gap=14):
    """Hati terbelah dua yang sedikit menjauh."""
    hp = "M0 30C-60-10-50-70 0-40C50-70 60-10 0 30z"
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="beat">'
            f'<clipPath id="bhL{x}{y}"><path d="M-80-80H0l-10 25l12 18l-10 20l8 50H-80z"/></clipPath>'
            f'<clipPath id="bhR{x}{y}"><path d="M80-80H0l-10 25l12 18l-10 20l8 50H80z"/></clipPath>'
            f'<g transform="translate({-gap/2} 0) rotate(-6)"><path d="{hp}" fill="{c}" clip-path="url(#bhL{x}{y})"/></g>'
            f'<g transform="translate({gap/2} 0) rotate(6)"><path d="{hp}" fill="{c}" clip-path="url(#bhR{x}{y})"/></g>'
            '</g></g></g>')

def arm_heat(x, y, s=1, d="d1"):
    """Lengan bawah dengan bantalan panas merah menyala + gelombang panas."""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<rect x="-120" y="-22" width="240" height="44" rx="22" fill="{CREAM}" stroke="{DARK}" stroke-width="4"/>'
            f'<rect x="-40" y="-30" width="80" height="60" rx="10" fill="{RED}" class="glow"/>'
            f'<text y="9" text-anchor="middle" {M} font-size="15" fill="{CREAM}">PANAS</text>'
            + "".join(f'<path d="M{dx} -40q-10-15 0-30t0-30" stroke="{BRICK}" stroke-width="5" fill="none" class="bob" opacity=".8"/>' for dx in (-25, 0, 25))
            + '</g></g>')

def thermo(x, y, s=1, d="d1", lvl=.85):
    h = 150 * lvl
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<rect x="-16" y="-90" width="32" height="170" rx="16" fill="{CREAM}" stroke="{DARK}" stroke-width="4"/>'
            f'<circle cy="90" r="28" fill="{RED}" stroke="{DARK}" stroke-width="4"/>'
            f'<g class="growUp"><rect x="-7" y="{80-h:.0f}" width="14" height="{h:.0f}" fill="{RED}"/></g></g></g>')

def venn(x, y, r=90, d="d1", l1="patah hati", l2="sakit fisik", c1=PINK, c2=RED):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}">'
            f'<circle cx="-55" r="{r}" fill="{c1}" opacity=".7"/><circle cx="55" r="{r}" fill="{c2}" opacity=".7"/>'
            f'<text x="-95" y="8" text-anchor="middle" {N} font-size="18" fill="{DARK}">{l1}</text>'
            f'<text x="95" y="8" text-anchor="middle" {N} font-size="18" fill="{CREAM}">{l2}</text>'
            f'<circle r="16" fill="{GOLD}" class="glow"/></g></g>')

def ball(x, y, r=18, d="d1", c=GOLD, cls="bob"):
    return f'<g class="pop {d}"><g class="{cls}"><circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{DARK}" stroke-width="3"/></g></g>'

def pillbottle(x, y, s=1, d="d1", lab="parasetamol"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<rect x="-45" y="-60" width="90" height="120" rx="12" fill="{CREAM}" stroke="{DARK}" stroke-width="4"/>'
            f'<rect x="-50" y="-82" width="100" height="26" rx="6" fill="{BRICK}"/>'
            f'<rect x="-38" y="-20" width="76" height="44" fill="{SKY}"/>'
            f'<text y="7" text-anchor="middle" {N} font-size="12" fill="{DARK}">{lab}</text>'
            f'<ellipse cx="80" cy="40" rx="16" ry="9" fill="{CREAM}" stroke="{DARK}" stroke-width="3" class="bob"/>'
            f'<ellipse cx="110" cy="52" rx="16" ry="9" fill="{CREAM}" stroke="{DARK}" stroke-width="3" class="bob"/></g></g>')

def heart_organ(x, y, s=1, d="d1", balloon=False, c="#c9605a"):
    """Jantung (organ) kartun; balloon=True: bilik kiri menggelembung seperti takotsubo."""
    body = ("M-10-70q-40-10-60 20q-20 40 10 80q30 40 60 50q30-10 55-50q25-45 5-85q-20-30-50-20z" if not balloon else
            "M-10-70q-40-10-60 20q-25 45 0 95q30 55 75 55q50-5 65-60q15-55-10-90q-20-30-50-20z")
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="beat">'
            f'<path d="{body}" fill="{c}" stroke="{DARK}" stroke-width="5"/>'
            f'<path d="M-20-70v-30M5-72v-34M30-60l14-28" stroke="{c}" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M-20-70v-30M5-72v-34M30-60l14-28" stroke="{DARK}" stroke-width="3" fill="none" opacity=".5"/>'
            + (f'<ellipse cx="10" cy="40" rx="40" ry="34" fill="{CREAM}" opacity=".18"/>' if balloon else "")
            + '</g></g></g>')

def octopot(x, y, s=1, d="d1"):
    """Takotsubo: guci perangkap gurita (leher sempit, dasar bulat) + gurita mengintip."""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<path d="M-22-80h44v14q0 10 14 24q44 36 44 82q0 50-80 50t-80-50q0-46 44-82q14-14 14-24z" fill="#a0603c" stroke="{DARK}" stroke-width="5"/>'
            f'<path d="M-50 20h100" stroke="{DARK}" stroke-width="3" opacity=".4"/><path d="M-60 50h120" stroke="{DARK}" stroke-width="3" opacity=".4"/>'
            f'<g class="bob"><circle cy="-92" r="22" fill="{PINK}"/><circle cx="-8" cy="-96" r="4" fill="{DARK}"/><circle cx="8" cy="-96" r="4" fill="{DARK}"/>'
            f'<path d="M-20-78q-10 10-22 4M20-78q10 10 22 4" stroke="{PINK}" stroke-width="7" fill="none" stroke-linecap="round"/></g></g></g>')

def ecg(x, y, w=500, d="d1", c=RED):
    pts = []
    n = 6
    for k in range(n):
        x0 = x - w / 2 + w * k / n
        seg = w / n
        pts += [(x0, y), (x0 + seg * .35, y), (x0 + seg * .42, y - 12), (x0 + seg * .48, y + 10), (x0 + seg * .54, y - 55), (x0 + seg * .6, y + 22), (x0 + seg * .68, y), (x0 + seg, y)]
    p = " ".join(f"{a:.0f},{b:.0f}" for a, b in pts)
    return f'<g class="fadeIn {d}"><polyline points="{p}" fill="none" stroke="{c}" stroke-width="5" stroke-linejoin="round" class="ecg"/></g>'

def calendar(x, y, n="11", lab="minggu", d="d1", c=TEAL):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}">'
            f'<rect x="-70" y="-70" width="140" height="140" rx="14" fill="{CREAM}" stroke="{DARK}" stroke-width="4"/>'
            f'<rect x="-70" y="-70" width="140" height="38" rx="14" fill="{c}"/><rect x="-70" y="-46" width="140" height="14" fill="{c}"/>'
            f'<text y="34" text-anchor="middle" {F} font-size="58" fill="{DARK}">{n}</text>'
            f'<text y="62" text-anchor="middle" {N} font-size="16" fill="{MUTED}">{lab}</text></g></g>')
