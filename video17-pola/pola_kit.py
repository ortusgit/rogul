"""Helper grafis tema pola hubungan/tipe pasangan & resolusi (video #17 + Short 29 Des 2026). Menumpuk di atas phub_kit."""
import sys, os
_here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_here, '..', 'video16-phubbing'))
from phub_kit import *

STYLE = ('<style>.active .drawL{stroke-dasharray:1600;stroke-dashoffset:1600;animation:draw 2.8s ease-out .4s forwards}'
         '.active .drawL2{stroke-dasharray:1600;stroke-dashoffset:1600;animation:draw 2.4s ease-out 1.6s forwards}'
         '.active .spinA{transform-box:fill-box;transform-origin:center;animation:spin 4s linear infinite}</style>')


def tperson(x, y, c=TEAL, s=1, d="", hair=DARK, glasses=False, skirt=False, scarf=None, lab="", cls="bob"):
    """Orang dengan ciri 'tipe': warna rambut, kacamata, syal."""
    body = (f'<path d="M-34 36h68l12 104h-92z" fill="{c}"/>' if skirt
            else f'<rect x="-32" y="36" width="64" height="104" rx="26" fill="{c}"/>')
    hr = f'<path d="M-34 -4q0-40 34-40q34 0 34 40q-8-22-34-22q-26 0-34 22z" fill="{hair}"/>'
    gl = (f'<g fill="none" stroke="{DARK}" stroke-width="3.5"><circle cx="-11" cy="-2" r="9"/><circle cx="11" cy="-2" r="9"/>'
          f'<path d="M-2 -2h4"/></g>') if glasses else ""
    sc = f'<path d="M-30 34q30 14 60 0v12q-30 14-60 0z" fill="{scarf}"/>' if scarf else ""
    lb = T(0, 168, 0, lab, 20, CREAM, N) if lab else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="{cls}">'
            f'<circle r="32" fill="{SKIN}"/>{hr}{body}{sc}'
            f'<circle cx="-11" cy="-2" r="3.5" fill="{DARK}"/><circle cx="11" cy="-2" r="3.5" fill="{DARK}"/>'
            f'<path d="M-8 14q8 6 16 0" stroke="{DARK}" stroke-width="3" fill="none"/>{gl}{lb}</g></g></g>')


def loop(x, y, r=70, d="d1", c=GOLD, lab=""):
    """Panah melingkar berputar (pola berulang)."""
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><g class="spinA">'
            f'<path d="M{r} 0A{r} {r} 0 1 1 {r*0.5:.0f} {-r*0.866:.0f}" stroke="{c}" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<path d="M{r*0.5-20:.0f} {-r*0.866-14:.0f}l28 6l-14 24z" fill="{c}"/></g>'
            + (T(0, 9, 0, lab, 24, CREAM, N) if lab else "") + '</g></g>')


def curve(x, y, w=620, h=200, d="", pts=None, c=GOLD, cls="drawL"):
    """Kurva garis: pts = daftar nilai 0..1 dari kiri ke kanan."""
    pts = pts or [.7, .65, .3, .9, .85, .6, .55]
    n = len(pts) - 1
    P = " ".join(f"{x + i * w / n:.0f},{y + h - v * h:.0f}" for i, v in enumerate(pts))
    return f'<polyline points="{P}" fill="none" stroke="{c}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round" class="{cls} {d}"/>'


def axes(x, y, w=620, h=200, ylab="kepuasan"):
    return (f'<path d="M{x} {y}v{h}h{w}" stroke="{MUTED}" stroke-width="4" fill="none"/>'
            + T(x - 10, y - 10, 0, ylab, 18, MUTED, N, anchor="start"))


def mirror(x, y, s=1, d="d1", inner=""):
    """Cermin oval berbingkai emas, isi = grafis pantulan."""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<ellipse rx="90" ry="120" fill="{GOLD}"/><ellipse rx="76" ry="106" fill="{SKY}" opacity=".35"/>'
            f'<path d="M-40 -70q20-20 40-24" stroke="#fff" stroke-width="8" opacity=".6" fill="none" stroke-linecap="round"/>'
            f'{inner}<rect x="-14" y="118" width="28" height="40" fill="{GOLD}"/></g></g>')


def magnet(x, y, s=1, d="d1", rot=0):
    return (f'<g transform="translate({x} {y}) scale({s}) rotate({rot})"><g class="pop {d}">'
            f'<path d="M-50 -40v40a50 50 0 0 0 100 0v-40h-30v40a20 20 0 0 1 -40 0v-40z" fill="{BRICK}"/>'
            f'<rect x="-50" y="-60" width="30" height="20" fill="{CREAM}"/><rect x="20" y="-60" width="30" height="20" fill="{CREAM}"/>'
            f'<g class="shake"><path d="M-70 -80l-12 -12M0 -86v-16M70 -80l12 -12" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/></g></g></g>')


def puzzle(x, y, s=1, c=TEAL, d="d1", rot=0):
    return (f'<g transform="translate({x} {y}) scale({s}) rotate({rot})"><g class="pop {d}">'
            f'<path d="M-40 -40h28a12 12 0 1 1 24 0h28v28a12 12 0 1 0 0 24v28h-28a12 12 0 1 1 -24 0h-28z" fill="{c}" stroke="{DARK}" stroke-width="4"/></g></g>')


