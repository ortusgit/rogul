"""Helper grafis tema mitos keperawanan (video #13 + Short 19 Des 2026: tes keperawanan, asal mitos darah).
Menumpuk di atas tarik_kit (video #12) -> lim_kit, ph_kit, kama_kit, ciuman_kit."""
import sys, os, math
_here = os.path.dirname(os.path.abspath(__file__))
for _p in ('video12-tertarik', 'video11-menikah', 'video06-ciuman', 'video07-kamasutra'):
    sys.path.insert(0, os.path.join(_here, '..', _p))
from tarik_kit import *
from ciuman_kit import globe, dotgrid
from kama_kit import icon_circle, bed, stamp, pill
from nikah_kit import church, money

BLOOD = "#c0392b"
WHITE = "#fbf6ea"

def padlock(x, y, s=1, d="", c=GOLD):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="shake">'
            f'<path d="M-38-20v-30a38 38 0 0 1 76 0v30" fill="none" stroke="{MUTED}" stroke-width="14"/>'
            f'<rect x="-60" y="-24" width="120" height="96" rx="16" fill="{c}" stroke="{DARK}" stroke-width="5"/>'
            f'<circle cy="16" r="12" fill="{DARK}"/><rect x="-5" y="18" width="10" height="28" fill="{DARK}"/></g></g></g>')

def bigx(x, y, r=70, d="d1", c=RED):
    return (f'<g transform="translate({x} {y})"><g class="zoomIn {d}"><path d="M{-r} {-r}L{r} {r}M{r} {-r}L{-r} {r}" stroke="{c}" stroke-width="16" stroke-linecap="round"/></g></g>')

def check(x, y, r=40, d="d1", c=GREEN):
    return (f'<g transform="translate({x} {y})"><g class="zoomIn {d}"><path d="M{-r} 0L{-r*0.3:.0f} {r*0.7:.0f}L{r} {-r*0.7:.0f}" fill="none" stroke="{c}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></g></g>')

def ringshape(x, y, d="d1", c=PINK, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="bob"><circle r="62" fill="{c}"/><circle r="30" fill="{BG1}"/></g></g></g>')

def crescent(x, y, d="d1", c=PINK, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="bob"><path d="M-62 0a62 62 0 0 0 124 0a62 62 0 0 0 -124 0z" fill="{c}"/>'
            f'<ellipse cy="-14" rx="40" ry="38" fill="{BG1}"/></g></g></g>')

def fringe(x, y, d="d1", c=PINK, s=1):
    """Variasi bentuk bergerigi (skematis)."""
    pts = " ".join(f"{(62 if k % 2 == 0 else 48) * math.cos(k * math.pi / 9):.0f},{(62 if k % 2 == 0 else 48) * math.sin(k * math.pi / 9):.0f}" for k in range(18))
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="bob"><polygon points="{pts}" fill="{c}"/><circle r="32" fill="{BG1}"/></g></g></g>')

def drop(x, y, s=1, d="d1", c=BLOOD, cls="pop"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="{cls} {d}"><path d="M0-40C14-18 26-4 26 12a26 26 0 0 1-52 0c0-16 12-30 26-52z" fill="{c}"/>'
            f'<ellipse cx="-9" cy="8" rx="6" ry="10" fill="#fff" opacity=".35"/></g></g>')

def sheet(x, y, s=1, d="d1", stain=True, held=False):
    """Seprai putih (dibentangkan), opsional noda merah."""
    out = f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="{"sway" if held else ""}">'
    out += f'<path d="M-120-80h240l-10 150c-40 14-80-10-110 4s-70 10-110-4z" fill="{WHITE}" stroke="{MUTED}" stroke-width="3"/>'
    out += f'<path d="M-80-60v120M-20-70v130M40-60v120" stroke="#e5dccb" stroke-width="3"/>'
    if stain:
        out += f'<ellipse cx="20" cy="10" rx="26" ry="18" fill="{BLOOD}" opacity=".85"/><ellipse cx="2" cy="22" rx="10" ry="7" fill="{BLOOD}" opacity=".7"/>'
    if held:
        out += f'<circle cx="-124" cy="-80" r="12" fill="{SKIN}"/><circle cx="124" cy="-80" r="12" fill="{SKIN}"/>'
    return out + '</g></g></g>'

def doc(x, y, w, h, title, lines, d="d1", rot=-2, head=BRICK):
    out = f'<g transform="translate({x} {y}) rotate({rot})"><g class="pop {d}"><rect width="{w}" height="{h}" rx="8" fill="{CREAM}"/><rect width="{w}" height="10" rx="4" fill="{head}"/>'
    out += f'<text x="{w/2}" y="44" text-anchor="middle" {F} font-size="22" fill="{DARK}">{title}</text>'
    for k, l in enumerate(lines):
        out += f'<text x="{w/2}" y="{84+k*30}" text-anchor="middle" {N} font-size="19" fill="#5a423b">{l}</text>'
    return out + '</g></g>'

def clipboard(x, y, s=1, d="d1", title="HASIL", line="PERAWAN?", rot=-3):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><g class="pop {d}"><rect x="-90" y="-110" width="180" height="230" rx="12" fill="#8a6447"/>'
            f'<rect x="-76" y="-94" width="152" height="200" rx="6" fill="{CREAM}"/><rect x="-34" y="-122" width="68" height="28" rx="8" fill="{MUTED}"/>'
            f'<text y="-54" text-anchor="middle" {F} font-size="22" fill="{DARK}">{title}</text>'
            f'<path d="M-56-30h112M-56-6h80" stroke="#cdbfa8" stroke-width="6" stroke-linecap="round"/>'
            f'<text y="46" text-anchor="middle" {F} font-size="24" fill="{BRICK}">{line}</text>'
            f'<path d="M-56 76h112" stroke="#cdbfa8" stroke-width="6" stroke-linecap="round"/></g></g>')

