#!/usr/bin/env python3
"""news-image-20261205 v6 — Saturday 5 December 2026, one-page broadsheet.

Drawn entirely in code with PIL + DejaVu fonts. No photographs, no copied
image, no network, no clock, no randomness: the output is byte-deterministic.
Written from scratch in this build session (v6); no earlier draw.py was read
or copied.

Layout (1024x1024): navy masthead + giant serif date, red subhead, numbers
strip, UTC timeline, 3 hero scenes, 10 pictured stories (2 rows of 5),
world map + ALSO list + TONIGHT box, region bar, DATE CHECK, HOW SURE legend.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FD = "/usr/share/fonts/truetype/dejavu/"

NAVY = (13, 27, 46)
NAVY2 = (18, 35, 61)
RED = (167, 30, 34)
RED_DK = (140, 22, 26)
CREAM = (247, 242, 231)
PAPER = (252, 250, 244)
INK = (26, 26, 26)
GREY = (90, 88, 82)
GOLD = (212, 175, 55)
GREEN = (30, 125, 50)
BLUE = (21, 101, 192)
AMBER = (176, 124, 0)
PURPLE = (106, 27, 154)
TEAL = (0, 121, 107)
LINE = (200, 192, 175)

F = {}


def font(name, size):
    key = (name, size)
    if key not in F:
        F[key] = ImageFont.truetype(FD + name, size)
    return F[key]


def serif_b(s):
    return font("DejaVuSerif-Bold.ttf", s)


def serif(s):
    return font("DejaVuSerif.ttf", s)


def sans(s):
    return font("DejaVuSans.ttf", s)


def sans_b(s):
    return font("DejaVuSans-Bold.ttf", s)


def tw(draw, text, fnt, maxw):
    """Greedy word wrap to a pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def fit(draw, text, fnt, maxw, maxlines):
    """Wrap and hard-truncate to maxlines with an ellipsis."""
    lines = tw(draw, text, fnt, maxw)[:maxlines]
    if len(lines) == maxlines and len(tw(draw, text, fnt, maxw)) > maxlines:
        while lines and draw.textlength(lines[-1] + "…", font=fnt) > maxw:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1] + "…"
    return lines


def badge(d, x, y, text, color, h=13, fs=9):
    """Small pill badge, right-aligned at x; returns its left edge."""
    f = sans_b(fs)
    w_ = d.textlength(text, font=f) + 10
    d.rounded_rectangle([x - w_, y, x, y + h], radius=6, fill=color)
    d.text((x - w_ + 5, y + 1.5), text, font=f, fill=(255, 255, 255))
    return x - w_


def num_badge(d, cx, cy, n):
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=RED,
              outline=(255, 255, 255), width=2)
    t = str(n)
    f = sans_b(11)
    d.text((cx - d.textlength(t, font=f) / 2, cy - 7.5), t, font=f,
           fill=(255, 255, 255))


def tag_chip(d, x, y, text):
    """Tag chip inside a scene, right-aligned at x, top y."""
    f = sans_b(10)
    w_ = d.textlength(text, font=f) + 12
    d.rounded_rectangle([x - w_, y, x, y + 16], radius=3, fill=RED)
    d.text((x - w_ + 6, y + 2.5), text, font=f, fill=(255, 255, 255))
    return x - w_


# ---------------------------------------------------------------- scenes
# Each scene draws flat, bold, high-contrast shapes into (x, y, w, h)
# using RELATIVE coordinates, so the same scene works in a hero cell
# (330x148) and a pictured cell (194x52). Bright first read at thumbnail
# size matters more than detail.

def _mk(d, x, y, w, h):
    X = lambda u: x + u * w
    Y = lambda v: y + v * h
    return X, Y


def sc_ukraine(d, x, y, w, h):
    X, Y = _mk(d, x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 54))
    d.ellipse([X(0.86), Y(0.06), X(0.95), Y(0.30)], fill=(240, 220, 140))
    # skyline, warm lit windows
    import math, random as _r
    _r.seed(7)
    bx = 0.0
    while bx < 0.92:
        bw = _r.choice([0.07, 0.09, 0.12])
        bh = _r.choice([0.38, 0.55, 0.72, 0.88])
        d.rectangle([X(bx), Y(1 - bh), X(bx + bw), y + h], fill=(32, 44, 78))
        wy = 1 - bh + 0.06
        while wy < 0.94:
            wx = bx + 0.015
            while wx < bx + bw - 0.015:
                if _r.random() < 0.5:
                    d.rectangle([X(wx), Y(wy), X(wx + 0.012), Y(wy + 0.05)],
                                fill=(255, 196, 66))
                wx += 0.03
            wy += 0.11
        bx += bw + 0.012
    # dam wall + water
    d.rectangle([x, Y(0.82), x + w, y + h], fill=(58, 74, 110))
    d.rectangle([x, Y(0.78), x + w, Y(0.82)], fill=(120, 130, 150))
    for cx, cy in ((0.18, 0.24), (0.66, 0.36)):
        for k in range(8):
            a = k * math.pi / 4
            d.line([X(cx), Y(cy), X(cx + 0.05 * math.cos(a)),
                    Y(cy + 0.12 * math.sin(a))], fill=(255, 214, 90), width=2)
        d.ellipse([X(cx) - 4, Y(cy) - 4, X(cx) + 4, Y(cy) + 4],
                  fill=(255, 240, 170))
    d.line([X(0.06), Y(0.16), X(0.28), Y(0.32)], fill=(255, 120, 90), width=2)
    d.line([X(0.92), Y(0.12), X(0.64), Y(0.42)], fill=(255, 120, 90), width=2)