def cig(x, y, s=1, d="d1", broken=False):
    if broken:
        return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
                f'<g transform="rotate(-18) translate(-40 0)"><rect x="-50" y="-10" width="80" height="20" fill="{CREAM}"/><rect x="-50" y="-10" width="24" height="20" fill="{GOLD}"/></g>'
                f'<g transform="rotate(18) translate(40 0)"><rect x="-30" y="-10" width="60" height="20" fill="{CREAM}"/><rect x="22" y="-10" width="8" height="20" fill="{BRICK}"/></g></g></g>')
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<rect x="-80" y="-10" width="160" height="20" fill="{CREAM}"/><rect x="-80" y="-10" width="44" height="20" fill="{GOLD}"/>'
            f'<rect x="72" y="-10" width="8" height="20" fill="{BRICK}"/>'
            f'<g class="steam"><path d="M88 -18q12-16 0-32q-12-16 0-32" stroke="{MUTED}" stroke-width="5" fill="none"/></g></g></g>')


def runner(x, y, c=TEAL, s=1, d="", skirt=False):
    """Orang berlari (kaki & lengan berayun)."""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="bob">'
            f'<circle r="28" fill="{SKIN}"/><circle cx="8" cy="-2" r="3.5" fill="{DARK}"/>'
            f'<path d="M-30 -12q30-30 60-6" stroke="{DARK}" stroke-width="10" fill="none"/>'
            f'<rect x="-24" y="32" width="48" height="74" rx="20" fill="{c}" transform="rotate(10)"/>'
            f'<g class="swing"><path d="M-6 100l-30 44M10 100l34 36" stroke="{c}" stroke-width="16" stroke-linecap="round"/></g>'
            f'<path d="M-20 50l-30 26M20 46l30 -16" stroke="{c}" stroke-width="12" stroke-linecap="round"/></g></g></g>')


def couch(x, y, c=TEAL, s=1, d=""):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<rect x="-90" y="20" width="180" height="50" rx="16" fill="#7a5638"/><rect x="-90" y="-20" width="180" height="50" rx="16" fill="#8b6a4a"/>'
            f'<circle cx="0" cy="-40" r="26" fill="{SKIN}"/><rect x="-26" y="-14" width="52" height="56" rx="20" fill="{c}"/>'
            f'<circle cx="-8" cy="-42" r="3" fill="{DARK}"/><circle cx="8" cy="-42" r="3" fill="{DARK}"/></g></g>')


def checklist(x, y, items, d0=1, w=300):
    out = f'<g transform="translate({x} {y})"><g class="pop d{d0}"><rect x="-20" y="-40" width="{w}" height="{len(items)*52+44}" rx="12" fill="{CREAM}"/>'
    for i, it in enumerate(items):
        yy = i * 52
        out += (f'<rect x="0" y="{yy-20}" width="30" height="30" rx="6" fill="none" stroke="{DARK}" stroke-width="4"/>'
                f'<path d="M5 {yy-6}l9 10l16-22" stroke="{GREEN}" stroke-width="6" fill="none" class="pop d{d0+1+i}"/>'
                f'<text x="44" y="{yy+3}" {N} font-size="22" fill="{DARK}">{it}</text>')
    return out + '</g></g>'


def badge2027(x, y, d="d1", s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="zoomIn {d}">'
            f'<circle r="70" fill="{GOLD}"/><circle r="58" fill="none" stroke="{CREAM}" stroke-width="4" stroke-dasharray="8 8"/>'
            f'<text y="14" text-anchor="middle" {F} font-size="44" fill="{DARK}">2027</text></g></g>')


def spark(x, y, d="d1", c=GOLD, s=1):
    rays = "".join(f'<line x1="0" y1="0" x2="{40*__import__("math").cos(a/8*6.283):.0f}" y2="{40*__import__("math").sin(a/8*6.283):.0f}" stroke="{c}" stroke-width="5" stroke-linecap="round"/>' for a in range(8))
    return f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="beat">{rays}</g></g></g>'


def face_outline(x, y, s=1, d="d1", c=SKIN, hair=DARK, lab=""):
    """Wajah sederhana untuk perbandingan kemiripan (suami vs ayah)."""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}">'
            f'<ellipse rx="54" ry="66" fill="{c}"/><path d="M-54 -14q0-60 54-60q54 0 54 60q-14-30-54-30q-40 0-54 30z" fill="{hair}"/>'
            f'<circle cx="-18" cy="0" r="5" fill="{DARK}"/><circle cx="18" cy="0" r="5" fill="{DARK}"/>'
            f'<path d="M-30 -16h20M10 -16h20" stroke="{DARK}" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M0 4v18h-8" stroke="{DARK}" stroke-width="3" fill="none"/><path d="M-16 38q16 8 32 0" stroke="{DARK}" stroke-width="4" fill="none"/>'
            f'<path d="M-22 48q22 16 44 0" stroke="{hair}" stroke-width="6" fill="none"/>'
            + (T(0, 100, 0, lab, 20, CREAM, N) if lab else "") + '</g></g>')
