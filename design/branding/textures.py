# -*- coding: utf-8 -*-
"""Procedural game textures (pitch, crowd, shadow, menu background)."""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "game", "assets", "tex")
os.makedirs(OUT, exist_ok=True)
rnd = random.Random(7)


def pitch():
    # 105 x 68 m pitch with a 3 m run-off on every side -> 111 x 74 m, 18 px/m
    S = 18
    W, H = 111 * S, 74 * S
    im = Image.new("RGB", (W, H), (46, 125, 50))
    d = ImageDraw.Draw(im)
    ox, oy = 3 * S, 3 * S
    stripe = 105 / 18
    for i in range(18):
        col = (52, 138, 56) if i % 2 == 0 else (44, 120, 48)
        d.rectangle([ox + i * stripe * S, 0, ox + (i + 1) * stripe * S, H], fill=col)
    # subtle grain
    px = im.load()
    for _ in range(W * H // 6):
        x, y = rnd.randrange(W), rnd.randrange(H)
        r, g, b = px[x, y]
        k = rnd.randint(-6, 6)
        px[x, y] = (max(0, r + k), max(0, g + k), max(0, b + k))
    L = (245, 245, 240)
    lw = max(2, int(0.12 * S))

    def m(x, y):  # metres from pitch centre -> px
        return ox + (x + 52.5) * S, oy + (y + 34) * S

    def rect(x0, y0, x1, y1):
        a, b = m(x0, y0), m(x1, y1)
        d.rectangle([a[0], a[1], b[0], b[1]], outline=L, width=lw)

    rect(-52.5, -34, 52.5, 34)
    d.line([m(0, -34), m(0, 34)], fill=L, width=lw)
    cx, cy = m(0, 0)
    r = 9.15 * S
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=L, width=lw)
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=L)
    for s in (-1, 1):
        gx = 52.5 * s
        rect(min(gx, gx - s * 16.5), -20.16, max(gx, gx - s * 16.5), 20.16)
        rect(min(gx, gx - s * 5.5), -9.16, max(gx, gx - s * 5.5), 9.16)
        px_, py_ = m(gx - s * 11, 0)
        d.ellipse([px_ - 4, py_ - 4, px_ + 4, py_ + 4], fill=L)
        # penalty arc
        bx, by = m(gx - s * 11, 0)
        ang = math.degrees(math.acos(5.5 / 9.15))
        if s == 1:
            d.arc([bx - r, by - r, bx + r, by + r], 180 - ang, 180 + ang, fill=L, width=lw)
        else:
            d.arc([bx - r, by - r, bx + r, by + r], -ang, ang, fill=L, width=lw)
        for cyy in (-34, 34):  # corner arcs
            ccx, ccy = m(gx, cyy)
            rr = 1 * S
            d.ellipse([ccx - rr, ccy - rr, ccx + rr, ccy + rr], outline=L, width=lw)
    # mask the outside of the corner arcs back to grass is unnecessary at this scale
    im.save(os.path.join(OUT, "pitch.png"), optimize=True)


def crowd():
    W, H = 1024, 256
    im = Image.new("RGB", (W, H), (20, 22, 30))
    d = ImageDraw.Draw(im)
    pal = [(215, 20, 26), (240, 240, 240), (20, 20, 20), (79, 179, 232), (245, 196, 0), (30, 158, 74),
           (200, 90, 40), (60, 70, 160), (230, 230, 230), (120, 30, 30)]
    for row in range(16):
        y = row * 16
        d.rectangle([0, y + 13, W, y + 16], fill=(40, 42, 52))
        for x in range(0, W, 8):
            if rnd.random() < 0.9:
                c = rnd.choice(pal)
                skin = rnd.choice([(92, 58, 36), (122, 78, 45), (160, 106, 66), (226, 180, 140), (74, 44, 29)])
                d.rectangle([x + 1, y + 6, x + 6, y + 13], fill=c)
                d.ellipse([x + 2, y + 1, x + 5, y + 5], fill=skin)
    im.save(os.path.join(OUT, "crowd.png"), optimize=True)


def shadow():
    S = 128
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([10, 10, S - 10, S - 10], fill=(0, 0, 0, 150))
    im = im.filter(ImageFilter.GaussianBlur(10))
    im.save(os.path.join(OUT, "shadow.png"))


def menu_bg():
    W, H = 1920, 1080
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(22 - 15 * t), int(40 - 27 * t), int(90 - 56 * t)))
    # diagonal light streaks
    over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    o = ImageDraw.Draw(over)
    for i, (x, w, a) in enumerate(((900, 260, 26), (1250, 120, 18), (1450, 60, 22), (500, 40, 12))):
        o.polygon([(x, 0), (x + w, 0), (x + w - 700, H), (x - 700, H)], fill=(120, 170, 255, a))
    # halftone dots bottom-right (comic accent)
    for yy in range(0, H, 22):
        for xx in range(0, W, 22):
            dist = math.hypot(W - xx, H - yy)
            r = max(0.0, 7 - dist / 160)
            if r > 0.4:
                o.ellipse([xx - r, yy - r, xx + r, yy + r], fill=(232, 185, 35, 60))
    im = Image.alpha_composite(im.convert("RGBA"), over)
    # pitch line motif
    o2 = ImageDraw.Draw(im)
    o2.arc([1180, 520, 2180, 1520], 180, 270, fill=(255, 255, 255, 30), width=4)
    o2.line([(1680, 520), (1680, 1080)], fill=(255, 255, 255, 30), width=4)
    im.convert("RGB").save(os.path.join(OUT, "menu_bg.jpg"), quality=88)


def ball_tex():
    S = 256
    im = Image.new("RGB", (S * 2, S), (245, 245, 245))
    d = ImageDraw.Draw(im)
    for i in range(10):
        x = (i * 0.1 + 0.05) * S * 2
        y = S * (0.3 if i % 2 else 0.7)
        pts = [(x + 26 * math.cos(math.radians(-90 + k * 72)), y + 22 * math.sin(math.radians(-90 + k * 72)))
               for k in range(5)]
        d.polygon(pts, fill=(20, 20, 20))
    im.save(os.path.join(OUT, "ball.png"))


if __name__ == "__main__":
    pitch(); crowd(); shadow(); menu_bg(); ball_tex()
    print("textures ->", OUT)
