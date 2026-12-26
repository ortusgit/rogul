import sys; sys.path.insert(0, '../video16-phubbing')
from phub_kit import *
import importlib.util as _u; _s = _u.spec_from_file_location("tx", "texts.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); TX = dict(_m.TX)
S = []
def add(sid, title, body, **k): S.append(scene(len(S) + 1, sid, title, TX[sid], body, **k))

def masked(x, y, c=TEAL, s=1, d="", skirt=False):
    """Orang tersenyum palsu: topeng senyum, di baliknya alis marah & awan petir kecil."""
    return (person(x, y, c, s, cls=d, skirt=skirt, face=False)
            + f'<g transform="translate({x} {y}) scale({s})"><g class="{d}">'
              f'<path d="M-18-12l12 5M18-12l-12 5" stroke="{DARK}" stroke-width="4" stroke-linecap="round"/>'
              f'<circle cx="-10" cy="-1" r="4" fill="{DARK}"/><circle cx="10" cy="-1" r="4" fill="{DARK}"/>'
              f'<path d="M-12 12q12 10 24 0" stroke="{DARK}" stroke-width="3.5" fill="none"/>'
              f'<g transform="translate(34 -50)"><g class="pop d2"><ellipse rx="26" ry="15" fill="#5a423b"/>'
              f'<path d="M-2 4l-7 14 9-5-4 13" stroke="{GOLD}" stroke-width="4" fill="none" stroke-linecap="round"/></g></g></g></g>')

def screen(x, y, w=170, h=100, txt="FILM PERANG", d="d1"):
    return (f'<g transform="translate({x} {y})"><g class="pop {d}"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="8" fill="{DARK}" stroke="{MUTED}" stroke-width="5"/>'
            f'<rect x="{-w/2+8}" y="{-h/2+8}" width="{w-16}" height="{h-16}" fill="#4a3a36" class="glow"/>'
            f'<path d="M{-w/2+20} {h/2-20}l25-30 20 18 30-40 40 52z" fill="#6b5a4a"/>'
            f'<text y="6" text-anchor="middle" {N} font-size="17" fill="{CREAM}">{txt}</text>'
            f'<path d="M-25 {h/2}l-12 22M25 {h/2}l12 22" stroke="{MUTED}" stroke-width="5"/></g></g>')

add("hook", "Hook",
  masked(230, 145, TEAL, 1.05)
  + bubble(250, 62, 260, "“aku baik-baik saja”", 20, "d1")
  + ignored(570, 145, PINK, 1.0, "d1", bubble_txt="?")
  + ecg(150, 345, 500, "d2", RED)
  + T(400, 310, 0, "kalian berdua ikut tegang", 24, GOLD, N, cls="fadeIn d3"), bg=NIGHT, tr="zoom")

add("eksperimen", "Eksperimen",
  T(400, 62, 0, "dua orang asing · film perang", 24, GOLD, N, cls="fadeIn")
  + screen(400, 135, d="d1")
  + person(250, 200, PINK, .8, skirt=True)
  + person(560, 200, TEAL, .8, skirt=True, cls="d1")
  + padlock(560, 212, .3, "d2")
  + T(560, 330, 0, "diam-diam: sembunyikan emosi", 20, CREAM, N, cls="fadeIn d2")
  + card(130, 290, "Emotion", "Butler dkk., 2003", rot=-2, d="d3"), tr="pan")

add("tensi", "Tensi",
  person(200, 140, TEAL, .9, skirt=True)
  + padlock(200, 152, .3, "")
  + person(420, 140, PINK, .9, skirt=True, cls="d1")
  + bubble(420, 70, 120, "…?", 22, "d1")
  + thermo(610, 150, 1.0, "d2", .85)
  + T(560, 340, 0, "tekanan darah DIA ↑", 24, BRICK, N, cls="zoomIn d3")
  + T(260, 310, 0, "obrolan tersendat", 22, MUTED, N, cls="fadeIn d2"), bg=NIGHT, tr="rise")

add("akrab", "Akrab",
  thermo(170, 150, .9, "", .8) + thermo(270, 150, .9, "d1", .8)
  + T(220, 300, 0, "keduanya ↑", 24, BRICK, N, cls="fadeIn d1")
  + gauge(360, 110, "rasa akrab", .25, BRICK, "d2", w=300)
  + T(520, 210, 0, "padahal baru kenal", 26, GOLD, N, cls="fadeIn d3")
  + card(400, 250, "Emotion 3(1)", "Butler dkk., 2003 · studi 2", rot=2, d="d3"), tr="iris")

add("CTA", "CTA",
  bubble(400, 70, 470, "“aku lagi kesal, kasih aku waktu”", 21, "")
  + T(400, 140, 0, "lebih jujur, lebih ringan", 22, GOLD, N, cls="fadeIn d1")
  + f'<rect x="245" y="170" width="430" height="80" rx="14" fill="{BG2}" stroke="{GOLD}" stroke-width="4"/>'
  + T(460, 222, 0, "▶ VIDEO LENGKAP", 30, CREAM, cls="zoomIn d1")
  + T(460, 288, 0, "konflik rumah tangga", 22, GOLD, N, cls="fadeIn d2")
  + lontar(590, 372, .5, "point", "slideR", "d2", flip=True), tr="travel")

open('scenes-short.html', 'w').write("\n".join(S)); print(len(S))