def sc_forthood(d, x, y, w, h):
    # light dawn sky — deliberately bright, unlike v5's dark fence
    X, Y = _mk(d, x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(233, 214, 178))
    d.rectangle([x, Y(0.66), x + w, y + h], fill=(196, 168, 120))
    # guardhouse building
    d.rectangle([X(0.05), Y(0.28), X(0.45), Y(0.66)], fill=(214, 196, 158))
    d.rectangle([X(0.03), Y(0.22), X(0.47), Y(0.28)], fill=(122, 72, 52))
    for wx in (0.10, 0.21, 0.32):
        d.rectangle([X(wx), Y(0.38), X(wx + 0.07), Y(0.58)],
                    fill=(70, 90, 110))
    # flagpole + US flag
    d.rectangle([X(0.82), Y(0.08), X(0.825), Y(0.66)], fill=(60, 60, 60))
    d.rectangle([X(0.825), Y(0.10), X(0.97), Y(0.34)], fill=(178, 34, 52))
    for i in range(3):
        d.rectangle([X(0.825), Y(0.14 + i * 0.07), X(0.97),
                     Y(0.165 + i * 0.07)], fill=(255, 255, 255))
    d.rectangle([X(0.825), Y(0.10), X(0.885), Y(0.22)], fill=(40, 60, 120))
    # fence line + two small figures
    for fx in (0.52, 0.56, 0.60, 0.64, 0.68, 0.72, 0.76):
        d.line([X(fx), Y(0.52), X(fx), Y(0.66)], fill=(90, 70, 50), width=2)
    d.line([X(0.50), Y(0.56), X(0.79), Y(0.56)], fill=(90, 70, 50), width=2)
    for fx in (0.52, 0.57):
        d.ellipse([X(fx), Y(0.68), X(fx + 0.02), Y(0.78)], fill=(40, 40, 40))
        d.rectangle([X(fx), Y(0.78), X(fx + 0.02), Y(0.96)],
                    fill=(40, 40, 40))


def sc_rekodiq(d, x, y, w, h):
    X, Y = _mk(d, x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(238, 205, 150))
    d.ellipse([X(0.86), Y(0.05), X(0.94), Y(0.27)], fill=(250, 226, 140))
    d.polygon([(x, y + h), (X(0.22), Y(0.24)), (X(0.46), y + h)],
              fill=(176, 128, 84))
    d.polygon([(X(0.34), y + h), (X(0.64), Y(0.16)), (X(0.97), y + h)],
              fill=(150, 104, 64))
    d.polygon([(X(0.64), Y(0.16)), (X(0.68), Y(0.32)), (X(0.59), Y(0.32))],
              fill=(250, 240, 220))
    d.rectangle([X(0.05), Y(0.64), X(0.30), Y(0.86)], fill=(120, 96, 70))
    d.rectangle([X(0.34), Y(0.72), X(0.52), Y(0.86)], fill=(96, 76, 56))
    d.line([X(0.30), Y(0.68), X(0.64), Y(0.54)], fill=(70, 56, 40), width=4)
    d.rectangle([X(0.62), Y(0.44), X(0.66), Y(0.58)], fill=(70, 56, 40))
    # helicopter
    hx, hy = X(0.70), Y(0.36)
    d.ellipse([hx - 14, hy - 6, hx + 14, hy + 6], fill=(52, 72, 52))
    d.rectangle([hx + 12, hy - 2, hx + 28, hy + 2], fill=(52, 72, 52))
    d.line([hx - 22, hy - 9, hx + 22, hy - 9], fill=(40, 40, 40), width=3)
    d.line([hx - 4, hy + 6, hx - 4, hy + 12], fill=(40, 40, 40), width=2)
    # evacuated workers
    for i, fx in enumerate((0.08, 0.13, 0.18, 0.23, 0.28)):
        d.ellipse([X(fx), Y(0.88), X(fx + 0.02), Y(0.94)], fill=(30, 30, 30))
        d.rectangle([X(fx), Y(0.94), X(fx + 0.02), y + h],
                    fill=(30, 60, 120) if i % 2 else (140, 40, 40))


def sc_gambia(d, x, y, w, h):
    X, Y = _mk(d, x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(126, 180, 110))
    d.rectangle([x, Y(0.76), x + w, y + h], fill=(90, 130, 80))
    # polling station
    d.rectangle([X(0.27), Y(0.16), X(0.73), Y(0.76)], fill=(240, 228, 200))
    d.polygon([(X(0.23), Y(0.18)), (X(0.5), Y(0.02)), (X(0.77), Y(0.18))],
              fill=(178, 34, 52))
    d.rectangle([X(0.45), Y(0.26), X(0.55), Y(0.76)], fill=(120, 90, 60))
    # marble drums: red, blue, green
    for dx, col in ((0.30, (200, 40, 40)), (0.45, (40, 80, 180)),
                    (0.60, (40, 140, 70))):
        d.rectangle([X(dx), Y(0.52), X(dx + 0.09), Y(0.76)], fill=col)
        d.ellipse([X(dx), Y(0.48), X(dx + 0.09), Y(0.56)], fill=(255, 255, 255),
                  outline=col, width=2)
        d.ellipse([X(dx + 0.035), Y(0.50), X(dx + 0.055), Y(0.54)], fill=col)
    # voters in a line
    for i, fx in enumerate((0.04, 0.09, 0.14, 0.19)):
        d.ellipse([X(fx), Y(0.62), X(fx + 0.03), Y(0.72)], fill=(60, 40, 30))
        d.rectangle([X(fx), Y(0.72), X(fx + 0.03), Y(0.96)],
                    fill=((200, 60, 60), (60, 90, 200), (240, 200, 60),
                          (40, 140, 70))[i % 4])
    # flag
    d.rectangle([X(0.04), Y(0.06), X(0.05), Y(0.26)], fill=(60, 60, 60))
    d.rectangle([X(0.05), Y(0.06), X(0.16), Y(0.12)], fill=(200, 40, 40))
    d.rectangle([X(0.05), Y(0.12), X(0.16), Y(0.18)], fill=(255, 255, 255))
    d.rectangle([X(0.05), Y(0.18), X(0.16), Y(0.24)], fill=(40, 120, 60))


