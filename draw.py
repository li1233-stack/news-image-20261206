"""Draw the 6 December 2026 world-news poster (1024x1024, PIL only).

Fresh code written for the make.fun news-image-20261206 bounty.
Everything is drawn with PIL shapes and DejaVu fonts; no external
images, no network, fully deterministic.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (247, 243, 234)
INK = (24, 28, 38)
NAVY = (18, 32, 62)
RED = (178, 34, 34)
GOLD = (198, 148, 42)
TEAL = (18, 92, 96)
SLATE = (88, 96, 110)
WHITE = (255, 255, 255)
CREAM = (250, 246, 236)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, lines, fnt, fill, leading=None):
    """Draw lines top-left at xy; returns bottom y."""
    x, y = xy
    step = leading or int(fnt.size * 1.22)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def kicker(draw, x, y, label, color=RED):
    f = font(SANSB, 17)
    draw.text((x, y), label.upper(), font=f, fill=color)
    return y + 24


def headline(draw, x, y, text, size, max_w, fill=INK, fname=SERIF):
    f = font(fname, size)
    lines = wrap(draw, text, f, max_w)
    return text_block(draw, (x, y), lines, f, fill,
                      leading=int(size * 1.12)), len(lines)


def body(draw, x, y, text, size, max_w, fill=(52, 58, 70)):
    f = font(SANS, size)
    lines = wrap(draw, text, f, max_w)
    return text_block(draw, (x, y), lines, f, fill,
                      leading=int(size * 1.3))


def panel(draw, box, fill, outline=(200, 192, 172)):
    draw.rectangle(box, fill=fill, outline=outline, width=2)


def draw_masthead(d):
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 124], fill=RED)
    f_small = font(SANSB, 20)
    d.text((36, 16), "THE WORLD IN ONE PICTURE", font=f_small,
           fill=(214, 178, 90))
    f_big = font(SERIF, 46)
    d.text((34, 44), "SUNDAY 6 DECEMBER 2026", font=f_big, fill=WHITE)
    f_tag = font(SANS, 19)
    d.text((34, 96), "Six stories that defined the day",
           font=f_tag, fill=(178, 190, 210))
    # small globe mark, top right
    cx, cy, r = 940, 58, 34
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=3)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=None)
    d.arc([cx - r, cy - r, cx + r, cy + r], 200, 340, fill=GOLD, width=3)
    d.line([cx - r, cy, cx + r, cy], fill=GOLD, width=2)
    d.line([cx, cy - r, cx, cy + r], fill=GOLD, width=2)
    d.text((cx - 8, cy - 12), "6", font=font(SANSB, 24), fill=GOLD)


def draw_bitcoin(d):
    # Lead panel: dark chart, falling line, big price.
    x0, y0, x1, y1 = 28, 140, 996, 410
    d.rectangle([x0, y0, x1, y1], fill=(16, 20, 30))
    d.rectangle([x0, y0, x1, y1], outline=INK, width=2)
    d.text((70, 152), "MARKETS  /  CRYPTO CRASH", font=font(SANSB, 18),
           fill=(235, 120, 110))
    d.text((70, 178), "BITCOIN CRASHES", font=font(SERIF, 44), fill=WHITE)
    d.text((560, 168), "$40,833", font=font(SERIF, 58), fill=(235, 64, 52))
    d.text((70, 232), "Lowest since January 2024  \u2014  $9 billion in "
           "losses in two days", font=font(SANSB, 22),
           fill=(214, 178, 90))
    # grid, kept below the text
    for gx in range(x0 + 60, x1 - 40, 90):
        d.line([gx, y0 + 140, gx, y1 - 18], fill=(42, 50, 66), width=1)
    for gy in range(y0 + 150, y1 - 10, 36):
        d.line([x0 + 30, gy, x1 - 30, gy], fill=(42, 50, 66), width=1)
    # falling price line with dots
    pts = [(70, 285), (190, 295), (310, 315), (430, 300), (550, 330),
           (660, 350), (770, 368), (880, 388), (950, 396)]
    d.line(pts, fill=(235, 64, 52), width=6, joint="curve")
    for px, py in pts:
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=(235, 64, 52))
    d.polygon([(950, 396), (928, 386), (950, 370)], fill=(235, 64, 52))


def draw_mine(d, box):
    x0, y0, x1, y1 = box
    panel(d, box, (232, 222, 200))
    # desert mountains + mine headframe, kept in the top 110 px
    d.polygon([(x0, y0 + 108), (x0 + 90, y0 + 34), (x0 + 200, y0 + 108)],
              fill=(150, 108, 66))
    d.polygon([(x0 + 130, y0 + 108), (x0 + 235, y0 + 18),
               (x0 + 300, y0 + 108)], fill=(120, 84, 52))
    d.rectangle([x0 + 18, y0 + 106, x1 - 18, y0 + 116], fill=(96, 68, 44))
    # headframe
    hx = x0 + 240
    d.line([hx, y0 + 106, hx - 20, y0 + 34], fill=(40, 36, 30), width=5)
    d.line([hx, y0 + 106, hx + 20, y0 + 34], fill=(40, 36, 30), width=5)
    d.line([hx - 20, y0 + 34, hx + 20, y0 + 34], fill=(40, 36, 30),
           width=5)
    d.line([hx - 10, y0 + 70, hx + 10, y0 + 70], fill=(40, 36, 30),
           width=4)
    # warning triangle
    tx, ty = x0 + 30, y0 + 14
    d.polygon([(tx, ty + 34), (tx + 20, ty), (tx + 40, ty + 34)],
              fill=(214, 160, 30), outline=INK)
    d.text((tx + 15, ty + 8), "!", font=font(SANSB, 22), fill=INK)
    kicker(d, x0 + 22, y0 + 126, "Pakistan")
    headline(d, x0 + 22, y0 + 150, "8 killed; Barrick halts mine",
             26, x1 - x0 - 44)
    body(d, x0 + 22, y0 + 216, "Hostages seized at Reko Diq; 3 foreigners "
         "among the 8 dead.",
         16, x1 - x0 - 44)


def draw_ukraine(d, box):
    x0, y0, x1, y1 = box
    panel(d, box, (226, 232, 238))
    # stylised map outline + pins, kept in the top 105 px
    d.polygon([(x0 + 30, y0 + 55), (x0 + 120, y0 + 28), (x0 + 220, y0 + 50),
               (x0 + 260, y0 + 95), (x0 + 200, y0 + 125),
               (x0 + 90, y0 + 118)], outline=(90, 110, 150), width=3)
    for px, py in [(x0 + 80, y0 + 62), (x0 + 150, y0 + 82),
                   (x0 + 210, y0 + 62), (x0 + 120, y0 + 102)]:
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED)
    kicker(d, x0 + 22, y0 + 128, "Ukraine  /  Doha Forum")
    d.text((x0 + 22, y0 + 152), "600,000", font=font(SERIF, 38),
           fill=NAVY)
    headline(d, x0 + 22, y0 + 198, "Russian troops killed, MI6 says",
             26, x1 - x0 - 44)


def draw_chip(d, box):
    x0, y0, x1, y1 = box
    panel(d, box, (228, 236, 228))
    # microchip, kept in the top 120 px
    cx0, cy0, cx1, cy1 = x0 + 90, y0 + 24, x0 + 210, y0 + 104
    for i in range(5):
        px = cx0 + 20 + i * 26
        d.line([px, cy0 - 14, px, cy0], fill=TEAL, width=4)
        d.line([px, cy1, px, cy1 + 14], fill=TEAL, width=4)
    for j in range(4):
        py = cy0 + 18 + j * 22
        d.line([cx0 - 14, py, cx0, py], fill=TEAL, width=4)
        d.line([cx1, py, cx1 + 14, py], fill=TEAL, width=4)
    d.rectangle([cx0, cy0, cx1, cy1], fill=INK)
    d.rectangle([cx0 + 34, cy0 + 26, cx1 - 34, cy1 - 26], outline=GOLD,
                width=3)
    # red cross over the chip: the plant is off
    d.line([cx0 - 6, cy0 - 6, cx1 + 6, cy1 + 6], fill=RED, width=7)
    d.line([cx1 + 6, cy0 - 6, cx0 - 6, cy1 + 6], fill=RED, width=7)
    kicker(d, x0 + 22, y0 + 132, "Chips  /  New York")
    headline(d, x0 + 22, y0 + 156, "$45bn chip plant scrapped",
             26, x1 - x0 - 44)
    body(d, x0 + 22, y0 + 216, "SK hynix unit Solidigm drops its New York "
         "NAND fab.",
         16, x1 - x0 - 44)


def draw_huang(d, box):
    x0, y0, x1, y1 = box
    panel(d, box, CREAM)
    # document with quote marks
    d.rectangle([x0 + 26, y0 + 20, x0 + 150, y0 + 108], fill=WHITE,
                outline=SLATE, width=2)
    for i, ln in enumerate([104, 78, 92, 60]):
        d.line([x0 + 42, y0 + 40 + i * 17, x0 + 42 + ln, y0 + 40 + i * 17],
               fill=(150, 158, 170), width=4)
    d.text((x0 + 168, y0 + 28), "\u201cI do not", font=font(SERIF, 30),
           fill=INK)
    d.text((x0 + 168, y0 + 62), "recall\u201d", font=font(SERIF, 30),
           fill=INK)
    d.text((x0 + 168, y0 + 96), "x 138", font=font(SERIF, 28), fill=RED)
    kicker(d, x0 + 22, y0 + 128, "Washington  /  Nvidia")
    headline(d, x0 + 22, y0 + 152, "House releases Huang transcript",
             26, x1 - x0 - 44)
    body(d, x0 + 22, y0 + 212, "Huang told the House hearing on chips and "
         "China.",
         15, x1 - x0 - 44)


def draw_trading(d, box):
    x0, y0, x1, y1 = box
    panel(d, box, (222, 230, 244))
    # clock face, hands near midnight
    cx, cy, r = x0 + 90, y0 + 70, 50
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE, outline=NAVY,
              width=4)
    for ang in range(0, 360, 30):
        import math
        a = math.radians(ang)
        d.line([cx + int(0.85 * r * math.sin(a)),
                cy - int(0.85 * r * math.cos(a)),
                cx + int(0.97 * r * math.sin(a)),
                cy - int(0.97 * r * math.cos(a))], fill=NAVY, width=3)
    d.line([cx, cy, cx, cy - 40], fill=INK, width=5)
    d.line([cx, cy, cx + 30, cy - 12], fill=INK, width=5)
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=RED)
    d.text((x0 + 168, y0 + 36), "23 HOURS", font=font(SERIF, 32),
           fill=NAVY)
    d.text((x0 + 168, y0 + 74), "A DAY", font=font(SERIF, 32), fill=NAVY)
    kicker(d, x0 + 22, y0 + 122, "Wall Street")
    headline(d, x0 + 22, y0 + 146, "US stocks go 23-hour",
             26, x1 - x0 - 44)
    body(d, x0 + 22, y0 + 204, "NYSE and Nasdaq open overnight trading "
         "tonight: US shares trade almost around the clock.",
         16, x1 - x0 - 44)


def draw_footer(d):
    d.rectangle([0, 968, W, H], fill=NAVY)
    d.text((36, 984), "Compiled from the day's reporting  |  "
           "Sunday 6 December 2026  |  make.fun news-image-20261206",
           font=font(SANS, 18), fill=(178, 190, 210))


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_bitcoin(d)
    gap = 14
    col_w = (968 - 2 * gap) // 3
    y2, y2h = 424, 270
    draw_mine(d, (28, y2, 28 + col_w, y2 + y2h))
    draw_ukraine(d, (28 + col_w + gap, y2, 28 + 2 * col_w + gap,
                     y2 + y2h))
    draw_chip(d, (28 + 2 * col_w + 2 * gap, y2, 996, y2 + y2h))
    y3, y3h = 708, 246
    half = (968 - gap) // 2
    draw_huang(d, (28, y3, 28 + half, y3 + y3h))
    draw_trading(d, (28 + half + gap, y3, 996, y3 + y3h))
    draw_footer(d)
    return img
