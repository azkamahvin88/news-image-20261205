#!/usr/bin/env python3
"""news-image-20261205 — draw entry.png by hand (PIL + DejaVu only).

Saturday 5 December 2026 world news in one image, 1024x1024.
No photos, no network, no clock. Every scene is drawn with PIL shapes.
Every fact was verified from primary reporting on 5 Dec 2026 (see STUDY.md).
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FDIR = "/usr/share/fonts/truetype/dejavu/"

def f(path, size):
    return ImageFont.truetype(FDIR + path, size)

SERIF_B = lambda s: f("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: f("DejaVuSerif.ttf", s)
SANS_B = lambda s: f("DejaVuSans-Bold.ttf", s)
SANS = lambda s: f("DejaVuSans.ttf", s)

NAVY = (13, 30, 58)
NAVY2 = (22, 46, 84)
GOLD = (201, 162, 39)
GOLD_L = (232, 196, 90)
RED = (172, 32, 32)
RED_L = (214, 74, 74)
PAPER = (250, 247, 240)
CREAM = (244, 238, 226)
INK = (22, 22, 22)
GRAY = (96, 96, 96)
LINE = (180, 172, 152)
SEA = (178, 205, 226)
LAND = (216, 203, 176)
TEAL = (18, 110, 110)

BADGE = {
    "OFFICIAL": ((18, 110, 60), (255, 255, 255)),
    "CONFIRMED": ((24, 84, 160), (255, 255, 255)),
    "REPORTED": ((176, 124, 12), (255, 255, 255)),
    "CLAIM": ((150, 30, 30), (255, 255, 255)),
    "TODAY": ((104, 58, 150), (255, 255, 255)),
}

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)


def chip(x, y, n, r=11):
    """small number chip, top-right of a panel"""
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=(255, 255, 255), width=2)
    text(x, y - r + 2, str(n), SANS_B(11), fill=(255, 255, 255), anchor="ma")


def badge(x, y, kind):
    bg, fg = BADGE[kind]
    w_ = d.textlength(kind, font=SANS_B(9)) + 10
    d.rounded_rectangle([x, y, x + w_, y + 14], radius=3, fill=bg)
    text(x + 5, y + 2, kind, SANS_B(9), fill=fg)
    return w_


def src(x, y, s, align="la"):
    text(x, y, s, SANS(8), fill=GRAY, anchor=align)


def sky(x, y, w_, h_, top, bot):
    for i in range(h_):
        t = i / max(1, h_ - 1)
        c = tuple(int(top[j] + (bot[j] - top[j]) * t) for j in range(3))
        d.line([(x, y + i), (x + w_, y + i)], fill=c)


def sun(x, y, r, col=(250, 200, 80)):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=(230, 170, 40), width=2)


def cloud(x, y, s, col=(255, 255, 255)):
    d.ellipse([x, y, x + 34 * s, y + 14 * s], fill=col)
    d.ellipse([x + 8 * s, y - 6 * s, x + 30 * s, y + 10 * s], fill=col)
    d.ellipse([x + 18 * s, y - 2 * s, x + 40 * s, y + 12 * s], fill=col)


# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 100], fill=NAVY)
d.rectangle([0, 100, W, 103], fill=GOLD)
text(512, 10, "T H E   W O R L D   I N   O N E   D A Y", SANS_B(15), fill=GOLD_L, anchor="ma")
text(512, 30, "Saturday 5 December 2026", SERIF_B(44), fill=(255, 255, 255), anchor="ma")
text(14, 84, "32 STORIES  ·  12 REGIONS  ·  18 DRAWN SCENES", SANS_B(9), fill=(170, 190, 220))
text(1010, 84, "BUILT 5 DEC 2026, ~18:00 UTC", SANS_B(9), fill=(170, 190, 220), anchor="ra")

# ---------------------------------------------------------------- subhead
d.rectangle([0, 103, W, 136], fill=RED)
text(512, 109, "MISSILES HIT KYIV AND KANIV  ·  GAMBIA VOTES  ·  MINE SIEGE IN PAKISTAN  ·  "
     "BITCOIN CRASHES  ·  MI6: 600,000+ DEAD  ·  TANKER HIT", SANS_B(12),
     fill=(255, 255, 255), anchor="ma")

# ---------------------------------------------------------------- numbers strip
NUMBERS = [
    ("148+", "DRONES & MISSILES — KYIV BARRAGE"),
    ("1.15M", "VOTERS — GAMBIA"),
    ("950", "RESCUED — REKO DIQ MINE"),
    ("4,000+", "HIT — GAZA FLOODS"),
    ("33", "CREW SAFE — FUJAIRAH TANKER"),
    ("365", "MIGRANTS — CANARY ISLANDS"),
]
nx = 8
for num, lab in NUMBERS:
    w_ = (W - 16 - 5 * 6) / 6
    d.rectangle([nx, 142, nx + w_, 178], fill=CREAM, outline=LINE, width=1)
    text(nx + w_ / 2, 146, num, SANS_B(20), fill=NAVY, anchor="ma")
    text(nx + w_ / 2, 168, lab, SANS_B(7), fill=GRAY, anchor="ma")
    nx += w_ + 6

# ---------------------------------------------------------------- heroes
HEROES = [
    dict(n=1, scene="dam",
         title="MISSILES HIT KYIV AND KANIV",
         body="148+ drones and missiles overnight; 4 killed. Ballistic missiles hit Kyiv "
              "and the Kaniv dam — its road shut.",
         why="WHY IT MATTERS: Traffic over the Kaniv dam was halted and gas sites were hit — "
             "the war's energy war, escalated.",
         source="Reuters · Kyiv Independent", badge="CONFIRMED"),
    dict(n=2, scene="ballot",
         title="GAMBIA VOTES BY MARBLE",
         body="1.15M voters choose among 7 candidates; Barrow seeks a third term. "
              "Results due Sunday.",
         why="WHY IT MATTERS: The first vote since parliament rejected a two-term limit — "
             "it decides how long one leader can rule.",
         source="Reuters · AP", badge="TODAY"),
    dict(n=3, scene="mine",
         title="MINE SIEGE IN PAKISTAN",
         body="Gunmen stormed the Reko Diq copper-gold camp, killing 5 and seizing about two "
              "dozen hostages, including Australians.",
         why="WHY IT MATTERS: 950 people were rescued — but a flagship foreign investment "
             "is now a hostage scene.",
         source="AP · Reuters", badge="CONFIRMED"),
]


def scene_ballot(x, y, w_, h_):
    sky(x, y, w_, h_, (150, 200, 140), (220, 235, 200))
    sun(x + 40, y + 22, 14)
    text(x + w_ / 2, y + 8, "1.15M VOTERS", SANS_B(12), fill=NAVY, anchor="ma")
    # voters queue on the left
    for i, px in enumerate([x + 34, x + 76, x + 118, x + 160]):
        col = [(30, 110, 60), (200, 60, 50), (40, 90, 160), (230, 180, 40)][i]
        d.ellipse([px - 11, y + 52, px + 11, y + 74], fill=(60, 50, 45))
        d.polygon([(px - 15, y + 74), (px, y + 60), (px + 15, y + 74),
                   (px + 15, y + h_ - 16), (px - 15, y + h_ - 16)], fill=col)
    # ballot box on the right
    bx0, bx1 = x + w_ - 118, x + w_ - 18
    d.rectangle([bx0, y + 62, bx1, y + h_ - 16], fill=(30, 110, 60))
    d.rectangle([bx0 - 6, y + 52, bx1 + 6, y + 62], fill=(22, 85, 45))
    d.rectangle([bx0 + 34, y + 54, bx1 - 34, y + 60], fill=(20, 20, 20))
    d.ellipse([bx0 + 42, y + 30, bx0 + 58, y + 46], fill=(255, 255, 255),
              outline=(150, 150, 150))
    d.text((bx0 + 50, y + 76), "VOTE", font=SANS_B(11), fill=(255, 255, 255), anchor="ma")


def scene_dam(x, y, w_, h_):
    sky(x, y, w_, h_, (90, 130, 180), (200, 215, 230))
    sun(x + w_ - 44, y + 24, 15, col=(250, 210, 110))
    # city skyline, Kyiv
    for bx, bw_, bh_ in [(x + 12, 30, 52), (x + 48, 24, 66), (x + 78, 34, 44),
                         (x + 118, 26, 60), (x + 150, 30, 48)]:
        d.rectangle([bx, y + 78 - bh_, bx + bw_, y + 78], fill=(70, 80, 100))
    # dam wall across the Dnipro
    d.rectangle([x, y + 78, x + w_, y + h_ - 18], fill=(150, 145, 135))
    for i in range(9):
        d.line([(x + 18 + i * 36, y + 78), (x + 18 + i * 36, y + h_ - 18)], fill=(120, 115, 105), width=2)
    # river below
    d.rectangle([x, y + h_ - 18, x + w_, y + h_], fill=(40, 90, 140))
    for i in range(5):
        d.line([(x + 10 + i * 66, y + h_ - 9), (x + 44 + i * 66, y + h_ - 9)], fill=(140, 200, 235), width=2)
    # explosion bursts over the dam
    for ex, ey, er in [(x + 90, y + 46, 20), (x + 210, y + 38, 24), (x + 270, y + 60, 14)]:
        for dx, dy in [(0, -er), (er, -er // 2), (er, er // 2), (0, er), (-er, er // 2), (-er, -er // 2)]:
            d.line([(ex, ey), (ex + dx, ey + dy)], fill=(255, 170, 40), width=3)
        d.ellipse([ex - 6, ey - 6, ex + 6, ey + 6], fill=(255, 220, 90))
    # smoke
    for sx, sy, sr in [(x + 60, y + 22, 14), (x + 180, y + 16, 18), (x + 250, y + 26, 12)]:
        d.ellipse([sx - sr, sy - sr // 2, sx + sr, sy + sr // 2], fill=(105, 105, 110))


def scene_mine(x, y, w_, h_):
    sky(x, y, w_, h_, (250, 210, 140), (240, 180, 110))
    sun(x + 48, y + 26, 18)
    # mountains
    d.polygon([(x, y + 90), (x + 70, y + 34), (x + 140, y + 90)], fill=(150, 105, 70))
    d.polygon([(x + 120, y + 90), (x + 210, y + 26), (x + w_, y + 90)], fill=(130, 90, 60))
    d.rectangle([x, y + 90, x + w_, y + h_], fill=(196, 150, 96))
    # camp buildings
    for bx, bw_, bh_, col in [(x + 30, 62, 34, (235, 225, 200)), (x + 100, 80, 44, (220, 205, 175)),
                              (x + 190, 56, 30, (235, 225, 200)), (x + 252, 70, 40, (210, 195, 165))]:
        d.rectangle([bx, y + h_ - 14 - bh_, bx + bw_, y + h_ - 14], fill=col)
        d.polygon([(bx - 4, y + h_ - 14 - bh_), (bx + bw_ / 2, y + h_ - 26 - bh_),
                   (bx + bw_ + 4, y + h_ - 14 - bh_)], fill=(120, 70, 45))
        d.rectangle([bx + bw_ / 2 - 6, y + h_ - 14 - 16, bx + bw_ / 2 + 6, y + h_ - 14], fill=(70, 50, 35))
    # fence
    for i in range(9):
        fx = x + 14 + i * 38
        d.line([(fx, y + h_ - 26), (fx, y + h_ - 8)], fill=(90, 70, 50), width=2)
    d.line([(x + 10, y + h_ - 22), (x + w_ - 10, y + h_ - 22)], fill=(90, 70, 50), width=2)
    # dust
    for dx, dy, dr in [(x + 90, y + 100, 12), (x + 210, y + 112, 16), (x + 280, y + 96, 10)]:
        d.ellipse([dx - dr, dy - dr // 2, dx + dr, dy + dr // 2], fill=(220, 190, 140))


hx = 8
for hero in HEROES:
    hw = 330
    d.rectangle([hx, 184, hx + hw, 430], fill=(255, 255, 255), outline=LINE, width=1)
    globals()["scene_" + hero["scene"]](hx + 1, 185, hw - 2, 138)
    chip(hx + hw - 16, 200, hero["n"])
    ty = 328
    for ln in wrap(hero["title"], SANS_B(15), hw - 16):
        text(hx + 8, ty, ln, SANS_B(15), fill=NAVY)
        ty += 18
    for ln in wrap(hero["body"], SANS(10), hw - 16):
        text(hx + 8, ty, ln, SANS(10))
        ty += 13
    ty += 2
    for ln in wrap(hero["why"], SANS(9), hw - 16):
        text(hx + 8, ty, ln, SANS(9), fill=(90, 40, 40))
        ty += 12
    badge(hx + 8, 412, hero["badge"])
    src(hx + hw - 8, 413, hero["source"], align="ra")
    hx += hw + 9

# ---------------------------------------------------------------- pictured grid
PICTURED = [
    dict(n=4, scene="bitcoin", title="BITCOIN CRASH DEEPENS",
         body="Crashed to $43,671 in an early flash sell-off; worst week since 2022.",
         source="CoinMetrics", badge="CONFIRMED"),
    dict(n=5, scene="tanker", title="TANKER HIT OFF FUJAIRAH",
         body="Unknown projectile struck MT Desh Viraat at 04:56 UTC; all 33 crew safe.",
         source="UKMTO", badge="CONFIRMED"),
    dict(n=6, scene="forum", title="MI6: 600,000+ RUSSIANS DEAD",
         body="Spy chief tells Doha Forum of 1.6M casualties; 50,000 a month.",
         source="CNN · AP", badge="OFFICIAL"),
    dict(n=7, scene="prison", title="FIRING SQUAD, TODAY",
         body="US Army set to execute Fort Hood gunman Nidal Hasan at 19:00 UTC.",
         source="AP", badge="TODAY"),
    dict(n=8, scene="plane", title="SPICEJET GROUNDS FLIGHTS",
         body="Cash-strapped carrier halts scheduled flights for six days; only 6 jets fly.",
         source="PTI · Reuters", badge="OFFICIAL"),
    dict(n=9, scene="flood", title="GAZA CAMPS FLOODED",
         body="Storms flood 12 tent camps; 4,000+ hit as meningitis spreads.",
         source="Anadolu · WHO", badge="CONFIRMED"),
    dict(n=10, scene="village", title="NIGERIA VILLAGE RAIDS",
         body="Gunmen raided Plateau villages for two days; 30+ killed, 1,000+ homes burnt.",
         source="Reuters", badge="REPORTED"),
    dict(n=11, scene="power", title="UKRAINE POWER CUTS",
         body="All-day cuts after grid strikes; Zaporizhzhia NPP on its 28th blackout.",
         source="Ukrenergo · IAEA", badge="OFFICIAL"),
    dict(n=12, scene="march", title="MACHADO & GONZÁLEZ MARCH",
         body="Exiled leaders rally together at Coromoto for Venezuela elections.",
         source="El País · Al Jazeera", badge="CONFIRMED"),
    dict(n=13, scene="strike", title="BOLIVIA STRIKE, DAY 6",
         body="Diesel-subsidy strike hits day six; highway blockades choke cities.",
         source="Infobae · Reuters", badge="REPORTED"),
    dict(n=14, scene="podium", title="MELONI AT ATREJU",
         body="Italian PM keynotes Rome's Atreju rally at the Circus Maximus.",
         source="ANSA · Guardian", badge="TODAY"),
    dict(n=15, scene="storm", title="KZN GALES BATTER COAST",
         body="Severe storms fell trees, ripped roofs along KwaZulu-Natal's coast.",
         source="SAWS · Citizen", badge="REPORTED"),
    dict(n=16, scene="racecar", title="F1: ABU DHABI QUALIFYING",
         body="Title decider: Norris, Verstappen and Piastri fight for pole.",
         source="F1", badge="TODAY"),
    dict(n=17, scene="rocket", title="SPACEX: NROL-132, 19:48 UTC",
         body="Falcon 9 to lift spy satellites from Vandenberg; booster on flight 21.",
         source="SpaceX", badge="TODAY"),
    dict(n=18, scene="football", title="16 SIDES PLAY WWC DECIDERS",
         body="Round 2 second legs settle Europe's Brazil 2027 berths.",
         source="UEFA · FIFA", badge="TODAY"),
]


def p_ballot(x, y, w_, h_):
    sky(x, y, w_, h_, (150, 200, 140), (220, 235, 200))
    d.rectangle([x + w_ / 2 - 34, y + h_ - 34, x + w_ / 2 + 34, y + h_ - 6], fill=(30, 110, 60))
    d.rectangle([x + w_ / 2 - 40, y + h_ - 40, x + w_ / 2 + 40, y + h_ - 30], fill=(22, 85, 45))
    d.rectangle([x + w_ / 2 - 12, y + h_ - 38, x + w_ / 2 + 12, y + h_ - 34], fill=(20, 20, 20))
    d.ellipse([x + w_ / 2 - 6, y + 8, x + w_ / 2 + 6, y + 20], fill=(255, 255, 255), outline=(150, 150, 150))
    d.text((x + w_ / 2, y + 26), "VOTE", font=SANS_B(9), fill=NAVY, anchor="ma")


def p_bitcoin(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(30, 30, 40))
    d.ellipse([x + w_ / 2 - 24, y + 4, x + w_ / 2 + 24, y + 52], fill=(247, 147, 26))
    d.text((x + w_ / 2, y + 12), "₿", font=SANS_B(26), fill=(255, 255, 255), anchor="ma")
    d.line([(x + w_ - 34, y + 8), (x + w_ - 14, y + 28), (x + w_ - 26, y + 28)], fill=(255, 80, 80), width=3)
    d.line([(x + w_ - 34, y + 8), (x + w_ - 14, y + 28)], fill=(255, 80, 80), width=3)
    d.line([(x + 12, y + 44), (x + 40, y + 30)], fill=(255, 80, 80), width=2)


def p_tanker(x, y, w_, h_):
    sky(x, y, w_, h_, (120, 170, 210), (190, 215, 235))
    d.rectangle([x, y + h_ - 22, x + w_, y + h_], fill=(28, 80, 120))
    d.polygon([(x + 18, y + h_ - 34), (x + w_ - 18, y + h_ - 34), (x + w_ - 34, y + h_ - 12),
               (x + 34, y + h_ - 12)], fill=(60, 60, 70))
    for i, col in enumerate([(200, 60, 50), (40, 120, 180), (240, 180, 40)]):
        d.rectangle([x + 34 + i * 44, y + h_ - 52, x + 72 + i * 44, y + h_ - 34], fill=col)
    d.ellipse([x + w_ - 60, y + 6, x + w_ - 40, y + 22], fill=(120, 120, 120))
    d.ellipse([x + w_ - 52, y + 12, x + w_ - 30, y + 30], fill=(100, 100, 100))
    d.polygon([(x + w_ - 44, y + 22), (x + w_ - 38, y + 6), (x + w_ - 30, y + 22)], fill=(255, 140, 0))


def p_forum(x, y, w_, h_):
    sky(x, y, w_, h_, (150, 190, 220), (220, 232, 242))
    for bx, bw_, bh_ in [(x + 16, 22, 34), (x + 44, 26, 46), (x + 76, 30, 40),
                         (x + 112, 24, 52), (x + 142, 26, 36), (x + 172, 18, 28)]:
        d.rectangle([bx, y + h_ - 6 - bh_, bx + bw_, y + h_ - 6], fill=(70, 90, 120))
    d.pieslice([x + w_ / 2 - 18, y + 2, x + w_ / 2 + 18, y + 30], 180, 360, fill=(190, 160, 90))


def p_prison(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(200, 190, 170))
    d.rectangle([x + 20, y + 10, x + w_ - 20, y + h_ - 6], fill=(150, 140, 125))
    for i in range(3):
        wx = x + 34 + i * 48
        d.rectangle([wx, y + 20, wx + 24, y + 38], fill=(40, 40, 45))
        d.line([(wx + 8, y + 20), (wx + 8, y + 38)], fill=(200, 200, 200), width=2)
        d.line([(wx + 16, y + 20), (wx + 16, y + 38)], fill=(200, 200, 200), width=2)
    d.rectangle([x + w_ / 2 - 14, y + h_ - 22, x + w_ / 2 + 14, y + h_ - 6], fill=(60, 50, 40))


def p_plane(x, y, w_, h_):
    sky(x, y, w_, h_, (150, 190, 220), (220, 232, 242))
    d.rectangle([x, y + h_ - 14, x + w_, y + h_], fill=(110, 110, 115))
    for i in range(5):
        d.rectangle([x + 12 + i * 38, y + h_ - 8, x + 30 + i * 38, y + h_ - 5], fill=(240, 220, 60))
    # parked plane, nose left
    d.ellipse([x + 30, y + 14, x + 150, y + 34], fill=(235, 235, 240))
    d.polygon([(x + 150, y + 18), (x + 176, y + 24), (x + 150, y + 30)], fill=(235, 235, 240))
    d.polygon([(x + 90, y + 14), (x + 104, y + 2), (x + 116, y + 14)], fill=(200, 40, 40))
    for i in range(5):
        d.rectangle([x + 44 + i * 18, y + 20, x + 54 + i * 18, y + 26], fill=(120, 170, 210))
    d.line([(x + w_ - 26, y + 4), (x + w_ - 10, y + 20)], fill=RED, width=4)
    d.line([(x + w_ - 10, y + 4), (x + w_ - 26, y + 20)], fill=RED, width=4)


def p_flood(x, y, w_, h_):
    sky(x, y, w_, h_, (120, 140, 170), (180, 195, 215))
    d.rectangle([x, y + h_ - 18, x + w_, y + h_], fill=(90, 130, 170))
    for tx, tw_ in [(x + 16, 44), (x + 76, 52), (x + 142, 40)]:
        d.polygon([(tx, y + h_ - 18), (tx + tw_ / 2, y + h_ - 44), (tx + tw_, y + h_ - 18)],
                  fill=(235, 230, 215))
        d.line([(tx + tw_ / 2, y + h_ - 44), (tx + tw_ / 2, y + h_ - 18)], fill=(150, 140, 120), width=2)
    for rx in (x + 30, x + 90, x + 150):
        d.line([(rx, y + 4), (rx - 4, y + 14)], fill=(200, 215, 235), width=2)
        d.line([(rx + 12, y + 8), (rx + 8, y + 18)], fill=(200, 215, 235), width=2)


def p_village(x, y, w_, h_):
    sky(x, y, w_, h_, (220, 170, 110), (245, 205, 150))
    d.rectangle([x, y + h_ - 12, x + w_, y + h_], fill=(150, 110, 70))
    for hx_, hw_ in [(x + 14, 46), (x + 74, 54), (x + 140, 44)]:
        d.rectangle([hx_, y + h_ - 34, hx_ + hw_, y + h_ - 12], fill=(120, 85, 50))
        d.polygon([(hx_ - 4, y + h_ - 34), (hx_ + hw_ / 2, y + h_ - 48), (hx_ + hw_ + 4, y + h_ - 34)],
                  fill=(90, 60, 35))
    for fx in (x + 30, x + 100, x + 160):
        d.polygon([(fx, y + h_ - 12), (fx + 8, y + h_ - 34), (fx + 16, y + h_ - 12)], fill=(255, 120, 20))
        d.polygon([(fx + 4, y + h_ - 12), (fx + 9, y + h_ - 24), (fx + 14, y + h_ - 12)], fill=(255, 190, 60))
    d.ellipse([x + w_ - 44, y + 6, x + w_ - 20, y + 26], fill=(110, 110, 110))


def p_power(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(22, 26, 44))
    for bx, bw_, bh_ in [(x + 14, 26, 26), (x + 48, 22, 34), (x + 76, 28, 22), (x + 110, 24, 30)]:
        d.rectangle([bx, y + h_ - 6 - bh_, bx + bw_, y + h_ - 6], fill=(50, 58, 80))
        for wy in range(2):
            d.rectangle([bx + 4, y + h_ - 6 - bh_ + 6 + wy * 10, bx + bw_ - 4,
                         y + h_ - 6 - bh_ + 10 + wy * 10], fill=(240, 200, 60))
    # pylon
    px = x + w_ - 34
    d.line([(px, y + 6), (px, y + h_ - 6)], fill=(180, 180, 190), width=3)
    d.line([(px - 14, y + 10), (px + 14, y + 10)], fill=(180, 180, 190), width=3)
    d.line([(px - 10, y + 18), (px + 10, y + 18)], fill=(180, 180, 190), width=2)
    d.polygon([(px - 22, y + 26), (px - 16, y + 34), (px - 20, y + 34), (px - 12, y + 44)],
              fill=(255, 220, 60))
    d.text((x + 10, y + 4), "ALL-DAY CUTS", font=SANS_B(8), fill=(255, 220, 60))


def p_march(x, y, w_, h_):
    sky(x, y, w_, h_, (170, 200, 225), (225, 235, 240))
    for i, px in enumerate([x + 20, x + 52, x + 84, x + 116, x + 148, x + 174]):
        col = [(200, 60, 50), (40, 90, 160), (230, 200, 40)][i % 3]
        d.ellipse([px - 6, y + h_ - 30, px + 6, y + h_ - 18], fill=(60, 50, 45))
        d.polygon([(px - 9, y + h_ - 18), (px, y + h_ - 28), (px + 9, y + h_ - 18),
                   (px + 9, y + h_ - 6), (px - 9, y + h_ - 6)], fill=col)
    d.rectangle([x + w_ / 2 - 52, y + 6, x + w_ / 2 + 52, y + 18], fill=(255, 255, 255),
                outline=(150, 150, 150))
    d.text((x + w_ / 2, y + 8), "ELECCIONES", font=SANS_B(8), fill=NAVY, anchor="ma")


def p_strike(x, y, w_, h_):
    sky(x, y, w_, h_, (190, 205, 220), (230, 235, 240))
    d.rectangle([x, y + h_ - 14, x + w_, y + h_], fill=(110, 110, 115))
    # bus
    d.rounded_rectangle([x + 20, y + 12, x + 120, y + h_ - 16], radius=6, fill=(40, 110, 180))
    for i in range(4):
        d.rectangle([x + 28 + i * 22, y + 18, x + 44 + i * 22, y + 26], fill=(180, 220, 240))
    d.ellipse([x + 34, y + h_ - 20, x + 46, y + h_ - 8], fill=(20, 20, 20))
    d.ellipse([x + 94, y + h_ - 20, x + 106, y + h_ - 8], fill=(20, 20, 20))
    # barrier
    d.rectangle([x + 132, y + 20, x + w_ - 12, y + 28], fill=(240, 200, 40))
    d.rectangle([x + 132, y + 20, x + w_ - 12, y + 28], outline=(0, 0, 0))
    for i in range(4):
        d.rectangle([x + 138 + i * 14, y + 20, x + 146 + i * 14, y + 28], fill=(0, 0, 0))
    d.line([(x + 140, y + 28), (x + 140, y + h_ - 14)], fill=(0, 0, 0), width=3)
    d.line([(x + w_ - 20, y + 28), (x + w_ - 20, y + h_ - 14)], fill=(0, 0, 0), width=3)


def p_podium(x, y, w_, h_):
    sky(x, y, w_, h_, (170, 190, 215), (225, 230, 238))
    # Roman columns / Circus Maximus hint
    for cx in (x + 18, x + 52, x + w_ - 64, x + w_ - 30):
        d.rectangle([cx, y + 10, cx + 12, y + h_ - 6], fill=(215, 210, 195))
        d.rectangle([cx - 2, y + 8, cx + 14, y + 12], fill=(200, 195, 180))
    d.polygon([(x + w_ / 2 - 46, y + h_ - 6), (x + w_ / 2 - 30, y + h_ - 30),
               (x + w_ / 2 + 30, y + h_ - 30), (x + w_ / 2 + 46, y + h_ - 6)], fill=(90, 40, 50))
    d.ellipse([x + w_ / 2 - 8, y + h_ - 44, x + w_ / 2 + 8, y + h_ - 30], fill=(60, 50, 45))
    d.line([(x + w_ / 2 + 4, y + h_ - 36), (x + w_ / 2 + 18, y + h_ - 44)], fill=(40, 40, 40), width=2)
    d.ellipse([x + w_ / 2 + 18, y + h_ - 48, x + w_ / 2 + 22, y + h_ - 44], fill=(40, 40, 40))


def p_storm(x, y, w_, h_):
    sky(x, y, w_, h_, (110, 125, 150), (170, 185, 205))
    d.ellipse([x + 20, y + 4, x + 80, y + 20], fill=(90, 95, 110))
    d.ellipse([x + 60, y + 10, x + 120, y + 26], fill=(80, 85, 100))
    for rx in (x + 30, x + 70, x + 110, x + 150):
        d.line([(rx, y + 26), (rx - 4, y + 36)], fill=(200, 215, 235), width=2)
    # fallen tree
    d.line([(x + 30, y + h_ - 8), (x + 110, y + h_ - 30)], fill=(90, 60, 35), width=5)
    d.ellipse([x + 104, y + h_ - 38, x + 130, y + h_ - 16], fill=(40, 110, 60))
    d.ellipse([x + 60, y + h_ - 26, x + 86, y + h_ - 6], fill=(50, 120, 65))
    d.rectangle([x + w_ - 40, y + h_ - 22, x + w_ - 14, y + h_ - 6], fill=(200, 200, 200))
    d.text((x + w_ - 27, y + h_ - 20), "!", font=SANS_B(12), fill=RED, anchor="ma")


def p_racecar(x, y, w_, h_):
    sky(x, y, w_, h_, (200, 170, 120), (240, 210, 160))
    d.rectangle([x, y + h_ - 16, x + w_, y + h_], fill=(70, 70, 75))
    for i in range(8):
        d.rectangle([x + 6 + i * 24, y + h_ - 9, x + 18 + i * 24, y + h_ - 6],
                    fill=(255, 255, 255) if i % 2 == 0 else (20, 20, 20))
    # F1 car
    d.polygon([(x + 30, y + 26), (x + 150, y + 22), (x + 172, y + 30), (x + 150, y + 34),
               (x + 40, y + 36)], fill=(200, 30, 40))
    d.polygon([(x + 84, y + 22), (x + 96, y + 8), (x + 112, y + 8), (x + 118, y + 22)], fill=(180, 20, 30))
    d.polygon([(x + 148, y + 20), (x + 168, y + 8), (x + 172, y + 20)], fill=(160, 15, 25))
    d.ellipse([x + 52, y + 30, x + 70, y + 44], fill=(20, 20, 20))
    d.ellipse([x + 126, y + 30, x + 144, y + 44], fill=(20, 20, 20))
    d.ellipse([x + 58, y + 34, x + 64, y + 40], fill=(150, 150, 150))
    d.ellipse([x + 132, y + 34, x + 138, y + 40], fill=(150, 150, 150))


def p_rocket(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(16, 22, 48))
    for sx, sy in [(x + 16, y + 8), (x + 50, y + 14), (x + 120, y + 6), (x + 160, y + 12), (x + 90, y + 4)]:
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    cx = x + w_ / 2
    d.polygon([(cx - 12, y + h_ - 14), (cx - 12, y + 14), (cx, y + 2), (cx + 12, y + 14),
               (cx + 12, y + h_ - 14)], fill=(240, 240, 245))
    d.polygon([(cx - 12, y + 34), (cx - 24, y + h_ - 16), (cx - 12, y + h_ - 22)], fill=(200, 40, 40))
    d.polygon([(cx + 12, y + 34), (cx + 24, y + h_ - 16), (cx + 12, y + h_ - 22)], fill=(200, 40, 40))
    d.ellipse([cx - 5, y + 18, cx + 5, y + 28], fill=(40, 90, 160))
    d.polygon([(cx - 6, y + h_ - 14), (cx, y + h_ - 2), (cx + 6, y + h_ - 14)], fill=(255, 170, 40))
    d.ellipse([cx - 10, y + h_ - 8, cx + 10, y + h_ - 2], fill=(255, 220, 120))


def p_football(x, y, w_, h_):
    sky(x, y, w_, h_, (120, 180, 110), (200, 230, 190))
    d.rectangle([x, y + h_ - 12, x + w_, y + h_], fill=(60, 140, 70))
    # goal
    d.rectangle([x + w_ / 2 - 56, y + 8, x + w_ / 2 + 56, y + h_ - 12], outline=(255, 255, 255), width=3)
    for gx in range(x + w_ // 2 - 56, x + w_ // 2 + 56, 14):
        d.line([(gx, y + 8), (gx, y + h_ - 12)], fill=(255, 255, 255), width=1)
    # ball
    d.ellipse([x + w_ / 2 - 13, y + h_ - 34, x + w_ / 2 + 13, y + h_ - 8], fill=(255, 255, 255),
              outline=(0, 0, 0))
    d.polygon([(x + w_ / 2 - 4, y + h_ - 28), (x + w_ / 2 + 4, y + h_ - 28),
               (x + w_ / 2 + 6, y + h_ - 20), (x + w_ / 2, y + h_ - 16),
               (x + w_ / 2 - 6, y + h_ - 20)], fill=(0, 0, 0))


SCENES = dict(ballot=p_ballot, bitcoin=p_bitcoin, tanker=p_tanker, forum=p_forum,
              prison=p_prison, plane=p_plane, flood=p_flood, village=p_village,
              power=p_power, march=p_march, strike=p_strike, podium=p_podium,
              storm=p_storm, racecar=p_racecar, rocket=p_rocket, football=p_football)


px0, py0, cw, ch, gx, gy = 12, 436, 195, 102, 6, 5
for i, p in enumerate(PICTURED):
    r, c = divmod(i, 5)
    x = px0 + c * (cw + gx)
    y = py0 + r * (ch + gy)
    d.rectangle([x, y, x + cw, y + ch], fill=(255, 255, 255), outline=LINE, width=1)
    SCENES[p["scene"]](x + 1, y + 1, cw - 2, 48)
    chip(x + cw - 13, y + 13, p["n"], r=10)
    ty = y + 52
    for ln in wrap(p["title"], SANS_B(10), cw - 12):
        text(x + 6, ty, ln, SANS_B(10), fill=NAVY)
        ty += 12
    for ln in wrap(p["body"], SANS(9), cw - 12)[:2]:
        text(x + 6, ty, ln, SANS(9))
        ty += 11
    src(x + cw - 6, y + ch - 11, p["source"], align="ra")
    badge(x + 6, y + ch - 14, p["badge"])

# ---------------------------------------------------------------- map + ALSO
d.rectangle([0, 756, W, 760], fill=LINE)
MAP_X, MAP_Y, MAP_W, MAP_H = 12, 764, 318, 146
d.rectangle([MAP_X, MAP_Y, MAP_X + MAP_W, MAP_Y + MAP_H], fill=SEA, outline=LINE, width=1)
text(MAP_X + 6, MAP_Y + 4, "WHERE IT HAPPENED", SANS_B(9), fill=NAVY)

CONTINENTS = {
    "NA": [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60), (-55, 47),
           (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16), (-105, 20), (-117, 33),
           (-125, 40), (-124, 48), (-135, 58), (-155, 58), (-165, 60)],
    "SA": [(-80, 10), (-75, 5), (-60, 0), (-50, 0), (-35, -8), (-40, -20), (-48, -28),
           (-58, -35), (-65, -41), (-70, -50), (-73, -40), (-75, -20), (-80, -5)],
    "EU": [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59), (18, 56),
           (21, 55), (28, 59), (30, 60), (30, 70), (25, 71), (18, 69), (12, 65), (5, 60),
           (-5, 58), (-10, 54), (-10, 43)],
    "AF": [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12),
           (51, 11), (48, 0), (40, -10), (35, -20), (32, -29), (25, -34), (18, -35),
           (15, -27), (12, -18), (9, -1), (-8, 4)],
    "AS": [(30, 70), (40, 68), (60, 70), (70, 72), (90, 75), (110, 76), (130, 72), (150, 70),
           (170, 66), (178, 65), (170, 60), (160, 55), (145, 50), (140, 40), (135, 35),
           (130, 33), (127, 35), (122, 30), (120, 25), (110, 20), (105, 10), (100, 8),
           (95, 15), (90, 22), (85, 20), (80, 10), (75, 8), (70, 20), (65, 25), (60, 25),
           (55, 26), (50, 29), (48, 30), (43, 35), (40, 36), (35, 36), (30, 36)],
    "OC": [(113, -22), (114, -30), (115, -35), (125, -32), (130, -32), (135, -35), (140, -38),
           (145, -38), (150, -37), (153, -27), (150, -22), (145, -15), (142, -11), (136, -12),
           (132, -11), (126, -14), (120, -20), (114, -22)],
}


def proj(lon, lat):
    return (MAP_X + 4 + (lon + 170) / 360 * (MAP_W - 8),
            MAP_Y + 16 + (75 - lat) / 130 * (MAP_H - 20))


for pts in CONTINENTS.values():
    d.polygon([proj(lo, la) for lo, la in pts], fill=LAND, outline=(160, 148, 120))

PINS = [(1, 30, 50), (2, -16, 13), (3, 62, 29), (5, 56, 25), (6, 51, 25),
        (7, -97, 31), (8, 77, 21), (9, 34, 31), (10, 8, 9), (11, 32, 49),
        (12, -66, 10), (13, -64, -17), (14, 12, 42), (15, 31, -29),
        (16, 54, 24), (17, -120, 34), (18, 10, 50)]
PIN_DX = {5: 6, 6: -6, 11: 4, 1: -4}
for n, lo, la in PINS:
    px, py = proj(lo, la)
    px += PIN_DX.get(n, 0)
    d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=(255, 255, 255), width=1)
    text(px, py - 5, str(n), SANS_B(7), fill=(255, 255, 255), anchor="ma")

ALSO = [
    (19, "Waltz named White House press secretary"),
    (20, "Zaporizhzhia: IAEA truce lets power repairs start"),
    (21, "Houthi missile hits Farasan pier, no hurt"),
    (22, "Aramco cuts January crude prices to Asia"),
    (23, "Taipei: Lai's bigger defence budget 'not provocation'"),
    (24, "Wadephul starts Pakistan-China trip"),
    (25, "Iran claims 3 tankers hit mines — unverified"),
    (26, "Canary Is: 365 migrants land overnight in 7 boats"),
    (27, "Sudan: RSF drone hits homes in Blue Nile state"),
    (28, "Karachi: first winter rain, 2 killed on the road"),
    (29, "Pacific: M6.1 quake in the East Pacific, no damage"),
    (30, "Kashmir: first snow of the season clears the smog"),
    (31, "Carney wins 2027 Charlemagne Prize"),
    (32, "Geneva: chess title rest day, Sindarov leads 5.5–3.5"),
]
text(342, 766, "ALSO ON 5 DECEMBER", SANS_B(11), fill=NAVY)
for i, (n, s) in enumerate(ALSO):
    col = 0 if i < 7 else 1
    row = i % 7
    ax = 342 + col * 338
    ay = 784 + row * 18
    text(ax, ay, f"{n}.", SANS_B(10), fill=RED)
    text(ax + 22, ay, s, SANS(10))

# ---------------------------------------------------------------- region bar
REGIONS = [("MIDDLE EAST", 6, (172, 32, 32)), ("EUROPE", 5, (18, 110, 60)),
           ("SOUTH ASIA", 4, (230, 120, 40)), ("E. EUROPE", 3, (180, 100, 30)),
           ("NORTH AMERICA", 3, (24, 84, 160)), ("WEST AFRICA", 2, (120, 80, 160)),
           ("OCEANIA", 2, (18, 110, 110)), ("S. AMERICA", 2, (60, 140, 60)),
           ("AFRICA", 2, (200, 90, 140)), ("GLOBAL", 1, (90, 90, 90)),
           ("E. ASIA", 1, (200, 120, 20)), ("SE ASIA", 1, (100, 60, 140))]
text(12, 916, "REGIONS:", SANS_B(10), fill=NAVY)
bx = 78
for name, cnt, col in REGIONS:
    w_ = cnt / 32 * 934
    d.rectangle([bx, 916, bx + w_, 928], fill=col)
    lab = f"{name} {cnt}" if w_ >= 62 else (str(cnt) if w_ >= 26 else "")
    if lab:
        fg = (255, 255, 255) if col not in ((200, 120, 20), (230, 120, 40)) else (30, 30, 30)
        text(bx + w_ / 2, 918, lab, SANS_B(7), fill=fg, anchor="ma")
    bx += w_

# ---------------------------------------------------------------- timeline
d.rectangle([0, 934, W, 954], fill=NAVY2)
text(12, 939, "TIMELINE (UTC)", SANS_B(10), fill=GOLD_L)
text(140, 939, "02:06 BTC $43,671  ·  04:56 Tanker hit off Fujairah  ·  08:00 Gambia polls open  ·  "
     "14:45 MI6 speech  ·  17:00 Gambia polls close  ·  19:00 Fort Hood due  ·  19:48 NROL-132 due",
     SANS(10), fill=(255, 255, 255))

# ---------------------------------------------------------------- footer: DATE CHECK + HOW SURE
d.rectangle([0, 958, W, 1024], fill=PAPER)
fy = 960
for ln in wrap("DATE CHECK — Built 5 Dec 2026, ~18:00 UTC. Every story happened or was first reported on "
               "Sat 5 Dec 2026. Gambia's result is due Sun 6 Dec — today is voting day; the 19:00 and 19:48 "
               "items are scheduled, not results.", SANS(8), 1000):
    text(12, fy, ln, SANS(8), fill=INK)
    fy += 10
for ln in wrap("LEFT OUT, NOT 5 DEC: F-16 Hormuz crash, US jobs −6,000, Bolton jailed, Fujian tunnel fire, "
               "Papua toll 64 (all 4 Dec) · Sarov blast (3 Dec) · Sydney 40°C heat (peaked Fri 4 Dec) · "
               "Sri Lanka “355” (DMC 1 Dec 2025; Cyclone Ditwah landed 28 Nov 2025).", SANS(8), 1000):
    text(12, fy, ln, SANS(8), fill=INK)
    fy += 10
for ln in wrap("HOW SURE:  OFFICIAL = government / institution statement  ·  CONFIRMED = two independent reports  ·  "
               "REPORTED = one trusted report  ·  CLAIM = one side alleges, not verified  ·  TODAY = scheduled today, outcome pending",
               SANS(8), 1000):
    text(12, fy, ln, SANS(8), fill=INK)
    fy += 10

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
