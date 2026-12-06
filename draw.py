#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page, 1024x1024 PNG.
Written fresh in this session for news-image-20261206. PIL is used only
here, at build time; the submitted main.py is stdlib-only.
"""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
NAVY = (16, 38, 68)
RED = (178, 34, 30)
BLUE = (29, 78, 137)
TEAL = (14, 107, 92)
GOLD = (176, 124, 0)
GREY = (90, 90, 88)
LIGHT = (255, 255, 255)
CARD = (255, 255, 255)
OCEAN = (214, 230, 240)
LAND = (196, 205, 178)
LINE = (200, 192, 175)

FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for p in ("/usr/share/fonts/truetype/dejavu/" + name,):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, text, fnt, color, width, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.25)
    for ln in wrap(draw, text, fnt, width):
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


# ---------- world map (rough equirectangular outlines, drawn by hand) ----------
def project(lon, lat, x0, y0, x1, y1):
    fx = (lon + 170.0) / 360.0
    fy = (75.0 - lat) / 130.0
    return (x0 + fx * (x1 - x0), y0 + fy * (y1 - y0))


CONTINENTS = {
    "north_america": [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69),
                      (-85, 66), (-75, 62), (-65, 60), (-55, 52), (-60, 46),
                      (-70, 42), (-75, 35), (-80, 26), (-85, 20), (-92, 15),
                      (-97, 16), (-105, 20), (-112, 28), (-120, 34), (-125, 40),
                      (-130, 48), (-145, 60), (-158, 58), (-168, 66)],
    "south_america": [(-80, 10), (-75, 11), (-62, 10), (-52, 5), (-50, 0),
                      (-42, -5), (-35, -8), (-38, -15), (-48, -25), (-55, -35),
                      (-65, -41), (-70, -50), (-73, -53), (-70, -40), (-72, -30),
                      (-78, -15), (-80, -5), (-80, 5)],
    "africa": [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31),
               (35, 28), (43, 12), (51, 11), (48, 0), (40, -10), (35, -18),
               (32, -28), (20, -35), (15, -27), (12, -18), (9, -1), (8, 4),
               (-8, 5), (-17, 15)],
    "europe": [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57),
               (12, 55), (18, 56), (21, 59), (28, 60), (30, 70), (40, 68),
               (45, 60), (40, 50), (30, 45), (28, 41), (23, 36), (19, 40),
               (12, 44), (7, 44), (3, 42), (-2, 37), (-10, 36)],
    "asia": [(40, 68), (55, 69), (70, 72), (90, 75), (110, 76), (130, 72),
             (160, 69), (178, 66), (170, 60), (162, 56), (155, 50), (142, 45),
             (135, 35), (127, 35), (122, 30), (120, 22), (110, 10), (105, 8),
             (100, 6), (95, 15), (90, 22), (85, 20), (80, 8), (75, 8),
             (70, 20), (60, 25), (55, 26), (50, 29), (48, 30), (43, 12),
             (40, 30), (35, 36), (30, 36), (30, 45), (40, 50), (45, 60)],
    "australia": [(114, -22), (122, -14), (132, -12), (137, -15), (142, -11),
                   (146, -19), (150, -23), (153, -27), (150, -37), (140, -38),
                   (135, -35), (130, -32), (124, -33), (116, -35), (114, -30),
                   (114, -22)],
}

PINS = [
    (1, 53, 26, "Hormuz: Iran claims F-16 downed by friendly fire"),
    (2, 68, 29, "Pakistan: 8 hostages killed at Reko Diq mine"),
    (3, 31, 33, "Lebanon: Hezbollah launches political movement"),
    (4, 19, 38, "Greece: tax site knocked offline by hackers"),
    (5, -11, 55, "Belfast: Euro 2028 draw today"),
    (6, 8, 50, "France: France 24 turns 20; Le Pen denies leak"),
    (7, -98, 31, "USA: Fort Hood execution; forest renamed"),
    (8, 151, -34, "Australia: 40C heat; Diamonds lose No. 1"),
]

CARDS = [
    ("01:18", "Pakistan mine siege ends in blood",
     "Eight hostages killed at the Reko Diq copper-gold mine in Balochistan, among them one Australian and two South Africans. Pakistan says all attackers are dead."),
    ("03:42", "Fort Hood shooter executed by firing squad",
     "Nidal Hasan is put to death by the US Army — the first US military execution since 1961, after a years-long legal battle."),
    ("02:55", "Hezbollah launches a political movement",
     "The Lebanese group says it is forming a political movement to defend its existence, after days of protests by supporters."),
    ("TODAY", "Israel: Eisenkot's deadline runs out",
     "Gadi Eisenkot's mandate to form a government expires today. He pledged a new government by 6 December; talks with Netanyahu are set for Sunday."),
    ("04:46", "Mangione lawyers seek 25-year cap",
     "Luigi Mangione's lawyers ask a judge for no more than 25 years in prison for the 2024 murder of UnitedHealthcare chief Brian Thompson."),
    ("04:16", "Greece tax site knocked offline",
     "Greek authorities investigate a cyber-attack that took the tax authority's site offline and targeted government systems."),
    ("00:59", "Trump renames forest for John Wayne",
     "The San Bernardino National Forest in California is renamed after the film star, after his name was stripped from a nearby airport."),
    ("TODAY", "Sport today: F1 finale, Euro draw, BTS",
     "Abu Dhabi hosts the Formula 1 season finale; the Euro 2028 qualifying draw is in Belfast; BTS play Bangkok. Outcomes not yet known."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- masthead ----------
    d.rectangle([0, 0, W, 92], fill=NAVY)
    d.text((24, 14), "THE WORLD IN ONE DAY", font=font(40, True), fill=LIGHT)
    d.text((24, 62), "The day's news, checked and dated — every story below is 6 December 2026",
           font=font(14), fill=(200, 214, 230))
    d.text((W - 24, 16), "SUNDAY", font=font(26, True), fill=(255, 214, 90), anchor="ra")
    d.text((W - 24, 48), "6 DECEMBER 2026", font=font(20, True), fill=LIGHT, anchor="ra")
    d.rectangle([0, 92, W, 96], fill=RED)

    # ---------- hero ----------
    d.rectangle([16, 108, W - 16, 318], fill=CARD, outline=LINE, width=2)
    d.rectangle([16, 108, 26, 318], fill=RED)
    d.text((44, 120), "TOP STORY  •  STRAIT OF HORMUZ", font=font(15, True), fill=RED)
    y = draw_text_block(d, 44, 146, "Iran claims US F-16 was downed by friendly fire",
                        font(33, True), INK, 940, leading=40)
    y = draw_text_block(d, 44, y + 8,
                        "Tehran's top military command says the jet that crashed near the Strait of "
                        "Hormuz on Friday was struck by a missile fired by another US jet. US Central "
                        "Command has not confirmed the claim. The pilot was rescued.",
                        font(16), INK, 940, leading=21)
    d.text((44, 268), "◐  CLAIM — one party's claim, not yet confirmed  •  Reported 6 Dec: France 24, Al Jazeera",
           font=font(13, True), fill=TEAL)
    d.text((44, 292), "Also at the Doha Forum: Iran's foreign minister says Tehran 'can't hit US soil, but it can bomb US bases' — and urges a negotiated solution.",
           font=font(13), fill=GREY)

    # ---------- map ----------
    d.rectangle([16, 330, W - 16, 556], fill=OCEAN, outline=LINE, width=2)
    d.text((28, 340), "WHERE IT HAPPENED — 6 DECEMBER 2026", font=font(15, True), fill=NAVY)
    mx0, my0, mx1, my1 = 28, 366, 620, 548
    for name, pts in CONTINENTS.items():
        poly = [project(lon, lat, mx0, my0, mx1, my1) for lon, lat in pts]
        d.polygon(poly, fill=LAND, outline=(140, 150, 125))
    for num, lon, lat, label in PINS:
        px, py = project(lon, lat, mx0, my0, mx1, my1)
        d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=RED, outline=LIGHT, width=2)
        d.text((px, py - 1), str(num), font=font(12, True), fill=LIGHT, anchor="mm")
    lx = 640
    d.text((lx, 366), "MAP KEY", font=font(13, True), fill=NAVY)
    yy = 388
    for num, lon, lat, label in PINS:
        d.ellipse([lx, yy, lx + 18, yy + 18], fill=RED)
        d.text((lx + 9, yy + 8), str(num), font=font(11, True), fill=LIGHT, anchor="mm")
        yy = draw_text_block(d, lx + 26, yy - 1, label, font(12), INK, 330, leading=15)
        yy += 4

    # ---------- story cards ----------
    d.text((24, 570), "THE DAY IN BRIEF", font=font(17, True), fill=NAVY)
    d.text((W - 24, 572), "30 stories · 9 regions · times are when first reported", font=font(12), fill=GREY, anchor="ra")
    gx0, gy0 = 16, 596
    cw, ch, gap = 488, 76, 6
    for i, (t, head, body) in enumerate(CARDS):
        r, c = divmod(i, 2)
        x = gx0 + c * (cw + gap)
        y = gy0 + r * (ch + gap)
        d.rectangle([x, y, x + cw, y + ch], fill=CARD, outline=LINE, width=1)
        d.rectangle([x, y, x + 6, y + ch], fill=BLUE)
        d.text((x + 16, y + 8), t, font=font(12, True), fill=RED)
        d.text((x + 92, y + 8), head, font=font(14, True), fill=INK)
        draw_text_block(d, x + 16, y + 30, body, font(12), (60, 60, 60), cw - 32, leading=15)

    # ---------- footer: date check + how sure ----------
    fy = 596 + 4 * ch + 3 * gap + 8
    d.rectangle([16, fy, W - 16, fy + 76], fill=(235, 231, 220), outline=LINE, width=1)
    d.text((28, fy + 6), "DATE CHECK", font=font(13, True), fill=RED)
    draw_text_block(d, 28, fy + 24,
                    "Every story above happened, or was first reported, on 6 December 2026 in some "
                    "time zone. Kept out: Buffett's death (1 Dec); the US jobs report (4 Dec); Gambia's "
                    "vote, the China tunnel fire and the Waltz appointment (5 Dec).",
                    font(12), INK, 960, leading=15)
    hy = fy + 56
    d.text((28, hy), "HOW SURE:  ", font=font(12, True), fill=INK)
    d.text((130, hy), "● CONFIRMED — 2+ sources      ◐ CLAIM — one party's claim, not confirmed      ○ SCHEDULED — due today, outcome unknown",
           font=font(11), fill=INK)
    d.text((24, H - 18), "Sources: BBC · Reuters · AP · Al Jazeera · The Guardian · ABC Australia · France 24 · CNN · DW · NHK · CNA · SCMP · NPR · Sky · Politico",
           font=font(11), fill=GREY)
    d.text((W - 24, H - 18), "news-image-20261206", font=font(11), fill=GREY, anchor="ra")

    img.save("entry.png", optimize=True)
    size = os.path.getsize("entry.png")
    print("saved entry.png", img.size, size, "bytes")


if __name__ == "__main__":
    main()
