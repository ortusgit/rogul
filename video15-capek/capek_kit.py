"""Helper grafis tema capek, stres & kurang tidur (video #15 + Short 24 Des 2026). Menumpuk di atas ghost_kit."""
import sys, os
_here = os.path.dirname(os.path.abspath(__file__))
for _p in ('video14-ghosting', 'video11-menikah'):
    sys.path.insert(0, os.path.join(_here, '..', _p))
from ghost_kit import *
from kama_kit import bed, moon
from nikah_kit import arrow


def battery(x, y, lvl=.2, s=1, d="d1", c=None, cls="pop", bolt=False):
    """Baterai horizontal; lvl 0..1."""
    c = c or (RED if lvl < .3 else (GOLD if lvl < .7 else GREEN))
    w = int(150 * lvl)
    b = (f'<path d="M-8-30l-14 32h12l-6 28 22-36h-12l8-24z" fill="{GOLD}" class="blink"/>' if bolt else "")
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="{cls} {d}">'
            f'<rect x="-85" y="-40" width="170" height="80" rx="14" fill="{DARK}" stroke="{CREAM}" stroke-width="6"/>'
            f'<rect x="88" y="-16" width="14" height="32" rx="4" fill="{CREAM}"/>'
            f'<rect x="-75" y="-30" width="{w}" height="60" rx="8" fill="{c}"/>{b}</g></g>')


def charging(x, y, s=1, d="d1"):
    """Baterai yang terisi (animasi growUp via 3 bar)."""
    bars = "".join(f'<rect x="{-72 + k*50}" y="-28" width="44" height="56" rx="6" fill="{GREEN}" class="fadeIn d{k+2}"/>' for k in range(3))
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<rect x="-85" y="-40" width="170" height="80" rx="14" fill="{DARK}" stroke="{CREAM}" stroke-width="6"/>'
            f'<rect x="88" y="-16" width="14" height="32" rx="4" fill="{CREAM}"/>{bars}'
            f'<path d="M-8-30l-14 32h12l-6 28 22-36h-12l8-24z" fill="{GOLD}" class="blink"/></g></g>')


def zzz(x, y, s=1, d="d1", c=SKY):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="fadeIn {d}"><g class="floatY">'
            + T(0, 0, 0, "z", 26, c) + T(22, -26, 0, "z", 34, c) + T(50, -60, 0, "Z", 44, c) + '</g></g></g>')


def tired(x, y, c=TEAL, s=1, d="", skirt=False, bags=True):
    """Orang capek: mata setengah tertutup + kantung mata."""
    eyes = (f'<path d="M-16-2h12M4-2h12" stroke="{DARK}" stroke-width="4" stroke-linecap="round"/>'
            + (f'<path d="M-16 5q6 4 12 0M4 5q6 4 12 0" stroke="#8a6bbf" stroke-width="3" fill="none"/>' if bags else "")
            + f'<path d="M-7 18q7-4 14 0" stroke="{DARK}" stroke-width="3" fill="none"/>')
    body = (f'<path d="M-34 36h68l12 104h-92z" fill="{c}"/>' if skirt else f'<rect x="-32" y="36" width="64" height="104" rx="26" fill="{c}"/>')
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="sway {d}">'
            f'<circle r="32" fill="{CREAM}"/>{body}{eyes}</g></g>')


def angry(x, y, c=GOLD, s=1, d="", skirt=False):
    body = (f'<path d="M-34 36h68l12 104h-92z" fill="{c}"/>' if skirt else f'<rect x="-32" y="36" width="64" height="104" rx="26" fill="{c}"/>')
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="shake {d}">'
            f'<circle r="32" fill="{CREAM}"/>{body}'
            f'<path d="M-18-12l12 6M18-12l-12 6" stroke="{DARK}" stroke-width="4" stroke-linecap="round"/>'
            f'<circle cx="-10" cy="0" r="4" fill="{DARK}"/><circle cx="10" cy="0" r="4" fill="{DARK}"/>'
            f'<path d="M-9 20q9-8 18 0" stroke="{DARK}" stroke-width="3" fill="none"/></g></g>')


def doll(x, y, s=1, d="d1", pins=3):
    """Boneka kain (eksperimen 'voodoo doll') dengan jarum."""
    p = "".join(f'<g class="dropIn d{min(8, k+2)}"><line x1="{-20+k*14}" y1="{-10+(k%2)*30}" x2="{-34+k*14}" y2="{-44+(k%2)*30}" stroke="{MUTED}" stroke-width="3"/>'
                f'<circle cx="{-34+k*14}" cy="{-44+(k%2)*30}" r="5" fill="{[RED, GOLD, SKY, PINK, GREEN][k % 5]}"/></g>' for k in range(pins))
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<circle cy="-50" r="26" fill="#c9a77c"/><path d="M-22 -26h44l10 70h-20l-12-30-12 30h-20z" fill="#c9a77c"/>'
            f'<path d="M-22-18l-28 20M22-18l28 20" stroke="#c9a77c" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M-9-56l6 6M-3-56l-6 6M3-56l6 6M9-56l-6 6" stroke="{DARK}" stroke-width="2"/>'
            f'<path d="M-8-38q8 4 16 0" stroke="{DARK}" stroke-width="2" fill="none"/>{p}</g></g>')


def tower(x, y, s=1, d="d1"):
    """Menara ATC + pesawat."""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<path d="M-14 0h28l8-140h-44z" fill="{MUTED}"/>'
            f'<path d="M-46-140h92l-12-40h-68z" fill="{SKY}" stroke="{CREAM}" stroke-width="4"/>'
            f'<rect x="-40" y="-148" width="80" height="10" fill="{CREAM}"/><circle cy="-192" r="6" fill="{RED}" class="blink"/></g></g>')


def plane(x, y, s=1, d="d1", cls="flyIn", c=CREAM):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="{cls} {d}">'
            f'<path d="M-50 0q0-8 10-8h70q20 0 22 8q-2 8-22 8h-70q-10 0-10-8z" fill="{c}"/>'
            f'<path d="M-6-6l-18-30h12l26 30zM-6 6l-18 30h12l26-30zM-44-6l-10-16h8l12 16z" fill="{c}"/>'
            f'<circle cx="34" cy="-2" r="3" fill="{SKY}"/><circle cx="20" cy="-2" r="3" fill="{SKY}"/></g></g>')


def laptop(x, y, s=1, d="d1", txt="DEADLINE"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<rect x="-80" y="-100" width="160" height="100" rx="8" fill="{DARK}" stroke="{MUTED}" stroke-width="5"/>'
            f'<rect x="-70" y="-90" width="140" height="80" fill="{BRICK}"/>' + T(0, -42, 0, txt, 18, CREAM, N, cls="blink") +
            f'<path d="M-100 0h200l-14 14h-172z" fill="{MUTED}"/></g></g>')


def plate(x, y, s=1, d="d1", empty=True):
    food = "" if empty else f'<circle cx="-10" cy="-6" r="14" fill="{GOLD}"/><circle cx="14" cy="-4" r="10" fill="{GREEN}"/>'
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><ellipse rx="60" ry="22" fill="{CREAM}"/>'
            f'<ellipse rx="40" ry="13" fill="none" stroke="{MUTED}" stroke-width="3"/>{food}</g></g>')


def glucose(x, y, pct=.25, d="d1", lab="gula darah"):
    return gauge(x, y, lab, pct, RED if pct < .4 else GREEN, d)
