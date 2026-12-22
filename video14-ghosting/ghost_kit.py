"""Helper grafis tema ghosting (video #14 + Short 22 Des 2026). Menumpuk di atas tarik_kit/perawan_kit."""
import sys, os
_here = os.path.dirname(os.path.abspath(__file__))
for _p in ('video12-tertarik', 'video13-keperawanan', 'video06-ciuman', 'video07-kamasutra', 'video10-patah-hati', 'video09-limerence'):
    sys.path.insert(0, os.path.join(_here, '..', _p))
from tarik_kit import *
from perawan_kit import couple, bigx, check, padlock, clipboard, doc
from ciuman_kit import dotgrid, arrowh
from kama_kit import icon_circle
from ph_kit import broken_heart, calendar, ecg
from lim_kit import face, profile, qperson, crack_heart, digi

def ghost(x, y, s=1, d="d1", c=CREAM, cls="floatY"):
    """Hantu kartun (ghosting)."""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="{cls}">'
            f'<path d="M-46 40V-10a46 46 0 0 1 92 0V40l-15-14-16 14-15-14-15 14-15-14z" fill="{c}" opacity=".92" stroke="{DARK}" stroke-width="4"/>'
            f'<ellipse cx="-16" cy="-8" rx="7" ry="10" fill="{DARK}"/><ellipse cx="16" cy="-8" rx="7" ry="10" fill="{DARK}"/>'
            f'<ellipse cx="0" cy="16" rx="8" ry="10" fill="{DARK}"/></g></g></g>')

def wall(x, y, w=300, h=40, txt="DITOLAK", d="d1", c=BRICK):
    """Pintu/tembok tegas: penolakan jelas."""
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="8" fill="{c}" stroke="{DARK}" stroke-width="4"/>'
            f'<text y="9" text-anchor="middle" {F} font-size="24" fill="{CREAM}">{txt}</text></g></g>')

def fog(x, y, w=260, d="d1"):
    """Kabut tanda tanya: ketidakpastian."""
    qs = "".join(f'<text x="{-w/2 + 20 + i*(w-40)/4:.0f}" y="{(i%2)*24}" text-anchor="middle" {F} font-size="{34+(i%3)*8}" fill="{MUTED}" class="floatY">?</text>' for i in range(5))
    return (f'<g transform="translate({x} {y})"><g class="fadeIn {d}"><ellipse rx="{w/2}" ry="48" fill="#6f6a80" opacity=".35"/>{qs}</g></g>')

def daybar(x, y, vals, c, lab, d="d1", w=34, gap=12, hmax=150):
    """Grafik batang harian (skematis)."""
    out = f'<g transform="translate({x} {y})">'
    for i, v in enumerate(vals):
        h = v * hmax
        out += f'<g class="pop {d}"><rect x="{i*(w+gap)}" y="{-h}" width="{w}" height="{h}" rx="5" fill="{c}"/></g>'
        out += f'<text x="{i*(w+gap)+w/2}" y="22" text-anchor="middle" {N} font-size="14" fill="{MUTED}">H{i+4}</text>'
    out += f'<text x="{len(vals)*(w+gap)/2}" y="50" text-anchor="middle" {N} font-size="18" fill="{c}">{lab}</text></g>'
    return out
