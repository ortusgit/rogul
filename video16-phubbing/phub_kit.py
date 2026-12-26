"""Helper grafis tema phubbing/ponsel (video #16 + Short 26 Des 2026). Menumpuk di atas capek_kit."""
import sys, os
_here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_here, '..', 'video15-capek'))
from capek_kit import *


def phubber(x, y, c=TEAL, s=1, d="", skirt=False, glow=True, notif=False):
    """Orang menunduk ke ponsel; wajah diterangi layar."""
    body = (f'<path d="M-34 36h68l12 104h-92z" fill="{c}"/>' if skirt
            else f'<rect x="-32" y="36" width="64" height="104" rx="26" fill="{c}"/>')
    gl = (f'<path d="M-6 58L-30 6h60L6 58z" fill="{SKY}" opacity=".28" class="glow"/>' if glow else "")
    nt = (f'<g class="pop d2"><circle cx="26" cy="40" r="11" fill="{RED}"/><text x="26" y="45" text-anchor="middle" {N} font-size="13" fill="{CREAM}">3</text></g>' if notif else "")
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="bob {d}">'
            f'<g transform="rotate(8)"><circle r="32" fill="{CREAM}"/></g>{body}'
            f'<circle cx="-9" cy="6" r="4" fill="{DARK}"/><circle cx="11" cy="7" r="4" fill="{DARK}"/>'
            f'<path d="M-6 19h12" stroke="{DARK}" stroke-width="3"/>'
            f'{gl}<g transform="translate(0 66) rotate(-12)"><rect x="-15" y="-24" width="30" height="48" rx="6" fill="{DARK}" stroke="{SKY}" stroke-width="3"/>'
            f'<rect x="-11" y="-19" width="22" height="36" fill="{SKY}" class="glow"/></g>'
            f'<path d="M-30 70q14 10 22 2M30 70q-14 10-22 2" stroke="{c}" stroke-width="12" stroke-linecap="round" fill="none"/>{nt}'
            f'</g></g>')


def ignored(x, y, c=PINK, s=1, d="", skirt=True, bubble_txt="…"):
    """Orang yang diabaikan: menoleh, mulut datar, gelembung kosong."""
    return (person(x, y, c, s, cls=d, skirt=skirt)
            + f'<g transform="translate({x + 40 * s} {y - 60 * s}) scale({s})"><g class="pop {d or "d1"}">'
              f'<rect x="-34" y="-22" width="68" height="40" rx="16" fill="{CREAM}"/><path d="M-20 16l-8 14 18-12z" fill="{CREAM}"/>'
              f'<text y="6" text-anchor="middle" {N} font-size="22" fill="{DARK}">{bubble_txt}</text></g></g>')


def table(x, y, w=300, d="d1", c="#7a5638"):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><rect x="{-w/2}" y="0" width="{w}" height="16" rx="6" fill="{c}"/>'
            f'<rect x="{-w/2 + 20}" y="16" width="12" height="70" fill="{c}"/><rect x="{w/2 - 32}" y="16" width="12" height="70" fill="{c}"/></g></g>')


def flatphone(x, y, s=1, d="d1", face_down=False, buzz=False):
    """Ponsel tergeletak di meja (tampak atas miring)."""
    scr = DARK if face_down else SKY
    bz = (f'<path d="M-44 -6l-8 -4M-44 6l-8 4M44 -6l8 -4M44 6l8 4" stroke="{GOLD}" stroke-width="4" class="blink"/>' if buzz else "")
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><rect x="-38" y="-14" width="76" height="28" rx="7" fill="{DARK}" stroke="#90a4ae" stroke-width="3"/>'
            f'<rect x="-32" y="-9" width="64" height="18" rx="3" fill="{scr}"/>{bz}</g></g>')


def plate_food(x, y, s=1, d="d1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><ellipse rx="40" ry="12" fill="{CREAM}"/><ellipse rx="26" ry="7" fill="#e0b061"/>'
            f'<circle cx="-8" cy="-4" r="6" fill="{GREEN}"/><circle cx="9" cy="-3" r="5" fill="{BRICK}"/></g></g>')


def chain(x, y, labels, d0=1, c=GOLD, gap=170):
    """Rantai kotak bertahap dengan panah."""
    out = ""
    for i, lab in enumerate(labels):
        d = f"d{min(3, d0 + i)}" if i < 3 else "d3"
        xx = x + i * gap
        out += (f'<g transform="translate({xx} {y})"><g class="pop {d}"><rect x="-72" y="-34" width="144" height="68" rx="14" fill="{BG2}" stroke="{c}" stroke-width="4"/>'
                f'<text y="-4" text-anchor="middle" {N} font-size="17" fill="{CREAM}">{lab[0]}</text>'
                f'<text y="20" text-anchor="middle" {N} font-size="17" fill="{lab[2] if len(lab) > 2 else GOLD}">{lab[1]}</text></g></g>')
        if i:
            out += f'<text x="{xx - gap / 2}" y="{y + 8}" text-anchor="middle" {N} font-size="26" fill="{c}" class="fadeIn {d}">→</text>'
    return out


def bigpct(x, y, txt, sub, c=GOLD, d="d1", size=96):
    return (T(x, y, 0, txt, size, c, cls=f"zoomIn {d}")
            + T(x, y + 40, 0, sub, 22, CREAM, N, cls=f"fadeIn {d}"))


def nophone(x, y, r=60, d="d1"):
    """Rambu dilarang ponsel."""
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><circle r="{r}" fill="{CREAM}" stroke="{RED}" stroke-width="10"/>'
            f'<rect x="-14" y="-28" width="28" height="56" rx="5" fill="{DARK}"/><rect x="-10" y="-22" width="20" height="40" fill="{SKY}"/>'
            f'<line x1="{-r*.7}" y1="{-r*.7}" x2="{r*.7}" y2="{r*.7}" stroke="{RED}" stroke-width="10"/></g></g>')


def virus(x, y, s=1, d="d1"):
    """Ikon 'menular': ponsel bercabang ke tiga orang kecil."""
    out = f'<g transform="translate({x} {y}) scale({s})">'
    for i, (dx, dy, c) in enumerate([(-110, 60, TEAL), (0, 90, PINK), (110, 60, GOLD)]):
        dd = ["d1", "d2", "d3"][i]
        out += (f'<line x1="0" y1="0" x2="{dx}" y2="{dy - 30}" stroke="{MUTED}" stroke-width="4" stroke-dasharray="6 6" class="fadeIn {dd}"/>'
                + phubber(dx, dy, c, .45, dd, glow=False))
    out += phubber(0, -60, BRICK, .55, "", notif=True) + '</g>'
    return out
