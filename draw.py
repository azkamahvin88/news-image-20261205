#!/usr/bin/env python3
"""Saturday 5 December 2026 — The World in One Day.

Draws the whole front page with PIL: navy broadsheet masthead, giant
serif date, red subhead, UTC timeline, numbers strip, 3 large hero
scenes, 10 pictured stories, pin map + ALSO list + TONIGHT box, DATE
CHECK strip and HOW SURE legend. Every panel is drawn in code — no
photographs, no copied image, no network, no clock. Every story on the
page happened or was first reported on Saturday 5 December 2026 (UTC).

Run: python3 draw.py  ->  writes entry.png (1024x1024) next to itself.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

PAPER = (247, 243, 234)
NAVY = (13, 27, 62)
NAVY2 = (24, 44, 92)
GOLD = (217, 164, 65)
RED = (176, 30, 36)
INK = (18, 18, 20)
GREY = (90, 88, 84)
LINE = (200, 192, 176)
CREAM2 = (238, 232, 218)
GREEN = (27, 120, 66)
BLUE = (24, 84, 160)
PURPLE = (98, 58, 150)
ORANGE = (214, 110, 30)
TEAL = (14, 120, 116)
SKY = (159, 197, 224)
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
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED,
              outline=(255, 255, 255), width=2)
    ft = f_sans(12, True)
    t = str(n)
    d.text((cx - d.textlength(t, font=ft) / 2, cy - 8), t, font=ft,
           fill=(255, 255, 255))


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
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill,
              outline=(230, 170, 40), width=2)


def burst(d, cx, cy, r1=16, r2=10, r3=5):
    # radiating spikes first, so the blast reads as an explosion, not a disc
    for k in range(8):
        ang = k * math.pi / 4
        r_in = r1 * 0.55
        r_out = r1 * (1.45 if k % 2 == 0 else 1.15)
        d.line([cx + r_in * math.cos(ang), cy + r_in * math.sin(ang),
                cx + r_out * math.cos(ang), cy + r_out * math.sin(ang)],
               fill=(255, 170, 60), width=3)
    for r, c in [(r1, (255, 170, 60)), (r2, (255, 110, 30)),
                 (r3, (255, 240, 160))]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)


# ---------------------------------------------------------------- scenes
# Each scene draws inside box (x0, y0, x1, y1). All vector shapes.

def scene_kyiv(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (10, 14, 38), (26, 30, 62), (70, 60, 80))
    # stars
    for sx, sy in [(x0 + 24, y0 + 14), (x0 + 90, y0 + 8), (x0 + 150, y0 + 20),
                   (x0 + 220, y0 + 10), (x0 + 290, y0 + 18), (x0 + 180, y0 + 30)]:
        d.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(255, 255, 255))
    # night skyline, lit windows
    for bx, bw, bh in [(x0 + 6, 30, 52), (x0 + 42, 22, 68), (x0 + 70, 28, 44),
                       (x0 + 104, 20, 74), (x0 + 130, 26, 56), (x0 + 162, 24, 64),
                       (x0 + 192, 30, 48), (x0 + 228, 22, 60), (x0 + 256, 28, 50),
                       (x0 + 290, 24, 58)]:
        d.rectangle([bx, y1 - 30 - bh, bx + bw, y1 - 30], fill=(16, 18, 34))
        for wy in range(y1 - 26 - bh, y1 - 34, 11):
            for wx in range(bx + 4, bx + bw - 3, 9):
                d.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 205, 100))
    # the Kaniv dam across the river, right
    d.rectangle([x0 + 196, y1 - 52, x1 - 8, y1 - 40], fill=(110, 110, 118))
    for px in range(x0 + 204, x1 - 12, 14):
        d.rectangle([px, y1 - 60, px + 4, y1 - 52], fill=(80, 80, 90))
    # river
    d.rectangle([x0, y1 - 30, x1, y1], fill=(40, 70, 110))
    for wx in range(x0 + 10, x1, 40):
        d.line([wx, y1 - 14, wx + 22, y1 - 14], fill=(120, 170, 210), width=2)
    # missile streaks + intercept bursts
    d.line([x0 + 40, y0 + 90, x0 + 96, y0 + 34], fill=(255, 180, 80), width=3)
    d.line([x1 - 60, y0 + 96, x1 - 110, y0 + 40], fill=(255, 180, 80), width=3)
    burst(d, x0 + 96, y0 + 34, 12, 8, 4)
    burst(d, x1 - 110, y0 + 40, 11, 7, 3)
    # smoke over the dam
    for sx, sy, r in [(x0 + 250, y0 + 58, 13), (x0 + 276, y0 + 48, 10),
                      (x1 - 24, y0 + 62, 11)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(190, 190, 195))


def scene_firing_squad(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (44, 52, 88), (64, 70, 108), (92, 94, 124))
    for sx, sy in [(x0 + 34, y0 + 16), (x0 + 128, y0 + 10), (x0 + 218, y0 + 20),
                   (x0 + 286, y0 + 12), (x0 + 176, y0 + 24)]:
        d.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(255, 255, 255))
    # brick wall
    d.rectangle([x0, y0 + 80, x1, y1], fill=(124, 76, 60))
    for ry in range(y0 + 86, y1, 12):
        d.line([x0, ry, x1, ry], fill=(98, 58, 46), width=1)
    for cx in range(x0 + 10, x1, 26):
        d.line([cx, y0 + 80, cx, y1], fill=(98, 58, 46), width=1)
    # flag pole + US flag (stripes + canton)
    d.rectangle([x0 + 24, y0 + 14, x0 + 27, y0 + 80], fill=(60, 58, 52))
    for i in range(7):
        d.rectangle([x0 + 27, y0 + 14 + i * 4, x0 + 64, y0 + 17 + i * 4],
                    fill=(178, 34, 34) if i % 2 == 0 else (240, 240, 235))
    d.rectangle([x0 + 27, y0 + 14, x0 + 42, y0 + 26], fill=(30, 50, 110))
    # the empty chair, centre-left
    d.rectangle([x0 + 88, y0 + 108, x0 + 122, y0 + 115], fill=(152, 122, 82))
    d.rectangle([x0 + 90, y0 + 115, x0 + 95, y1 - 4], fill=(152, 122, 82))
    d.rectangle([x0 + 115, y0 + 115, x0 + 120, y1 - 4], fill=(152, 122, 82))
    d.rectangle([x0 + 88, y0 + 92, x0 + 93, y0 + 108], fill=(152, 122, 82))
    d.rectangle([x0 + 117, y0 + 92, x0 + 122, y0 + 108], fill=(152, 122, 82))
    # firing squad: five figures, rifles raised
    for i in range(5):
        fx = x0 + 158 + i * 30
        d.ellipse([fx - 8, y0 + 88, fx + 8, y0 + 104], fill=(38, 40, 44))
        d.polygon([(fx - 11, y0 + 104), (fx + 11, y0 + 104), (fx + 9, y1 - 6),
                   (fx - 9, y1 - 6)], fill=(52, 62, 44))
        d.line([fx + 6, y0 + 108, fx + 28, y0 + 96], fill=(30, 30, 30), width=3)


def scene_reko(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (242, 202, 132), (234, 178, 112), (212, 152, 96))
    sun(d, x0 + 38, y0 + 24, 15)
    # mountains
    d.polygon([(x0, y1 - 42), (x0 + 62, y0 + 32), (x0 + 124, y1 - 42)],
              fill=(152, 112, 80))
    d.polygon([(x0 + 84, y1 - 42), (x0 + 174, y0 + 20), (x0 + 254, y1 - 42)],
              fill=(122, 88, 62))
    d.polygon([(x0 + 154, y0 + 20), (x0 + 174, y0 + 20), (x0 + 164, y0 + 36)],
              fill=(240, 240, 235))
    # camp ground
    d.rectangle([x0, y1 - 42, x1, y1], fill=(180, 144, 98))
    # tents
    for tx in [x0 + 16, x0 + 68, x0 + 120]:
        d.polygon([(tx, y1 - 42), (tx + 22, y1 - 64), (tx + 44, y1 - 42)],
                  fill=(234, 226, 202))
        d.rectangle([tx + 18, y1 - 48, tx + 26, y1 - 42], fill=(90, 60, 40))
    # camp hut with lit windows
    d.rectangle([x0 + 180, y1 - 64, x1 - 16, y1 - 42], fill=(98, 80, 60))
    d.rectangle([x0 + 190, y1 - 56, x0 + 204, y1 - 46], fill=(255, 220, 120))
    d.rectangle([x0 + 218, y1 - 56, x0 + 232, y1 - 46], fill=(255, 220, 120))
    # helicopter, top right
    hx, hy = x1 - 68, y0 + 28
    d.ellipse([hx - 16, hy - 6, hx + 16, hy + 8], fill=(40, 60, 50))
    d.polygon([(hx + 14, hy), (hx + 34, hy - 4), (hx + 34, hy + 2),
               (hx + 14, hy + 4)], fill=(40, 60, 50))
    d.line([hx - 30, hy - 8, hx + 30, hy - 8], fill=(30, 30, 30), width=3)
    d.line([hx - 6, hy + 8, hx - 10, hy + 18], fill=(30, 30, 30), width=2)
    d.line([hx + 6, hy + 8, hx + 10, hy + 18], fill=(30, 30, 30), width=2)
    # rescue column walking out, bottom left
    for i, fx in enumerate([x0 + 200, x0 + 222, x0 + 244]):
        d.ellipse([fx - 5, y1 - 36, fx + 5, y1 - 26], fill=(52, 38, 28))
        d.polygon([(fx - 6, y1 - 26), (fx + 6, y1 - 26), (fx + 4, y1 - 6),
                   (fx - 4, y1 - 6)], fill=[(30, 80, 160), (178, 40, 40),
                                             (34, 120, 70)][i])


def scene_gambia(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (142, 202, 172), (182, 222, 192), (234, 228, 192))
    sun(d, x0 + 44, y0 + 26, 17)
    # ground
    d.rectangle([x0, y1 - 32, x1, y1], fill=(198, 166, 120))
    # queue of voters (heads + shoulders, varied colours)
    cols = [(34, 120, 70), (178, 40, 40), (30, 80, 160), (220, 170, 30),
            (120, 60, 140), (220, 110, 40)]
    for i, c in enumerate(cols):
        vx = x0 + 26 + i * 26
        d.ellipse([vx - 9, y0 + 54, vx + 9, y0 + 72], fill=(52, 38, 28))
        d.polygon([(vx - 13, y0 + 72), (vx + 13, y0 + 72), (vx + 10, y1 - 32),
                   (vx - 10, y1 - 32)], fill=c)
    # three ballot drums in Gambia colours, with rim bands
    for i, (dx, c) in enumerate([(x1 - 96, (24, 110, 66)),
                                 (x1 - 64, (200, 40, 40)),
                                 (x1 - 32, (30, 80, 180))]):
        d.rectangle([dx, y0 + 58, dx + 26, y1 - 32], fill=c)
        d.ellipse([dx - 2, y0 + 54, dx + 28, y0 + 62], fill=(20, 20, 20))
        d.line([dx, y0 + 66, dx + 26, y0 + 66], fill=(255, 255, 255), width=1)
        # darker base band for depth (VOTE text paints over it on mid drum)
        d.rectangle([dx, y1 - 44, dx + 26, y1 - 32],
                    fill=(c[0] // 2, c[1] // 2, c[2] // 2))
    # a hand dropping a white marble into the first drum
    d.ellipse([x1 - 118, y0 + 32, x1 - 96, y0 + 50], fill=(120, 84, 58))
    d.ellipse([x1 - 112, y0 + 28, x1 - 100, y0 + 40], fill=(255, 255, 255),
              outline=(120, 120, 120), width=1)
    d.ellipse([x1 - 88, y0 + 40, x1 - 76, y0 + 52], fill=(255, 255, 255),
              outline=(120, 120, 120), width=1)
    # "VOTE" sign on the middle drum
    d.text((x1 - 62, y0 + 78), "VOTE", font=f_sans(12, True),
           fill=(255, 255, 255))


def scene_tianwen(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(8, 10, 26))
    # starfield
    for sx, sy, r in [(x0 + 20, y0 + 16, 1), (x0 + 70, y0 + 10, 2),
                      (x0 + 130, y0 + 22, 1), (x0 + 190, y0 + 12, 1),
                      (x0 + 250, y0 + 20, 2), (x0 + 300, y0 + 10, 1),
                      (x0 + 46, y0 + 44, 1), (x0 + 280, y0 + 46, 1),
                      (x0 + 160, y0 + 8, 1), (x0 + 224, y0 + 34, 1)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 255))
    # the asteroid: grey, cratered rock, bottom right
    d.ellipse([x1 - 150, y1 - 92, x1 - 6, y1 + 6], fill=(150, 148, 140),
              outline=(110, 108, 100), width=2)
    for cx, cy, r in [(x1 - 110, y1 - 60, 12), (x1 - 70, y1 - 40, 8),
                      (x1 - 46, y1 - 70, 6), (x1 - 96, y1 - 24, 5)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 118, 110),
                  outline=(96, 94, 86), width=1)
    # the probe: gold body + two solar panels, hovering above the rock
    px, py = x0 + 118, y0 + 46
    # antenna mast + dish on top
    d.line([px, py - 10, px, py - 24], fill=(200, 200, 205), width=2)
    d.arc([px - 10, py - 34, px + 10, py - 18], 180, 360,
          fill=(230, 230, 235), width=2)
    d.rectangle([px - 26, py - 10, px + 26, py + 10], fill=(217, 164, 65),
                outline=(160, 110, 30), width=2)
    d.rectangle([px - 62, py - 6, px - 28, py + 6], fill=(30, 60, 160),
                outline=(90, 130, 220), width=1)
    d.rectangle([px + 28, py - 6, px + 62, py + 6], fill=(30, 60, 160),
                outline=(90, 130, 220), width=1)
    # panel cell grid lines
    for gx in [px - 51, px - 40, px + 40, px + 51]:
        d.line([gx, py - 6, gx, py + 6], fill=(90, 130, 220), width=1)
    d.line([px - 62, py, px - 28, py], fill=(90, 130, 220), width=1)
    d.line([px + 28, py, px + 62, py], fill=(90, 130, 220), width=1)
    d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=(255, 240, 200))
    # sampling arm reaching down to the rock
    d.line([px, py + 10, px + 18, y1 - 78], fill=(200, 200, 205), width=3)
    d.ellipse([px + 12, y1 - 84, px + 24, y1 - 72], fill=(230, 230, 235),
              outline=(150, 150, 155), width=1)
    # dust kicked up at the touch point
    for dx, dy, r in [(px + 18, y1 - 66, 5), (px + 30, y1 - 60, 4),
                      (px + 6, y1 - 58, 3), (px + 26, y1 - 70, 3)]:
        d.ellipse([dx - r, dy - r, dx + r, dy + r], fill=(210, 208, 200))
    # Earth, small and blue, far left
    d.ellipse([x0 + 12, y0 + 82, x0 + 44, y0 + 114], fill=(40, 110, 200),
              outline=(120, 180, 240), width=1)
    d.arc([x0 + 12, y0 + 82, x0 + 44, y0 + 114], 200, 340,
          fill=(120, 200, 120), width=3)


def scene_sudan(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (232, 190, 120), (238, 210, 150), (226, 190, 130))
    sun(d, x1 - 40, y0 + 24, 16, fill=(255, 200, 80))
    # flat desert
    d.rectangle([x0, y1 - 44, x1, y1], fill=(206, 172, 116))
    # a dirt road cutting across
    d.polygon([(x0 + 20, y1), (x0 + 90, y1 - 44), (x0 + 150, y1 - 44),
               (x0 + 90, y1)], fill=(178, 142, 92))
    # the family truck, centre
    tx, ty = x0 + 118, y1 - 62
    d.rectangle([tx, ty, tx + 84, ty + 18], fill=(232, 226, 210))
    d.rectangle([tx + 62, ty - 12, tx + 84, ty], fill=(200, 190, 160))
    d.rectangle([tx + 66, ty - 9, tx + 80, ty - 2], fill=(120, 170, 210))
    for wx in [tx + 12, tx + 30, tx + 48]:
        d.ellipse([wx - 8, ty + 18, wx + 8, ty + 34], fill=(30, 30, 32),
                  outline=(120, 120, 120), width=1)
    # dust + smoke plume rising behind the truck
    for sx, sy, r in [(tx - 8, ty - 12, 14), (tx - 26, ty - 26, 11),
                      (tx - 40, ty - 38, 9), (tx + 20, ty - 30, 8)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(200, 186, 160))
    # scattered scrub + a lone acacia
    d.rectangle([x1 - 52, y1 - 44, x1 - 48, y1 - 18], fill=(90, 70, 40))
    d.ellipse([x1 - 66, y1 - 52, x1 - 34, y1 - 42], fill=(90, 120, 60))
    for gx in range(x0 + 8, x0 + 60, 16):
        d.line([gx, y1 - 40, gx + 4, y1 - 48], fill=(120, 140, 70), width=2)


def scene_riyadh(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (16, 24, 54), (48, 52, 96), (120, 84, 60))
    sun(d, x1 - 42, y0 + 28, 15)
    # city skyline
    for bx, bw, bh in [(x0 + 8, 26, 46), (x0 + 40, 20, 60), (x0 + 66, 30, 38),
                       (x0 + 102, 18, 66), (x0 + 126, 26, 50), (x0 + 158, 22, 58),
                       (x0 + 186, 30, 42), (x0 + 222, 24, 52), (x0 + 252, 28, 44),
                       (x0 + 284, 22, 56)]:
        d.rectangle([bx, y1 - 34 - bh, bx + bw, y1 - 34], fill=(24, 28, 48))
        for wy in range(y1 - 30 - bh, y1 - 38, 10):
            for wx in range(bx + 4, bx + bw - 3, 8):
                d.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 210, 110))
    # twisted tower
    d.polygon([(x0 + 236, y1 - 34), (x0 + 244, y1 - 100), (x0 + 252, y1 - 100),
               (x0 + 260, y1 - 34)], fill=(30, 36, 60))
    # ground
    d.rectangle([x0, y1 - 34, x1, y1], fill=(70, 58, 44))
    # two jets crossing the sky
    for jx, jy, s in [(x0 + 92, y0 + 36, 1), (x0 + 196, y0 + 60, -1)]:
        d.polygon([(jx - 26 * s, jy), (jx + 10 * s, jy - 6), (jx + 26 * s, jy),
                   (jx + 10 * s, jy + 6)], fill=(200, 205, 210))
        d.polygon([(jx - 8 * s, jy - 4), (jx + 2 * s, jy - 12),
                   (jx + 8 * s, jy - 4)], fill=(170, 175, 182))
    # interceptor trails + burst
    d.line([x0 + 62, y0 + 98, x0 + 112, y0 + 46], fill=(255, 180, 80), width=3)
    d.line([x1 - 72, y0 + 102, x1 - 112, y0 + 54], fill=(255, 180, 80), width=3)
    burst(d, x0 + 112, y0 + 46)
    burst(d, x1 - 112, y0 + 54, 12, 8, 4)


def scene_machado(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (140, 190, 220), (180, 210, 235), (225, 225, 220))
    sun(d, x0 + 40, y0 + 22, 14)
    # hills + shrine on the horizon
    d.polygon([(x0, y1 - 48), (x0 + 90, y0 + 46), (x0 + 180, y1 - 48)],
              fill=(120, 160, 110))
    d.polygon([(x0 + 150, y1 - 48), (x0 + 250, y0 + 34), (x1, y1 - 48)],
              fill=(100, 140, 95))
    sx, sy = x1 - 46, y0 + 30
    d.rectangle([sx - 18, sy, sx + 18, sy + 22], fill=(240, 235, 220))
    d.polygon([(sx - 20, sy), (sx, sy - 12), (sx + 20, sy)], fill=(180, 40, 40))
    d.rectangle([sx - 4, sy + 8, sx + 4, sy + 22], fill=(90, 60, 40))
    # the road
    d.rectangle([x0, y1 - 48, x1, y1], fill=(96, 96, 100))
    d.line([x0, y1 - 30, x1, y1 - 30], fill=(255, 255, 255), width=2)
    for dx in range(x0 + 12, x1, 44):
        d.rectangle([dx, y1 - 32, dx + 22, y1 - 28], fill=(255, 255, 255))
    # the convoy: three cars
    for cx, col in [(x0 + 30, (30, 60, 140)), (x0 + 120, (220, 220, 225)),
                    (x0 + 210, (178, 40, 40))]:
        d.rectangle([cx, y1 - 44, cx + 62, y1 - 26], fill=col)
        d.polygon([(cx + 12, y1 - 44), (cx + 20, y1 - 56), (cx + 44, y1 - 56),
                   (cx + 52, y1 - 44)], fill=(40, 80, 140))
        d.ellipse([cx + 10, y1 - 28, cx + 22, y1 - 16], fill=(20, 20, 22))
        d.ellipse([cx + 42, y1 - 28, cx + 54, y1 - 16], fill=(20, 20, 22))
    # stones arcing in from the roadside crowd, left
    for ax, ay in [(x0 + 90, y0 + 62), (x0 + 130, y0 + 52), (x0 + 170, y0 + 66)]:
        d.ellipse([ax - 3, ay - 3, ax + 3, ay + 3], fill=(60, 60, 60))
        d.arc([ax - 22, ay - 8, ax + 8, ay + 22], 300, 60,
              fill=(120, 120, 120), width=1)
    # roadside crowd
    for i, fx in enumerate([x0 + 16, x0 + 36, x0 + 56]):
        d.ellipse([fx - 5, y0 + 78, fx + 5, y0 + 88], fill=(52, 38, 28))
        d.polygon([(fx - 6, y0 + 88), (fx + 6, y0 + 88), (fx + 4, y1 - 48),
                   (fx - 4, y1 - 48)], fill=[(178, 40, 40), (30, 80, 160),
                                              (220, 170, 30)][i])


def scene_uganda(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (150, 190, 225), (190, 210, 235), (225, 225, 220))
    # green roadside + trees
    d.rectangle([x0, y0 + 66, x1, y1], fill=(110, 170, 100))
    for tx in [x0 + 18, x0 + 60, x1 - 30, x1 - 70]:
        d.rectangle([tx, y0 + 40, tx + 5, y0 + 66], fill=(110, 78, 46))
        d.ellipse([tx - 10, y0 + 22, tx + 16, y0 + 44], fill=(40, 120, 60))
    # the road
    d.rectangle([x0, y1 - 40, x1, y1], fill=(90, 90, 94))
    d.line([x0, y1 - 20, x1, y1 - 20], fill=(255, 220, 60), width=2)
    for dx in range(x0 + 10, x1, 42):
        d.rectangle([dx, y1 - 22, dx + 20, y1 - 18], fill=(255, 255, 255))
    # the school bus, swerved across the road
    bx, by = x0 + 26, y1 - 66
    d.rectangle([bx, by, bx + 96, by + 26], fill=(240, 200, 40))
    d.rectangle([bx + 8, by + 4, bx + 88, by + 12], fill=(120, 170, 210))
    d.text((bx + 30, by + 14), "SCHOOL", font=f_sans(8, True), fill=(30, 30, 30))
    d.ellipse([bx + 12, by + 26, bx + 26, by + 38], fill=(20, 20, 22))
    d.ellipse([bx + 70, by + 26, bx + 84, by + 38], fill=(20, 20, 22))
    # the taxi, crumpled nose-to-nose with the bus
    tx, ty = x0 + 128, y1 - 62
    d.polygon([(tx, ty + 22), (tx + 10, ty), (tx + 52, ty), (tx + 62, ty + 22)],
              fill=(200, 200, 205))
    d.rectangle([tx + 14, ty + 4, tx + 48, ty + 12], fill=(120, 170, 210))
    d.ellipse([tx + 8, ty + 22, tx + 20, ty + 32], fill=(20, 20, 22))
    d.ellipse([tx + 44, ty + 22, tx + 56, ty + 32], fill=(20, 20, 22))
    # impact star + hazard triangle
    burst(d, tx - 2, ty + 10, 10, 6, 3)
    hx = x1 - 40
    d.polygon([(hx, y0 + 78), (hx + 14, y0 + 100), (hx - 14, y0 + 100)],
              fill=(255, 220, 60), outline=(200, 30, 30), width=2)
    d.text((hx - 2, y0 + 86), "!", font=f_sans(12, True), fill=(200, 30, 30))
    # ambulance light, far right
    d.rectangle([x1 - 58, y1 - 58, x1 - 20, y1 - 40], fill=(255, 255, 255))
    d.ellipse([x1 - 46, y1 - 64, x1 - 32, y1 - 56], fill=(220, 30, 30))


def scene_football(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (30, 60, 110), (60, 100, 160), (140, 170, 200))
    # stands
    d.rectangle([x0, y0 + 36, x1, y0 + 58], fill=(70, 78, 100))
    for gx in range(x0 + 6, x1 - 4, 10):
        d.ellipse([gx, y0 + 40, gx + 6, y0 + 46], fill=(235, 210, 180))
    # pitch
    d.rectangle([x0, y0 + 58, x1, y1], fill=(46, 130, 62))
    d.line([x0, y0 + 58, x1, y0 + 58], fill=(255, 255, 255), width=2)
    d.ellipse([x0 + 70, y0 + 68, x1 - 70, y1 + 10], outline=(255, 255, 255),
              width=2)
    # goal, right
    d.rectangle([x1 - 58, y0 + 64, x1 - 12, y1 - 20], outline=(255, 255, 255),
                width=3)
    for gx in range(x1 - 56, x1 - 12, 8):
        d.line([gx, y0 + 66, gx, y1 - 22], fill=(255, 255, 255), width=1)
    for gy in range(y0 + 68, y1 - 20, 8):
        d.line([x1 - 56, gy, x1 - 14, gy], fill=(255, 255, 255), width=1)
    # striker in blue + ball
    sx, sy = x0 + 82, y1 - 34
    d.ellipse([sx - 6, sy - 30, sx + 6, sy - 18], fill=(52, 38, 28))
    d.polygon([(sx - 8, sy - 18), (sx + 8, sy - 18), (sx + 6, sy + 2),
               (sx - 6, sy + 2)], fill=(20, 60, 180))
    d.line([sx - 4, sy + 2, sx - 12, sy + 14], fill=(20, 20, 20), width=3)
    d.line([sx + 4, sy + 2, sx + 12, sy + 12], fill=(20, 20, 20), width=3)
    d.ellipse([sx + 30, sy + 4, sx + 42, sy + 16], fill=(255, 255, 255),
              outline=(30, 30, 30), width=1)
    d.polygon([(sx + 30, sy + 10), (sx + 34, sy + 6), (sx + 38, sy + 10),
               (sx + 36, sy + 14), (sx + 32, sy + 14)], fill=(30, 30, 30))
    # red card held up, left
    d.rectangle([x0 + 14, y0 + 66, x0 + 26, y0 + 86], fill=(200, 30, 30),
                outline=(255, 255, 255), width=1)


def scene_f1(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (12, 16, 44), (30, 34, 80), (90, 60, 90))
    # floodlight towers
    for fx in [x0 + 28, x1 - 28]:
        d.rectangle([fx - 2, y0 + 16, fx + 2, y0 + 60], fill=(60, 60, 66))
        d.ellipse([fx - 10, y0 + 8, fx + 10, y0 + 22], fill=(255, 244, 190))
        d.line([fx - 8, y0 + 14, fx - 22, y0 + 32], fill=(255, 244, 190), width=1)
        d.line([fx + 8, y0 + 14, fx + 22, y0 + 32], fill=(255, 244, 190), width=1)
    # grandstand
    d.rectangle([x0 + 8, y0 + 60, x1 - 8, y0 + 86], fill=(40, 44, 70))
    for gx in range(x0 + 14, x1 - 10, 12):
        d.ellipse([gx, y0 + 66, gx + 6, y0 + 72], fill=(220, 220, 220))
        d.ellipse([gx, y0 + 76, gx + 6, y0 + 82], fill=(180, 180, 190))
    # track
    d.rectangle([x0, y0 + 86, x1, y1], fill=(96, 96, 104))
    d.line([x0, y0 + 106, x1, y0 + 106], fill=(255, 255, 255), width=2)
    for dx in range(x0 + 10, x1, 36):
        d.rectangle([dx, y0 + 104, dx + 18, y0 + 108], fill=(255, 255, 255))
    # race car, low and long
    cx, cy = x0 + (x1 - x0) // 2, y0 + 118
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
    d.rectangle([x1 - 36, y0 + 90, x1 - 32, y0 + 118], fill=(60, 58, 52))
    for fy in range(4):
        for fx in range(3):
            if (fx + fy) % 2 == 0:
                d.rectangle([x1 - 32 + fx * 6, y0 + 90 + fy * 6,
                             x1 - 26 + fx * 6, y0 + 96 + fy * 6],
                            fill=(20, 20, 20))
            else:
                d.rectangle([x1 - 32 + fx * 6, y0 + 90 + fy * 6,
                             x1 - 26 + fx * 6, y0 + 96 + fy * 6],
                            fill=(255, 255, 255))


def scene_gaza(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (90, 100, 120), (120, 128, 140), (160, 165, 170))
    # rain streaks
    for rx in range(x0 + 8, x1, 22):
        d.line([rx, y0 + 8, rx - 6, y0 + 30], fill=(200, 210, 220), width=2)
    # flood water
    d.rectangle([x0, y1 - 46, x1, y1], fill=(70, 110, 140))
    for wx in range(x0 + 10, x1, 36):
        d.arc([wx, y1 - 36, wx + 22, y1 - 24], 0, 180, fill=(200, 225, 240),
              width=2)
    # tents, half-submerged
    for tx in [x0 + 12, x0 + 76, x0 + 140]:
        d.polygon([(tx, y1 - 46), (tx + 26, y1 - 78), (tx + 52, y1 - 46)],
                  fill=(232, 224, 200))
        d.rectangle([tx + 21, y1 - 52, tx + 31, y1 - 46], fill=(90, 60, 40))
        d.line([tx + 4, y1 - 54, tx + 48, y1 - 54], fill=(180, 170, 150), width=1)
    # a figure wading, holding a bundle overhead
    fx = x1 - 34
    d.ellipse([fx - 6, y1 - 80, fx + 6, y1 - 68], fill=(52, 38, 28))
    d.polygon([(fx - 8, y1 - 68), (fx + 8, y1 - 68), (fx + 6, y1 - 46),
               (fx - 6, y1 - 46)], fill=(120, 60, 40))
    d.rectangle([fx - 12, y1 - 90, fx + 12, y1 - 82], fill=(200, 170, 90))
    d.line([fx - 8, y1 - 82, fx - 6, y1 - 70], fill=(120, 60, 40), width=3)
    d.line([fx + 8, y1 - 82, fx + 6, y1 - 70], fill=(120, 60, 40), width=3)


def scene_tankers(d, box):
    x0, y0, x1, y1 = box
    sky_band(d, box, (200, 120, 70), (220, 160, 100), (232, 200, 150))
    sun(d, x0 + 42, y0 + 24, 15, fill=(255, 230, 150))
    # strait cliffs, left and right
    d.polygon([(x0, y0 + 60), (x0 + 44, y0 + 40), (x0 + 60, y1 - 40),
               (x0, y1 - 40)], fill=(140, 110, 80))
    d.polygon([(x1, y0 + 66), (x1 - 40, y0 + 46), (x1 - 56, y1 - 40),
               (x1, y1 - 40)], fill=(120, 94, 68))
    # sea
    d.rectangle([x0, y1 - 40, x1, y1], fill=(40, 90, 130))
    for wx in range(x0 + 10, x1, 38):
        d.line([wx, y1 - 20, wx + 22, y1 - 20], fill=(120, 180, 220), width=2)
    # two tankers, one burning
    for tx, burning in [(x0 + 66, True), (x0 + 176, False)]:
        d.rectangle([tx, y1 - 66, tx + 84, y1 - 40], fill=(120, 30, 30))
        d.rectangle([tx + 8, y1 - 80, tx + 30, y1 - 66], fill=(240, 240, 235))
        d.rectangle([tx + 44, y1 - 76, tx + 76, y1 - 66], fill=(200, 200, 195))
        d.line([tx, y1 - 52, tx + 84, y1 - 52], fill=(255, 255, 255), width=2)
        if burning:
            burst(d, tx + 40, y1 - 92, 15, 10, 5)
            for sx, sy, r in [(tx + 26, y1 - 108, 12), (tx + 48, y1 - 116, 10),
                              (tx + 60, y1 - 104, 8)]:
                d.ellipse([sx - r, sy - r, sx + r, sy + r],
                          fill=(90, 90, 95))
    # small patrol boat between them
    bx, by = x0 + 150, y1 - 34
    d.polygon([(bx, by), (bx + 26, by), (bx + 20, by + 8), (bx + 6, by + 8)],
              fill=(200, 205, 210))


# ---------------------------------------------------------------- cells

def hero_cell(d, x, y, w_, h_, n, scene, kicker, headline, body, why,
              source, kind, tag):
    d.rectangle([x, y, x + w_, y + h_], outline=LINE, width=1,
                fill=(255, 255, 255))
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
    d.text((x + 15, wy + 4), why_lines[0], font=f_sans(9, False),
           fill=(90, 40, 20))
    if len(why_lines) > 1:
        d.text((x + 15, wy + 16), why_lines[1], font=f_sans(9, False),
               fill=(90, 40, 20))
    d.text((x + 10, y + h_ - 16), source, font=f_sans(8, False), fill=GREY)
    badge(d, x + w_ - 10, y + h_ - 18, kind)


def pic_cell(d, x, y, w_, h_, n, scene, kicker, headline, body, source, kind,
             tag):
    d.rectangle([x, y, x + w_, y + h_], outline=LINE, width=1,
                fill=(255, 255, 255))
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
    [(122, 28), (164, 22), (196, 32), (192, 52), (162, 60), (142, 56),
     (126, 44)],
    # Australia
    [(172, 92), (194, 90), (198, 102), (178, 106)],
]

PINS = {  # story no -> (x, y) on the 208x124 map
    1: (118, 36), 2: (44, 50), 3: (142, 56), 4: (94, 66), 5: (192, 18),
    6: (108, 72), 7: (122, 64), 8: (52, 84), 9: (112, 78), 10: (100, 30),
    11: (138, 66), 12: (116, 52), 13: (148, 54),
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
           "All 6 inhabited continents + space — 5 is the asteroid",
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
    d.text((W - 24 - d.textlength("35 STORIES · 10 REGIONS · 13 DRAWN SCENES",
                                  font=f_sans(10, True)), 12),
           "35 STORIES · 10 REGIONS · 13 DRAWN SCENES",
           font=f_sans(10, True), fill=(200, 205, 220))
    d.text((24, 30), "Saturday 5 December 2026", font=f_serif(46, True),
           fill=(255, 255, 255))
    d.text((W - 24 - d.textlength("ALL DATED 5 DEC 2026 · TIMES UTC",
                                  font=f_sans(10, True)), 58),
           "ALL DATED 5 DEC 2026 · TIMES UTC",
           font=f_sans(10, True), fill=(200, 205, 220))
    d.rectangle([0, 92, W, 93], fill=GOLD)

    # --- red subhead
    d.rectangle([0, 93, W, 113], fill=RED)
    sub = ("RUSSIAN STRIKES KILL 12 IN UKRAINE  ·  FORT HOOD GUNMAN EXECUTED  ·  "
           "REKO DIQ SIEGE ENDS — ALL DATED 5 DEC")
    d.text(((W - d.textlength(sub, font=f_sans(13, True))) / 2, 99), sub,
           font=f_sans(13, True), fill=(255, 255, 255))

    # --- timeline strip
    d.rectangle([0, 113, W, 133], fill=CREAM2)
    d.text((24, 119), "THE DAY IN UTC", font=f_sans(10, True), fill=RED)
    tl = ("03:59  Tianwen-2 samples asteroid   ·   08:00  Gambia polls open   ·   "
          "12:30  Chelsea 3–0 Liverpool   ·   14:00  Hadjar on pole   ·   "
          "17:00  Gambia polls close   ·   19:17  Hasan executed")
    d.text((150, 119), tl, font=f_sans(9, False), fill=INK)

    # --- numbers strip
    nums = [
        ("12", "killed in Russian strikes"),
        ("8", "hostages dead at Reko Diq"),
        ("1.15M", "Gambia voters, 7 on ballot"),
        ("$43,600", "Bitcoin after $41,700 low"),
        ("10", "killed in Uganda crash"),
        ("03:59", "Tianwen-2 touches asteroid"),
    ]
    d.text((24, 140), "SATURDAY\nIN NUMBERS", font=f_sans(9, True), fill=RED)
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
    hero_cell(d, hx, hy, hw, hh, 1, scene_kyiv,
              "UKRAINE · WAR",
              "Russian strikes kill at least 12 across Ukraine",
              "Missiles hit Kyiv and the Kaniv dam on the Dnipro; 25 cruise "
              "missiles were shot down, 123 drones launched.",
              "The dam is the town's only road over the Dnipro — now closed.",
              "Reuters · Al Jazeera", "CONFIRMED", "12 KILLED")
    hero_cell(d, hx + 334, hy, hw, hh, 2, scene_firing_squad,
              "UNITED STATES · JUSTICE",
              "Firing squad executes Fort Hood gunman",
              "Ex-Army Maj. Nidal Hasan, 56, was shot by a 14-soldier squad "
              "at Fort Hood; pronounced dead 1:17 p.m. CST.",
              "First US military execution since 1961 — and the first firing "
              "squad since the Second World War.",
              "US Army · CNN · AP", "OFFICIAL", "FIRST SINCE 1961")
    hero_cell(d, hx + 668, hy, hw, hh, 3, scene_reko,
              "PAKISTAN · SECURITY",
              "Reko Diq siege ends: 8 hostages dead",
              "All seven gunmen were killed as the rescue ended Saturday "
              "night; 1,000+ workers were evacuated to safety.",
              "The dead hostages include one Australian and two South "
              "Africans; Barrick has suspended the mine.",
              "AP · Reuters", "CONFIRMED", "8 HOSTAGES DEAD")

    # --- pictured, row 1
    px, py, pw, ph = 15, 490, 194, 172
    pic_cell(d, px, py, pw, ph, 4, scene_gambia,
             "THE GAMBIA · ELECTION", "Gambia votes; counting under way",
             "Polls closed 17:00 GMT; 1.15M voters, 7 on ballot. Winner due Sunday.",
             "IEC · Reuters", "TODAY", "MARBLE VOTE")
    pic_cell(d, px + 200, py, pw, ph, 5, scene_tianwen,
             "CHINA · SPACE", "Tianwen-2 grabs first asteroid samples",
             "Touched Kamo'oalewa at 03:59 UTC, lifted off with rock and dust.",
             "CNSA · SpaceNews", "OFFICIAL", "FIRST SAMPLES")
    pic_cell(d, px + 400, py, pw, ph, 6, scene_sudan,
             "SUDAN · WAR", "30+ killed in West Kordofan drone strike",
             "Ministry: a drone hit a family truck; most dead were women, children.",
             "Sudan Times · Ministry", "REPORTED", "30+ KILLED")
    pic_cell(d, px + 600, py, pw, ph, 7, scene_riyadh,
             "SAUDI ARABIA · WAR", "Riyadh targeted a third night",
             "Coalition downed a Houthi missile aimed at Riyadh, plus a drone.",
             "Reuters · Al Jazeera", "CONFIRMED", "3RD NIGHT")
    pic_cell(d, px + 800, py, pw, ph, 8, scene_machado,
             "VENEZUELA · POLITICS", "Stones thrown at Machado's convoy",
             "No injuries as the convoy was pelted en route to Coromoto shrine.",
             "Reuters", "CONFIRMED", "LEADER UNHURT")

    # --- pictured, row 2
    py2 = 670
    pic_cell(d, px, py2, pw, ph, 9, scene_uganda,
             "UGANDA · ROADS", "Bus and taxi collide, killing 10",
             "Bus swerved into a taxi at Nalutuntu, Kassanda, 09:50 local; 6 hurt.",
             "Police · Pearl Times", "CONFIRMED", "10 KILLED")
    pic_cell(d, px + 200, py2, pw, ph, 10, scene_football,
             "ENGLAND · FOOTBALL", "Chelsea beat 10-man Liverpool 3–0",
             "Caicedo, Emegha, Estêvão scored; Barcola sent off at 60'.",
             "Reuters", "CONFIRMED", "CHE 3–0 LIV")
    pic_cell(d, px + 400, py2, pw, ph, 11, scene_f1,
             "UAE · FORMULA 1", "Hadjar takes maiden F1 pole",
             "Hadjar, 22, took his first pole in Abu Dhabi, 1:23.956.",
             "F1 · PA", "CONFIRMED", "MAIDEN POLE")
    pic_cell(d, px + 600, py2, pw, ph, 12, scene_gaza,
             "GAZA · AID", "Storms flood 12 Gaza tent camps",
             "Floods hit 4,000+ people; WHO counts 570 meningitis cases.",
             "Anadolu · WHO", "CONFIRMED", "12 CAMPS FLOODED")
    pic_cell(d, px + 800, py2, pw, ph, 13, scene_tankers,
             "IRAN · GULF", "Iran says 5 tankers caught fire",
             "Guards: five tankers burned in Hormuz; no ships named, unverified.",
             "IRGC · AP", "CLAIM", "IRAN'S CLAIM")

    # --- bottom band: map + ALSO + TONIGHT
    by = 850
    draw_map(d, 15, by, 208, 116)
    d.text((236, by + 2), "ALSO ON SATURDAY 5 DECEMBER — 22 MORE",
           font=f_sans(10, True), fill=RED)
    also_l = [
        "14  Nigeria: Plateau raids toll rises to 62",
        "15  Italy: Meloni keynotes Atreju rally in Rome",
        "16  Bolivia: diesel strike hits day 6; roads blocked",
        "17  UAE: tanker hit off Fujairah; all 33 crew safe",
        "18  Indonesia: Hercules airlift flies Wamena out",
        "19  US: Nvidia delays its 10-Q, cites control flaws",
        "20  Chess: Gukesh draws game 8 vs Sindarov",
        "21  UK: MI6 chief warns of AI 'cognitive warfare'",
        "22  Vatican: Pope's concert for the poor; 8,000 attend",
        "23  US: Mangione asks for 25 yrs; 'not a hero'",
        "24  Nauru: HIV test rule for Fiji arrivals; WHO objects",
    ]
    also_r = [
        "25  Afghanistan: Kunar landslide kills 3, hurts 2",
        "26  S. Africa: KZN gales fell trees and ripped roofs",
        "27  Fr. Guiana: 'human zoo' dead buried after 134 yrs",
        "28  Myanmar: monks rally in Naypyitaw vs ICJ ruling",
        "29  Football: Jamaica face Canada in CONCACAF final",
        "30  Qatar: Doha Forum day 2; Guterres takes award",
        "31  India: SpiceJet halt, day 2; charters fly on",
        "32  Lebanon: 8 soldiers wounded, 13 arrested in Beirut",
        "33  US: Waltz named press secretary; starts 1 Jan",
        "34  Greece: tax portal offline 3 hrs after cyberattack",
        "35  US: friendly fire probed in F-16 loss (crash 4 Dec)",
    ]
    also_src_l = ["Reuters · BYM", "ANSA · Guardian", "Infobae · Reuters",
                  "UKMTO · Reuters", "Antara", "Nvidia filing", "FIDE",
                  "MI6 · Doha Forum", "Vatican News", "NPR", "ABC · WHO"]
    also_src_r = ["Xinhua", "SAWS · SABC", "AP", "Eleven Media", "CONCACAF",
                  "QNA · Doha News", "PTI · Reuters", "Reuters · Arab News",
                  "AP", "BBC", "Air & Space Forces"]
    ay = by + 18
    for i, (t, s) in enumerate(zip(also_l, also_src_l)):
        yy = ay + i * 9
        d.text((236, yy), t, font=f_sans(8, False), fill=INK)
        sw = d.textlength(s, font=f_sans(7, False))
        d.text((566 - sw, yy), s, font=f_sans(7, False), fill=GREY)
    for i, (t, s) in enumerate(zip(also_r, also_src_r)):
        yy = ay + i * 9
        d.text((576, yy), t, font=f_sans(8, False), fill=INK)
        sw = d.textlength(s, font=f_sans(7, False))
        d.text((1009 - sw, yy), s, font=f_sans(7, False), fill=GREY)

    # TONIGHT box
    tx, tw_ = 812, 197
    d.rectangle([tx, by, tx + tw_, by + 116], fill=NAVY, outline=NAVY, width=1)
    d.text((tx + 10, by + 6), "TONIGHT STILL TO COME", font=f_sans(10, True),
           fill=GOLD)
    d.line([tx + 10, by + 22, tx + tw_ - 10, by + 22], fill=GOLD, width=1)
    tonight = [
        ("Tonight", "Gambia result due; the IEC"),
        ("", "declares the winner."),
        ("13:00 UTC", "Abu Dhabi GP: Hadjar on pole;"),
        ("", "McLaren–Red Bull tied 456–456"),
        ("", "for 3rd in the constructors'."),
        ("Today", "Doha Forum closes after two"),
        ("", "days of talks on global trust."),
    ]
    ty = by + 28
    for tag, ln in tonight:
        if tag:
            d.text((tx + 10, ty), tag, font=f_sans(8, True), fill=GOLD)
            d.text((tx + 64, ty), ln, font=f_sans(8, False),
                   fill=(255, 255, 255))
        else:
            d.text((tx + 64, ty), ln, font=f_sans(8, False),
                   fill=(255, 255, 255))
        ty += 12

    # --- region bar
    ry = 970
    d.text((15, ry), "REGIONS:", font=f_sans(9, True), fill=RED)
    regions = [("MIDDLE EAST", 7), ("EUROPE", 7), ("AFRICA", 5),
               ("N. AMERICA", 5), ("SOUTH ASIA", 3), ("S. AMERICA", 3),
               ("SE ASIA", 2), ("SPACE", 1), ("OCEANIA", 1), ("CARIBBEAN", 1)]
    rx = 78
    for name, cnt in regions:
        lab = f"{name} {cnt}"
        w_ = d.textlength(lab, font=f_sans(8, True)) + 10
        d.rectangle([rx, ry - 2, rx + w_, ry + 12], fill=NAVY2)
        d.text((rx + 5, ry + 1), lab, font=f_sans(8, True),
               fill=(255, 255, 255))
        rx += w_ + 5

    # --- DATE CHECK strip
    d.rectangle([0, 984, W, 1006], fill=(250, 240, 225))
    dc = ("DATE CHECK — All 35 stories happened or were first reported Sat 5 Dec 2026 (UTC). NOT 5 DEC, LEFT OUT: "
          "F-16 crash (4 Dec) · RBI 6.00% (4 Dec) · US jobs −6,000 (4 Dec) · Fujian fire (4 Dec) · "
          "Sarov (3 Dec) · Çorum quake (3 Dec) · Myanmar Yangon/Mandalay marches (4 Dec) · Sri Lanka “355” (2025 fig.). "
          "Sudan toll is Sat’s statement on a Fri strike; Gambia has no winner yet; Myanmar: only Sat’s Naypyitaw rally.")
    dl = wrap(d, dc, f_sans(8, False), W - 30)
    text_block(d, 15, 986, dl[:2], f_sans(8, False), (60, 40, 20), 10)

    # --- footer legend
    d.rectangle([0, 1006, W, 1024], fill=NAVY)
    d.text((15, 1011), "HOW SURE:  ", font=f_sans(9, True), fill=GOLD)
    lx = 15 + d.textlength("HOW SURE:  ", font=f_sans(9, True))
    for lab, col in [("CONFIRMED 2+ outlets", GREEN),
                     ("OFFICIAL court / agency / data", BLUE),
                     ("REPORTED one outlet", (176, 130, 20)),
                     ("CLAIM one side, unverified", (150, 60, 60)),
                     ("TODAY scheduled 5 Dec", PURPLE)]:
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
