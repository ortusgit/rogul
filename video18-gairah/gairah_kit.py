"""Helper grafis tema gairah/hal baru bersama & tradisi tahun baru (video #18 + Short 31 Des 2026). Menumpuk di atas pola_kit."""
import sys, os
_here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_here, '..', 'video17-pola'))
from pola_kit import *


def strap(x1, y1, x2, y2, d="d1", c="#2f6f8f"):
    """Tali velcro yang mengikat dua titik (pergelangan)."""
    return (f'<g class="pop {d}"><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="14" stroke-linecap="round"/>'
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#ffffff55" stroke-width="3" stroke-dasharray="4 5"/></g>')


def crawler(x, y, c=TEAL, s=1, d="", hair=DARK, flip=False):
    """Tokoh merangkak (tampak samping)."""
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})"><g class="pop {d}"><g class="bob">'
            f'<rect x="-45" y="-30" width="80" height="30" rx="14" fill="{c}"/>'
            f'<line x1="-35" y1="-4" x2="-38" y2="30" stroke="{c}" stroke-width="12" stroke-linecap="round"/>'
            f'<line x1="25" y1="-4" x2="28" y2="30" stroke="{c}" stroke-width="12" stroke-linecap="round"/>'
            f'<circle cx="55" cy="-30" r="20" fill="{SKIN}"/><path d="M37 -38q18-20 38 0" fill="{hair}"/>'
            f'<circle cx="62" cy="-31" r="3" fill="{DARK}"/></g></g></g>')


def pillow(x, y, s=1, d="d1", c=CREAM):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="floatY">'
            f'<rect x="-45" y="-18" width="90" height="36" rx="18" fill="{c}" stroke="{GOLD}" stroke-width="4"/>'
            f'<line x1="-30" y1="0" x2="30" y2="0" stroke="{GOLD}" stroke-width="2" stroke-dasharray="6 6"/></g></g></g>')


def barrier(x, y, w=40, h=70, d="d1", c=BRICK):
    return (f'<g class="pop {d}"><rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" rx="6" fill="{c}"/>'
            f'<line x1="{x-w/2}" y1="{y-h/2}" x2="{x+w/2}" y2="{y-h/2}" stroke="{CREAM}" stroke-width="4"/></g>')


def ball(x, y, r=18, d="d1", c=SKY, roll=True):
    cls = "spinA" if roll else ""
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><g class="{cls}"><circle r="{r}" fill="{c}"/>'
            f'<path d="M{-r} 0h{2*r}M0 {-r}v{2*r}" stroke="{DARK}" stroke-width="2" opacity=".4"/></g></g></g>')


def meter(x, y, lvl, lab, c=GREEN, d="d1", h=150, w=46):
    """Batang ukur vertikal yang tumbuh."""
    fh = h * lvl
    return (f'<g class="pop {d}"><rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" rx="10" fill="#00000033" stroke="{CREAM}" stroke-width="3"/>'
            f'<rect x="{x-w/2+5}" y="{y-fh+5}" width="{w-10}" height="{fh-10:.0f}" rx="6" fill="{c}" class="growUp {d}"/></g>'
            + T(x, y + 30, 0, lab, 20, CREAM, N, cls=f"fadeIn {d}"))


def bridge(x, y, w=420, d="d1", c="#8b6a4a"):
    """Jembatan gantung bergoyang."""
    planks = "".join(f'<rect x="{x - w/2 + i*w/12:.0f}" y="{y + 18*__import__("math").sin(i/11*3.14159):.0f}" width="{w/12-4:.0f}" height="10" fill="{c}"/>' for i in range(12))
    return (f'<g class="pop {d}"><g class="sway">'
            f'<path d="M{x-w/2} {y-60} Q{x} {y+10} {x+w/2} {y-60}" stroke="{CREAM}" stroke-width="4" fill="none"/>'
            f'<path d="M{x-w/2} {y} Q{x} {y+36} {x+w/2} {y}" stroke="{c}" stroke-width="3" fill="none"/>'
            f'{planks}</g>'
            f'<rect x="{x-w/2-10}" y="{y-70}" width="12" height="90" fill="{c}"/><rect x="{x+w/2-2}" y="{y-70}" width="12" height="90" fill="{c}"/></g>')


def grapes(x, y, s=1, d="d1", c="#7fb24a", n=12, lab=True):
    """Dua belas butir anggur bernomor dalam lingkaran (bulan)."""
    import math
    out = f'<g transform="translate({x} {y}) scale({s})">'
    for i in range(n):
        a = -math.pi/2 + i * 2*math.pi/n
        gx, gy = 70*math.cos(a), 70*math.sin(a)
        dd = f"d{1 + i//4}"
        out += f'<g class="pop {dd}"><circle cx="{gx:.0f}" cy="{gy:.0f}" r="17" fill="{c}" stroke="#4d7a25" stroke-width="3"/>'
        if lab:
            out += f'<text x="{gx:.0f}" y="{gy+6:.0f}" text-anchor="middle" font-size="15" fill="{DARK}" {N}>{i+1}</text>'
        out += '</g>'
    return out + '</g>'


def suitcase(x, y, s=1, d="d1", c=BRICK, roll=True):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="{"bob" if roll else ""}">'
            f'<rect x="-40" y="-55" width="80" height="100" rx="10" fill="{c}"/>'
            f'<rect x="-14" y="-72" width="28" height="18" rx="5" fill="none" stroke="{DARK}" stroke-width="5"/>'
            f'<line x1="-15" y1="-45" x2="-15" y2="35" stroke="#00000033" stroke-width="4"/><line x1="15" y1="-45" x2="15" y2="35" stroke="#00000033" stroke-width="4"/>'
            f'<circle cx="-25" cy="52" r="8" fill="{DARK}"/><circle cx="25" cy="52" r="8" fill="{DARK}"/></g></g></g>')


def wave(x, y, w=200, d="d1", c=SKY, n=1):
    out = ""
    for k in range(n):
        yy = y + k*22
        segs = "".join(f"q{w/8:.0f} -22 {w/4:.0f} 0" for _ in range(4))
        out += f'<path d="M{x-w/2} {yy}{segs}" stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round" class="pop {d}"/>'
    return f'<g class="floatY">{out}</g>'


def undies(x, y, s=1, d="d1", c=RED):
    """Celana dalam bermotif hati (kartun, sopan)."""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="floatY">'
            f'<path d="M-50 -30h100v18l-30 42h-40l-30-42z" fill="{c}"/>'
            f'<rect x="-50" y="-30" width="100" height="12" fill="#00000030"/>'
            f'<path d="M0 6c-6-10-20-2-10 8l10 8l10-8c10-10-4-18-10-8z" fill="{CREAM}"/></g></g></g>')


def compass_rose(x, y, s=1, d="d1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="spinA">'
            f'<circle r="40" fill="{CREAM}" stroke="{GOLD}" stroke-width="5"/>'
            f'<path d="M0 -34L8 0L0 34L-8 0z" fill="{RED}"/><path d="M-34 0L0 8L34 0L0 -8z" fill="{DARK}" opacity=".6"/></g></g></g>')
