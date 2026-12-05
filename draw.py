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
text(14, 84, "34 STORIES  ·  12 REGIONS  ·  18 DRAWN SCENES", SANS_B(9), fill=(170, 190, 220))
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
    # road across the dam top, shut: barrier stripes
    d.rectangle([x, y + 78, x + w_, y + 84], fill=(60, 60, 65))
    for i in range(6):
        d.rectangle([x + 12 + i * 52, y + 78, x + 28 + i * 52, y + 84],
                    fill=(255, 220, 60) if i % 2 == 0 else (220, 40, 40))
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
    dict(n=15, scene="missile", title="HOUTHI MISSILE DOWNED",
         body="Coalition downs a Houthi missile and drone aimed at Riyadh.",
         source="Reuters · Al Jazeera", badge="CONFIRMED"),
    dict(n=16, scene="racecar", title="F1: ABU DHABI QUALIFYING",
         body="Title decider: Norris, Verstappen and Piastri fight for pole.",
         source="F1", badge="TODAY"),
    dict(n=17, scene="rocket", title="SPACEX: NROL-132, 19:48 UTC",
         body="Falcon 9 to lift spy satellites from Vandenberg; booster on flight 21.",
         source="SpaceX", badge="TODAY"),
    dict(n=18, scene="hercules", title="HERCULES AIRLIFT: WAMENA",
         body="TNI flies 3 Hercules to evacuate Wamena residents; 6 sorties, free.",
         source="Antara · jawawa.id", badge="CONFIRMED"),
]


def p_ballot(x, y, w_, h_):
    sky(x, y, w_, h_, (150, 200, 140), (220, 235, 200))
    sun(x + 28, y + 14, 11)
    for i, px in enumerate([x + 22, x + 52, x + 82, x + 112]):
        col = [(30, 110, 60), (200, 60, 50), (40, 90, 160), (230, 180, 40)][i]
        d.ellipse([px - 8, y + 28, px + 8, y + 44], fill=(60, 50, 45))
        d.polygon([(px - 11, y + 44), (px, y + 34), (px + 11, y + 44),
                   (px + 11, y + h_ - 6), (px - 11, y + h_ - 6)], fill=col)
    d.rectangle([x + w_ - 58, y + 30, x + w_ - 8, y + h_ - 6], fill=(30, 110, 60))
    d.rectangle([x + w_ - 62, y + 24, x + w_ - 4, y + 30], fill=(22, 85, 45))
    d.rectangle([x + w_ - 42, y + 25, x + w_ - 24, y + 29], fill=(20, 20, 20))
    d.ellipse([x + w_ - 40, y + 10, x + w_ - 26, y + 24], fill=(255, 255, 255),
              outline=(150, 150, 150))
    d.text((x + w_ - 33, y + 38), "VOTE", font=SANS_B(8), fill=(255, 255, 255), anchor="ma")


def p_bitcoin(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(20, 24, 40))
    for i in range(4):
        d.line([(x + 8, y + 12 + i * 12), (x + w_ - 8, y + 12 + i * 12)],
               fill=(45, 50, 70), width=1)
    d.ellipse([x + 14, y + 8, x + 58, y + 52], fill=(247, 147, 26))
    d.text((x + 36, y + 30), "B", font=SANS_B(24), fill=(255, 255, 255), anchor="mm")
    d.line([(x + 66, y + 14), (x + 96, y + 30), (x + 118, y + 24),
            (x + 146, y + 44), (x + w_ - 10, y + 52)], fill=(255, 60, 60), width=3)
    d.polygon([(x + w_ - 10, y + 52), (x + w_ - 20, y + 46), (x + w_ - 20, y + 58)],
              fill=(255, 60, 60))
    d.text((x + 6, y + h_ - 12), "$43,671", font=SANS_B(9), fill=(255, 220, 90), anchor="la")


