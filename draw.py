#!/usr/bin/env python3
"""Draw the make.fun news-image-20261206 front page: Sunday 6 December 2026.

All text is real text rendered with DejaVu fonts; every picture is drawn
with flat vector shapes by this script. Deterministic output: entry.png.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 242, 231)
PAPER2 = (255, 253, 247)
NAVY = (20, 38, 63)
NAVY2 = (28, 52, 84)
RED = (185, 28, 28)
RED_D = (150, 20, 20)
GOLD = (201, 162, 39)
INK = (17, 17, 17)
GREY = (90, 86, 78)
LINE = (200, 192, 172)
SKY = (214, 232, 240)
TAN = (222, 196, 138)
TAN2 = (205, 176, 118)
GREEN = (22, 120, 60)
ORANGE = (214, 110, 20)
PURPLE = (110, 60, 160)

FDIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SERIF_I = lambda s: font("DejaVuSerif-Italic.ttf", s) if os.path.exists(
    os.path.join(FDIR, "DejaVuSerif-Italic.ttf")) else font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
MONO = lambda s: font("DejaVuSansMono.ttf", s)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, x, y, text, fnt, max_w, fill=INK, lh=None, max_lines=None):
    lines = wrap(d, text, fnt, max_w)
    if max_lines:
        lines = lines[:max_lines]
    if lh is None:
        lh = int(fnt.size * 1.18)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def fit_font(text, name, max_w, start):
    """Largest size <= start whose rendered width fits max_w."""
    size = start
    while size > 10:
        f = font(name, size)
        if ImageDraw.Draw(Image.new("RGB", (8, 8))).textlength(text, font=f) <= max_w:
            return f
        size -= 1
    return font(name, 10)


BADGE_FILL = {"CLAIM": RED, "REPORTED": ORANGE, "CONFIRMED": GREEN,
              "OFFICIAL": NAVY, "TODAY": PURPLE}


def badge(d, x, y, label):
    f = SANS_B(11)
    w = int(d.textlength(label, font=f)) + 12
    d.rounded_rectangle([x, y, x + w, y + 16], radius=3, fill=BADGE_FILL[label])
    d.text((x + 6, y + 2), label, font=f, fill=(255, 255, 255))
    return w


def badge_right(d, right, y, label):
    """Draw badge ending at x=right; returns its left edge."""
    f = SANS_B(11)
    w = int(d.textlength(label, font=f)) + 12
    d.rounded_rectangle([right - w, y, right, y + 16], radius=3,
                        fill=BADGE_FILL[label])
    d.text((right - w + 6, y + 2), label, font=f, fill=(255, 255, 255))
    return right - w


def kicker_band(d, x, y, w, text, fill):
    f = SANS_B(11)
    d.rectangle([x, y, x + w, y + 18], fill=fill)
    d.text((x + 6, y + 3), text, font=f, fill=(255, 255, 255))


# ---------------------------------------------------------------- scenes
def scene_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(12, 22, 44))
    for sx, sy in [(8, 12), (40, 6), (90, 16), (140, 8), (190, 14), (215, 6)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
    d.ellipse([x + w - 46, y + 4, x + w - 22, y + 28], fill=(240, 230, 190))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(16, 44, 78))
    for wx in range(0, w, 34):
        d.arc([x + wx, y + h - 16, x + wx + 26, y + h - 2], 0, 180,
              fill=(120, 180, 220), width=2)
    for i, tx in enumerate([6, 78, 150]):
        bx, by = x + tx, y + h - 24
        d.rectangle([bx, by, bx + 62, by + 14], fill=(40, 40, 44))
        d.rectangle([bx + 8, by - 8, bx + 18, by], fill=(70, 70, 76))
        d.rectangle([bx + 40, by - 6, bx + 48, by], fill=(70, 70, 76))
        fx = bx + 26
        d.polygon([(fx, by - 8), (fx - 10, by - 22), (fx + 2, by - 16),
                   (fx + 10, by - 24), (fx + 16, by - 8)], fill=(255, 140, 0))
        d.polygon([(fx + 2, by - 6), (fx - 5, by - 18), (fx + 9, by - 19),
                   (fx + 12, by - 6)], fill=(255, 210, 60))
        d.ellipse([bx + 22, by - 30, bx + 42, by - 18], fill=(120, 120, 125))
        d.ellipse([bx + 30, by - 36, bx + 54, by - 24], fill=(100, 100, 105))


def scene_knesset(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 205))
    d.rectangle([x + 8, y + h - 34, x + w - 8, y + h - 18], fill=(150, 140, 118))
    d.rectangle([x + 30, y + h - 62, x + w - 30, y + h - 34], fill=(210, 198, 168))
    for cx in range(x + 40, x + w - 30, 26):
        d.rectangle([cx, y + h - 58, cx + 10, y + h - 34], fill=(150, 140, 118))
    d.polygon([(x + 30, y + h - 62), (x + w // 2, y + h - 84),
               (x + w - 30, y + h - 62)], fill=(190, 176, 140))
    d.rectangle([x + w // 2 - 10, y + h - 58, x + w // 2 + 10, y + h - 34],
                fill=(120, 100, 70))
    # clock at midnight
    cx, cy, r = x + w - 42, y + 26, 20
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255),
              outline=NAVY, width=3)
    d.line([cx, cy, cx, cy - r + 5], fill=NAVY, width=3)
    d.line([cx, cy, cx, cy - r + 5], fill=NAVY, width=3)
    d.text((cx - 14, cy + r + 2), "00:00", font=SANS_B(10), fill=RED)
    # seat bars 27-27 and 48 of 61
    bx, by = x + 10, y + 10
    d.rectangle([bx, by, bx + 96, by + 10], fill=(200, 200, 200))
    d.rectangle([bx, by, bx + 48, by + 10], fill=NAVY)
    d.rectangle([bx + 48, by, bx + 96, by + 10], fill=RED)
    d.text((bx, by + 12), "27-27", font=SANS_B(10), fill=INK)
    d.rectangle([bx, by + 28, bx + 96, by + 38], fill=(200, 200, 200))
    d.rectangle([bx, by + 28, bx + 75, by + 38], fill=GREEN)
    d.text((bx, by + 40), "48 of 61", font=SANS_B(10), fill=INK)


def scene_gambia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 228, 200))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(190, 170, 130))
    cols = [(220, 180, 40), (40, 110, 200), (200, 50, 50)]
    labels = ["49.0%", "29.8%", "15.1%"]
    for i, (c, lab) in enumerate(zip(cols, labels)):
        bx = x + 14 + i * 72
        d.rectangle([bx, y + 34, bx + 56, y + h - 14], fill=c)
        d.ellipse([bx - 2, y + 26, bx + 58, y + 40], fill=(255, 255, 255),
                  outline=(120, 120, 120))
        d.ellipse([bx + 20, y + 28, bx + 36, y + 38], fill=(60, 60, 60))
        d.text((bx + 6, y + h - 30), lab, font=SANS_B(11), fill=(255, 255, 255))
    # hand dropping a marble
    hx, hy = x + w - 46, y + 8
    d.ellipse([hx, hy, hx + 26, hy + 22], fill=(235, 190, 150))
    d.ellipse([hx + 8, hy + 22, hx + 20, hy + 34], fill=(235, 190, 150))
    d.ellipse([hx + 10, hy + 36, hx + 18, hy + 44], fill=(255, 255, 255),
              outline=(60, 60, 60))


def scene_azores(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 150, 170))
    d.polygon([(x, y + 44), (x + 90, y + 10), (x + 170, y + 38),
               (x + w, y + 22), (x + w, y + 60), (x, y + 60)], fill=(90, 130, 80))
    for hx in [14, 62, 110, 158, 198]:
        d.rectangle([x + hx, y + 26, x + hx + 34, y + 52], fill=(255, 255, 255),
                    outline=(180, 180, 180))
        d.polygon([(x + hx - 2, y + 26), (x + hx + 17, y + 14),
                   (x + hx + 36, y + 26)], fill=RED_D)
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(70, 110, 150))
    for wx in range(0, w, 30):
        d.arc([x + wx, y + h - 26, x + wx + 24, y + h - 12], 0, 180,
              fill=(200, 230, 250), width=2)
    # red car carried away, tilted
    cx, cy = x + 88, y + h - 34
    d.polygon([(cx, cy + 12), (cx + 58, cy + 4), (cx + 62, cy + 14),
               (cx + 4, cy + 22)], fill=RED)
    d.polygon([(cx + 14, cy + 2), (cx + 30, cy - 4), (cx + 44, cy + 2),
               (cx + 42, cy + 8)], fill=(180, 40, 40))
    d.ellipse([cx + 12, cy + 14, cx + 24, cy + 26], fill=(20, 20, 20))
    d.ellipse([cx + 40, cy + 10, cx + 52, cy + 22], fill=(20, 20, 20))


# ---------------------------------------------------------------- mid scenes
def scene_f1(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 24, 34))
    for i in range(6):
        for j in range(2):
            c = (255, 255, 255) if (i + j) % 2 == 0 else (20, 20, 20)
            d.rectangle([x + 8 + i * 12, y + 6 + j * 12, x + 20 + i * 12,
                         y + 18 + j * 12], fill=c)
    d.text((x + 88, y + 8), "P1", font=SANS_B(18), fill=GOLD)
    d.rectangle([x + 30, y + h - 22, x + w - 30, y + h - 12], fill=(200, 30, 30))
    d.polygon([(x + 60, y + h - 22), (x + 90, y + h - 30), (x + 130, y + h - 30),
               (x + 150, y + h - 22)], fill=(200, 30, 30))
    d.rectangle([x + w - 34, y + h - 30, x + w - 22, y + h - 12], fill=(200, 30, 30))
    for wx in (52, 168):
        d.ellipse([x + wx, y + h - 14, x + wx + 20, y + h + 4], fill=(10, 10, 10),
                  outline=(200, 200, 200))


def scene_markets(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 240, 235))
    cx, cy, r = x + 34, y + h // 2 + 2, 15
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255),
              outline=NAVY, width=2)
    d.line([cx, cy, cx, cy - 10], fill=NAVY, width=2)
    d.line([cx, cy, cx + 8, cy], fill=NAVY, width=2)
    pts = [(x + 60, y + h - 10), (x + 95, y + h - 18), (x + 125, y + h - 14),
           (x + 160, y + h - 26), (x + 195, y + h - 30), (x + 225, y + 12)]
    d.line(pts, fill=GREEN, width=3)
    d.polygon([(x + 225, y + 12), (x + 215, y + 14), (x + 223, y + 22)],
              fill=GREEN)


def scene_cyprus(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    d.rectangle([x + 20, y + 12, x + 70, y + h - 6], fill=(150, 110, 60))
    d.rectangle([x + 14, y + 6, x + 76, y + 14], fill=(120, 85, 45))
    d.rectangle([x + 40, y + 2, x + 50, y + 8], fill=(255, 255, 255),
                outline=NAVY)
    for i, px in enumerate([100, 128, 156, 184, 212]):
        d.ellipse([x + px, y + 8, x + px + 12, y + 20], fill=(235, 190, 150))
        d.polygon([(x + px - 2, y + 22), (x + px + 14, y + 22),
                   (x + px + 10, y + h - 4), (x + px + 2, y + h - 4)],
                  fill=[NAVY, RED, GREEN, (90, 60, 140), ORANGE][i])


def scene_doha(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 238))
    d.rectangle([x + 30, y + 16, x + w - 30, y + h - 6], fill=(250, 248, 240),
                outline=(150, 150, 150))
    d.polygon([(x + 30, y + 16), (x + w // 2, y + 2), (x + w - 30, y + 16)],
              fill=NAVY)
    for i, fx in enumerate([48, 84, 120, 156, 192]):
        d.rectangle([x + fx, y + 8, x + fx + 3, y + 26], fill=(80, 80, 80))
        d.rectangle([x + fx + 3, y + 8, x + fx + 20, y + 17],
                    fill=[RED, GREEN, NAVY, GOLD, PURPLE][i])
    d.text((x + w // 2 - 34, y + h - 16), "DOHA FORUM", font=SANS_B(10),
           fill=NAVY)


def scene_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 234, 220))
    bx, by, s = x + 14, y + 4, 9
    for r in range(4):
        for c in range(4):
            fill = (60, 40, 30) if (r + c) % 2 == 0 else (245, 235, 210)
            d.rectangle([bx + c * s, by + r * s, bx + (c + 1) * s,
                         by + (r + 1) * s], fill=fill)
    kx, ky = x + 78, y + 6
    d.ellipse([kx, ky, kx + 26, ky + 26], fill=(255, 255, 255), outline=GOLD,
              width=2)
    d.text((kx + 8, ky + 4), "K", font=SERIF_B(16), fill=INK)
    d.polygon([(x + 120, y + 8), (x + 132, y + 22), (x + 144, y + 8),
               (x + 156, y + 22), (x + 168, y + 8), (x + 180, y + 22),
               (x + 192, y + 8), (x + 204, y + 22), (x + 216, y + 8),
               (x + 216, y + 26), (x + 120, y + 26)], fill=GOLD)
    d.text((x + 120, y + h - 14), "5.5 - 3.5", font=SANS_B(11), fill=INK)


def scene_quake(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 246, 236))
    d.line([(x + 6, y + h // 2), (x + 40, y + h // 2), (x + 55, y + 6),
            (x + 70, y + h - 8), (x + 85, y + h // 2 - 6), (x + 100, y + h // 2),
            (x + 130, y + 10), (x + 145, y + h - 6), (x + 160, y + h // 2),
            (x + 200, y + h // 2), (x + 215, y + 12), (x + 228, y + h // 2)],
           fill=RED, width=2)
    px, py = x + w - 34, y + 8
    d.ellipse([px - 2, py - 2, px + 18, py + 18], fill=RED)
    d.ellipse([px + 4, py + 4, px + 12, py + 12], fill=(255, 255, 255))
    d.text((x + 8, y + h - 14), "M4.6", font=SANS_B(11), fill=INK)


def scene_sec(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 90, 50))
    for i in range(0, w, 24):
        d.line([x + i, y + h, x + i + 12, y], fill=(50, 120, 70), width=2)
    d.ellipse([x + 16, y + 8, x + 66, y + 30], fill=(120, 70, 30))
    d.line([x + 22, y + 12, x + 60, y + 26], fill=(255, 255, 255), width=2)
    d.line([x + 30, y + 9, x + 34, y + 28], fill=(255, 255, 255), width=1)
    d.line([x + 46, y + 9, x + 50, y + 28], fill=(255, 255, 255), width=1)
    d.rectangle([x + w - 92, y + 6, x + w - 10, y + 28], fill=(20, 20, 20))
    d.text((x + w - 84, y + 9), "34 - 17", font=SANS_B(14), fill=(255, 220, 80))


def scene_heat(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 238, 200))
    sx, sy = x + 26, y + 4
    for ang in range(0, 360, 45):
        import math
        x2 = sx + 16 + int(22 * math.cos(math.radians(ang)))
        y2 = sy + 16 + int(22 * math.sin(math.radians(ang)))
        d.line([sx + 16, sy + 16, x2, y2], fill=(255, 170, 0), width=3)
    d.ellipse([sx, sy, sx + 32, sy + 32], fill=(255, 200, 0),
              outline=(255, 150, 0), width=2)
    tx = x + 120
    d.rounded_rectangle([tx, y + 4, tx + 14, y + h - 6], radius=6,
                        fill=(255, 255, 255), outline=(150, 150, 150))
    d.rectangle([tx + 4, y + 12, tx + 10, y + h - 12], fill=RED)
    d.ellipse([tx - 3, y + h - 14, tx + 17, y + h + 2], fill=RED)
    d.text((tx + 24, y + 8), "40C", font=SANS_B(15), fill=RED_D)


# ---------------------------------------------------------------- data
LEADS = [
    dict(region="STRAIT OF HORMUZ", kick="LEAD 1", badge="CLAIM",
         scene=scene_hormuz,
         head="Iran says five oil tankers are on fire in Hormuz",
         body="IRGC navy says the ships ran crude on \u2018unauthorised routes\u2019 east of the strait; AP could not verify the claim.",
         why="A fifth of the world\u2019s oil moves through the strait.",
         src="Sources: Al Jazeera, AP, IRNA"),
    dict(region="ISRAEL", kick="LEAD 2", badge="TODAY",
         scene=scene_knesset,
         head="Eisenkot\u2019s deadline to oust Netanyahu",
         body="Eisenkot faces a Sunday-night deadline to form a government or seek a 14-day extension; Yashar has 27 seats, level with Likud, after 6 defections.",
         why="A deal could end Netanyahu\u2019s long rule.",
         src="Sources: Reuters, Times of Israel"),
    dict(region="THE GAMBIA", kick="LEAD 3", badge="REPORTED",
         scene=scene_gambia,
         head="Gambia counts its marbles: result due",
         body="One marble per voter, dropped in a drum per candidate; Barrow leads 49.0% with 18.9% counted at 03:00 GMT; Darboe 29.8%, Bensouda 15.1%; 1,146,474 registered.",
         why="A Barrow win means 15 years in power.",
         src="Sources: IEC, AP, Reuters"),
    dict(region="PORTUGAL", kick="LEAD 4", badge="CONFIRMED",
         scene=scene_azores,
         head="Floods sweep cars through Azores streets",
         body="Torrential rain swamps S\u00e3o Miguel island; cars carried down streets in videos shared overnight (00:21 UTC); 102 incidents reported.",
         why="Cars and streets swamped on the Azores\u2019 main island.",
         src="Sources: Al Jazeera, RTP"),
]

MIDS = [
    dict(no=5, region="THE GULF — F1", badge="TODAY", scene=scene_f1,
         head="Hadjar on pole as F1 finale lights up Abu Dhabi",
         body="Hadjar took his first F1 pole (1:23.956); lights out 13:00 UTC.",
         src="Reuters, FIA"),
    dict(no=6, region="N. AMERICA — MARKETS", badge="OFFICIAL", scene=scene_markets,
         head="Wall Street goes 23-hour trading from Sunday 9 p.m. ET",
         body="Nasdaq and NYSE Arca start 23-hours-a-day trading, five days a week.",
         src="Nasdaq, NYSE"),
    dict(no=7, region="EUROPE — CYPRUS", badge="TODAY", scene=scene_cyprus,
         head="Northern Cyprus votes twice in one day",
         body="227,642 voters elect 50 MPs and local officials; CTP near a majority.",
         src="Anadolu, CNA"),
    dict(no=8, region="MIDDLE EAST — DIPLOMACY", badge="TODAY", scene=scene_doha,
         head="Doha Forum\u2019s final day",
         body="6,750 people from 126 countries close the \u2018Redefining Global Trust\u2019 talks.",
         src="Gulf Times, Al Jazeera"),
    dict(no=9, region="WESTERN EUROPE — CHESS", badge="TODAY", scene=scene_chess,
         head="Sindarov two points from the chess crown",
         body="Game 10 vs Gukesh, Geneva 14:00 GMT; Sindarov leads 5\u00bd\u20133\u00bd; first to 7\u00bd wins.",
         src="FIDE, ChessBase"),
    dict(no=10, region="E. ASIA — JAPAN", badge="CONFIRMED", scene=scene_quake,
         head="M4.6 quake near Amami islands",
         body="Struck 05:28 JST Sunday (20:28 UTC Sat); no tsunami warning.",
         src="USGS"),
    dict(no=11, region="N. AMERICA — SPORT", badge="CONFIRMED", scene=scene_sec,
         head="Georgia beat Texas 34\u201317 for SEC title",
         body="Bulldogs win a third straight SEC title; No. 1 Playoff seed.",
         src="AP"),
    dict(no=12, region="OCEANIA — AUSTRALIA", badge="CONFIRMED", scene=scene_heat,
         head="Australia bakes above 40\u00b0C",
         body="Tasmania back-burns a bushfire before severe winds; Sydney heat eases.",
         src="ABC Australia, BOM"),
]

ALSO = [
    "Gaza: storm floods 20,000 tents (BBC)",
    "Beirut protest; 80 troops hurt (WaPo)",
    "US: China space test \u2018brazen\u2019 (NYT)",
    "AI found encryption flaws (OpenAI)",
    "India: 7 states ratify quota (TOI)",
    "Snooker final: Trump v Wu Yize (BBC)",
    "US South: tornado threat (NWS)",
    "Bitcoin $43,168 at 00:10 UTC (NYT)",
    "Ukraine: EBRD anti-graft drive (ST)",
    "Sudan: army vows to respect UN (AA)",
    "Ethiopia: secession reform (ENA)",
    "CIA: Iran to lose all oil revenue (ST)",
    "Pentagon: $58.3bn gap (DoD)",
    "NFL: Purdy starts for 49ers (ESPN)",
    "Spain: Constitution Day at 48 (El Pa\u00eds)",
    "Finland: 109 years independent (HS)",
    "Spurs v Arsenal derby, 16:30 GMT (PL)",
    "Newcastle v Sunderland derby (Sky)",
    "Hanukkah: third candle lit (JTA)",
    "Singapore: StanChart outage (CNA)",
    "SpaceX: 32 OneWeb sats (Eutelsat)",
]

NUMBERS = [
    ("5", "tankers ablaze, Iran claims"),
    ("27\u201327", "seats each: Yashar, Likud"),
    ("48 of 61", "seats, Eisenkot\u2019s bloc"),
    ("227,642", "N. Cyprus voters"),
    ("49.0%", "Barrow leads, 18.9% counted"),
    ("$43,168", "Bitcoin, Sun 00:10 UTC"),
]

TIMELINE = ("SUNDAY IN UTC   Sat 20:28 Amami quake (Sun JST)  \u00b7  00:01 IRGC tanker claim  "
            "\u00b7  00:21 Azores flood videos  \u00b7  03:00 Gambia count  \u00b7  08:00 N. Cyprus polls open  "
            "\u00b7  13:00 F1 finale lights out  \u00b7  22:00 Eisenkot deadline")

DATECHECK = ("LEFT OUT \u2014 big stories of 4\u20135 Dec, NOT Sunday news:  Fort Hood firing-squad "
             "execution (Sat)  \u00b7  Reko Diq mine attack, 8 killed (Sat)  \u00b7  US F-16 lost near Hormuz, "
             "pilot rescued (Fri)  \u00b7  Jikeng tunnel fire, 26 dead (Fri)  \u00b7  Waltz named press "
             "secretary (Fri)  \u00b7  Gambia voted Saturday \u2014 only the count is Sunday  \u00b7  "
             "Putin met Modi in New Delhi (Fri)  \u00b7  TSMC broke ground on Arizona fab (4 Dec).")

FOOTER = ("HOW SURE:  OFFICIAL = from the authority  \u00b7  CONFIRMED = several outlets  \u00b7  "
          "REPORTED = one outlet  \u00b7  CLAIM = one side, unverified  \u00b7  TODAY = scheduled for Sunday.   "
          "Every story happened, was first reported, or is scheduled on Sunday 6 December 2026 (any time zone). "
          "All drawings are original, not photos.")


# ---------------------------------------------------------------- map
def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y, x + w, y + h], outline=LINE)
    mx, my, mw, mh = x + 6, y + 4, w - 12, h - 8

    def P(pts):
        return [(mx + px * mw, my + py * mh) for px, py in pts]

    continents = [
        [(0.02, 0.18), (0.10, 0.06), (0.20, 0.08), (0.26, 0.16), (0.24, 0.28),
         (0.18, 0.34), (0.12, 0.30), (0.06, 0.26)],
        [(0.26, 0.04), (0.30, 0.03), (0.31, 0.09), (0.27, 0.10)],
        [(0.20, 0.42), (0.27, 0.40), (0.30, 0.48), (0.27, 0.62), (0.22, 0.70),
         (0.19, 0.58), (0.18, 0.48)],
        [(0.47, 0.10), (0.52, 0.06), (0.57, 0.10), (0.56, 0.16), (0.51, 0.18),
         (0.47, 0.15)],
        [(0.46, 0.24), (0.54, 0.22), (0.60, 0.28), (0.59, 0.40), (0.54, 0.52),
         (0.49, 0.46), (0.46, 0.34)],
        [(0.58, 0.06), (0.72, 0.04), (0.86, 0.08), (0.96, 0.14), (0.94, 0.24),
         (0.86, 0.30), (0.78, 0.26), (0.70, 0.30), (0.64, 0.24), (0.58, 0.16)],
        [(0.82, 0.62), (0.90, 0.60), (0.95, 0.66), (0.90, 0.72), (0.83, 0.70)],
    ]
    for c in continents:
        d.polygon(P(c), fill=TAN, outline=TAN2)
    for ix, iy in [(0.82, 0.32), (0.86, 0.34), (0.79, 0.36)]:
        d.ellipse([mx + ix * mw - 3, my + iy * mh - 2, mx + ix * mw + 3,
                   my + iy * mh + 2], fill=TAN)
    pins = {1: (0.655, 0.185), 2: (0.625, 0.155), 3: (0.455, 0.30),
            4: (0.415, 0.155), 5: (0.685, 0.22), 6: (0.17, 0.16),
            7: (0.585, 0.13), 8: (0.65, 0.25), 9: (0.505, 0.125),
            10: (0.875, 0.22), 11: (0.12, 0.29), 12: (0.93, 0.68)}
    for n, (px, py) in pins.items():
        cx, cy = mx + px * mw, my + py * mh
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED,
                  outline=(255, 255, 255), width=1)
        f = SANS_B(10)
        tw = d.textlength(str(n), font=f)
        d.text((cx - tw / 2, cy - 7), str(n), font=f, fill=(255, 255, 255))
    # Gulf zoom inset (bottom-left, clear of all pins)
    ix, iy, iw, ih = x + 6, y + h - 66, 172, 60
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=(255, 253, 247),
                outline=NAVY, width=1)
    d.text((ix + 6, iy + 3), "GULF ZOOM", font=SANS_B(10), fill=NAVY)
    d.polygon([(ix + 20, iy + 40), (ix + 60, iy + 22), (ix + 120, iy + 26),
               (ix + 150, iy + 44), (ix + 110, iy + 54), (ix + 50, iy + 52)],
              fill=TAN)
    zpins = {1: (92, 32), 2: (58, 28), 5: (120, 38), 8: (102, 48)}
    for n, (px, py) in zpins.items():
        cx, cy = ix + px, iy + py
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED,
                  outline=(255, 255, 255), width=1)
        f = SANS_B(9)
        tw = d.textlength(str(n), font=f)
        d.text((cx - tw / 2, cy - 6), str(n), font=f, fill=(255, 255, 255))


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    M = 10
    CW = W - 2 * M  # 1004

    # 1. kicker strip
    d.rectangle([0, 0, W, 20], fill=NAVY)
    kf = SANS_B(11)
    kt = "THE WORLD ON ONE PAGE  \u00b7  EVERY ITEM DATED  \u00b7  NEWS OF SUNDAY, IN ANY TIME ZONE"
    d.text(((W - d.textlength(kt, font=kf)) / 2, 4), kt, font=kf, fill=GOLD)

    # 2. masthead
    d.rectangle([0, 20, W, 112], fill=NAVY)
    title = "Sunday 6 December 2026"
    tf = fit_font(title, "DejaVuSerif-Bold.ttf", 1000, 92)
    d.text(((W - d.textlength(title, font=tf)) / 2, 30), title, font=tf,
           fill=(255, 255, 255))
    d.line([M, 112, W - M, 112], fill=GOLD, width=2)
    # sub-headline (red italic) left, red stat box right
    sub = ("Iran claims five tankers ablaze in Hormuz  \u00b7  Eisenkot\u2019s midnight deadline  "
           "\u00b7  Azores floods  \u00b7  Gambia counts marbles")
    sf = SERIF_I(14)
    draw_wrapped(d, M, 122, sub, sf, 780, fill=RED, lh=17, max_lines=1)
    d.rectangle([W - M - 208, 116, W - M, 150], fill=RED)
    d.text((W - M - 198, 119), "DATED STORIES  33", font=SANS_B(13),
           fill=(255, 255, 255))
    d.text((W - M - 198, 136), "6 CONTINENTS \u00b7 10 FIELDS", font=SANS_B(11),
           fill=(255, 235, 200))

    # 3. timeline strip
    d.rectangle([0, 150, W, 186], fill=(30, 30, 34))
    draw_wrapped(d, M, 154, TIMELINE, SANS(12), CW, fill=(240, 240, 235),
                 lh=15, max_lines=2)

    # 4. numbers strip
    bw = (CW - 5 * 8) // 6
    for i, (num, cap) in enumerate(NUMBERS):
        bx = M + i * (bw + 8)
        d.rectangle([bx, 192, bx + bw, 242], fill=PAPER2, outline=LINE)
        nf = SANS_B(22)
        d.text((bx + (bw - d.textlength(num, font=nf)) / 2, 193), num,
               font=nf, fill=RED)
        draw_wrapped(d, bx + 4, 220, cap, SANS(10), bw - 8, fill=GREY, lh=11,
                     max_lines=2)

    # 5. four leads
    lw = (CW - 3 * 8) // 4
    ly, lhgt = 248, 256
    for i, lead in enumerate(LEADS):
        lx = M + i * (lw + 8)
        d.rectangle([lx, ly, lx + lw, ly + lhgt], fill=PAPER2, outline=LINE)
        lead["scene"](d, lx + 1, ly + 1, lw - 2, 64)
        kicker_band(d, lx + 1, ly + 65, lw - 2,
                    "%s  \u00b7  %s" % (lead["kick"], lead["region"]), NAVY)
        y = ly + 86
        y = draw_wrapped(d, lx + 6, y, lead["head"], SERIF_B(20), lw - 12,
                         fill=INK, lh=22, max_lines=3)
        y = draw_wrapped(d, lx + 6, y + 3, lead["body"], SANS(13), lw - 12,
                         fill=(40, 40, 40), lh=14, max_lines=5)
        y = draw_wrapped(d, lx + 6, y + 3, "WHY IT MATTERS: " + lead["why"],
                         SANS_B(11), lw - 12, fill=NAVY, lh=12, max_lines=2)
        d.text((lx + 6, ly + lhgt - 15), lead["src"], font=SANS(9), fill=GREY)
        badge_right(d, lx + lw - 6, ly + lhgt - 17, lead["badge"])

    # 6. eight mid cards, 4 x 2
    mw_ = (CW - 3 * 8) // 4
    my0, mhgt = 510, 128
    for r in range(2):
        for c in range(4):
            mid = MIDS[r * 4 + c]
            mx = M + c * (mw_ + 8)
            my = my0 + r * (mhgt + 6)
            d.rectangle([mx, my, mx + mw_, my + mhgt], fill=PAPER2,
                        outline=LINE)
            mid["scene"](d, mx + 1, my + 1, mw_ - 2, 30)
            kicker_band(d, mx + 1, my + 31, mw_ - 2,
                        "%d  \u00b7  %s" % (mid["no"], mid["region"]), NAVY2)
            y = my + 52
            y = draw_wrapped(d, mx + 6, y, mid["head"], SERIF_B(15), mw_ - 12,
                             fill=INK, lh=16, max_lines=2)
            y = draw_wrapped(d, mx + 6, y + 1, mid["body"], SANS(11), mw_ - 12,
                             fill=(40, 40, 40), lh=12, max_lines=2)
            d.text((mx + 6, my + mhgt - 14), mid["src"], font=SANS(9),
                   fill=GREY)
            badge_right(d, mx + mw_ - 6, my + mhgt - 16, mid["badge"])

    # 7. bottom: map left, ALSO list right
    by0, bhgt = 778, 162
    d.rectangle([M, by0, M + 498, by0 + bhgt], fill=PAPER2, outline=LINE)
    d.text((M + 8, by0 + 4), "WHERE SUNDAY HAPPENED  \u00b7  pins = story nos.",
           font=SANS_B(12), fill=NAVY)
    draw_map(d, M + 6, by0 + 22, 486, bhgt - 28)
    ax0 = M + 506
    d.rectangle([ax0, by0, ax0 + 498, by0 + bhgt], fill=PAPER2, outline=LINE)
    d.text((ax0 + 8, by0 + 4), "ALSO ON SUNDAY 6 DECEMBER",
           font=SANS_B(12), fill=NAVY)
    d.line([ax0 + 8, by0 + 20, ax0 + 490, by0 + 20], fill=RED, width=2)
    colw = 242
    for ci in range(2):
        cx = ax0 + 6 + ci * (colw + 6)
        cy = by0 + 26
        for j in range(11 if ci == 0 else 10):
            n = 13 + ci * 11 + j
            item = ALSO[n - 13]
            txt = "%d  %s" % (n, item)
            cy = draw_wrapped(d, cx, cy, txt, SANS(11), colw, fill=INK,
                              lh=12, max_lines=1)
            cy += 1

    # 8. date check box
    dy0 = 946
    d.rectangle([M, dy0, W - M, dy0 + 42], outline=RED, width=2, fill=(253, 240, 240))
    draw_wrapped(d, M + 8, dy0 + 4, DATECHECK, SANS(11), CW - 16, fill=INK,
                 lh=12, max_lines=3)

    # 9. footer
    draw_wrapped(d, M, 992, FOOTER, SANS(10), CW, fill=GREY, lh=12,
                 max_lines=2)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    size = os.path.getsize(out)
    print("entry.png", img.size, size, "bytes")
    if size > 1048576:
        img.convert("P", palette=Image.ADAPTIVE, colors=256).save(out,
                                                                  optimize=True)
        print("quantized:", os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