def doctor(x, y, s=1, d="d1"):
    """Dokter kartun: jas putih + stetoskop."""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="bob">'
            f'<path d="M-46 120v-70a46 40 0 0 1 92 0v70z" fill="{WHITE}" stroke="{MUTED}" stroke-width="3"/>'
            f'<path d="M0 12v60" stroke="{MUTED}" stroke-width="3"/>'
            f'<circle cy="-20" r="34" fill="{SKIN}"/><path d="M-34-28a34 34 0 0 1 68 0q-34-18-68 0z" fill="#3b2a24"/>'
            f'<circle cx="-12" cy="-20" r="4" fill="{DARK}"/><circle cx="12" cy="-20" r="4" fill="{DARK}"/><path d="M-10-4q10 6 20 0" fill="none" stroke="{DARK}" stroke-width="3" stroke-linecap="round"/>'
            f'<path d="M-22 22q-8 40 22 50q30-10 22-50" fill="none" stroke="{TEAL}" stroke-width="5"/><circle cy="74" r="9" fill="{TEAL}"/>'
            f'</g></g></g>')

def soldier(x, y, s=1, d="d1", c="#5b6b3a"):
    """Calon prajurit wanita (kartun, ilustrasi)."""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="bob">'
            f'<path d="M-42 120v-66a42 38 0 0 1 84 0v66z" fill="{c}"/>'
            f'<circle cy="-16" r="32" fill="{SKIN}"/><path d="M-30 0q-6 30 4 46M30 0q6 30-4 46" stroke="#3b2a24" stroke-width="10" stroke-linecap="round" fill="none"/>'
            f'<path d="M-36-26q36-34 72 0z" fill="{c}"/><rect x="-40" y="-30" width="80" height="10" rx="4" fill="#47552c"/>'
            f'<circle cx="-11" cy="-14" r="4" fill="{DARK}"/><circle cx="11" cy="-14" r="4" fill="{DARK}"/><path d="M-9 2q9 6 18 0" fill="none" stroke="{DARK}" stroke-width="3" stroke-linecap="round"/>'
            f'</g></g></g>')

def flag_id(x, y, s=1, d="d1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><rect x="-4" y="-10" width="8" height="150" rx="3" fill="{MUTED}"/>'
            f'<g class="sway"><rect x="4" y="-10" width="110" height="36" fill="#d7262e"/><rect x="4" y="26" width="110" height="36" fill="{WHITE}"/></g></g></g>')