def p_tanker(x, y, w_, h_):
    sky(x, y, w_, h_, (235, 200, 150), (250, 225, 185))
    d.rectangle([x, y + h_ * 0.62, x + w_, y + h_], fill=(30, 80, 130))
    for i in range(4):
        d.line([(x + 8 + i * 46, y + h_ - 10), (x + 38 + i * 46, y + h_ - 10)],
               fill=(140, 200, 235), width=2)
    d.rectangle([x + 18, y + 22, x + w_ - 18, y + 38], fill=(90, 30, 25))
    d.rectangle([x + 30, y + 12, x + 52, y + 22], fill=(200, 200, 200))
    d.line([(x + 41, y + 12), (x + 41, y + 4)], fill=(60, 60, 60), width=2)
    d.rectangle([x + w_ - 52, y + 16, x + w_ - 34, y + 22], fill=(240, 240, 240))
    for sx, sy, sr in [(x + 44, y + 8, 9), (x + 58, y + 4, 11), (x + 74, y + 8, 8)]:
        d.ellipse([sx - sr, sy - sr // 2, sx + sr, sy + sr // 2], fill=(90, 90, 95))
    for fx, fy in [(x + 40, y + 20), (x + 52, y + 16), (x + 64, y + 21)]:
        d.polygon([(fx, fy - 7), (fx + 4, fy), (fx - 4, fy)], fill=(255, 120, 30))
    d.text((x + 6, y + h_ - 12), "33 SAFE", font=SANS_B(8), fill=(255, 255, 255), anchor="la")


def p_forum(x, y, w_, h_):
    sky(x, y, w_, h_, (70, 60, 90), (140, 120, 150))
    d.rectangle([x, y + h_ - 16, x + w_, y + h_], fill=(40, 35, 50))
    for i, fx in enumerate([x + 16, x + 46, x + 76, x + 106, x + 136, x + 162]):
        d.line([(fx, y + h_ - 16), (fx, y + 22)], fill=(200, 200, 200), width=2)
        d.rectangle([fx - 6, y + 8, fx + 6, y + 22],
                    fill=[(180, 30, 30), (30, 90, 160), (240, 200, 40),
                          (30, 110, 60), (120, 60, 140), (200, 90, 30)][i])
    d.rectangle([x + w_ / 2 - 26, y + 26, x + w_ / 2 + 26, y + h_ - 16], fill=(90, 60, 40))
    d.rectangle([x + w_ / 2 - 32, y + 20, x + w_ / 2 + 32, y + 26], fill=(70, 45, 30))
    d.ellipse([x + w_ / 2 - 7, y + 6, x + w_ / 2 + 7, y + 20], fill=(200, 160, 120))
    d.rectangle([x + w_ / 2 - 9, y + 20, x + w_ / 2 + 9, y + 26], fill=(30, 30, 30))
    d.text((x + 6, y + h_ - 14), "DOHA", font=SANS_B(8), fill=(255, 220, 120))


def p_prison(x, y, w_, h_):
    sky(x, y, w_, h_, (50, 55, 80), (110, 110, 130))
    sun(x + w_ - 22, y + 12, 8, col=(220, 220, 220))
    d.rectangle([x, y + h_ - 18, x + w_, y + h_], fill=(35, 35, 40))
    d.rectangle([x + 12, y + 22, x + w_ - 12, y + h_ - 18], fill=(120, 120, 125))
    for i in range(5):
        d.rectangle([x + 20 + i * 30, y + 28, x + 30 + i * 30, y + h_ - 18],
                    fill=(70, 70, 75))
    d.rectangle([x + w_ - 34, y + 8, x + w_ - 14, y + h_ - 18], fill=(90, 90, 95))
    d.polygon([(x + w_ - 38, y + 8), (x + w_ - 10, y + 8), (x + w_ - 24, y - 2)],
              fill=(60, 60, 65))
    d.line([(x + w_ - 24, y + 6), (x + 30, y + h_ - 10)], fill=(255, 240, 160), width=2)
    d.text((x + 6, y + 4), "19:00 UTC", font=SANS_B(8), fill=(255, 240, 160))


def p_plane(x, y, w_, h_):
    sky(x, y, w_, h_, (170, 205, 235), (225, 240, 250))
    d.rectangle([x, y + h_ - 14, x + w_, y + h_], fill=(90, 90, 95))
    for i in range(6):
        d.line([(x + 10 + i * 30, y + h_ - 7), (x + 22 + i * 30, y + h_ - 7)],
               fill=(255, 220, 60), width=2)
    d.ellipse([x + 22, y + 12, x + w_ - 22, y + 34], fill=(240, 240, 245),
              outline=(150, 150, 155))
    d.polygon([(x + w_ - 30, y + 14), (x + w_ - 8, y + 4), (x + w_ - 8, y + 22)],
              fill=(220, 60, 50))
    d.polygon([(x + 26, y + 34), (x + 40, y + 44), (x + 46, y + 34)], fill=(200, 200, 205))
    for i in range(4):
        d.ellipse([x + 44 + i * 22, y + 20, x + 52 + i * 22, y + 28], fill=(60, 120, 180))
    d.rectangle([x + 8, y + h_ - 30, x + 52, y + h_ - 14], fill=(160, 150, 130))
    d.text((x + 6, y + 4), "6 DAYS", font=SANS_B(8), fill=(120, 30, 20), anchor="la")


def p_flood(x, y, w_, h_):
    sky(x, y, w_, h_, (120, 140, 160), (190, 200, 210))
    for i in range(8):
        d.line([(x + 10 + i * 22, y + 4), (x + 4 + i * 22, y + 18)],
               fill=(200, 215, 230), width=1)
    d.rectangle([x, y + h_ * 0.55, x + w_, y + h_], fill=(90, 140, 180))
    for tx in [x + 14, x + 66, x + 118]:
        d.polygon([(tx, y + 18), (tx + 26, y + 18), (tx + 13, y + 4)], fill=(240, 235, 210))
        d.rectangle([tx + 2, y + 18, tx + 24, y + h_ * 0.55], fill=(210, 200, 170))
    for i in range(5):
        d.line([(x + 8 + i * 36, y + h_ - 8), (x + 30 + i * 36, y + h_ - 8)],
               fill=(180, 220, 245), width=2)
    d.text((x + 6, y + h_ - 12), "12 CAMPS", font=SANS_B(8), fill=(255, 255, 255), anchor="la")


def p_village(x, y, w_, h_):
    sky(x, y, w_, h_, (230, 190, 140), (245, 220, 180))
    d.rectangle([x, y + h_ - 12, x + w_, y + h_], fill=(140, 100, 60))
    for hx in [x + 10, x + 62, x + 114]:
        d.polygon([(hx, y + 30), (hx + 20, y + 30), (hx + 10, y + 16)], fill=(120, 80, 40))
        d.rectangle([hx + 2, y + 30, hx + 18, y + h_ - 12], fill=(180, 140, 90))
    for sx, sy, sr in [(x + 40, y + 10, 9), (x + 96, y + 6, 11), (x + 150, y + 10, 9)]:
        d.ellipse([sx - sr, sy - sr // 2, sx + sr, sy + sr // 2], fill=(80, 80, 85))
    for fx, fy in [(x + 46, y + 28), (x + 102, y + 24), (x + 156, y + 28)]:
        d.polygon([(fx, fy - 8), (fx + 5, fy), (fx - 5, fy)], fill=(255, 120, 30))
    d.text((x + 6, y + h_ - 12), "30+ KILLED", font=SANS_B(8), fill=(255, 255, 255), anchor="la")


def p_power(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(25, 28, 45))
    for i in range(30):
        d.ellipse([x + (i * 37) % w_, y + (i * 17) % 20, x + (i * 37) % w_ + 2,
                   y + (i * 17) % 20 + 2], fill=(220, 220, 240))
    for hx in [x + 14, x + 70, x + 126]:
        d.rectangle([hx, y + 34, hx + 34, y + h_ - 8], fill=(50, 50, 70))
        d.polygon([(hx - 3, y + 34), (hx + 17, y + 22), (hx + 37, y + 34)], fill=(35, 35, 55))
        d.rectangle([hx + 6, y + 42, hx + 12, y + 48], fill=(255, 220, 90))
        d.rectangle([hx + 22, y + 42, hx + 28, y + 48], fill=(40, 40, 50))
    d.line([(x + 30, y + 8), (x + 30, y + 34)], fill=(120, 120, 130), width=2)
    d.line([(x + 18, y + 12), (x + 42, y + 12)], fill=(120, 120, 130), width=2)
    d.line([(x + 24, y + 18), (x + 36, y + 18)], fill=(120, 120, 130), width=2)
    d.polygon([(x + 30, y + 6), (x + 34, y + 12), (x + 30, y + 12), (x + 34, y + 18),
               (x + 28, y + 12), (x + 32, y + 12)], fill=(255, 220, 60))
    d.text((x + 6, y + h_ - 12), "ALL-DAY CUTS", font=SANS_B(8), fill=(255, 220, 90), anchor="la")


def p_march(x, y, w_, h_):
    sky(x, y, w_, h_, (150, 200, 230), (220, 235, 245))
    d.rectangle([x, y + h_ - 10, x + w_, y + h_], fill=(120, 120, 115))
    for i, px in enumerate([x + 20, x + 48, x + 76, x + 104, x + 132, x + 160]):
        col = [(200, 60, 50), (40, 90, 160), (230, 180, 40), (30, 110, 60),
               (120, 60, 140), (200, 60, 50)][i]
        d.ellipse([px - 8, y + 30, px + 8, y + 46], fill=(60, 50, 45))
        d.polygon([(px - 11, y + 46), (px, y + 36), (px + 11, y + 46),
                   (px + 11, y + h_ - 10), (px - 11, y + h_ - 10)], fill=col)
    for fx in [x + 30, x + 90, x + 150]:
        d.line([(fx, y + 14), (fx, y + 34)], fill=(80, 80, 80), width=2)
        d.polygon([(fx, y + 14), (fx + 16, y + 19), (fx, y + 24)],
                  fill=[(255, 220, 0), (0, 90, 180), (220, 40, 40)][[x + 30, x + 90, x + 150].index(fx)])
    d.text((x + w_ / 2, y + 4), "ELECCIONES", font=SANS_B(9), fill=NAVY, anchor="ma")


def p_strike(x, y, w_, h_):
    sky(x, y, w_, h_, (200, 210, 220), (235, 240, 245))
    d.rectangle([x, y + h_ - 14, x + w_, y + h_], fill=(70, 70, 75))
    for i in range(5):
        d.line([(x + 8 + i * 36, y + h_ - 7), (x + 26 + i * 36, y + h_ - 7)],
               fill=(255, 220, 60), width=2)
    for tx in [x + 12, x + 82]:
        d.rectangle([tx, y + 22, tx + 52, y + h_ - 14], fill=(40, 90, 160))
        d.rectangle([tx + 40, y + 14, tx + 52, y + 22], fill=(200, 200, 205))
        d.ellipse([tx + 8, y + h_ - 20, tx + 16, y + h_ - 12], fill=(20, 20, 20))
        d.ellipse([tx + 36, y + h_ - 20, tx + 44, y + h_ - 12], fill=(20, 20, 20))
    for bx in [x + 150, x + 164]:
        d.rectangle([bx, y + h_ - 26, bx + 10, y + h_ - 14], fill=(220, 60, 40))
        d.rectangle([bx + 2, y + h_ - 30, bx + 8, y + h_ - 26], fill=(200, 200, 200))
    d.text((x + w_ / 2, y + 4), "DAY 6", font=SANS_B(9), fill=(180, 30, 20), anchor="ma")


def p_podium(x, y, w_, h_):
    sky(x, y, w_, h_, (240, 220, 190), (250, 240, 220))
    for cx in [x + 18, x + 58, x + 98, x + 138, x + 168]:
        d.rectangle([cx - 6, y + 12, cx + 6, y + h_ - 20], fill=(230, 225, 210))
        d.rectangle([cx - 10, y + 8, cx + 10, y + 12], fill=(220, 210, 190))
        d.rectangle([cx - 10, y + h_ - 20, cx + 10, y + h_ - 16], fill=(220, 210, 190))
    d.rectangle([x + w_ / 2 - 22, y + 34, x + w_ / 2 + 22, y + h_ - 12], fill=(120, 70, 40))
    d.rectangle([x + w_ / 2 - 28, y + 28, x + w_ / 2 + 28, y + 34], fill=(90, 50, 30))
    d.ellipse([x + w_ / 2 - 7, y + 12, x + w_ / 2 + 7, y + 26], fill=(200, 160, 120))
    d.rectangle([x + w_ / 2 - 9, y + 26, x + w_ / 2 + 9, y + 32], fill=(30, 30, 35))
    for i, px in enumerate([x + 16, x + 40, x + 146, x + 168]):
        d.ellipse([px - 6, y + h_ - 20, px + 6, y + h_ - 8], fill=(60, 50, 45))
    d.text((x + w_ / 2, y + h_ - 10), "ATREJU", font=SANS_B(7), fill=(255, 255, 255), anchor="ma")


def p_missile(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(18, 22, 45))
    for i in range(24):
        d.ellipse([x + (i * 41) % w_, y + (i * 13) % 22, x + (i * 41) % w_ + 2,
                   y + (i * 13) % 22 + 2], fill=(220, 220, 240))
    for bx, bw_, bh_ in [(x + 8, 26, 30), (x + 40, 20, 40), (x + 66, 30, 24),
                         (x + 102, 22, 36), (x + 130, 28, 28), (x + 162, 18, 34)]:
        d.rectangle([bx, y + h_ - 8 - bh_, bx + bw_, y + h_ - 8], fill=(45, 45, 65))
        for wy in range(2):
            d.rectangle([bx + 5, y + h_ - 8 - bh_ + 6 + wy * 12, bx + 10,
                         y + h_ - 8 - bh_ + 11 + wy * 12], fill=(255, 220, 90))
    d.line([(x + 30, y + 6), (x + 70, y + 16), (x + 110, y + 30), (x + 138, y + 42)],
           fill=(255, 200, 80), width=2)
    for ex, ey, er in [(x + 138, y + 42, 10), (x + 150, y + 30, 7)]:
        for dx, dy in [(0, -er), (er, -er // 2), (er, er // 2), (0, er),
                       (-er, er // 2), (-er, -er // 2)]:
            d.line([(ex, ey), (ex + dx, ey + dy)], fill=(255, 170, 40), width=2)
        d.ellipse([ex - 4, ey - 4, ex + 4, ey + 4], fill=(255, 220, 90))
    d.text((x + 6, y + 4), "3RD NIGHT", font=SANS_B(8), fill=(255, 220, 90))


def p_hercules(x, y, w_, h_):
    sky(x, y, w_, h_, (170, 200, 220), (225, 235, 245))
    d.polygon([(x + 8, y + 30), (x + 30, y + 26), (x + 60, y + 22), (x + 90, y + 22),
               (x + 110, y + 26), (x + 130, y + 30), (x + 150, y + 34), (x + 168, y + 38)],
              fill=(120, 140, 120))
    d.rectangle([x, y + h_ - 12, x + w_, y + h_], fill=(90, 90, 95))
    for i in range(5):
        d.line([(x + 10 + i * 36, y + h_ - 6), (x + 28 + i * 36, y + h_ - 6)],
               fill=(255, 220, 60), width=2)
    d.ellipse([x + 24, y + 18, x + w_ - 24, y + 40], fill=(150, 155, 160),
              outline=(110, 115, 120))
    d.polygon([(x + w_ - 32, y + 20), (x + w_ - 10, y + 8), (x + w_ - 10, y + 30)],
              fill=(130, 135, 140))
    for px in [x + 52, x + 78, x + 104, x + 130]:
        d.line([(px, y + 14), (px, y + 44)], fill=(90, 95, 100), width=2)
        d.line([(px - 6, y + 22), (px + 6, y + 36)], fill=(90, 95, 100), width=2)
    for i in range(3):
        d.ellipse([x + 56 + i * 20, y + 26, x + 62 + i * 20, y + 32], fill=(60, 120, 180))
    for i, px in enumerate([x + 20, x + 38, x + 56]):
        d.ellipse([px - 5, y + h_ - 22, px + 5, y + h_ - 12], fill=(60, 50, 45))
        d.rectangle([px - 6, y + h_ - 12, px + 6, y + h_ - 2],
                    fill=[(200, 60, 50), (40, 90, 160), (230, 180, 40)][i])
    d.text((x + 6, y + h_ - 12), "3 PLANES", font=SANS_B(8), fill=(255, 255, 255), anchor="la")


def p_racecar(x, y, w_, h_):
    sky(x, y, w_, h_, (200, 220, 240), (240, 245, 250))
    d.rectangle([x, y + 10, x + w_, y + 26], fill=(60, 60, 70))
    for i in range(8):
        d.rectangle([x + 8 + i * 22, y + 14, x + 16 + i * 22, y + 22],
                    fill=(255, 220, 90) if i % 2 else (40, 40, 50))
    d.rectangle([x, y + h_ - 16, x + w_, y + h_], fill=(70, 70, 75))
    for i in range(6):
        d.line([(x + 8 + i * 30, y + h_ - 8), (x + 24 + i * 30, y + h_ - 8)],
               fill=(255, 255, 255), width=2)
    d.polygon([(x + 30, y + 34), (x + 95, y + 30), (x + 130, y + 36), (x + 128, y + 46),
               (x + 40, y + 48)], fill=(200, 30, 30))
    d.polygon([(x + 95, y + 30), (x + 118, y + 26), (x + 130, y + 36)], fill=(160, 20, 20))
    d.ellipse([x + 44, y + 42, x + 60, y + 52], fill=(20, 20, 20))
    d.ellipse([x + 104, y + 42, x + 120, y + 52], fill=(20, 20, 20))
    d.ellipse([x + 48, y + 45, x + 56, y + 49], fill=(180, 180, 185))
    d.ellipse([x + 108, y + 45, x + 116, y + 49], fill=(180, 180, 185))
    for i in range(3):
        d.line([(x + 8 + i * 8, y + 38), (x + 20 + i * 8, y + 38)], fill=(255, 255, 255), width=2)
    d.text((x + 6, y + h_ - 12), "POLE", font=SANS_B(8), fill=(255, 255, 255), anchor="la")


def p_rocket(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(15, 20, 45))
    for i in range(24):
        d.ellipse([x + (i * 43) % w_, y + (i * 11) % 24, x + (i * 43) % w_ + 2,
                   y + (i * 11) % 24 + 2], fill=(220, 220, 240))
    d.rectangle([x + w_ / 2 - 14, y + h_ - 12, x + w_ / 2 + 14, y + h_], fill=(90, 90, 100))
    d.rectangle([x + w_ / 2 - 7, y + 8, x + w_ / 2 + 7, y + 40], fill=(240, 240, 245))
    d.polygon([(x + w_ / 2 - 7, y + 8), (x + w_ / 2, y - 2), (x + w_ / 2 + 7, y + 8)],
              fill=(220, 60, 50))
    d.polygon([(x + w_ / 2 - 7, y + 30), (x + w_ / 2 - 16, y + 44), (x + w_ / 2 - 7, y + 40)],
              fill=(220, 60, 50))
    d.polygon([(x + w_ / 2 + 7, y + 30), (x + w_ / 2 + 16, y + 44), (x + w_ / 2 + 7, y + 40)],
              fill=(220, 60, 50))
    d.ellipse([x + w_ / 2 - 4, y + 14, x + w_ / 2 + 4, y + 22], fill=(60, 120, 180))
    for fx, fy in [(x + w_ / 2 - 4, y + 44), (x + w_ / 2 + 2, y + 48), (x + w_ / 2 - 1, y + 52)]:
        d.polygon([(fx, fy - 6), (fx + 4, fy), (fx - 4, fy)], fill=(255, 170, 40))
    for sx, sy, sr in [(x + w_ / 2 - 22, y + h_ - 8, 8), (x + w_ / 2 + 20, y + h_ - 6, 10)]:
        d.ellipse([sx - sr, sy - sr // 2, sx + sr, sy + sr // 2], fill=(180, 180, 190))
    d.text((x + 6, y + 4), "19:48 UTC", font=SANS_B(8), fill=(255, 220, 90))


def p_football(x, y, w_, h_):
    sky(x, y, w_, h_, (60, 140, 80), (120, 200, 130))
    d.rectangle([x, y + 8, x + w_, y + 26], fill=(50, 50, 60))
    for i in range(14):
        d.ellipse([x + 6 + i * 13, y + 12, x + 12 + i * 13, y + 18],
                  fill=[(240, 240, 240), (220, 60, 50), (40, 90, 160), (230, 180, 40)][i % 4])
    d.rectangle([x, y + 26, x + w_, y + h_], fill=(40, 160, 70))
    for i in range(4):
        d.line([(x + 10 + i * 46, y + 34), (x + 40 + i * 46, y + 34)],
               fill=(220, 240, 220), width=1)
    d.ellipse([x + w_ / 2 - 42, y + 30, x + w_ / 2 + 42, y + h_ - 6],
              outline=(255, 255, 255), width=2)
    d.line([(x + w_ / 2, y + 30), (x + w_ / 2, y + h_ - 6)], fill=(255, 255, 255), width=2)
    d.ellipse([x + w_ / 2 - 14, y + h_ - 26, x + w_ / 2 + 14, y + h_ - 6],
              fill=(255, 255, 255), outline=(40, 40, 40))
    d.polygon([(x + w_ / 2 - 6, y + h_ - 22), (x + w_ / 2 + 2, y + h_ - 18),
               (x + w_ / 2 - 2, y + h_ - 10), (x + w_ / 2 - 8, y + h_ - 14)],
              fill=(30, 30, 30))
    d.text((x + w_ / 2, y + 2), "16 SIDES", font=SANS_B(8), fill=(255, 255, 255), anchor="ma")


SCENES = {"ballot": p_ballot, "bitcoin": p_bitcoin, "tanker": p_tanker, "forum": p_forum,
          "prison": p_prison, "plane": p_plane, "flood": p_flood, "village": p_village,
          "power": p_power, "march": p_march, "strike": p_strike, "podium": p_podium,
          "missile": p_missile, "hercules": p_hercules, "racecar": p_racecar,
          "rocket": p_rocket, "football": p_football}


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
        (12, -66, 10), (13, -64, -17), (14, 12, 42), (15, 47, 25),
        (16, 54, 24), (17, -120, 34), (18, 139, -4)]
PIN_DX = {5: 8, 6: 0, 15: -8, 11: 4, 1: -4}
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
    (33, "KZN: gales batter the coast, trees down"),
    (34, "16 sides play WWC deciders, incl. Ukraine–England"),
]
text(342, 766, "ALSO ON 5 DECEMBER", SANS_B(11), fill=NAVY)
for i, (n, s) in enumerate(ALSO):
    col = i // 8
    row = i % 8
    ax = 342 + col * 338
    ay = 784 + row * 14
    text(ax, ay, f"{n}.", SANS_B(10), fill=RED)
    text(ax + 22, ay, s, SANS(10))

# ---------------------------------------------------------------- region bar
REGIONS = [("MIDDLE EAST", 7, (172, 32, 32)), ("EUROPE", 5, (18, 110, 60)),
           ("SOUTH ASIA", 4, (230, 120, 40)), ("E. EUROPE", 3, (180, 100, 30)),
           ("NORTH AMERICA", 3, (24, 84, 160)), ("WEST AFRICA", 2, (120, 80, 160)),
           ("OCEANIA", 3, (18, 110, 110)), ("S. AMERICA", 2, (60, 140, 60)),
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
text(140, 939, "00:29 Riyadh downed  ·  02:06 BTC $43,671  ·  04:56 Tanker hit  ·  08:00 polls open  ·  "
     "14:45 MI6 speech  ·  17:00 polls close  ·  19:00 Fort Hood due  ·  19:48 NROL-132 due",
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