def sc_tianwen(d, x, y, w, h):
    X, Y = _mk(d, x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(12, 16, 40))
    for sx, sy in ((0.10, 0.12), (0.35, 0.30), (0.85, 0.16), (0.65, 0.40),
                   (0.20, 0.48)):
        d.ellipse([X(sx), Y(sy), X(sx) + 2, Y(sy) + 2], fill=(255, 255, 255))
    # asteroid, big grey rock bottom-right
    d.ellipse([X(0.60), Y(0.48), X(1.05), Y(1.15)], fill=(150, 148, 140))
    d.ellipse([X(0.70), Y(0.58), X(0.80), Y(0.76)], fill=(120, 118, 110))
    d.ellipse([X(0.82), Y(0.70), X(0.90), Y(0.84)], fill=(120, 118, 110))
    # probe body + panels + dish
    px, py = X(0.26), Y(0.30)
    d.rectangle([px, py, px + w * 0.14, py + h * 0.26], fill=(200, 200, 205))
    d.rectangle([px + w * 0.03, py + h * 0.26, px + w * 0.11, py + h * 0.34],
                fill=(150, 150, 155))
    d.rectangle([px - w * 0.11, py + h * 0.06, px, py + h * 0.20],
                fill=(30, 90, 160))
    d.rectangle([px + w * 0.14, py + h * 0.06, px + w * 0.25, py + h * 0.20],
                fill=(30, 90, 160))
    d.arc([px + w * 0.10, py - h * 0.14, px + w * 0.18, py + h * 0.08], 200,
          340, fill=(255, 255, 255), width=3)
    # sampler arm down to the rock
    d.line([px + w * 0.07, py + h * 0.34, X(0.55), Y(0.62)],
           fill=(220, 220, 220), width=3)
    d.ellipse([X(0.52), Y(0.56), X(0.58), Y(0.68)], fill=(255, 210, 90))
    for cx, cy in ((0.62, 0.64), (0.66, 0.72), (0.56, 0.74)):
        d.ellipse([X(cx) - 3, Y(cy) - 3, X(cx) + 3, Y(cy) + 3],
                  fill=(200, 196, 186))


def sc_sudan(d, x, y, w, h):
    X, Y = _mk(d, x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(232, 196, 138))
    d.ellipse([X(0.80), Y(0.06), X(0.90), Y(0.26)], fill=(250, 226, 140))
    d.rectangle([x, Y(0.78), x + w, y + h], fill=(190, 150, 100))
    # road
    d.polygon([(X(0.10), y + h), (X(0.90), y + h), (X(0.70), Y(0.78)),
               (X(0.30), Y(0.78))], fill=(90, 80, 70))
    # truck
    d.rectangle([X(0.26), Y(0.44), X(0.54), Y(0.78)], fill=(180, 60, 40))
    d.rectangle([X(0.54), Y(0.50), X(0.68), Y(0.78)], fill=(200, 200, 200))
    d.ellipse([X(0.32), Y(0.74), X(0.40), Y(0.88)], fill=(30, 30, 30))
    d.ellipse([X(0.58), Y(0.74), X(0.66), Y(0.88)], fill=(30, 30, 30))
    # smoke column
    for sx, sy, r in ((0.44, 0.16, 5), (0.50, 0.28, 6), (0.40, 0.36, 4)):
        d.ellipse([X(sx) - r, Y(sy) - r, X(sx) + r, Y(sy) + r],
                  fill=(90, 86, 84))
    # drone silhouette
    d.line([X(0.12), Y(0.14), X(0.32), Y(0.14)], fill=(40, 40, 40), width=2)
    d.ellipse([X(0.19), Y(0.10), X(0.25), Y(0.20)], fill=(40, 40, 40))


def sc_riyadh(d, x, y, w, h):
    X, Y = _mk(d, x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(18, 28, 58))
    d.ellipse([X(0.78), Y(0.08), X(0.90), Y(0.32)], fill=(240, 220, 140))
    # skyline
    bx = 0.03
    while bx < 0.90:
        bw = 0.06 if int(bx * 100) % 2 else 0.09
        bh = 0.30 + ((int(bx * 100) * 7) % 30) / 100
        d.rectangle([X(bx), Y(1 - bh), X(bx + bw), y + h], fill=(40, 54, 92))
        wy = 1 - bh + 0.06
        while wy < 0.94:
            wx = bx + 0.012
            while wx < bx + bw - 0.01:
                if (int(wx * 100) + int(wy * 100)) % 3 == 0:
                    d.rectangle([X(wx), Y(wy), X(wx + 0.008), Y(wy + 0.04)],
                                fill=(255, 196, 66))
                wx += 0.025
            wy += 0.10
        bx += bw + 0.012
    # missile arc + intercept burst
    d.arc([X(0.15), Y(-0.10), X(0.85), Y(0.55)], 200, 340,
          fill=(255, 150, 90), width=3)
    cx, cy = 0.70, 0.22
    for k in range(8):
        import math
        a = k * math.pi / 4
        d.line([X(cx), Y(cy), X(cx + 0.04 * math.cos(a)),
                Y(cy + 0.10 * math.sin(a))], fill=(255, 214, 90), width=2)
    d.ellipse([X(cx) - 3, Y(cy) - 3, X(cx) + 3, Y(cy) + 3],
              fill=(255, 240, 170))
    # tower
    d.rectangle([X(0.48), Y(0.34), X(0.52), y + h], fill=(70, 84, 120))
    d.ellipse([X(0.46), Y(0.28), X(0.54), Y(0.40)], fill=(255, 196, 66))


def sc_machado(d, x, y, w, h):
    X, Y = _mk(d, x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(150, 200, 160))
    d.rectangle([x, Y(0.72), x + w, y + h], fill=(110, 110, 100))
    d.polygon([(x, Y(0.72)), (X(0.31), Y(0.18)), (X(0.67), Y(0.72))],
              fill=(90, 150, 100))
    d.polygon([(X(0.46), Y(0.72)), (X(0.82), Y(0.08)), (x + w, Y(0.72))],
              fill=(70, 130, 85))
    # convoy: two dark cars
    for cx in (0.12, 0.49):
        d.rounded_rectangle([X(cx), Y(0.52), X(cx + 0.30), Y(0.72)], radius=5,
                            fill=(40, 44, 60))
        d.rectangle([X(cx + 0.05), Y(0.42), X(cx + 0.23), Y(0.52)],
                    fill=(40, 44, 60))
        d.ellipse([X(cx + 0.05), Y(0.70), X(cx + 0.11), Y(0.84)],
                  fill=(20, 20, 20))
        d.ellipse([X(cx + 0.20), Y(0.70), X(cx + 0.26), Y(0.84)],
                  fill=(20, 20, 20))
    # thrown stones
    for sx, sy in ((0.36, 0.14), (0.43, 0.24), (0.30, 0.28), (0.77, 0.18),
                   (0.84, 0.30)):
        d.ellipse([X(sx), Y(sy), X(sx) + 4, Y(sy) + 4], fill=(90, 88, 84))
    # crowd figures at right
    for i, fx in enumerate((0.84, 0.89, 0.94)):
        d.ellipse([X(fx), Y(0.44), X(fx + 0.03), Y(0.54)], fill=(60, 40, 30))
        d.rectangle([X(fx), Y(0.54), X(fx + 0.03), Y(0.72)],
                    fill=((200, 60, 60), (60, 90, 200), (240, 200, 60))[i % 3])


