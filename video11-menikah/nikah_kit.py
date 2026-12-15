"""Helper grafis tema sejarah pernikahan (video #11 + Short 15 Des 2026). Menumpuk di atas ph_kit & kama_kit."""
import sys, os
_here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_here, '..', 'video10-patah-hati')); sys.path.insert(0, os.path.join(_here, '..', 'video07-kamasutra'))
from ph_kit import *
from kama_kit import gentleman, scholar, stamp, pill, manuscript, leafpage, icon_circle
SKIN = "#e8c39e"

def hand(x, y, s=1, d="d1", ring=True, glow=True, c=SKIN):
    """Telapak tangan kiri tegak; cincin emas di jari manis (jari ke-4). (x,y)=pergelangan."""
    fingers = [(-46, -150, 26), (-16, -178, 26), (14, -172, 26), (42, -148, 24)]  # telunjuk..kelingking
    out = f'<g transform="translate({x} {y}) scale({s})"><g class="growUp {d}">'
    out += f'<rect x="-60" y="-110" width="128" height="120" rx="34" fill="{c}"/>'
    for fx, fy, w in fingers:
        out += f'<rect x="{fx-w/2}" y="{fy}" width="{w}" height="{-fy-80}" rx="{w/2}" fill="{c}"/>'
    out += f'<rect x="-104" y="-96" width="26" height="80" rx="13" fill="{c}" transform="rotate(-32 -80 -30)"/>'
    if ring:
        g = f'<circle cx="42" cy="-128" r="26" fill="{GOLD}" opacity=".35" class="beat"/>' if glow else ""
        out += g + f'<rect x="26" y="-134" width="32" height="12" rx="5" fill="{GOLD}" stroke="#8a6420" stroke-width="2"/>'
    return out + '</g></g>'

def ring(x, y, s=1, d="d1", cls="pop"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="{cls} {d}"><circle r="30" fill="none" stroke="{GOLD}" stroke-width="10"/>'
            f'<path d="M-10-34l10-14 10 14z" fill="{SKY}"/></g></g>')

def pyramid(x, y, s=1, d="d1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="growUp {d}"><path d="M-70 0L0-80 70 0z" fill="{GOLD}"/>'
            f'<path d="M0-80L70 0H20z" fill="#b88630"/></g></g>')

def tablet(x, y, s=1, d="d1", rot=-4):
    """Lempeng tanah liat berhuruf paku."""
    lines = "".join(f'<path d="M-50 {-40+k*18}h100" stroke="#7a5638" stroke-width="3" stroke-dasharray="6 5"/>' for k in range(5))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><g class="pop {d}"><rect x="-66" y="-60" width="132" height="120" rx="16" fill="#c79a6b"/>{lines}</g></g>')

def church(x, y, s=1, d="d1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="growUp {d}"><rect x="-50" y="-70" width="100" height="70" fill="{CREAM}"/>'
            f'<path d="M-60-70L0-120 60-70z" fill="{BRICK}"/><rect x="-12" y="-150" width="24" height="40" fill="{CREAM}"/><path d="M0-175v22M-9-166h18" stroke="{GOLD}" stroke-width="5"/>'
            f'<path d="M-14 0v-30a14 14 0 0 1 28 0v30z" fill="{DARK}"/></g></g>')

def money(x, y, s=1, d="d1", lab="$"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><path d="M-34-10q0-30 34-30t34 30v34q0 16-34 16t-34-16z" fill="#c79a6b"/>'
            f'<path d="M-12-44l12 8 12-8" stroke="#7a5638" stroke-width="5" fill="none"/>'
            f'<text y="22" text-anchor="middle" {F} font-size="34" fill="{DARK}">{lab}</text></g></g>')

def arrow(x1, y1, x2, y2, c=GOLD, d="d1", w=6):
    return (f'<g class="fadeIn {d}"><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<circle cx="{x2}" cy="{y2}" r="{w+3}" fill="{c}"/></g>')
