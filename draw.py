#!/usr/bin/env python3
"""Sunday 6 December 2026 — The World in One Day.

Draws the whole front page with PIL: navy broadsheet masthead, giant
serif date, red subhead, UTC timeline, numbers strip, 3 large hero
scenes, 10 pictured stories, pin map + ALSO list + TONIGHT box, DATE
CHECK strip and HOW SURE legend. Every panel is drawn in code — no
photographs, no copied image, no network, no clock.

Run: python3 draw.py  ->  writes entry.png (1024x1024) next to itself.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

PAPER = (247, 243, 234)
NAVY = (13, 27, 62)
NAVY2 = (24, 44, 92)
GOLD = (217, 164, 65)
RED = (176, 30, 36)
RED_DK = (140, 22, 28)
INK = (18, 18, 20)
GREY = (90, 88, 84)
LINE = (200, 192, 176)
CREAM2 = (238, 232, 218)
GREEN = (27, 120, 66)
GREEN_DK = (18, 90, 48)
BLUE = (24, 84, 160)
PURPLE = (98, 58, 150)
ORANGE = (214, 110, 30)
TEAL = (14, 120, 116)
SKY = (159, 197, 224)
SKY_DK = (110, 150, 190)
SAND = (217, 201, 164)
SAND_DK = (190, 168, 124)
SEA = (214, 230, 238)

FD = "/usr/share/fonts/truetype/dejavu"


def f_serif(size, bold=False):
    return ImageFont.truetype(
        f"{FD}/DejaVuSerif{'-Bold' if bold else ''}.ttf", size)


def f_sans(size, bold=False):
    return ImageFont.truetype(
        f"{FD}/DejaVuSans{'-Bold' if bold else ''}.ttf", size)


def wrap(d, text, font, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if d.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, font, fill, leading=None):
    if leading is None:
        leading = font.size + 3
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def scene_img(fn, w_, h_):
    """Draw a scene in canonical 326x128 space, then scale to the cell."""
    tmp = Image.new("RGB", (326, 128), PAPER)
    td = ImageDraw.Draw(tmp)
    fn(td, (0, 0, 326, 128))
    return tmp.resize((w_, h_), Image.LANCZOS)


PAGE = None  # the page image, set in build(); cells paste scenes onto it


def chip(d, x, y, label, fill, fg=(255, 255, 255), size=9):
    """Small rounded label; returns width used."""
    ft = f_sans(size, True)
    tw = d.textlength(label, font=ft)
    w_ = int(tw) + 12
    h_ = size + 8
    d.rounded_rectangle([x, y, x + w_, y + h_], radius=3, fill=fill)
    d.text((x + 6, y + 4), label, font=ft, fill=fg)
    return w_


def badge(d, x_right, y, kind):
    """HOW SURE badge, right-aligned at x_right."""
    colors = {"OFFICIAL": BLUE, "CONFIRMED": GREEN, "REPORTED": (176, 130, 20),
              "CLAIM": (150, 60, 60), "TODAY": PURPLE, "DATA": (60, 90, 140)}
    fill = colors.get(kind, GREY)
    ft = f_sans(9, True)
    tw = d.textlength(kind, font=ft)
    w_ = int(tw) + 12
    d.rounded_rectangle([x_right - w_, y, x_right, y + 17], radius=3, fill=fill)
    d.text((x_right - w_ + 6, y + 4), kind, font=ft, fill=(255, 255, 255))


def num_disc(d, cx, cy, n, r=11):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255), width=2)
    ft = f_sans(12, True)
    t = str(n)
    d.text((cx - d.textlength(t, font=ft) / 2, cy - 8), t, font=ft, fill=(255, 255, 255))


def tag_bar(d, x, y, w_, label, fill=RED):
    """Red tag strip across the bottom of a scene."""
    ft = f_sans(10, True)
    d.rectangle([x, y, x + w_, y + 20], fill=fill)
    d.text((x + 8, y + 4), label, font=ft, fill=(255, 255, 255))


def sky_band(d, box, top, mid, bot):
    x0, y0, x1, y1 = box
    third = (y1 - y0) // 3
    d.rectangle([x0, y0, x1, y0 + third], fill=top)
    d.rectangle([x0, y0 + third, x1, y0 + 2 * third], fill=mid)
    d.rectangle([x0, y0 + 2 * third, x1, y1], fill=bot)


def sun(d, cx, cy, r, fill=(255, 214, 90)):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=(230, 170, 40), width=2)

# ---------------------------------------------------------------- scenes
# Each scene draws inside box (x0, y0, x1, y1). All vector shapes.

def scene_firing_squad(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (38, 48, 84), (58, 66, 104), (84, 88, 120))
    for sx, sy in [(x0 + 30, y0 + 18), (x0 + 120, y0 + 10), (x0 + 210, y0 + 22),
                   (x0 + 280, y0 + 12), (x0 + 170, y0 + 26)]:
        d.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(255, 255, 255))
    # brick wall
    d.rectangle([x0, y0 + 78, x1, y1], fill=(122, 74, 58))
    for ry in range(y0 + 84, y1, 12):
        d.line([x0, ry, x1, ry], fill=(96, 56, 44), width=1)
    for cx in range(x0 + 8, x1, 26):
        d.line([cx, y0 + 78, cx, y1], fill=(96, 56, 44), width=1)
    # flag pole + US flag (simple stripes + blue canton)
    d.rectangle([x0 + 22, y0 + 12, x0 + 25, y0 + 78], fill=(60, 58, 52))
    for i in range(7):
        d.rectangle([x0 + 25, y0 + 12 + i * 4, x0 + 62, y0 + 15 + i * 4],
                    fill=(178, 34, 34) if i % 2 == 0 else (240, 240, 235))
    d.rectangle([x0 + 25, y0 + 12, x0 + 40, y0 + 24], fill=(30, 50, 110))
    # firing squad: five figures in a line, rifles raised
    for i in range(5):
        fx = x0 + 150 + i * 30
        d.ellipse([fx - 8, y0 + 86, fx + 8, y0 + 102], fill=(38, 40, 44))  # head
        d.polygon([(fx - 11, y0 + 102), (fx + 11, y0 + 102), (fx + 9, y1 - 6),
                   (fx - 9, y1 - 6)], fill=(52, 62, 44))  # body
        d.line([fx + 6, y0 + 106, fx + 28, y0 + 94], fill=(30, 30, 30), width=3)
    # empty chair, centre-left, small
    d.rectangle([x0 + 84, y0 + 106, x0 + 118, y0 + 113], fill=(150, 120, 80))
    d.rectangle([x0 + 86, y0 + 113, x0 + 91, y1 - 4], fill=(150, 120, 80))
    d.rectangle([x0 + 111, y0 + 113, x0 + 116, y1 - 4], fill=(150, 120, 80))


def scene_coalition(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (16, 24, 54), (48, 52, 96), (120, 84, 60))
    sun(d, x1 - 40, y0 + 26, 15)
    # city skyline, Riyadh
    for bx, bw, bh in [(x0 + 8, 26, 46), (x0 + 40, 20, 60), (x0 + 66, 30, 38),
                       (x0 + 102, 18, 66), (x0 + 126, 26, 50), (x0 + 158, 22, 58),
                       (x0 + 186, 30, 42), (x0 + 222, 24, 52), (x0 + 252, 28, 44),
                       (x0 + 284, 22, 56)]:
        d.rectangle([bx, y1 - 34 - bh, bx + bw, y1 - 34], fill=(24, 28, 48))
        for wy in range(y1 - 30 - bh, y1 - 38, 10):
            for wx in range(bx + 4, bx + bw - 3, 8):
                d.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 210, 110))
    # KAFD-style twisted tower
    d.polygon([(x0 + 236, y1 - 34), (x0 + 244, y1 - 100), (x0 + 252, y1 - 100),
               (x0 + 260, y1 - 34)], fill=(30, 36, 60))
    # ground
    d.rectangle([x0, y1 - 34, x1, y1], fill=(70, 58, 44))
    # two jets crossing the sky
    for jx, jy, s in [(x0 + 90, y0 + 34, 1), (x0 + 190, y0 + 58, -1)]:
        d.polygon([(jx - 26 * s, jy), (jx + 10 * s, jy - 6), (jx + 26 * s, jy),
                   (jx + 10 * s, jy + 6)], fill=(200, 205, 210))
        d.polygon([(jx - 8 * s, jy - 4), (jx + 2 * s, jy - 12), (jx + 8 * s, jy - 4)],
                  fill=(170, 175, 182))
    # missile trails
    d.line([x0 + 60, y0 + 96, x0 + 110, y0 + 44], fill=(255, 180, 80), width=3)
    d.line([x1 - 70, y0 + 100, x1 - 110, y0 + 52], fill=(255, 180, 80), width=3)
    # intercept burst
    for r, c in [(10, (255, 220, 120)), (6, (255, 150, 60)), (3, (255, 255, 255))]:
        d.ellipse([x0 + 100 - r, y0 + 34 - r, x0 + 100 + r, y0 + 34 + r], fill=c)


def scene_gambia(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (140, 200, 170), (180, 220, 190), (232, 226, 190))
    sun(d, x0 + 42, y0 + 24, 16)
    # ground
    d.rectangle([x0, y1 - 30, x1, y1], fill=(196, 164, 118))
    # queue of voters (heads + shoulders, varied colours)
    cols = [(34, 120, 70), (178, 40, 40), (30, 80, 160), (220, 170, 30),
            (120, 60, 140), (220, 110, 40)]
    for i, c in enumerate(cols):
        vx = x0 + 24 + i * 26
        d.ellipse([vx - 9, y0 + 52, vx + 9, y0 + 70], fill=(52, 38, 28))
        d.polygon([(vx - 13, y0 + 70), (vx + 13, y0 + 70), (vx + 10, y1 - 30),
                   (vx - 10, y1 - 30)], fill=c)
    # ballot box with marble slot
    d.rectangle([x1 - 92, y0 + 56, x1 - 22, y1 - 30], fill=(24, 110, 66))
    d.rectangle([x1 - 92, y0 + 56, x1 - 22, y0 + 66], fill=(18, 88, 52))
    d.rectangle([x1 - 66, y0 + 60, x1 - 48, y0 + 63], fill=(10, 10, 10))
    d.text((x1 - 82, y0 + 78), "VOTE", font=f_sans(13, True), fill=(255, 255, 255))
    # marble dropping in
    d.ellipse([x1 - 60, y0 + 34, x1 - 48, y0 + 46], fill=(255, 255, 255),
              outline=(120, 120, 120), width=1)
    d.ellipse([x1 - 58, y0 + 36, x1 - 54, y0 + 40], fill=(200, 220, 255))
    # hand holding a marble
    d.ellipse([x1 - 118, y0 + 30, x1 - 96, y0 + 48], fill=(120, 84, 58))
    d.ellipse([x1 - 112, y0 + 26, x1 - 100, y0 + 38], fill=(255, 255, 255),
              outline=(120, 120, 120), width=1)


def scene_zaporizhzhia(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (96, 128, 168), (150, 176, 205), (205, 216, 228))
    # snow ground
    d.rectangle([x0, y1 - 34, x1, y1], fill=(238, 242, 246))
    for sx in range(x0 + 6, x1, 34):
        d.ellipse([sx, y1 - 30, sx + 5, y1 - 25], fill=(255, 255, 255))
    # Christmas tree, centre
    cx = x0 + (x1 - x0) // 2 + 20
    d.polygon([(cx - 52, y0 + 96), (cx, y0 + 34), (cx + 52, y0 + 96)], fill=(26, 96, 54))
    d.polygon([(cx - 40, y0 + 76), (cx, y0 + 26), (cx + 40, y0 + 76)], fill=(34, 116, 66))
    d.polygon([(cx - 28, y0 + 58), (cx, y0 + 18), (cx + 28, y0 + 58)], fill=(44, 136, 78))
    d.polygon([(cx - 3, y0 + 12), (cx + 3, y0 + 12), (cx, y0 + 4)], fill=(255, 210, 80))
    for lx, ly in [(cx - 26, y0 + 66), (cx + 18, y0 + 72), (cx - 8, y0 + 46),
                   (cx + 26, y0 + 50), (cx - 34, y0 + 86), (cx + 34, y0 + 88)]:
        d.ellipse([lx - 3, ly - 3, lx + 3, ly + 3], fill=(255, 210, 80))
    d.rectangle([cx - 7, y0 + 92, cx + 7, y1 - 28], fill=(110, 78, 46))
    # drone strike burst, right of tree
    bx, by = x1 - 52, y0 + 66
    for r, c in [(16, (255, 170, 60)), (10, (255, 110, 30)), (5, (255, 240, 160))]:
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=c)
    d.line([bx - 22, by + 10, bx - 34, by + 26], fill=(120, 120, 120), width=3)
    d.line([bx + 18, by + 12, bx + 30, by + 28], fill=(120, 120, 120), width=3)
    # fleeing figures, left
    for i, fx in enumerate([x0 + 26, x0 + 52, x0 + 78]):
        d.ellipse([fx - 5, y0 + 84, fx + 5, y0 + 94], fill=(40, 40, 44))
        d.polygon([(fx - 6, y0 + 94), (fx + 6, y0 + 94), (fx + 4, y1 - 30),
                   (fx - 4, y1 - 30)], fill=[(30, 80, 160), (178, 40, 40), (34, 120, 70)][i])
    # blue-yellow flag
    d.rectangle([x0 + 12, y0 + 12, x0 + 15, y0 + 44], fill=(60, 58, 52))
    d.rectangle([x0 + 15, y0 + 12, x0 + 44, y0 + 22], fill=(40, 110, 200))
    d.rectangle([x0 + 15, y0 + 22, x0 + 44, y0 + 32], fill=(255, 214, 60))


def scene_bitcoin(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(16, 20, 40))
    # grid
    for gx in range(x0 + 12, x1, 24):
        d.line([gx, y0 + 8, gx, y1 - 8], fill=(34, 42, 70), width=1)
    for gy in range(y0 + 12, y1, 24):
        d.line([x0 + 8, gy, x1 - 8, gy], fill=(34, 42, 70), width=1)
    # giant coin, right
    cx, cy, r = x1 - 62, y0 + 62, 44
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 147, 26),
              outline=(200, 110, 10), width=3)
    d.text((cx - 16, cy - 26), "B", font=f_sans(44, True), fill=(255, 255, 255))
    # red falling chart
    pts = [(x0 + 12, y0 + 30), (x0 + 52, y0 + 44), (x0 + 92, y0 + 38),
           (x0 + 128, y0 + 66), (x0 + 168, y0 + 84), (x0 + 208, y0 + 104)]
    d.line(pts, fill=(235, 60, 60), width=4)
    for px, py in pts:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 255, 255))
    # arrow head
    d.polygon([(x0 + 208, y0 + 104), (x0 + 196, y0 + 96), (x0 + 200, y0 + 112)],
              fill=(235, 60, 60))
    d.text((x0 + 12, y1 - 26), "-17% in 24h", font=f_sans(12, True), fill=(255, 120, 120))


def scene_reko(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (240, 200, 130), (232, 176, 110), (210, 150, 95))
    sun(d, x0 + 36, y0 + 22, 14)
    # mountains
    d.polygon([(x0, y1 - 40), (x0 + 60, y0 + 30), (x0 + 120, y1 - 40)], fill=(150, 110, 78))
    d.polygon([(x0 + 80, y1 - 40), (x0 + 170, y0 + 18), (x0 + 250, y1 - 40)],
              fill=(120, 86, 60))
    d.polygon([(x0 + 150, y0 + 18), (x0 + 170, y0 + 18), (x0 + 160, y0 + 34)],
              fill=(240, 240, 235))
    # camp: tents + huts
    d.rectangle([x0, y1 - 40, x1, y1], fill=(178, 142, 96))
    for tx in [x0 + 14, x0 + 66, x0 + 118]:
        d.polygon([(tx, y1 - 40), (tx + 22, y1 - 62), (tx + 44, y1 - 40)],
                  fill=(232, 224, 200))
        d.rectangle([tx + 18, y1 - 46, tx + 26, y1 - 40], fill=(90, 60, 40))
    d.rectangle([x0 + 176, y1 - 62, x1 - 14, y1 - 40], fill=(96, 78, 58))
    d.rectangle([x0 + 186, y1 - 54, x0 + 200, y1 - 44], fill=(255, 220, 120))
    d.rectangle([x0 + 214, y1 - 54, x0 + 228, y1 - 44], fill=(255, 220, 120))
    # helicopter
    hx, hy = x1 - 66, y0 + 26
    d.ellipse([hx - 16, hy - 6, hx + 16, hy + 8], fill=(40, 60, 50))
    d.polygon([(hx + 14, hy), (hx + 34, hy - 4), (hx + 34, hy + 2), (hx + 14, hy + 4)],
              fill=(40, 60, 50))
    d.line([hx - 30, hy - 8, hx + 30, hy - 8], fill=(30, 30, 30), width=3)
    d.line([hx - 6, hy + 8, hx - 10, hy + 18], fill=(30, 30, 30), width=2)
    d.line([hx + 6, hy + 8, hx + 10, hy + 18], fill=(30, 30, 30), width=2)


def scene_f1(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (12, 16, 44), (30, 34, 80), (90, 60, 90))
    # floodlight towers
    for fx in [x0 + 26, x1 - 26]:
        d.rectangle([fx - 2, y0 + 14, fx + 2, y0 + 58], fill=(60, 60, 66))
        d.ellipse([fx - 10, y0 + 6, fx + 10, y0 + 20], fill=(255, 244, 190))
        d.line([fx - 8, y0 + 12, fx - 22, y0 + 30], fill=(255, 244, 190), width=1)
        d.line([fx + 8, y0 + 12, fx + 22, y0 + 30], fill=(255, 244, 190), width=1)
    # grandstand
    d.rectangle([x0 + 8, y0 + 58, x1 - 8, y0 + 84], fill=(40, 44, 70))
    for gx in range(x0 + 14, x1 - 10, 12):
        d.ellipse([gx, y0 + 64, gx + 6, y0 + 70], fill=(220, 220, 220))
        d.ellipse([gx, y0 + 74, gx + 6, y0 + 80], fill=(180, 180, 190))
    # track
    d.rectangle([x0, y0 + 84, x1, y1], fill=(96, 96, 104))
    d.line([x0, y0 + 104, x1, y0 + 104], fill=(255, 255, 255), width=2)
    for dx in range(x0 + 10, x1, 36):
        d.rectangle([dx, y0 + 102, dx + 18, y0 + 106], fill=(255, 255, 255))
    # race car, low and long
    cx, cy = x0 + (x1 - x0) // 2, y0 + 116
    d.polygon([(cx - 78, cy + 8), (cx - 70, cy - 6), (cx - 30, cy - 12),
               (cx + 10, cy - 12), (cx + 52, cy - 4), (cx + 78, cy + 2),
               (cx + 78, cy + 8)], fill=(235, 40, 45))
    d.polygon([(cx - 30, cy - 12), (cx - 12, cy - 22), (cx + 8, cy - 22),
               (cx + 14, cy - 12)], fill=(60, 60, 80))
    d.polygon([(cx + 62, cy - 6), (cx + 84, cy - 14), (cx + 84, cy - 4)],
              fill=(30, 30, 40))
    for wx in [cx - 52, cx + 42]:
        d.ellipse([wx - 12, cy - 2, wx + 12, cy + 12], fill=(16, 16, 18),
                  outline=(120, 120, 120), width=2)
        d.ellipse([wx - 5, cy + 1, wx + 5, cy + 9], fill=(200, 200, 205))
    # speed lines
    for sy in [cy - 16, cy + 14]:
        d.line([x0 + 8, sy, cx - 88, sy], fill=(255, 255, 255), width=2)
    # checkered flag
    d.rectangle([x1 - 34, y0 + 88, x1 - 30, y0 + 116], fill=(60, 58, 52))
    for fy in range(4):
        for fx in range(3):
            if (fx + fy) % 2 == 0:
                d.rectangle([x1 - 30 + fx * 6, y0 + 88 + fy * 6,
                             x1 - 24 + fx * 6, y0 + 94 + fy * 6], fill=(20, 20, 20))
            else:
                d.rectangle([x1 - 30 + fx * 6, y0 + 88 + fy * 6,
                             x1 - 24 + fx * 6, y0 + 94 + fy * 6], fill=(255, 255, 255))


def scene_cricket(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (120, 180, 220), (170, 205, 235), (210, 225, 235))
    sun(d, x1 - 34, y0 + 22, 13)
    # crowd
    d.rectangle([x0, y0 + 44, x1, y0 + 70], fill=(60, 70, 90))
    for gx in range(x0 + 8, x1 - 6, 11):
        d.ellipse([gx, y0 + 48, gx + 7, y0 + 55], fill=(230, 200, 170))
        d.rectangle([gx - 1, y0 + 55, gx + 8, y0 + 70],
                    fill=[(200, 40, 40), (40, 90, 200), (240, 220, 120),
                          (40, 140, 80)][(gx // 11) % 4])
    # outfield + pitch
    d.rectangle([x0, y0 + 70, x1, y1], fill=(70, 150, 80))
    d.rectangle([x0 + 60, y0 + 70, x1 - 60, y1], fill=(214, 186, 132))
    # stumps
    for sx in [x0 + 96, x0 + 102, x0 + 108]:
        d.rectangle([sx, y1 - 52, sx + 3, y1 - 34], fill=(240, 210, 120))
    d.rectangle([x0 + 95, y1 - 55, x0 + 112, y1 - 52], fill=(240, 210, 120))
    # batter mid-swing
    bx, by = x0 + 132, y1 - 56
    d.ellipse([bx - 6, by - 26, bx + 6, by - 14], fill=(60, 44, 32))
    d.polygon([(bx - 8, by - 14), (bx + 8, by - 14), (bx + 6, by + 6),
               (bx - 6, by + 6)], fill=(20, 90, 160))
    d.line([bx + 4, by - 12, bx + 34, by - 34], fill=(150, 110, 60), width=5)
    # ball in the air
    d.ellipse([x1 - 52, y0 + 82, x1 - 42, y0 + 92], fill=(200, 30, 30),
              outline=(255, 255, 255), width=1)
    d.arc([x1 - 52, y0 + 82, x1 - 42, y0 + 92], 20, 160, fill=(255, 255, 255), width=1)


def scene_football(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (30, 60, 110), (60, 100, 160), (140, 170, 200))
    # stands
    d.rectangle([x0, y0 + 34, x1, y0 + 56], fill=(70, 78, 100))
    for gx in range(x0 + 6, x1 - 4, 10):
        d.ellipse([gx, y0 + 38, gx + 6, y0 + 44], fill=(235, 210, 180))
    # pitch
    d.rectangle([x0, y0 + 56, x1, y1], fill=(46, 130, 62))
    d.line([x0, y0 + 56, x1, y0 + 56], fill=(255, 255, 255), width=2)
    d.ellipse([x0 + 70, y0 + 66, x1 - 70, y1 + 8], outline=(255, 255, 255), width=2)
    # goal, right
    d.rectangle([x1 - 58, y0 + 62, x1 - 12, y1 - 20], outline=(255, 255, 255), width=3)
    for gx in range(x1 - 56, x1 - 12, 8):
        d.line([gx, y0 + 64, gx, y1 - 22], fill=(255, 255, 255), width=1)
    for gy in range(y0 + 66, y1 - 20, 8):
        d.line([x1 - 56, gy, x1 - 14, gy], fill=(255, 255, 255), width=1)
    # striker in blue + ball
    sx, sy = x0 + 78, y1 - 34
    d.ellipse([sx - 6, sy - 30, sx + 6, sy - 18], fill=(52, 38, 28))
    d.polygon([(sx - 8, sy - 18), (sx + 8, sy - 18), (sx + 6, sy + 2),
               (sx - 6, sy + 2)], fill=(20, 60, 180))
    d.line([sx - 4, sy + 2, sx - 12, sy + 14], fill=(20, 20, 20), width=3)
    d.line([sx + 4, sy + 2, sx + 12, sy + 12], fill=(20, 20, 20), width=3)
    d.ellipse([sx + 30, sy + 4, sx + 42, sy + 16], fill=(255, 255, 255),
              outline=(30, 30, 30), width=1)
    d.polygon([(sx + 30, sy + 10), (sx + 34, sy + 6), (sx + 38, sy + 10),
               (sx + 36, sy + 14), (sx + 32, sy + 14)], fill=(30, 30, 30))


def scene_lebanon(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (70, 60, 90), (110, 90, 100), (180, 140, 110))
    # government building (Grand Serail silhouette)
    d.rectangle([x0 + 30, y0 + 52, x1 - 30, y1 - 26], fill=(196, 176, 140))
    d.rectangle([x0 + 40, y0 + 40, x1 - 40, y0 + 52], fill=(170, 148, 112))
    for wx in range(x0 + 44, x1 - 44, 22):
        d.rectangle([wx, y0 + 62, wx + 10, y0 + 76], fill=(60, 52, 40))
        d.rectangle([wx, y0 + 84, wx + 10, y0 + 98], fill=(60, 52, 40))
    d.polygon([(x0 + 84, y0 + 40), (x0 + 102, y0 + 22), (x0 + 120, y0 + 40)],
              fill=(150, 128, 92))
    # smoke + fireworks sparks
    for sx, sy, r in [(x0 + 40, y0 + 26, 12), (x0 + 66, y0 + 18, 9),
                      (x1 - 44, y0 + 30, 11), (x1 - 70, y0 + 20, 8)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(200, 200, 200))
    for ax, ay in [(x0 + 120, y0 + 16), (x1 - 90, y0 + 12), (x0 + 160, y0 + 24)]:
        for dx, dy in [(-8, -6), (8, -6), (0, -10), (-10, 2), (10, 2)]:
            d.line([ax, ay, ax + dx, ay + dy], fill=(255, 200, 60), width=2)
    # crowd with yellow flags
    for i in range(7):
        fx = x0 + 16 + i * 26
        d.ellipse([fx - 6, y1 - 48, fx + 6, y1 - 36], fill=(52, 38, 28))
        d.polygon([(fx - 8, y1 - 36), (fx + 8, y1 - 36), (fx + 6, y1 - 26),
                   (fx - 6, y1 - 26)], fill=[(40, 40, 44), (90, 60, 30),
                                              (30, 80, 160)][i % 3])
        if i % 2 == 0:
            d.rectangle([fx + 4, y1 - 66, fx + 6, y1 - 40], fill=(60, 58, 52))
            d.rectangle([fx + 6, y1 - 66, fx + 24, y1 - 54], fill=(255, 220, 40))


def scene_doha(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (14, 34, 78), (30, 60, 120), (90, 110, 160))
    # stage
    d.rectangle([x0, y0 + 66, x1, y1], fill=(24, 32, 62))
    d.rectangle([x0 + 10, y0 + 60, x1 - 10, y0 + 66], fill=(217, 164, 65))
    # big screen
    d.rectangle([x0 + 56, y0 + 18, x1 - 56, y0 + 60], fill=(10, 20, 46),
                outline=(217, 164, 65), width=2)
    d.text((x0 + 72, y0 + 30), "DOHA FORUM", font=f_sans(15, True), fill=(255, 255, 255))
    d.text((x0 + 72, y0 + 46), "24TH · GLOBAL TRUST", font=f_sans(8, True), fill=GOLD)
    # flags row
    for i, c in enumerate([(178, 34, 34), (30, 80, 160), (34, 120, 70),
                           (220, 170, 30), (120, 60, 140), (240, 240, 235)]):
        fx = x0 + 22 + i * 14
        d.rectangle([fx, y0 + 74, fx + 2, y0 + 96], fill=(200, 200, 200))
        d.rectangle([fx + 2, y0 + 74, fx + 12, y0 + 84], fill=c)
    # two figures at podium + award
    for px, c in [(x0 + 84, (240, 240, 235)), (x0 + 124, (30, 40, 60))]:
        d.ellipse([px - 7, y0 + 84, px + 7, y0 + 98], fill=(52, 38, 28))
        d.polygon([(px - 10, y0 + 98), (px + 10, y0 + 98), (px + 8, y1 - 8),
                   (px - 8, y1 - 8)], fill=c)
    # trophy between them
    d.polygon([(x0 + 100, y0 + 96), (x0 + 108, y0 + 96), (x0 + 104, y0 + 110)],
              fill=GOLD)
    d.ellipse([x0 + 98, y0 + 90, x0 + 110, y0 + 100], fill=GOLD)
    # audience dots
    for gx in range(x0 + 8, x1 - 6, 13):
        d.ellipse([gx, y1 - 14, gx + 7, y1 - 7], fill=(180, 180, 190))


def scene_spicejet(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (150, 190, 225), (190, 210, 235), (225, 225, 220))
    # tarmac
    d.rectangle([x0, y0 + 78, x1, y1], fill=(120, 122, 126))
    d.line([x0, y0 + 96, x1, y0 + 96], fill=(255, 220, 60), width=2)
    for dx in range(x0 + 10, x1, 40):
        d.rectangle([dx, y0 + 94, dx + 20, y0 + 98], fill=(255, 255, 255))
    # parked plane, side view
    px, py = x0 + 30, y0 + 52
    d.ellipse([px, py - 8, px + 130, py + 14], fill=(240, 240, 245))
    d.polygon([(px + 118, py - 4), (px + 158, py + 4), (px + 118, py + 12)],
              fill=(240, 240, 245))
    d.polygon([(px + 20, py - 8), (px + 34, py - 26), (px + 44, py - 26),
               (px + 52, py - 8)], fill=(200, 30, 40))
    for wx in range(px + 14, px + 108, 14):
        d.rectangle([wx, py - 2, wx + 7, py + 4], fill=(40, 80, 140))
    d.rectangle([px + 96, py - 4, px + 104, py + 2], fill=(200, 30, 40))
    # no-entry sign on a stand
    sx = x1 - 44
    d.rectangle([sx + 10, y0 + 66, sx + 14, y1 - 6], fill=(60, 60, 60))
    d.ellipse([sx - 6, y0 + 40, sx + 30, y0 + 76], fill=(255, 255, 255),
              outline=(200, 30, 30), width=4)
    d.rectangle([sx + 1, y0 + 54, sx + 23, y0 + 62], fill=(200, 30, 30))
    # small crew figure
    d.ellipse([x0 + 18, y0 + 100, x0 + 28, y0 + 110], fill=(52, 38, 28))
    d.polygon([(x0 + 14, y0 + 110), (x0 + 32, y0 + 110), (x0 + 30, y1 - 6),
               (x0 + 16, y1 - 6)], fill=(220, 140, 30))


def scene_gaza(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (90, 100, 120), (120, 128, 140), (160, 165, 170))
    # rain streaks
    for rx in range(x0 + 8, x1, 22):
        d.line([rx, y0 + 8, rx - 6, y0 + 30], fill=(200, 210, 220), width=2)
    # flood water
    d.rectangle([x0, y1 - 44, x1, y1], fill=(70, 110, 140))
    for wx in range(x0 + 10, x1, 36):
        d.arc([wx, y1 - 34, wx + 22, y1 - 22], 0, 180, fill=(200, 225, 240), width=2)
    # tents, half-submerged
    for tx in [x0 + 12, x0 + 76, x0 + 140]:
        d.polygon([(tx, y1 - 44), (tx + 26, y1 - 76), (tx + 52, y1 - 44)],
                  fill=(232, 224, 200))
        d.rectangle([tx + 21, y1 - 50, tx + 31, y1 - 44], fill=(90, 60, 40))
        d.line([tx + 4, y1 - 52, tx + 48, y1 - 52], fill=(180, 170, 150), width=1)
    # a figure wading, holding a bundle overhead
    fx = x1 - 34
    d.ellipse([fx - 6, y1 - 78, fx + 6, y1 - 66], fill=(52, 38, 28))
    d.polygon([(fx - 8, y1 - 66), (fx + 8, y1 - 66), (fx + 6, y1 - 44),
               (fx - 6, y1 - 44)], fill=(120, 60, 40))
    d.rectangle([fx - 12, y1 - 88, fx + 12, y1 - 80], fill=(200, 170, 90))
    d.line([fx - 8, y1 - 80, fx - 6, y1 - 68], fill=(120, 60, 40), width=3)
    d.line([fx + 8, y1 - 80, fx + 6, y1 - 68], fill=(120, 60, 40), width=3)

# ---------------------------------------------------------------- cells

def hero_cell(d, x, y, w_, h_, n, scene, kicker, headline, body, why,
              source, kind, tag):
    d.rectangle([x, y, x + w_, y + h_], outline=LINE, width=1, fill=(255, 255, 255))
    PAGE.paste(scene_img(scene, w_ - 2, 127), (x + 1, y + 1))
    tag_bar(d, x + 1, y + 108, w_ - 2, tag)
    num_disc(d, x + 18, y + 18, n)
    d.text((x + 10, y + 134), kicker, font=f_sans(10, True), fill=RED)
    hl = wrap(d, headline, f_serif(19, True), w_ - 20)
    text_block(d, x + 10, y + 148, hl[:2], f_serif(19, True), INK, 21)
    bl = wrap(d, body, f_sans(10, False), w_ - 20)
    text_block(d, x + 10, y + 193, bl[:3], f_sans(10, False), (40, 40, 42), 12)
    # WHY IT MATTERS box
    why_lines = wrap(d, "WHY IT MATTERS — " + why, f_sans(9, False), w_ - 30)
    wy = y + 234
    d.rectangle([x + 10, wy, x + w_ - 10, wy + 30], fill=(253, 240, 232),
                outline=(230, 180, 140), width=1)
    d.text((x + 15, wy + 4), why_lines[0], font=f_sans(9, False), fill=(90, 40, 20))
    if len(why_lines) > 1:
        d.text((x + 15, wy + 16), why_lines[1], font=f_sans(9, False), fill=(90, 40, 20))
    d.text((x + 10, y + h_ - 16), source, font=f_sans(8, False), fill=GREY)
    badge(d, x + w_ - 10, y + h_ - 18, kind)


def pic_cell(d, x, y, w_, h_, n, scene, kicker, headline, body, source, kind, tag):
    d.rectangle([x, y, x + w_, y + h_], outline=LINE, width=1, fill=(255, 255, 255))
    PAGE.paste(scene_img(scene, w_ - 2, 75), (x + 1, y + 1))
    tag_bar(d, x + 1, y + 56, w_ - 2, tag)
    num_disc(d, x + 16, y + 15, n, r=10)
    d.text((x + 8, y + 81), kicker, font=f_sans(9, True), fill=RED)
    hl = wrap(d, headline, f_serif(13, True), w_ - 16)
    text_block(d, x + 8, y + 95, hl[:2], f_serif(13, True), INK, 15)
    bl = wrap(d, body, f_sans(9, False), w_ - 16)
    text_block(d, x + 8, y + 127, bl[:2], f_sans(9, False), (40, 40, 42), 11)
    d.text((x + 8, y + h_ - 14), source, font=f_sans(8, False), fill=GREY)
    badge(d, x + w_ - 8, y + h_ - 16, kind)


# ---------------------------------------------------------------- map

CONTINENTS = [
    # North America
    [(8, 34), (30, 24), (56, 26), (64, 40), (50, 54), (32, 60), (16, 50)],
    # South America
    [(40, 76), (54, 70), (60, 86), (50, 106), (40, 94)],
    # Europe
    [(96, 26), (114, 22), (122, 34), (106, 42), (96, 36)],
    # Africa
    [(94, 60), (112, 56), (122, 70), (114, 90), (100, 88), (92, 70)],
    # Asia
    [(122, 28), (164, 22), (196, 32), (192, 52), (162, 60), (142, 56), (126, 44)],
    # Australia
    [(172, 92), (194, 90), (198, 102), (178, 106)],
]

PINS = {  # story no -> (x, y) on the 208x124 map
    1: (44, 50), 2: (122, 60), 3: (90, 68), 4: (118, 36), 5: (76, 92),
    6: (142, 56), 7: (130, 62), 8: (186, 100), 9: (100, 30), 10: (120, 54),
    11: (127, 58), 12: (146, 58), 13: (117, 52),
}


def draw_map(d, x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=SEA, outline=LINE, width=1)
    d.text((x + 8, y + 5), "WHERE IT HAPPENED", font=f_sans(10, True), fill=RED)
    d.text((x + w_ - 62, y + 5), "PINS 1–13", font=f_sans(8, True), fill=GREY)
    mx, my = x + 4, y + 12
    for poly in CONTINENTS:
        pts = [(mx + px * 0.95, my + py * 0.85) for px, py in poly]
        d.polygon(pts, fill=SAND, outline=SAND_DK)
    for n, (px, py) in PINS.items():
        cx, cy = mx + px * 0.95, my + py * 0.85
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=RED,
                  outline=(255, 255, 255), width=1)
        ft = f_sans(7, True)
        t = str(n)
        d.text((cx - d.textlength(t, font=ft) / 2, cy - 5), t, font=ft,
               fill=(255, 255, 255))
    d.text((x + 8, y + h_ - 13),
           "All 6 inhabited continents — pins match stories 1–13",
           font=f_sans(7, False), fill=GREY)


# ---------------------------------------------------------------- page

def build():
    global PAGE
    img = Image.new("RGB", (W, H), PAPER)
    PAGE = img
    d = ImageDraw.Draw(img)

    # --- masthead
    d.rectangle([0, 0, W, 92], fill=NAVY)
    d.text((24, 10), "T H E   W O R L D   I N   O N E   D A Y",
           font=f_sans(13, True), fill=GOLD)
    d.text((W - 24 - d.textlength("31 STORIES · 10 REGIONS · 13 DRAWN SCENES",
                                  font=f_sans(10, True)), 12),
           "31 STORIES · 10 REGIONS · 13 DRAWN SCENES",
           font=f_sans(10, True), fill=(200, 205, 220))
    d.text((24, 30), "Sunday 6 December 2026", font=f_serif(46, True),
           fill=(255, 255, 255))
    d.text((W - 24 - d.textlength("ALL DATED 6 DEC 2026 · TIMES UTC",
                                  font=f_sans(10, True)), 58),
           "ALL DATED 6 DEC 2026 · TIMES UTC",
           font=f_sans(10, True), fill=(200, 205, 220))
    d.rectangle([0, 92, W, 93], fill=GOLD)

    # --- red subhead
    d.rectangle([0, 93, W, 113], fill=RED)
    sub = ("HASAN EXECUTED BY FIRING SQUAD  ·  COALITION HITS BACK AT HOUTHIS  ·  "
           "GAMBIA COUNTS — ALL DATED 6 DEC")
    d.text(((W - d.textlength(sub, font=f_sans(13, True))) / 2, 99), sub,
           font=f_sans(13, True), fill=(255, 255, 255))

    # --- timeline strip
    d.rectangle([0, 113, W, 133], fill=CREAM2)
    d.text((24, 119), "THE DAY IN UTC", font=f_sans(10, True), fill=RED)
    tl = ("SAT 12:30  Chelsea–Liverpool 3–0   ·   SAT 17:00  Gambia polls close   ·   "
          "SAT 19:17  Hasan pronounced dead   ·   SUN 13:00  Abu Dhabi GP   ·   "
          "TONIGHT  Gambia results due")
    d.text((150, 119), tl, font=f_sans(10, False), fill=INK)

    # --- numbers strip
    nums = [
        ("65 yrs", "since last US military execution"),
        ("1.15M", "Gambia voters, 7 on ballot"),
        ("$43,600", "Bitcoin holds after $41,700 low"),
        ("1,200+", "rescued at Reko Diq mine"),
        ("5", "wounded at Zaporizhzhia tree"),
        ("1 wicket", "WBBL final margin, 1 ball left"),
    ]
    d.text((24, 140), "SUNDAY\nIN NUMBERS", font=f_sans(9, True), fill=RED)
    cw = (W - 130) // 6
    for i, (big, small) in enumerate(nums):
        cx = 130 + i * cw
        if i:
            d.line([cx - 4, 138, cx - 4, 180], fill=LINE, width=1)
        d.text((cx + 6, 142), big, font=f_serif(20, True), fill=NAVY)
        d.text((cx + 6, 166), small, font=f_sans(8, False), fill=GREY)
    d.line([0, 184, W, 184], fill=LINE, width=1)

    # --- heroes
    hx, hy, hw, hh = 15, 192, 326, 290
    hero_cell(d, hx, hy, hw, hh, 1, scene_firing_squad,
              "UNITED STATES · JUSTICE",
              "Hasan executed by firing squad",
              "Ex-Army Maj. Nidal Hasan, 56, was shot by a 14-soldier squad at "
              "Fort Hood on Saturday; pronounced dead 1:17 p.m. CST.",
              "Ends a 17-year legal fight after the 2009 shooting that killed 13.",
              "US Army · CNN · AP", "OFFICIAL", "FIRST SINCE 1961")
    hero_cell(d, hx + 334, hy, hw, hh, 2, scene_coalition,
              "SAUDI ARABIA · WAR",
              "Coalition hits back at Houthis",
              "The Saudi-led coalition launched a “decisive military response” on "
              "Saturday after a Houthi missile hit a Farasan pier.",
              "Third straight night of fire on the Saudi capital; the Gulf war widens.",
              "Reuters · Al Jazeera", "CONFIRMED", "DECISIVE RESPONSE")
    hero_cell(d, hx + 668, hy, hw, hh, 3, scene_gambia,
              "THE GAMBIA · ELECTION",
              "Gambia counts; race too close to call",
              "Counting is under way after Saturday’s vote; early tallies from 41 "
              "stations put Darboe ahead of Barrow — too early to call.",
              "First vote since parliament rejected a two-term limit; marbles decide it.",
              "IEC · Reuters", "TODAY", "1.15M VOTERS")

    # --- pictured, row 1
    px, py, pw, ph = 15, 490, 194, 172
    pic_cell(d, px, py, pw, ph, 4, scene_zaporizhzhia,
             "UKRAINE · WAR", "Drone hits crowd at Christmas tree",
             "A Russian drone struck people posing by a tree in Zaporizhzhia; five "
             "wounded, incl. a girl of 2 and her baby brother.",
             "Kyiv Independent · Guardian", "CONFIRMED", "5 WOUNDED")
    pic_cell(d, px + 200, py, pw, ph, 5, scene_bitcoin,
             "WORLD · MARKETS", "Bitcoin steadies near $43,600",
             "After Friday’s plunge to $41,700, bitcoin held near $43,600 late "
             "Saturday; $3.8B in positions liquidated.",
             "CoinDesk · Finnhub", "DATA", "$43,600")
    pic_cell(d, px + 400, py, pw, ph, 6, scene_reko,
             "PAKISTAN · BALOCHISTAN", "1,200+ rescued at Reko Diq",
             "Security forces cleared 99% of the Barrick copper-gold camp; five "
             "were killed, about two dozen seized.",
             "Arab News · AP", "CONFIRMED", "1,200+ RESCUED")
    pic_cell(d, px + 600, py, pw, ph, 7, scene_f1,
             "UAE · FORMULA 1", "Hadjar takes maiden pole",
             "Isack Hadjar, 22, took his first F1 pole in Abu Dhabi, 1:23.956; "
             "Antonelli joins him on the front row.",
             "F1 · PA", "CONFIRMED", "MAIDEN POLE")
    pic_cell(d, px + 800, py, pw, ph, 8, scene_cricket,
             "AUSTRALIA · CRICKET", "Sixers win WBBL by 1 wicket",
             "Sydney chased Perth’s 123 with one ball to spare; Gardner’s 40 and "
             "3-15 sealed a third title.",
             "cricket.com.au", "CONFIRMED", "1 WICKET, 1 BALL")

    # --- pictured, row 2
    py2 = 670
    pic_cell(d, px, py2, pw, ph, 9, scene_football,
             "ENGLAND · FOOTBALL", "Chelsea rout Liverpool 3–0",
             "Caicedo, Emegha and Estêvão scored as 10-man Liverpool fell at "
             "Stamford Bridge; Alonso’s statement win.",
             "Reuters", "CONFIRMED", "3–0")
    pic_cell(d, px + 200, py2, pw, ph, 10, scene_lebanon,
             "LEBANON · UNREST", "Beirut warns Hezbollah",
             "Eight soldiers were wounded and 13 arrested as Hezbollah’s “day of "
             "rage” hit the Grand Serail.",
             "Reuters · Arab News", "CONFIRMED", "8 WOUNDED")
    pic_cell(d, px + 400, py2, pw, ph, 11, scene_doha,
             "QATAR · DIPLOMACY", "Doha Forum closes, day 2",
             "Guterres took the forum’s award from the Emir as the 24th Doha "
             "Forum wrapped up under “Global Trust”.",
             "QNA · Doha News", "OFFICIAL", "DAY 2")
    pic_cell(d, px + 600, py2, pw, ph, 12, scene_spicejet,
             "INDIA · AVIATION", "SpiceJet halt, day 2",
             "The cash-strapped carrier’s scheduled flights stay grounded until "
             "10 Dec; charters fly on, six jets working.",
             "PTI · Reuters", "OFFICIAL", "DAY 2 OF 6")
    pic_cell(d, px + 800, py2, pw, ph, 13, scene_gaza,
             "GAZA · WEATHER", "Floods swamp 12 Gaza camps",
             "Storms flooded 12 displacement camps, hitting 4,000+ people; WHO "
             "counts 570 meningitis cases, 4× last year.",
             "Anadolu · WHO", "CONFIRMED", "12 CAMPS FLOODED")

    # --- bottom band: map + ALSO + TONIGHT
    by = 850
    draw_map(d, 15, by, 208, 116)
    d.text((236, by + 2), "ALSO ON SUNDAY 6 DECEMBER — 18 MORE",
           font=f_sans(10, True), fill=RED)
    also_l = [
        "14  Ukraine: hourly power cuts go on; ZNPP line repair",
        "15  Nigeria: Plateau raids toll rises to 62",
        "16  Italy: Meloni keynotes Atreju rally in Rome",
        "17  Venezuela: Machado & González rally at Coromoto",
        "18  Bolivia: diesel strike hits day 7; roads blocked",
        "19  UAE: tanker hit off Fujairah; all 33 crew safe",
        "20  Indonesia: Hercules airlift flies Wamena out",
        "21  US: Nvidia delays its 10-Q, cites control flaws",
        "22  Chess: Gukesh draws game 8 vs Sindarov",
    ]
    also_r = [
        "23  Faith: second night of Hanukkah; candles at dusk",
        "24  Saudi Arabia: Aramco sets January crude prices",
        "25  Iran: Tehran claims 3 tankers hit mines — unverified",
        "26  Pacific: M6.1 quake in the East Pacific; no damage",
        "27  Kashmir: first snow of the season clears the smog",
        "28  S. Africa: KZN gales fell trees and ripped roofs",
        "29  Europe: 16 sides played WWC qualifying deciders",
        "30  Spain: 365 migrants land in the Canaries in 7 boats",
        "31  Football: Jamaica face Canada in CONCACAF final",
    ]
    also_src_l = ["Ukrenergo · IAEA", "Reuters · BYM", "ANSA · Guardian",
                  "El País", "Infobae · Reuters", "UKMTO · Reuters", "Antara",
                  "Nvidia filing", "FIDE"]
    also_src_r = ["Calendar", "Aramco", "Reuters", "USGS", "IMD", "SAWS · SABC",
                  "UEFA · FIFA", "EFE", "CONCACAF"]
    ay = by + 20
    for i, (t, s) in enumerate(zip(also_l, also_src_l)):
        yy = ay + i * 10
        d.text((236, yy), t, font=f_sans(8, False), fill=INK)
        sw = d.textlength(s, font=f_sans(7, False))
        d.text((566 - sw, yy), s, font=f_sans(7, False), fill=GREY)
    for i, (t, s) in enumerate(zip(also_r, also_src_r)):
        yy = ay + i * 10
        d.text((576, yy), t, font=f_sans(8, False), fill=INK)
        sw = d.textlength(s, font=f_sans(7, False))
        d.text((1009 - sw, yy), s, font=f_sans(7, False), fill=GREY)

    # TONIGHT box
    tx, tw_ = 812, 197
    d.rectangle([tx, by, tx + tw_, by + 116], fill=NAVY, outline=NAVY, width=1)
    d.text((tx + 10, by + 6), "TONIGHT STILL TO COME", font=f_sans(10, True), fill=GOLD)
    d.line([tx + 10, by + 22, tx + tw_ - 10, by + 22], fill=GOLD, width=1)
    tonight = [
        ("13:00 UTC", "Abu Dhabi GP: Hadjar on pole"),
        ("", "McLaren–Red Bull tied 456–456"),
        ("", "for 3rd in constructors’ race."),
        ("Tonight", "Gambia results due; IEC to"),
        ("", "announce the winner."),
        ("Today", "Doha Forum closes after two"),
        ("", "days of talks on global trust."),
    ]
    ty = by + 28
    for tag, ln in tonight:
        if tag:
            d.text((tx + 10, ty), tag, font=f_sans(8, True), fill=GOLD)
            d.text((tx + 64, ty), ln, font=f_sans(8, False), fill=(255, 255, 255))
        else:
            d.text((tx + 64, ty), ln, font=f_sans(8, False), fill=(255, 255, 255))
        ty += 12

    # --- region bar
    ry = 970
    d.text((15, ry), "REGIONS:", font=f_sans(9, True), fill=RED)
    regions = [("MIDDLE EAST", 8), ("EUROPE", 7), ("AFRICA", 3), ("SOUTH ASIA", 3),
               ("NORTH AMERICA", 2), ("OCEANIA", 2), ("S. AMERICA", 2),
               ("SE ASIA", 1), ("CARIBBEAN", 1), ("GLOBAL", 2)]
    rx = 78
    for name, cnt in regions:
        lab = f"{name} {cnt}"
        w_ = d.textlength(lab, font=f_sans(8, True)) + 10
        d.rectangle([rx, ry - 2, rx + w_, ry + 12], fill=NAVY2)
        d.text((rx + 5, ry + 1), lab, font=f_sans(8, True), fill=(255, 255, 255))
        rx += w_ + 5

    # --- DATE CHECK strip
    d.rectangle([0, 984, W, 1006], fill=(250, 240, 225))
    dc = ("DATE CHECK — Built from the Sunday-morning cycle: Saturday-evening outcomes first reported overnight + "
          "Sunday’s scheduled events. LEFT OUT, NOT 6 DEC: F-16 Hormuz crash (4 Dec) · US jobs −6,000 (4 Dec) · "
          "Fujian tunnel fire, 26 dead (4 Dec) · Sarov blast (3 Dec) · Sri Lanka “355” — never used (1 Dec 2025 figure).")
    dl = wrap(d, dc, f_sans(8, False), W - 30)
    text_block(d, 15, 986, dl[:2], f_sans(8, False), (60, 40, 20), 10)

    # --- footer legend
    d.rectangle([0, 1006, W, 1024], fill=NAVY)
    d.text((15, 1011), "HOW SURE:  ", font=f_sans(9, True), fill=GOLD)
    lx = 15 + d.textlength("HOW SURE:  ", font=f_sans(9, True))
    for lab, col in [("CONFIRMED 2+ outlets", GREEN), ("OFFICIAL court / agency / data", BLUE),
                     ("REPORTED one outlet", (176, 130, 20)),
                     ("CLAIM one side, unverified", (150, 60, 60)),
                     ("TODAY scheduled 6 Dec", PURPLE)]:
        w_ = chip(d, lx, 1009, lab, col, size=8)
        lx += w_ + 6
    d.text((W - 15 - d.textlength("Original editorial vector art, not photos",
                                  font=f_sans(8, False)), 1011),
           "Original editorial vector art, not photos",
           font=f_sans(8, False), fill=(200, 205, 220))

    out = os.path.join(HERE, "entry.png")
    img.save(out)
    print("wrote", out, img.size)


if __name__ == "__main__":
    build()