def sc_uganda(d, x, y, w, h):
    X, Y = _mk(d, x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(140, 190, 220))
    d.ellipse([X(0.06), Y(0.06), X(0.16), Y(0.26)], fill=(250, 226, 140))
    d.rectangle([x, Y(0.74), x + w, y + h], fill=(120, 160, 90))
    d.polygon([(X(0.15), y + h), (X(0.85), y + h), (X(0.65), Y(0.74)),
               (X(0.35), Y(0.74))], fill=(90, 86, 80))
    # bus (yellow) and taxi (white) head-on
    d.rounded_rectangle([X(0.07), Y(0.40), X(0.47), Y(0.74)], radius=4,
                        fill=(240, 190, 40))
    for wx in (0.11, 0.19, 0.27, 0.35):
        d.rectangle([X(wx), Y(0.46), X(wx + 0.04), Y(0.62)],
                    fill=(60, 90, 120))
    d.rounded_rectangle([X(0.53), Y(0.44), X(0.93), Y(0.74)], radius=4,
                        fill=(240, 240, 240))
    d.rectangle([X(0.57), Y(0.50), X(0.69), Y(0.62)], fill=(60, 90, 120))
    # impact star
    cx, cy = 0.50, 0.58
    for k in range(8):
        import math
        a = k * math.pi / 4
        d.line([X(cx), Y(cy), X(cx + 0.035 * math.cos(a)),
                Y(cy + 0.09 * math.sin(a))], fill=(255, 120, 60), width=2)
    # trees
    for tx in (0.90, 0.02):
        d.rectangle([X(tx), Y(0.48), X(tx + 0.02), Y(0.74)],
                    fill=(100, 70, 40))
        d.ellipse([X(tx - 0.03), Y(0.34), X(tx + 0.05), Y(0.52)],
                  fill=(50, 130, 60))


def sc_chelsea(d, x, y, w, h):
    X, Y = _mk(d, x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(70, 160, 90))
    for i in range(5):
        if i % 2 == 0:
            d.rectangle([x, Y(i / 5), x + w, Y((i + 1) / 5)],
                        fill=(60, 145, 80))
    d.ellipse([X(0.33), Y(0.28), X(0.67), Y(0.72)],
              outline=(255, 255, 255), width=2)
    d.line([X(0.5), y, X(0.5), y + h], fill=(255, 255, 255), width=2)
    # goal
    d.rectangle([X(0.87), Y(0.10), X(0.97), Y(0.46)],
                outline=(255, 255, 255), width=2)
    for gx in (0.88, 0.91, 0.94):
        d.line([X(gx), Y(0.10), X(gx), Y(0.46)], fill=(255, 255, 255),
               width=1)
    # ball + players (blue vs red)
    d.ellipse([X(0.78), Y(0.60), X(0.84), Y(0.74)], fill=(255, 255, 255),
              outline=(0, 0, 0), width=1)
    for px, py, col in ((0.15, 0.66, (20, 60, 180)),
                        (0.32, 0.22, (20, 60, 180)),
                        (0.51, 0.70, (200, 40, 40)),
                        (0.64, 0.18, (200, 40, 40))):
        d.ellipse([X(px), Y(py), X(px + 0.04), Y(py + 0.10)],
                  fill=(60, 40, 30))
        d.rectangle([X(px), Y(py + 0.10), X(px + 0.04), Y(py + 0.28)],
                    fill=col)
    # ball + players (blue vs red)


def sc_hadjar(d, x, y, w, h):
    X, Y = _mk(d, x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(30, 34, 68))
    d.ellipse([X(0.80), Y(0.06), X(0.90), Y(0.26)], fill=(240, 220, 140))
    # floodlight poles
    for lx in (0.08, 0.86):
        d.rectangle([X(lx), Y(0.08), X(lx + 0.015), Y(0.66)],
                    fill=(120, 124, 130))
        d.rectangle([X(lx - 0.02), Y(0.04), X(lx + 0.035), Y(0.12)],
                    fill=(255, 244, 200))
    # track
    d.rectangle([x, Y(0.74), x + w, y + h], fill=(60, 60, 66))
    d.line([x, Y(0.74), x + w, Y(0.74)], fill=(255, 255, 255), width=2)
    # F1 car, side profile
    cx, cy = 0.18, 0.56
    d.polygon([(X(cx), Y(cy + 0.10)), (X(cx + 0.15), Y(cy)),
               (X(cx + 0.48), Y(cy)), (X(cx + 0.62), Y(cy + 0.10))],
              fill=(20, 40, 120))
    d.polygon([(X(cx + 0.15), Y(cy)), (X(cx + 0.22), Y(cy - 0.08)),
               (X(cx + 0.33), Y(cy - 0.08)), (X(cx + 0.39), Y(cy))],
              fill=(20, 40, 120))
    d.rectangle([X(cx + 0.48), Y(cy - 0.04), X(cx + 0.62), Y(cy)],
                fill=(200, 30, 40))
    d.rectangle([X(cx + 0.03), Y(cy + 0.04), X(cx + 0.13), Y(cy + 0.09)],
                fill=(255, 255, 255))
    for wx in (cx + 0.11, cx + 0.48):
        d.ellipse([X(wx), Y(cy + 0.06), X(wx + 0.10), Y(cy + 0.20)],
                  fill=(15, 15, 15))
        d.ellipse([X(wx + 0.03), Y(cy + 0.10), X(wx + 0.07), Y(cy + 0.16)],
                  fill=(120, 124, 130))
    # checkered flag
    d.rectangle([X(0.76), Y(0.06), X(0.765), Y(0.28)], fill=(200, 200, 200))
    for r in range(2):
        for c in range(3):
            if (r + c) % 2 == 0:
                d.rectangle([X(0.765 + c * 0.035), Y(0.06 + r * 0.07),
                             X(0.80 + c * 0.035), Y(0.13 + r * 0.07)],
                            fill=(20, 20, 20))
    d.rectangle([X(0.765), Y(0.06), X(0.87), Y(0.20)],
                outline=(20, 20, 20), width=1)


