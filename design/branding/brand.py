# -*- coding: utf-8 -*-
"""
Vector branding generator for Kings of the Pitch.

    python3 design/branding/brand.py

Writes clean, hand-constructed SVG artwork (and PNG renders for the game and
the PDF) to design/branding/out/:
    logo/      game logo + wordmark
    crests/    club crests (BG Stars, BG United, Dubai Kings XI redrawn by hand;
               every other club built from the crest system)
    comps/     tournament logos
    balls/     tournament match balls
    kits/      club + national home/away kits
    trophies/  trophy illustrations
All shapes are geometric constructions - no traced or generated imagery.
"""
import hashlib
import json
import math
import os
import sys

import cairosvg

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(HERE, "out")
GAME_ART = os.path.join(ROOT, "game", "assets", "art")
D = json.load(open(os.path.join(ROOT, "design", "world", "out", "world_full.json"), encoding="utf-8"))

FONT = "Inter Display, Inter, DejaVu Sans, sans-serif"
NAVY, GOLD, PITCH = "#0E1A3D", "#E8B923", "#1F7A3A"


def save(svg, sub, name, png=None, game=False):
    d = os.path.join(OUT, sub)
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, name + ".svg")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(svg)
    if png:
        cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(d, name + ".png"),
                         output_width=png)
        if game:
            gd = os.path.join(GAME_ART, sub)
            os.makedirs(gd, exist_ok=True)
            cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(gd, name + ".png"),
                             output_width=png)