def castle(x, y, s=1, d="d1", c="#8b7765"):
    out = f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><rect x="-90" y="-60" width="180" height="120" fill="{c}"/>'
    out += "".join(f'<rect x="{-90 + k * 40}" y="-80" width="20" height="22" fill="{c}"/>' for k in range(5))
    out += f'<rect x="-120" y="-100" width="44" height="160" fill="{c}"/><rect x="76" y="-100" width="44" height="160" fill="{c}"/>'
    out += f'<path d="M-124-100l26-40 26 40zM72-100l26-40 26 40z" fill="{BRICK}"/><path d="M-26 60v-50a26 26 0 0 1 52 0v50z" fill="{DARK}"/>'
    out += f'<rect x="-60" y="-30" width="16" height="24" rx="8" fill="{GOLD}"/><rect x="44" y="-30" width="16" height="24" rx="8" fill="{GOLD}"/>'
    return out + '</g></g>'

def crown(x, y, s=1, d="d1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="bob"><path d="M-50 30l-10-60 32 26 28-44 28 44 32-26-10 60z" fill="{GOLD}" stroke="{DARK}" stroke-width="3"/>'
            f'<circle cx="0" cy="8" r="7" fill="{BRICK}"/><circle cx="-30" cy="12" r="5" fill="{TEAL}"/><circle cx="30" cy="12" r="5" fill="{TEAL}"/></g></g></g>')

def oldbook(x, y, s=1, d="d1", year="1573", lab="Paré"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><path d="M0-70q-60-16-110 0v150q50-16 110 0z" fill="#e9dcc0" stroke="#8a6447" stroke-width="5"/>'
            f'<path d="M0-70q60-16 110 0v150q-50-16-110 0z" fill="#efe3c9" stroke="#8a6447" stroke-width="5"/>'
            f'<text x="-55" y="-10" text-anchor="middle" {F} font-size="30" fill="{DARK}">{year}</text>'
            f'<text x="-55" y="26" text-anchor="middle" {N} font-size="18" fill="#6b4f3a">{lab}</text>'
            f'<path d="M24-30h66M24-6h66M24 18h50M24 42h60" stroke="#bfae8f" stroke-width="5" stroke-linecap="round"/></g></g>')

def fish(x, y, s=1, d="d1", c="#9fb8c8", blood=True):
    out = (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="bob"><path d="M-70 0q40-46 100 0q-60 46-100 0z" fill="{c}" stroke="{DARK}" stroke-width="3"/>'
           f'<path d="M30 0l40-30v60z" fill="{c}" stroke="{DARK}" stroke-width="3"/><circle cx="-44" cy="-6" r="5" fill="{DARK}"/>')
    if blood:
        out += f'<ellipse cx="-8" cy="4" rx="26" ry="14" fill="{BLOOD}" opacity=".85"/>'
    return out + '</g></g></g>'

def rooster(x, y, s=1, d="d1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="pop {d}"><g class="bob">'
            f'<path d="M30-10q40-40 30 30q-20 30-60 20q-40-10-30-50q10-20 30-10z" fill="{BRICK}"/>'
            f'<path d="M40-20q30-30 40 10q-10 0-14 20" fill="#2e6f6a"/>'
            f'<circle cx="-16" cy="-40" r="22" fill="{CREAM}"/><path d="M-30-62q6-14 14-4q6-12 14 0q8-8 10 6z" fill="{BLOOD}"/>'
            f'<path d="M-38-40l-16 6 16 4z" fill="{GOLD}"/><circle cx="-22" cy="-44" r="4" fill="{DARK}"/><path d="M-30-22q4 14 10 0z" fill="{BLOOD}"/>'
            f'<path d="M0 40v26M20 40v26M-6 66h14M14 66h14" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/></g></g></g>')

def scalpel(x, y, s=1, d="d1", rot=-30):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><g class="pop {d}"><rect x="-80" y="-8" width="100" height="16" rx="6" fill="{MUTED}"/>'
            f'<path d="M20-8h30q30 8 0 16h-30z" fill="#dfe6ea" stroke="{DARK}" stroke-width="2"/></g></g>')

def bubbles_q(x, y, d="d1"):
    return T(x, y, 0, "?", 60, GOLD, cls=f"zoomIn {d}")

def couple(x, y, s=1, d="d1"):
    return person(x - 60 * s, y, TEAL, .85 * s, cls=d) + person(x + 60 * s, y, PINK, .85 * s, cls=d, skirt=True)