def sc_gaza(d, x, y, w, h):
    X, Y = _mk(d, x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(120, 150, 180))
    # rain streaks
    for rx in (0.04, 0.12, 0.20, 0.28, 0.36, 0.44, 0.52, 0.60, 0.68, 0.76,
               0.84, 0.92):
        d.line([X(rx), Y(0.05), X(rx - 0.02), Y(0.25)], fill=(200, 210, 225),
               width=2)
    # tents row
    for i, tx in enumerate((0.03, 0.25, 0.47, 0.69)):
        d.polygon([(X(tx), Y(0.72)), (X(tx + 0.09), Y(0.44)),
                   (X(tx + 0.19), Y(0.72))], fill=(240, 234, 214))
        d.line([X(tx + 0.09), Y(0.44), X(tx + 0.09), Y(0.72)],
               fill=(180, 170, 150), width=1)
    # flood water
    d.rectangle([x, Y(0.72), x + w, y + h], fill=(50, 100, 150))
    for wx in (0.05, 0.18, 0.31, 0.44, 0.57, 0.70, 0.83):
        d.arc([X(wx), Y(0.78), X(wx + 0.09), Y(0.94)], 0, 180,
              fill=(200, 225, 245), width=2)
    # clinic cross sign
    d.rectangle([X(0.83), Y(0.06), X(0.94), Y(0.28)], fill=(255, 255, 255))
    d.rectangle([X(0.865), Y(0.10), X(0.905), Y(0.24)], fill=(200, 40, 40))
    d.rectangle([X(0.845), Y(0.14), X(0.925), Y(0.20)], fill=(200, 40, 40))