def svg_doc(w, h, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>{defs}</defs>{body}</svg>')


def poly(pts, fill, stroke="none", sw=0, extra=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" ' \
           f'stroke-linejoin="round" {extra}/>'


def star_pts(cx, cy, r1, r2, n=5, rot=-90):
    pts = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        a = math.radians(rot + i * 180 / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def reg_poly(cx, cy, r, n, rot=-90):
    return [(cx + r * math.cos(math.radians(rot + i * 360 / n)),
             cy + r * math.sin(math.radians(rot + i * 360 / n))) for i in range(n)]


def lum(hexc):
    h = hexc.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ink(hexc):
    return "#111111" if lum(hexc) > 0.6 else "#FFFFFF"


# ------------------------------------------------------------------ football
def football(cx, cy, r, uid, panel="#111111", base="#FFFFFF", line="#111111"):
    """A classic truncated-icosahedron ball drawn from a centre pentagon and
    five clipped outer pentagons."""
    cid = f"bc{uid}"
    s = [f'<clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>',
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{base}"/>', f'<g clip-path="url(#{cid})">']
    pr = r * 0.36
    centre = reg_poly(cx, cy, pr, 5)
    s.append(poly(centre, panel))
    for i in range(5):
        a = math.radians(-90 + i * 72)
        ox, oy = cx + r * 1.02 * math.cos(a), cy + r * 1.02 * math.sin(a)
        s.append(poly(reg_poly(ox, oy, pr * 1.05, 5, -90 + i * 72 + 36), panel))
        # seams from centre pentagon vertex to outer pentagon
        vx, vy = centre[i]
        s.append(f'<line x1="{vx:.1f}" y1="{vy:.1f}" x2="{cx + r * 0.72 * math.cos(a):.1f}" '
                 f'y2="{cy + r * 0.72 * math.sin(a):.1f}" stroke="{line}" stroke-width="{r * 0.03:.1f}"/>')
    for i in range(5):  # seams between outer pentagons
        a = math.radians(-90 + 36 + i * 72)
        s.append(f'<line x1="{cx + r * 0.52 * math.cos(a):.1f}" y1="{cy + r * 0.52 * math.sin(a):.1f}" '
                 f'x2="{cx + r * 1.1 * math.cos(a):.1f}" y2="{cy + r * 1.1 * math.sin(a):.1f}" '
                 f'stroke="{line}" stroke-width="{r * 0.03:.1f}"/>')
    s.append("</g>")
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{line}" '
             f'stroke-width="{r * 0.06:.1f}"/>')
    return "".join(s)


def crown_shape(cx, cy, w, h, fill, stroke="#111111", sw=4, points=5, jewels=True):
    """Classic crown: a jewelled band with `points` tips topped by orbs."""
    x0, x1 = cx - w / 2, cx + w / 2
    base = cy + h / 2
    top = cy - h / 2 + h * 0.12
    band_top = base - h * 0.24
    valley = cy + h * 0.02
    pts = [(x0, base), (x0 + w * 0.02, band_top)]
    for i in range(points):
        tx = x0 + w * i / (points - 1)
        ty = top + (h * 0.12 if (i % 2 == 1 and points > 3) else 0)
        pts.append((tx, ty))
        if i < points - 1:
            pts.append((x0 + w * (i + 0.5) / (points - 1), valley))
    pts += [(x1 - w * 0.02, band_top), (x1, base)]
    s = poly(pts, fill, stroke, sw)
    s += f'<rect x="{x0:.1f}" y="{band_top:.1f}" width="{w:.1f}" height="{base - band_top:.1f}" ' \
         f'rx="{h * 0.03:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
    for i in range(points):
        tx = x0 + w * i / (points - 1)
        ty = top + (h * 0.12 if (i % 2 == 1 and points > 3) else 0)
        s += f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="{h * 0.08:.1f}" fill="{fill}" stroke="{stroke}" ' \
             f'stroke-width="{sw * 0.8}"/>'
    if jewels:
        for i in range(points):
            px = x0 + w * (i + 0.5) / points
            col = "#C8102E" if i % 2 == 0 else "#1F5FBF"
            s += f'<circle cx="{px:.1f}" cy="{(band_top + base) / 2:.1f}" r="{h * 0.06:.1f}" fill="{col}" ' \
                 f'stroke="{stroke}" stroke-width="{sw * 0.5}"/>'
    return s


# ------------------------------------------------------------------ motifs
def motif(kind, cx, cy, s, c1, c2, uid="m"):
    """Geometric emblem drawn inside a box of size s centred on (cx, cy)."""
    k = s / 100.0

    def P(pts, fill, stroke="none", sw=0):
        return poly([(cx + x * k, cy + y * k) for x, y in pts], fill, stroke, sw * k)

    out = []
    if kind == "lion":
        mane = []
        for i in range(24):
            a = math.radians(-90 + i * 15)
            r = 48 if i % 2 == 0 else 36
            mane.append((r * math.cos(a), r * math.sin(a) + 2))
        out.append(P(mane, c2, c1, 3))
        out.append(P([(0, -26), (22, -14), (24, 10), (12, 30), (0, 34), (-12, 30), (-24, 10), (-22, -14)], c1))
        out.append(P([(-15, -4), (-5, -1), (-14, 2)], c2))
        out.append(P([(15, -4), (5, -1), (14, 2)], c2))
        out.append(P([(-6, 12), (6, 12), (0, 19)], c2))
        out.append(P([(-9, 24), (0, 21), (9, 24), (0, 28)], c2))
    elif kind == "elephant":
        out.append(P([(-14, -30), (-46, -26), (-48, 8), (-24, 18), (-14, 4)], c2, c1, 3))
        out.append(P([(14, -30), (46, -26), (48, 8), (24, 18), (14, 4)], c2, c1, 3))
        out.append(P([(-16, -32), (16, -32), (20, -6), (10, 10), (8, 34), (16, 44), (6, 46), (-4, 36),
                      (-8, 10), (-20, -6)], c2, c1, 3))
        out.append(P([(-10, 10), (-26, 30), (-22, 32), (-6, 16)], "#FFFFFF", c1, 2))
        out.append(P([(10, 10), (26, 30), (22, 32), (6, 16)], "#FFFFFF", c1, 2))
        out.append(P([(-11, -12), (-5, -12), (-8, -8)], c1))
        out.append(P([(11, -12), (5, -12), (8, -8)], c1))
    elif kind in ("eagle", "condor"):
        wing = [(0, -6), (-48, -30), (-40, -18), (-50, -14), (-38, -4), (-46, 2), (-30, 8), (-10, 14)]
        out.append(P(wing, c2, c1, 3))
        out.append(P([(-x, y) for x, y in wing], c2, c1, 3))
        out.append(P([(0, -38), (9, -26), (7, 8), (0, 30), (-7, 8), (-9, -26)], c2, c1, 3))
        out.append(P([(0, -38), (10, -34), (4, -30)], c1))
        out.append(P([(-6, 30), (0, 44), (6, 30)], c2, c1, 3))
        if kind == "condor":
            out.append(P([(-9, -24), (9, -24), (8, -18), (-8, -18)], "#FFFFFF"))
    elif kind == "buffalo":
        out.append(P([(-14, -18), (-36, -26), (-50, -16), (-46, -36), (-30, -40), (-12, -30)], c2, c1, 3))
        out.append(P([(14, -18), (36, -26), (50, -16), (46, -36), (30, -40), (12, -30)], c2, c1, 3))
        out.append(P([(-18, -28), (18, -28), (20, 6), (12, 34), (-12, 34), (-20, 6)], c1))
        out.append(P([(-10, -6), (-4, -4), (-9, -1)], c2))
        out.append(P([(10, -6), (4, -4), (9, -1)], c2))
        out.append(P([(-8, 24), (8, 24), (6, 30), (-6, 30)], c2))
    elif kind == "rhino":
        out.append(P([(-46, 20), (-44, -6), (-30, -22), (0, -26), (22, -18), (34, -6), (40, -28),
                      (44, -4), (50, 8), (40, 20), (26, 22), (22, 36), (12, 36), (10, 24), (-20, 24),
                      (-22, 36), (-32, 36), (-34, 22)], c2, c1, 3))
        out.append(P([(24, -12), (30, -10), (26, -6)], c1))
    elif kind in ("claw", "talon"):
        for i, dx in enumerate((-22, 0, 22)):
            out.append(P([(dx - 10, -40), (dx + 4, -40), (dx + 12, 30), (dx + 4, 42), (dx - 2, 30)],
                         c2, c1, 3))
    elif kind in ("tusk", "horn1"):
        out.append(P([(-30, 40), (-34, 10), (-24, -20), (0, -40), (30, -46), (8, -26), (-6, 0), (-10, 40)],
                     "#F4EBD8" if kind == "tusk" else c2, c1, 3))
    elif kind == "horns":
        out.append(P([(-6, 20), (-30, 6), (-44, -20), (-36, -42), (-30, -16), (-12, -2)], c2, c1, 3))
        out.append(P([(6, 20), (30, 6), (44, -20), (36, -42), (30, -16), (12, -2)], c2, c1, 3))
        out.append(f'<circle cx="{cx}" cy="{cy + 26 * k}" r="{12 * k}" fill="{c1}"/>')
    elif kind in ("crown", "crown3"):
        if kind == "crown":
            out.append(football(cx, cy + 18 * k, 26 * k, uid + "c"))
            out.append(crown_shape(cx, cy - 22 * k, 80 * k, 46 * k, c2, c1, 3 * k, 5))
        else:
            out.append(crown_shape(cx, cy - 6 * k, 86 * k, 56 * k, c2, c1, 3 * k, 3))
        if kind == "crown3":
            out.append(f'<path d="M{cx - 40 * k},{cy + 32 * k} Q{cx},{cy + 46 * k} {cx + 40 * k},'
                       f'{cy + 32 * k}" fill="none" stroke="{c2}" stroke-width="{4 * k}"/>')
            for i in range(9):
                a = math.radians(200 + i * 17.5)
                out.append(poly(star_pts(cx + 52 * k * math.cos(a) * 0.9, cy + 8 * k - 52 * k * math.sin(a) * -0.55,
                                         3.2 * k, 1.4 * k), c2))
    elif kind == "rings":
        for i, r in enumerate((44, 34, 24)):
            col = c1 if i % 2 == 0 else c2
            out.append(f'<path d="M{cx - r * k},{cy} A{r * k},{r * k} 0 1 1 {cx + r * 0.2 * k},'
                       f'{cy + r * 0.98 * k}" fill="none" stroke="{col}" stroke-width="{8 * k}" '
                       f'stroke-linecap="round"/>')
        out.append(football(cx, cy, 14 * k, uid + "r"))
    elif kind == "bolt":
        out.append(P([(8, -46), (-22, 6), (-2, 6), (-12, 46), (24, -10), (4, -10)], c2, c1, 3))
    elif kind == "africa":
        out.append(P([(-14, -44), (10, -42), (20, -30), (32, -28), (44, -14), (30, -2), (26, 14), (16, 22),
                      (8, 40), (-4, 44), (-10, 30), (-14, 10), (-24, 0), (-38, -6), (-44, -18), (-34, -34)],
                     c2, c1, 3))
        out.append(poly(star_pts(cx - 4 * k, cy - 8 * k, 12 * k, 5 * k), c1))
    elif kind == "stars":
        for i in range(10):
            a = math.radians(-90 + i * 36)
            out.append(poly(star_pts(cx + 38 * k * math.cos(a), cy + 38 * k * math.sin(a), 8 * k, 3.3 * k), c2))
        out.append(football(cx, cy, 20 * k, uid + "s"))
    elif kind == "sun":
        for i in range(16):
            a = math.radians(i * 22.5)
            out.append(P([(30 * math.cos(a - 0.12), 30 * math.sin(a - 0.12)),
                          (48 * math.cos(a), 48 * math.sin(a)),
                          (30 * math.cos(a + 0.12), 30 * math.sin(a + 0.12))], c2))
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{28 * k}" fill="{c2}" stroke="{c1}" stroke-width="{3 * k}"/>')
    elif kind == "star":
        out.append(poly(star_pts(cx, cy, 46 * k, 19 * k), c2, c1, 3 * k))
    elif kind == "wave":
        for i, dy in enumerate((-20, 0, 20)):
            out.append(f'<path d="M{cx - 46 * k},{cy + dy * k} q{11.5 * k},{-16 * k} {23 * k},0 '
                       f't{23 * k},0 t{23 * k},0 t{23 * k},0" fill="none" stroke="{c2 if i != 1 else c1}" '
                       f'stroke-width="{8 * k}" stroke-linecap="round"/>')
    elif kind == "laurel":
        for side in (-1, 1):
            for i in range(7):
                a = math.radians(110 + i * 20)
                x = side * 34 * math.cos(a) * -1
                y = 34 * math.sin(a) * -1 + 6
                out.append(f'<ellipse cx="{cx + x * k}" cy="{cy - y * k + 12 * k}" rx="{5 * k}" ry="{11 * k}" '
                           f'fill="{c2}" transform="rotate({side * (i * 20 - 50)} {cx + x * k} {cy - y * k + 12 * k})"/>')
        out.append(football(cx, cy, 18 * k, uid + "l"))
    elif kind == "peak":
        out.append(f'<circle cx="{cx + 22 * k}" cy="{cy - 22 * k}" r="{12 * k}" fill="{c2}"/>')
        out.append(P([(-48, 36), (-12, -30), (6, 0), (18, -14), (48, 36)], "#FFFFFF", c1, 3))
        out.append(P([(-12, -30), (-22, -12), (-12, -16), (-4, -10)], c1))
    elif kind == "ubuntu":
        out.append(f'<circle cx="{cx - 16 * k}" cy="{cy}" r="{28 * k}" fill="none" stroke="{c2}" stroke-width="{10 * k}"/>')
        out.append(f'<circle cx="{cx + 16 * k}" cy="{cy}" r="{28 * k}" fill="none" stroke="{c1 if lum(c1) > 0.2 else "#2E7D32"}" '
                   f'stroke-width="{10 * k}"/>')
        out.append(football(cx, cy, 11 * k, uid + "u"))
    elif kind == "shield":
        out.append(P([(-34, -40), (34, -40), (34, 4), (0, 44), (-34, 4)], c1, c2, 4))
        out.append(f'<circle cx="{cx}" cy="{cy - 2 * k}" r="{16 * k}" fill="{c2}"/>')
        out.append(P([(-3, -36), (3, -36), (3, -20), (-3, -20)], c2))
        out.append(P([(-9, -31), (9, -31), (9, -26), (-9, -26)], c2))
    elif kind == "cloud":
        for (x, y, r) in ((-20, -6, 18), (4, -16, 22), (26, -4, 16), (0, 2, 20)):
            out.append(f'<circle cx="{cx + x * k}" cy="{cy + y * k}" r="{r * k}" fill="{c2}"/>')
        for x in (-22, -2, 18):
            out.append(P([(x, 26), (x + 5, 36), (x, 44), (x - 5, 36)], c1 if lum(c1) < 0.8 else "#00695C"))
    else:
        out.append(football(cx, cy, 36 * k, uid + "x"))
    return "".join(out)


# ------------------------------------------------------------------ game logo
def kotp_logo(dark=True):
    w, h = 1200, 800
    bg = (f'<rect width="{w}" height="{h}" rx="40" fill="url(#bgg)"/>' if dark else "")
    defs = ('<linearGradient id="bgg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16285A"/>'
            '<stop offset="1" stop-color="#070D22"/></linearGradient>'
            '<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE38A"/>'
            '<stop offset="0.55" stop-color="#E8B923"/><stop offset="1" stop-color="#B07D0A"/></linearGradient>')
    txt = "#FFFFFF" if dark else NAVY
    body = bg
    # pitch arc + centre circle
    body += f'<path d="M180,470 Q600,330 1020,470" fill="none" stroke="{PITCH}" stroke-width="10"/>'
    body += f'<ellipse cx="600" cy="300" rx="150" ry="150" fill="none" stroke="{PITCH}" stroke-width="10" opacity="0.9"/>'
    body += football(600, 300, 110, "logo")
    body += crown_shape(600, 150, 250, 140, "url(#gold)", "#111111", 7, 5)
    body += (f'<text x="600" y="610" text-anchor="middle" font-family="{FONT}" font-weight="900" '
             f'font-size="150" letter-spacing="10" fill="{txt}">KINGS</text>')
    body += f'<rect x="250" y="655" width="140" height="8" fill="url(#gold)"/>'
    body += f'<rect x="810" y="655" width="140" height="8" fill="url(#gold)"/>'
    body += (f'<text x="600" y="672" text-anchor="middle" font-family="{FONT}" font-weight="800" '
             f'font-size="48" letter-spacing="12" fill="url(#gold)">OF THE PITCH</text>')
    return svg_doc(w, h, body, defs)


def kotp_icon():
    w = 512
    defs = ('<linearGradient id="bgg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16285A"/>'
            '<stop offset="1" stop-color="#070D22"/></linearGradient>'
            '<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE38A"/>'
            '<stop offset="0.55" stop-color="#E8B923"/><stop offset="1" stop-color="#B07D0A"/></linearGradient>')
    body = f'<rect width="{w}" height="{w}" rx="96" fill="url(#bgg)"/>'
    body += f'<circle cx="256" cy="300" r="150" fill="none" stroke="{PITCH}" stroke-width="12"/>'
    body += football(256, 300, 118, "icon")
    body += crown_shape(256, 140, 240, 130, "url(#gold)", "#111111", 8, 5)
    return svg_doc(w, w, body, defs)


# ------------------------------------------------------------------ hand crests
def crest_bg_stars():
    w = 600
    cx, cy = 300, 260
    defs = f'<clipPath id="bgsc"><circle cx="{cx}" cy="{cy}" r="196"/></clipPath>'
    b = f'<circle cx="{cx}" cy="{cy}" r="232" fill="#111111"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="216" fill="#FFFFFF"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="204" fill="#111111"/>'
    b += '<g clip-path="url(#bgsc)">'
    b += f'<rect x="{cx - 200}" y="{cy - 200}" width="400" height="400" fill="#FFFFFF"/>'
    b += f'<rect x="{cx - 46}" y="{cy - 200}" width="22" height="400" fill="#111111"/>'
    b += f'<rect x="{cx - 24}" y="{cy - 200}" width="18" height="400" fill="#FFFFFF"/>'
    b += f'<rect x="{cx - 6}" y="{cy - 200}" width="24" height="400" fill="#111111"/>'
    b += f'<rect x="{cx + 18}" y="{cy - 200}" width="190" height="400" fill="#D7141A"/>'
    b += '</g>'
    b += f'<circle cx="{cx}" cy="{cy}" r="88" fill="#111111"/>'
    b += football(cx, cy, 80, "bgs")
    # eight-point star above the ball - the 'constellation'
    b += poly(star_pts(cx, cy - 145, 26, 10, 5), "#111111", "#FFFFFF", 4)
    b += f'<rect x="90" y="500" width="420" height="80" rx="8" fill="#111111"/>'
    b += (f'<text x="300" y="560" text-anchor="middle" font-family="{FONT}" font-weight="900" '
          f'font-size="56" letter-spacing="6" fill="#FFFFFF">BG STARS</text>')
    b += f'<line x1="110" y1="602" x2="200" y2="602" stroke="#D7141A" stroke-width="5"/>'
    b += f'<line x1="400" y1="602" x2="490" y2="602" stroke="#D7141A" stroke-width="5"/>'
    b += (f'<text x="300" y="614" text-anchor="middle" font-family="{FONT}" font-weight="800" '
          f'font-size="34" letter-spacing="8" fill="#D7141A">EST 1908</text>')
    return svg_doc(w, 640, b, defs)


def crest_bg_united():
    w, h = 900, 620
    sky, dark = "#4FB3E8", "#111111"
    b = ""
    for side in (-1, 1):
        for i, (y, l) in enumerate(((150, 380), (225, 340), (300, 300))):
            x0 = 450 + side * 150
            x1 = 450 + side * (150 + l)
            pts = [(x0, y), (x1, y - 40), (x1 - side * 60, y + 50), (x0, y + 70)]
            b += poly(pts, sky, dark, 10)
            b += poly([(x0, y + 10), (x1 - side * 30, y - 24), (x1 - side * 40, y - 8), (x0, y + 26)],
                      "#BFE6FA")
    b += poly([(270, 120), (630, 120), (630, 360), (450, 560), (270, 360)], "#FFFFFF", dark, 14)
    b += poly([(296, 144), (604, 144), (604, 352), (450, 524), (296, 352)], "none", sky, 5)
    # rook tower
    b += poly([(365, 175), (395, 175), (395, 200), (425, 200), (425, 175), (475, 175), (475, 200),
               (505, 200), (505, 175), (535, 175), (535, 255), (365, 255)], sky, dark, 8)
    b += poly([(395, 255), (505, 255), (480, 390), (420, 390)], sky, dark, 8)
    b += football(450, 420, 70, "bgu")
    b += (f'<text x="450" y="612" text-anchor="middle" font-family="{FONT}" font-weight="900" '
          f'font-size="54" letter-spacing="8" fill="{dark}">BG UNITED</text>')
    return svg_doc(w, h + 20, b)


def crest_dkx():
    w, h = 600, 700
    y, k = "#F5C400", "#111111"
    defs = '<clipPath id="dkc"><path d="M150,200 L450,200 L450,470 L300,580 L150,470 Z"/></clipPath>'
    b = poly([(130, 180), (470, 180), (470, 480), (300, 610), (130, 480)], k, y, 12)
    b += '<g clip-path="url(#dkc)">'
    for i in range(6):
        b += f'<rect x="{150 + i * 50}" y="200" width="25" height="400" fill="{y}"/>'
    b += '</g>'
    b += f'<rect x="170" y="300" width="260" height="130" rx="6" fill="{k}" stroke="{y}" stroke-width="6"/>'
    b += (f'<text x="300" y="410" text-anchor="middle" font-family="{FONT}" font-weight="900" '
          f'font-size="130" fill="{y}" letter-spacing="10">XI</text>')
    b += football(300, 205, 52, "dkx")
    b += crown_shape(300, 110, 260, 130, y, k, 8, 5)
    b += (f'<text x="300" y="672" text-anchor="middle" font-family="{FONT}" font-weight="900" '
          f'font-size="46" letter-spacing="6" fill="{k}">DUBAI KINGS XI</text>')
    return svg_doc(w, h, b, defs)


# ------------------------------------------------------------------ crest system
SHAPES = ["shield", "round", "hex", "spade", "badge"]
PAT = ["stripes", "halves", "sash", "plain", "hoops", "chevron"]


def crest_generic(c):
    h = int(hashlib.md5(c["id"].encode()).hexdigest(), 16)
    shape = SHAPES[h % len(SHAPES)]
    pat = PAT[(h // 7) % len(PAT)]
    c1, c2, c3 = c["colors"]
    if lum(c1) > 0.85 and lum(c2) > 0.85:
        c2 = "#111111"
    W, H = 600, 680
    outline = "#111111" if lum(c1) > 0.25 or lum(c2) > 0.25 else "#FFFFFF"
    if shape == "shield":
        path = "M110,90 L490,90 L490,330 Q490,500 300,600 Q110,500 110,330 Z"
    elif shape == "round":
        path = "M300,80 A250,250 0 1 1 299.9,80 Z"
    elif shape == "hex":
        pts = reg_poly(300, 340, 260, 6)
        path = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"
    elif shape == "spade":
        path = "M300,70 Q520,180 490,380 Q460,540 300,610 Q140,540 110,380 Q80,180 300,70 Z"
    else:
        path = "M120,110 L220,70 L300,100 L380,70 L480,110 L480,400 L300,600 L120,400 Z"
    cid = "cc" + c["id"]
    defs = f'<clipPath id="{cid}"><path d="{path}"/></clipPath>'
    b = f'<path d="{path}" fill="{outline}" transform="translate(300 340) scale(1.06) translate(-300 -340)"/>'
    b += f'<g clip-path="url(#{cid})"><rect width="600" height="680" fill="{c1}"/>'
    if pat == "stripes":
        for i in range(0, 600, 80):
            b += f'<rect x="{i + 40}" y="0" width="40" height="680" fill="{c2}"/>'
    elif pat == "halves":
        b += f'<rect x="300" y="0" width="300" height="680" fill="{c2}"/>'
    elif pat == "sash":
        b += poly([(60, 0), (200, 0), (600, 520), (600, 680), (540, 680), (0, 120), (0, 0)], c2)
    elif pat == "hoops":
        for i in range(0, 680, 110):
            b += f'<rect x="0" y="{i + 55}" width="600" height="50" fill="{c2}"/>'
    elif pat == "chevron":
        b += poly([(0, 220), (300, 380), (600, 220), (600, 320), (300, 480), (0, 320)], c2)
    b += '</g>'
    # central roundel with monogram or motif
    disc = "#FFFFFF" if lum(c1) < 0.5 or lum(c2) < 0.5 else "#111111"
    b += f'<circle cx="300" cy="320" r="130" fill="{disc}" stroke="{outline}" stroke-width="10"/>'
    mono = "".join(w[0] for w in c["name"].replace("'", "").split() if w[0].isupper())[:3]
    mono = mono or c["short"][:2]
    mcol = c1 if lum(c1) < 0.85 and lum(c1) - lum(disc) != 0 else c2
    if abs(lum(mcol) - lum(disc)) < 0.25:
        mcol = "#111111" if lum(disc) > 0.5 else "#FFFFFF"
    fs = 120 if len(mono) <= 2 else 92
    b += (f'<text x="300" y="{320 + fs * 0.36:.0f}" text-anchor="middle" font-family="{FONT}" '
          f'font-weight="900" font-size="{fs}" fill="{mcol}">{mono}</text>')
    # tier stars above roundel
    stars = {1: 3, 2: 2, 3: 1}.get(c["tier"], 0)
    for i in range(stars):
        x = 300 + (i - (stars - 1) / 2) * 50
        b += poly(star_pts(x, 160, 20, 8), GOLD, "#111111", 3)
    # founded banner
    b += f'<rect x="180" y="470" width="240" height="56" rx="6" fill="{outline}"/>'
    b += (f'<text x="300" y="510" text-anchor="middle" font-family="{FONT}" font-weight="800" '
          f'font-size="34" letter-spacing="4" fill="{"#FFFFFF" if outline == "#111111" else "#111111"}">'
          f'EST {c["founded"]}</text>')
    name = c["name"].upper()
    fs = 52 if len(name) <= 14 else (42 if len(name) <= 19 else 34)
    b += (f'<text x="300" y="664" text-anchor="middle" font-family="{FONT}" font-weight="900" '
          f'font-size="{fs}" letter-spacing="2" fill="#111111">{name}</text>')
    return svg_doc(W, H, b, defs)


# ------------------------------------------------------------------ competition logos
def comp_logo(c):
    c1, c2, c3 = c["colors"]
    W, H = 800, 800
    defs = (f'<linearGradient id="g{c["id"]}" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{shade(c1, -0.35)}"/>'
            f'</linearGradient>')
    b = f'<rect width="{W}" height="{H}" rx="60" fill="url(#g{c["id"]})"/>'
    b += f'<rect x="24" y="24" width="{W - 48}" height="{H - 48}" rx="44" fill="none" stroke="{c2}" stroke-width="6"/>'
    b += f'<circle cx="400" cy="300" r="190" fill="{shade(c1, 0.12)}" stroke="{c2}" stroke-width="10"/>'
    mk = c.get("mark", "ball")
    b += motif(mk, 400, 300, 300, c1 if lum(c1) < 0.85 else "#111111", c2, c["id"])
    if c["id"] == "slL":  # Super Lions League keeps the gold star-swoosh and adds lions
        b += poly(star_pts(400, 150, 44, 18), c2, "#111111", 4)
    words = c["name"].upper().replace("THE ", "THE\n", 1).split("\n") if c["name"].startswith("The ") \
        else [c["name"].upper()]
    if len(words) == 1 and len(words[0]) > 14:
        parts = words[0].split(" ")
        half = (len(parts) + 1) // 2
        words = [" ".join(parts[:half]), " ".join(parts[half:])]
    tcol = ink(c1)
    longest = max(len(wd) for wd in words if wd != "THE")
    fs = 92 if longest <= 10 else (76 if longest <= 13 else (62 if longest <= 16 else 52))
    y = 610 if len(words) == 1 else 585
    for i, wd in enumerate(words):
        f2 = 44 if (wd == "THE" and len(words) > 1) else fs
        b += (f'<text x="400" y="{y}" text-anchor="middle" font-family="{FONT}" font-weight="900" '
              f'font-size="{f2}" letter-spacing="4" fill="{tcol}">{wd}</text>')
        y += f2 + 8
    b += (f'<text x="400" y="{H - 52}" text-anchor="middle" font-family="{FONT}" font-weight="700" '
          f'font-size="26" letter-spacing="8" fill="{c2}">{c["body"]}</text>')
    return svg_doc(W, H, b, defs)


def shade(hexc, f):
    h = hexc.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    if f < 0:
        r, g, b = (int(v * (1 + f)) for v in (r, g, b))
    else:
        r, g, b = (int(v + (255 - v) * f) for v in (r, g, b))
    return f"#{r:02X}{g:02X}{b:02X}"


def ball_design(c):
    c1, c2, c3 = c["colors"]
    W = 500
    cx = cy = 250
    r = 220
    base = "#FFFFFF" if lum(c1) < 0.8 else "#F4F4F4"
    defs = (f'<clipPath id="bl{c["id"]}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
            f'<radialGradient id="sh{c["id"]}" cx="0.35" cy="0.3" r="0.8"><stop offset="0" '
            f'stop-color="#FFFFFF" stop-opacity="0.5"/><stop offset="0.7" stop-color="#FFFFFF" '
            f'stop-opacity="0"/><stop offset="1" stop-color="#000000" stop-opacity="0.35"/></radialGradient>')
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{base}"/>'
    b += f'<g clip-path="url(#bl{c["id"]})">'
    for i in range(3):  # three propeller panels
        a = i * 120
        b += (f'<path d="M{cx},{cy} C{cx + 60},{cy - 160} {cx + 220},{cy - 160} {cx + 240},{cy - 20} '
              f'C{cx + 160},{cy - 60} {cx + 80},{cy - 40} {cx},{cy} Z" fill="{c1}" '
              f'transform="rotate({a} {cx} {cy})"/>')
        b += (f'<path d="M{cx},{cy} C{cx + 40},{cy - 120} {cx + 170},{cy - 130} {cx + 200},{cy - 40}" '
              f'fill="none" stroke="{c2}" stroke-width="14" transform="rotate({a + 30} {cx} {cy})"/>')
    b += '</g>'
    b += f'<circle cx="{cx}" cy="{cy}" r="58" fill="{base}" stroke="{c1}" stroke-width="6"/>'
    b += motif(c.get("mark", "ball"), cx, cy, 80, c1 if lum(c1) < 0.85 else "#111111", c2, "b" + c["id"])
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#sh{c["id"]})"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#222222" stroke-width="5"/>'
    return svg_doc(W, W, b, defs)


def trophy(c):
    W, H = 400, 520
    t = c["trophy"].lower()
    metal = "#E8B923" if "gold" in t and "silver" not in t[:20] else "#C9CED6"
    accent = c["colors"][1]
    defs = (f'<linearGradient id="mt{c["id"]}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" '
            f'stop-color="{shade(metal, -0.35)}"/><stop offset="0.45" stop-color="{shade(metal, 0.45)}"/>'
            f'<stop offset="1" stop-color="{shade(metal, -0.25)}"/></linearGradient>')
    m = f"url(#mt{c['id']})"
    b = '<rect x="110" y="430" width="180" height="70" rx="6" fill="#1E1E1E"/>'
    b += f'<rect x="130" y="440" width="140" height="14" fill="{accent}"/>'
    if "pentagon" in t or "crystal" in t or "plaque" in t:
        b += poly(reg_poly(200, 260, 140, 5), "#BFD7EA", metal, 8, 'fill-opacity="0.75"')
        b += motif(c.get("mark", "ball"), 200, 260, 140, "#333333", metal, "t" + c["id"])
        b += '<rect x="120" y="390" width="160" height="40" fill="#2A2A2A"/>'
    elif "globe" in t or "pillars" in t:
        for i in range(8):
            x = 128 + i * 20
            b += f'<rect x="{x}" y="300" width="10" height="130" fill="{m}"/>'
        b += f'<circle cx="200" cy="230" r="90" fill="{m}" stroke="#555" stroke-width="3"/>'
        b += f'<ellipse cx="200" cy="230" rx="90" ry="30" fill="none" stroke="#666" stroke-width="3"/>'
        b += f'<line x1="200" y1="140" x2="200" y2="320" stroke="#666" stroke-width="3"/>'
    elif "peak" in t or "mountain" in t:
        b += poly([(80, 430), (200, 120), (320, 430)], m, "#555", 3)
        b += f'<line x1="200" y1="120" x2="200" y2="60" stroke="#555" stroke-width="5"/>'
        b += poly([(200, 60), (250, 75), (200, 90)], accent)
    else:  # classic cup
        b += f'<path d="M110,90 L290,90 Q290,250 200,290 Q110,250 110,90 Z" fill="{m}" stroke="#555" stroke-width="3"/>'
        b += f'<path d="M110,110 Q50,120 70,180 Q90,230 140,240" fill="none" stroke="{m}" stroke-width="16"/>'
        b += f'<path d="M290,110 Q350,120 330,180 Q310,230 260,240" fill="none" stroke="{m}" stroke-width="16"/>'
        b += f'<rect x="185" y="290" width="30" height="90" fill="{m}"/>'
        b += f'<path d="M140,430 L160,380 L240,380 L260,430 Z" fill="{m}" stroke="#555" stroke-width="3"/>'
        b += f'<rect x="110" y="140" width="180" height="18" fill="{accent}" opacity="0.9"/>'
        if "crown" in t:
            b += crown_shape(200, 62, 200, 70, metal if metal != "#C9CED6" else "#E8B923", "#555", 3, 5)
        else:
            b += motif(c.get("mark", "ball"), 200, 190, 80, "#333333", accent, "t" + c["id"])
    return svg_doc(W, H, b, defs)


# ------------------------------------------------------------------ kits
SHIRT = ("M100,40 L150,20 Q200,48 250,20 L300,40 L350,100 L310,130 L290,110 L290,260 "
         "L110,260 L110,110 L90,130 L50,100 Z")


def kit_svg(kit, uid, label=""):
    pat, base, trim, shorts = kit
    cid = "k" + uid
    defs = f'<clipPath id="{cid}"><path d="{SHIRT}"/></clipPath>'
    b = f'<path d="{SHIRT}" fill="{base}"/>'
    b += f'<g clip-path="url(#{cid})">'
    if pat == "band":
        b += f'<rect x="0" y="105" width="400" height="44" fill="{trim}"/>'
    elif pat == "stripes":
        for x in range(110, 300, 36):
            b += f'<rect x="{x + 18}" y="0" width="18" height="300" fill="{trim}"/>'
    elif pat == "pinstripe":
        for x in range(110, 300, 22):
            b += f'<rect x="{x + 10}" y="0" width="3" height="300" fill="{trim}"/>'
    elif pat == "hoops":
        for y in range(40, 270, 44):
            b += f'<rect x="0" y="{y + 22}" width="400" height="22" fill="{trim}"/>'
    elif pat == "sash":
        b += poly([(110, 40), (160, 40), (300, 230), (300, 270), (260, 270), (110, 80)], trim)
    elif pat == "halves":
        b += f'<rect x="200" y="0" width="200" height="300" fill="{trim}"/>'
    elif pat == "chevron":
        b += poly([(0, 60), (200, 150), (400, 60), (400, 100), (200, 190), (0, 100)], trim)
    elif pat == "quarters":
        b += f'<rect x="200" y="0" width="200" height="150" fill="{trim}"/><rect x="0" y="150" width="200" height="150" fill="{trim}"/>'
    b += f'<rect x="0" y="0" width="400" height="14" fill="{trim}"/>'
    b += '</g>'
    edge = "#111111" if lum(base) > 0.15 else "#555555"
    b += f'<path d="{SHIRT}" fill="none" stroke="{edge}" stroke-width="4" stroke-linejoin="round"/>'
    b += f'<path d="M150,20 Q200,62 250,20" fill="none" stroke="{trim}" stroke-width="10"/>'
    b += f'<line x1="56" y1="104" x2="92" y2="128" stroke="{trim}" stroke-width="10"/>'
    b += f'<line x1="344" y1="104" x2="308" y2="128" stroke="{trim}" stroke-width="10"/>'
    # shorts + socks
    b += f'<path d="M115,270 L285,270 L295,350 L210,350 L200,320 L190,350 L105,350 Z" fill="{shorts}" stroke="{edge}" stroke-width="4"/>'
    sock = base if pat != "halves" else shorts
    b += f'<rect x="125" y="360" width="50" height="70" rx="6" fill="{sock}" stroke="{edge}" stroke-width="3"/>'
    b += f'<rect x="225" y="360" width="50" height="70" rx="6" fill="{sock}" stroke="{edge}" stroke-width="3"/>'
    b += f'<rect x="125" y="372" width="50" height="10" fill="{trim}"/><rect x="225" y="372" width="50" height="10" fill="{trim}"/>'
    if label:
        b += f'<text x="200" y="470" text-anchor="middle" font-family="{FONT}" font-weight="800" font-size="30" fill="#222">{label}</text>'
    return svg_doc(400, 480 if label else 440, b, defs)


# ------------------------------------------------------------------ main
def main():
    save(kotp_logo(True), "logo", "kings_of_the_pitch_dark", 1200, game=True)
    save(kotp_logo(False), "logo", "kings_of_the_pitch_light", 1200)
    save(kotp_icon(), "logo", "app_icon", 512, game=True)
    hand = {"bgs": crest_bg_stars, "bgu": crest_bg_united, "dkx": crest_dkx}
    for c in D["clubs"]:
        svg = hand[c["id"]]() if c["id"] in hand else crest_generic(c)
        save(svg, "crests", c["id"], 256, game=True)
        save(kit_svg(c["home"], c["id"] + "h"), "kits", c["id"] + "_home", 240)
        save(kit_svg(c["away"], c["id"] + "a"), "kits", c["id"] + "_away", 240)
    for n in D["nations"]:
        save(kit_svg(n["home"], n["code"] + "h"), "kits", n["code"] + "_home", 240)
        save(kit_svg(n["away"], n["code"] + "a"), "kits", n["code"] + "_away", 240)
    for c in D["comps"]:
        save(comp_logo(c), "comps", c["id"], 400, game=True)
        if c["kind"] != "qual":
            save(ball_design(c), "balls", c["id"], 300, game=True)
            save(trophy(c), "trophies", c["id"], 300)
    print("branding written to", OUT)


if __name__ == "__main__":
    main()