def sc_iran(d, x, y, w, h):
    X, Y = _mk(d, x, y, w, h)
    d.rectangle([x, y, x + w, y + h], fill=(210, 140, 90))
    d.ellipse([X(0.07), Y(0.06), X(0.17), Y(0.26)], fill=(250, 226, 140))
    # sea
    d.rectangle([x, Y(0.66), x + w, y + h], fill=(40, 90, 130))
    for wx in (0.03, 0.15, 0.27, 0.39, 0.51, 0.63, 0.75, 0.87):
        d.arc([X(wx), Y(0.72), X(wx + 0.09), Y(0.86)], 0, 180,
              fill=(150, 200, 230), width=2)
    # tanker
    d.rectangle([X(0.11), Y(0.44), X(0.89), Y(0.66)], fill=(140, 40, 40))
    d.rectangle([X(0.78), Y(0.30), X(0.87), Y(0.44)], fill=(240, 240, 240))
    d.rectangle([X(0.17), Y(0.34), X(0.30), Y(0.44)], fill=(200, 200, 200))
    # fire + smoke
    for fx, fy, r in ((0.26, 0.30, 5), (0.37, 0.22, 6), (0.48, 0.32, 4)):
        d.ellipse([X(fx) - r, Y(fy) - r, X(fx) + r, Y(fy) + r],
                  fill=(255, 150, 40))
        d.ellipse([X(fx) - r // 2, Y(fy) - r // 2, X(fx) + r // 2,
                   Y(fy) + r // 2], fill=(255, 220, 90))
    d.ellipse([X(0.33), Y(0.08), X(0.44), Y(0.24)], fill=(90, 86, 84))
    d.ellipse([X(0.42), Y(0.14), X(0.51), Y(0.28)], fill=(110, 106, 104))



# ---------------------------------------------------------------- content

HEROES = [
    dict(n=1, tag="12 KILLED", kicker="UKRAINE · WAR",
         head="Russian strikes kill at least 12 across Ukraine",
         body="Missiles hit Kyiv and the Kaniv dam; 25 cruise missiles "
              "downed, 123 drones launched.",
         why="The dam is the town's only Dnipro road — closed.",
         src="Reuters · Al Jazeera", badge="CONFIRMED", bc=GREEN,
         scene=sc_ukraine),
    dict(n=2, tag="FIRST SINCE 1961", kicker="UNITED STATES · JUSTICE",
         head="Firing squad executes Fort Hood gunman",
         body="Ex-Army Maj. Nidal Hasan, 56, shot by a 14-soldier squad at "
              "Fort Hood; dead 1:17 p.m. CST.",
         why="First US execution by firing squad since WWII.",
         src="US Army · CNN · AP", badge="OFFICIAL", bc=BLUE,
         scene=sc_forthood),
    dict(n=3, tag="8 HOSTAGES DEAD", kicker="PAKISTAN · SECURITY",
         head="Reko Diq siege ends: 8 hostages dead",
         body="All seven gunmen were killed as the rescue ended Saturday "
              "night; 1,000+ workers evacuated.",
         why="Australian + 2 South Africans dead; mine shut.",
         src="AP · Reuters", badge="CONFIRMED", bc=GREEN,
         scene=sc_rekodiq),
]

PICTURED = [
    dict(n=4, tag="MARBLE VOTE", kicker="THE GAMBIA · ELECTION",
         head="Gambia votes; counting under way",
         body="Polls closed 17:00 GMT; 1.15M voted. Winner due Sunday.",
         src="IEC · Reuters", badge="TODAY", bc=PURPLE, scene=sc_gambia),
    dict(n=5, tag="FIRST SAMPLES", kicker="CHINA · SPACE",
         head="Tianwen-2 grabs first asteroid samples",
         body="First samples from Kamo'oalewa, taken 03:59 UTC.",
         src="CNSA · SpaceNews", badge="OFFICIAL", bc=BLUE,
         scene=sc_tianwen),
    dict(n=6, tag="30+ KILLED", kicker="SUDAN · WAR",
         head="30+ killed in West Kordofan drone strike",
         body="Drone hit a family truck; most dead women and children.",
         src="Sudan Times · Ministry", badge="REPORTED", bc=AMBER,
         scene=sc_sudan),
    dict(n=7, tag="3RD NIGHT", kicker="SAUDI ARABIA · WAR",
         head="Riyadh targeted a third night",
         body="Coalition downed a Houthi missile aimed at Riyadh.",
         src="Reuters · Al Jazeera", badge="CONFIRMED", bc=GREEN,
         scene=sc_riyadh),
    dict(n=8, tag="LEADER UNHURT", kicker="VENEZUELA · POLITICS",
         head="Stones thrown at Machado's convoy",
         body="No injuries as the convoy was pelted near Coromoto shrine.",
         src="Reuters", badge="CONFIRMED", bc=GREEN, scene=sc_machado),
    dict(n=9, tag="10 KILLED", kicker="UGANDA · ROADS",
         head="Bus and taxi collide, killing 10",
         body="Bus hit a taxi at Nalutuntu, 09:50 local; 6 badly hurt.",
         src="Police · Pearl Times", badge="CONFIRMED", bc=GREEN,
         scene=sc_uganda),
    dict(n=10, tag="CHE 3–0 LIV", kicker="ENGLAND · FOOTBALL",
         head="Chelsea beat 10-man Liverpool 3–0",
         body="Caicedo, Emegha, Estêvão scored; Barcola off at 60'.",
         src="Reuters", badge="CONFIRMED", bc=GREEN, scene=sc_chelsea),
    dict(n=11, tag="MAIDEN POLE", kicker="UAE · FORMULA 1",
         head="Hadjar takes maiden F1 pole",
         body="Hadjar, 22, took his first pole in Abu Dhabi, 1:23.956.",
         src="F1 · PA", badge="CONFIRMED", bc=GREEN, scene=sc_hadjar),
    dict(n=12, tag="12 CAMPS FLOODED", kicker="GAZA · AID",
         head="Storms flood 12 Gaza tent camps",
         body="Floods hit 4,000+ people; WHO counts 570 meningitis cases.",
         src="Anadolu · WHO", badge="CONFIRMED", bc=GREEN, scene=sc_gaza),
    dict(n=13, tag="IRAN'S CLAIM", kicker="IRAN · GULF",
         head="Iran says 5 tankers caught fire",
         body="Five tankers burned in Hormuz, Guards say; none named.",
         src="IRGC · AP", badge="CLAIM", bc=PURPLE, scene=sc_iran),
]

ALSO = [
    (14, "Nigeria", "Plateau toll rises to 62", "Reuters·BYM"),
    (15, "Italy", "Meloni keynotes Atreju rally in Rome", "ANSA·Guardian"),
    (16, "Bolivia", "diesel strike hits day 6, roads blocked",
     "Infobae·Reuters"),
    (17, "UAE", "tanker hit off Fujairah, all 33 crew safe",
     "UKMTO·Reuters"),
    (18, "Indonesia", "Hercules airlift to Wamena (6 sorties)", "Antara"),
    (19, "US", "Nvidia delays 10-Q, cites control flaws", "Nvidia filing"),
    (20, "Chess", "Gukesh draws game 8 vs Sindarov", "FIDE"),
    (21, "UK", "MI6 chief warns of AI “cognitive warfare”", "MI6"),
    (22, "Vatican", "Pope's concert for the poor, 8,000 attend",
     "Vatican News"),
    (23, "US", "Mangione asks for 25 yrs, “certainly not a hero”", "NPR"),
    (24, "Nauru", "HIV tests required for Fiji arrivals", "ABC·WHO"),
    (25, "Afghanistan", "Kunar landslide kills 3, hurts 2", "Xinhua"),
    (26, "Philippines", "ICC witness rejects Duterte denials", "AlJazeera"),
    (27, "Fr. Guiana", "“human zoo” dead buried after 134 yrs", "AP"),
    (28, "Myanmar", "monks rally in Naypyitaw vs ICJ ruling", "Eleven Media"),
    (29, "US", "ICE shooting victim critical; lawyer disputes ICE",
     "AP·CNN"),
    (30, "Qatar", "Doha Forum day 2, Guterres takes award", "QNA"),
    (31, "India", "SpiceJet halt day 2, flights grounded", "PTI·Reuters"),
    (32, "Lebanon", "8 soldiers wounded, 13 arrested", "Reuters"),
    (33, "US", "Waltz named press secretary, starts 1 Jan", "AP"),
    (34, "Greece", "tax portal offline ~3 hrs after cyberattack", "BBC"),
    (35, "US", "F-16 friendly-fire probe opens", "Air & Space Forces Mag"),
]

NUMBERS = [
    ("12", "killed in Russian strikes"),
    ("8", "hostages dead at Reko Diq"),
    ("62", "killed in Nigeria Plateau"),
    ("570", "meningitis cases in Gaza"),
    ("10", "killed in Uganda crash"),
    ("1.15M", "Gambia voters, 7 on ballot"),
]

TIMELINE = [
    ("03:59", "Tianwen-2 touches asteroid"),
    ("08:00", "Gambia polls open"),
    ("12:30", "Chelsea 3–0 Liverpool"),
    ("14:00", "Hadjar on pole"),
    ("17:00", "Gambia polls close"),
    ("19:17", "Hasan executed"),
]

# F1 result + Gambia declaration are 6 Dec news: they belong in the
# DATE CHECK / TONIGHT box only, honestly labelled, never as 5 Dec stories.
TONIGHT = [
    ("Tonight", "Gambia result due; the IEC declares the winner Sun night."),
    ("13:00 UTC", "Abu Dhabi GP — Hadjar on pole; McLaren–Red Bull tied "
                  "456–456 for 3rd."),
    ("Today", "Doha Forum closes after two days of talks on global trust."),
]

DATE_CHECK = (
    "DATE CHECK — ALL 35 STORIES HAPPENED OR WERE FIRST REPORTED SAT 5 DEC "
    "(UTC). LEFT OUT, NOT 5 DEC: F-16 crash · RBI 6.00% · US jobs −6,000 · "
    "Fujian fire, 26 dead · Sarov blast · Çorum quake · Myanmar Fri marches "
    "· Sydney 40°C (all 3–4 Dec). SRI LANKA 355 NEVER USED (1 Dec 2025 "
    "figure). SUN 6 DEC, AFTER THIS PAGE: Gambia count 64.15% in at 10:00 "
    "GMT — Barrow 49.90%; declaration due Sun night. Abu Dhabi GP raced Sun "
    "13:00 UTC."
)

REGION_BAR = ("REGIONS:  MIDDLE EAST 7 · EUROPE 6 · NORTH AMERICA 6 · "
              "AFRICA 4 · SOUTH AMERICA 3 · SOUTH ASIA 3 · SE ASIA 3 · "
              "OCEANIA 1 · SPACE 1 · GLOBAL 1")


# ---------------------------------------------------------------- page

def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 238))
    d.rectangle([x, y, x + w, y + h], outline=LINE, width=1)
    # stylised continents (rough blobs, recognisable at this size)
    land = (232, 214, 170)
    d.polygon([(x + 8, y + 22), (x + 78, y + 12), (x + 96, y + 34),
               (x + 66, y + 66), (x + 30, y + 62), (x + 10, y + 40)], fill=land)
    d.polygon([(x + 62, y + 78), (x + 92, y + 74), (x + 102, y + 106),
               (x + 84, y + 138), (x + 70, y + 112)], fill=land)
    d.polygon([(x + 132, y + 16), (x + 168, y + 10), (x + 176, y + 32),
               (x + 150, y + 42), (x + 134, y + 30)], fill=land)
    d.polygon([(x + 134, y + 50), (x + 178, y + 44), (x + 192, y + 76),
               (x + 170, y + 116), (x + 146, y + 96), (x + 130, y + 70)],
              fill=land)
    d.polygon([(x + 182, y + 14), (x + 282, y + 8), (x + 300, y + 44),
               (x + 262, y + 72), (x + 214, y + 62), (x + 188, y + 38)],
              fill=land)
    d.polygon([(x + 256, y + 108), (x + 296, y + 104), (x + 300, y + 124),
               (x + 266, y + 130)], fill=land)
    pins = {1: (168, 28), 2: (38, 40), 3: (234, 48), 4: (140, 72),
            5: (268, 38), 6: (166, 84), 7: (202, 64), 8: (76, 88),
            9: (170, 100), 10: (146, 22), 11: (214, 56), 12: (188, 70),
            13: (224, 42)}
    for n, (px, py) in pins.items():
        cx, cy = x + px, y + py
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        t = str(n)
        f = sans_b(9)
        d.text((cx - d.textlength(t, font=f) / 2, cy - 6), t, font=f,
               fill=(255, 255, 255))
    d.text((x + 8, y + h - 14), "All 6 inhabited continents — pins match "
           "stories 1–13", font=sans(9), fill=GREY)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    d.rectangle([0, 0, W, 90], fill=NAVY)
    d.text((10, 8), "THE WORLD IN ONE DAY", font=sans_b(13), fill=GOLD)
    d.text((10, 28), "Saturday 5 December 2026", font=serif_b(46),
           fill=(255, 255, 255))
    d.text((W - 10, 10), "35 STORIES · 10 REGIONS · 13 DRAWN SCENES",
           font=sans_b(12), fill=GOLD, anchor="ra")
    d.text((W - 10, 30), "ALL DATED 5 DEC 2026 · TIMES UTC",
           font=sans_b(11), fill=(200, 205, 215), anchor="ra")

    # ---- red subhead
    d.rectangle([0, 90, W, 114], fill=RED)
    d.text((W // 2, 96),
           "RUSSIAN STRIKES KILL 12 IN UKRAINE · FORT HOOD GUNMAN EXECUTED · "
           "REKO DIQ SIEGE ENDS — ALL DATED 5 DEC",
           font=sans_b(15), fill=(255, 255, 255), anchor="ma")

    # ---- numbers strip
    y0 = 114
    d.rectangle([0, y0, W, y0 + 52], fill=PAPER)
    d.text((10, y0 + 8), "SATURDAY", font=sans_b(13), fill=RED)
    d.text((10, y0 + 24), "IN NUMBERS", font=sans_b(13), fill=RED)
    cw = (W - 130) // 6
    for i, (num, lab) in enumerate(NUMBERS):
        cx = 130 + i * cw
        if i:
            d.line([cx - 6, y0 + 8, cx - 6, y0 + 44], fill=LINE, width=1)
        d.text((cx, y0 + 2), num, font=serif_b(26), fill=NAVY)
        d.text((cx, y0 + 32), lab, font=sans(10), fill=GREY)

    # ---- UTC timeline
    y0 = 166
    d.rectangle([0, y0, W, y0 + 34], fill=NAVY2)
    d.text((10, y0 + 13), "THE DAY IN UTC", font=sans_b(11), fill=GOLD)
    tx0, tx1 = 170, W - 12
    d.line([tx0, y0 + 18, tx1, y0 + 18], fill=(120, 135, 160), width=2)
    for i, (t, lab) in enumerate(TIMELINE):
        px = tx0 + (tx1 - tx0) * i / (len(TIMELINE) - 1)
        d.ellipse([px - 4, y0 + 14, px + 4, y0 + 22], fill=RED,
                  outline=(255, 255, 255), width=1)
        lx = min(max(px, 78), W - 78)
        if i % 2 == 0:
            d.text((lx, y0 + 3), t + "  " + lab, font=sans_b(9),
                   fill=GOLD, anchor="ma")
        else:
            d.text((lx, y0 + 23), t + "  " + lab, font=sans_b(9),
                   fill=(255, 255, 255), anchor="ma")

    # ---- heroes
    y0, hh = 200, 288
    hw = (W - 16 - 16) // 3
    for i, s in enumerate(HEROES):
        x = 8 + i * (hw + 8)
        d.rectangle([x, y0, x + hw, y0 + hh], fill=(255, 255, 255),
                    outline=LINE, width=1)
        s["scene"](d, x + 1, y0 + 1, hw - 2, 148)
        num_badge(d, x + 14, y0 + 15, s["n"])
        tag_chip(d, x + hw - 6, y0 + 8, s["tag"])
        d.rectangle([x, y0 + 149, x + hw, y0 + 167], fill=RED)
        d.text((x + 8, y0 + 152), s["kicker"], font=sans_b(11),
               fill=(255, 255, 255))
        lines = fit(d, s["head"], serif_b(23), hw - 16, 2)
        yy = y0 + 171
        for ln in lines:
            d.text((x + 8, yy), ln, font=serif_b(23), fill=INK)
            yy += 26
        lines = fit(d, s["body"], sans(12), hw - 16, 2)
        yy = y0 + 225
        for ln in lines:
            d.text((x + 8, yy), ln, font=sans(12), fill=(60, 60, 60))
            yy += 14
        # WHY IT MATTERS box
        wy = y0 + 255
        d.rectangle([x + 6, wy, x + hw - 6, wy + 18], fill=(253, 238, 226),
                    outline=(232, 180, 150), width=1)
        wl = fit(d, "WHY: " + s["why"], sans(10), hw - 22, 1)
        d.text((x + 11, wy + 3), wl[0] if wl else "", font=sans(10),
               fill=(120, 60, 30))
        d.text((x + 8, y0 + hh - 12), s["src"], font=sans(9), fill=GREY)
        badge(d, x + hw - 6, y0 + hh - 14, s["badge"], s["bc"])

    # ---- pictured rows
    y0 = 494
    ph, pw = 138, (W - 16 - 24) // 5
    for r in range(2):
        for c in range(5):
            s = PICTURED[r * 5 + c]
            x = 8 + c * (pw + 6)
            yy = y0 + r * (ph + 6)
            d.rectangle([x, yy, x + pw, yy + ph], fill=(255, 255, 255),
                        outline=LINE, width=1)
            s["scene"](d, x + 1, yy + 1, pw - 2, 52)
            num_badge(d, x + 12, yy + 13, s["n"])
            tag_chip(d, x + pw - 5, yy + 6, s["tag"])
            d.rectangle([x, yy + 53, x + pw, yy + 67], fill=RED)
            d.text((x + 6, yy + 55), s["kicker"], font=sans_b(9),
                   fill=(255, 255, 255))
            lines = fit(d, s["head"], serif_b(15), pw - 12, 2)
            ly = yy + 70
            for ln in lines:
                d.text((x + 6, ly), ln, font=serif_b(15), fill=INK)
                ly += 16
            lines = fit(d, s["body"], sans(11), pw - 12, 2)
            ly = yy + 103
            for ln in lines:
                d.text((x + 6, ly), ln, font=sans(11), fill=(60, 60, 60))
                ly += 12
            d.text((x + 6, yy + ph - 10), s["src"], font=sans(8), fill=GREY)
            badge(d, x + pw - 5, yy + ph - 11, s["badge"], s["bc"], h=11,
                  fs=8)

    # ---- bottom band: map | ALSO (TONIGHT box dropped: the live top 3
    # carry no TONIGHT box, and ALSO needs the width for legible lines;
    # Gambia-result-due + Abu Dhabi GP live in the DATE CHECK instead)
    y0, bh = 782, 146
    d.text((8, y0), "WHERE IT HAPPENED", font=sans_b(12), fill=RED)
    d.text((338, y0), "ALSO ON SATURDAY 5 DECEMBER — 22 MORE",
           font=sans_b(12), fill=RED)
    draw_map(d, 8, y0 + 18, 322, bh - 18)
    # ALSO, two columns, source inline at the end of each line
    ax, aw = 338, 678
    colw = aw // 2
    for i, (n, place, text, src) in enumerate(ALSO):
        col = i // 11
        row = i % 11
        xx = ax + col * colw
        yy = y0 + 18 + row * 11.5
        d.text((xx, yy), str(n), font=sans_b(10), fill=RED)
        line = fit(d, place + ": " + text + " — " + src, sans(10),
                   colw - 24, 1)[0]
        d.text((xx + 18, yy), line, font=sans(10), fill=INK)

    # ---- region bar
    y0 = 928
    d.rectangle([0, y0, W, y0 + 20], fill=(238, 232, 220))
    d.text((W // 2, y0 + 4), REGION_BAR, font=sans_b(11), fill=NAVY,
           anchor="ma")

    # ---- DATE CHECK (up to 3 lines)
    y0 = 948
    full = tw(d, DATE_CHECK, sans_b(10), W - 20)
    yy = y0 + 2
    for ln in full:
        d.text((10, yy), ln, font=sans_b(10), fill=(120, 20, 20))
        yy += 12

    # ---- footer: HOW SURE legend + credit
    y0 = 986
    d.rectangle([0, y0, W, H], fill=NAVY)
    lx = 10
    d.text((lx, y0 + 12), "HOW SURE:", font=sans_b(10), fill=GOLD)
    lx += 72
    for text, col in (("CONFIRMED 2+ outlets", GREEN),
                      ("OFFICIAL gov't / agency", BLUE),
                      ("REPORTED one outlet", AMBER),
                      ("CLAIM unverified", PURPLE),
                      ("TODAY scheduled 5 Dec", (140, 140, 140))):
        d.rectangle([lx, y0 + 13, lx + 10, y0 + 23], fill=col)
        lx += 14
        d.text((lx, y0 + 12), text, font=sans(10), fill=(255, 255, 255))
        lx += d.textlength(text, font=sans(10)) + 12
    d.text((W - 10, y0 + 12), "Original editorial vector art, not photos",
           font=sans(9), fill=(170, 175, 190), anchor="ra")
    return img


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    render().save(out, "PNG")
    print("wrote", out)
