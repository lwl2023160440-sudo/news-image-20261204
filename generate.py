#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (1024x1024, PIL only).

Layout: masthead + date, one lead story with a small illustration,
six stories in a two-column grid, one more story in a bottom strip.
All eight stories were first reported on Friday 4 December 2026
(Reuters, AP, The Guardian). Deterministic: no clock, no random
numbers, no network -- the same bytes on every run.
"""
import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 236)
INK = (24, 24, 24)
DIM = (88, 82, 70)
RED = (178, 36, 28)
RULE = (198, 190, 170)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def fnt(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, max_w):
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def lines(draw, text_lines, font, x, y, fill, gap=3, centre=False, width=W):
    for line in text_lines:
        lx = x + (width - draw.textlength(line, font=font)) // 2 if centre else x
        draw.text((lx, y), line, font=font, fill=fill)
        y += font.size + gap
    return y


def tag(draw, x, y, label, colour):
    pad = 10
    w = int(draw.textlength(label, font=fnt(SANS_B, 15))) + 2 * pad
    draw.rectangle([x, y, x + w, y + 26], fill=colour)
    draw.text((x + w // 2, y + 4), label, font=fnt(SANS_B, 15),
              fill=(255, 255, 255), anchor="mt")
    return w


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# Frame
d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=3)
d.rectangle([22, 22, W - 23, H - 23], outline=INK, width=1)

# Masthead and date
y = 36
y = lines(d, ["THE WORLD TODAY"], fnt(SERIF_B, 60), 0, y, INK, centre=True)
y = 112
d.line([60, y, W - 60, y], fill=INK, width=2)
y += 10
y = lines(d, ["FRIDAY, 4 DECEMBER 2026"], fnt(SANS_B, 26), 0, y, RED, centre=True)
y += 38
d.line([60, y, W - 60, y], fill=INK, width=2)
d.line([60, y + 4, W - 60, y + 4], fill=INK, width=1)

# ---- Lead story: Sarov ----
y = 202
tag(d, 60, y, "RUSSIA", RED)
head = "Blast kills five at Russia's nuclear research centre"
hl = wrap(d, head, fnt(SERIF_B, 38), 904)
y = lines(d, hl, fnt(SERIF_B, 38), 60, y + 40, INK, gap=2)
y += 2
deck = "Explosion in a conventional munitions shop at Sarov; officials say no radiation leaked."
dl = wrap(d, deck, fnt(SANS, 21), 904)
y = lines(d, dl, fnt(SANS, 21), 60, y, DIM, gap=2)

# Small illustration: fenced facility skyline with a burst above it
top = 356
d.rectangle([60, top, W - 60, top + 62], fill=(233, 229, 215))
for bx, bh in [(60, 42), (122, 56), (184, 34), (246, 50), (308, 30),
               (370, 54), (432, 38), (494, 58), (556, 32), (618, 52),
               (680, 36), (742, 56), (804, 40), (866, 54), (922, 34)]:
    d.rectangle([bx, top + 62 - bh, bx + 50, top + 62], fill=(44, 44, 44))
cx, cy = 700, top + 24
for ang in range(0, 360, 30):
    a = math.radians(ang)
    d.line([cx + 10 * math.cos(a), cy + 10 * math.sin(a),
            cx + 26 * math.cos(a), cy + 26 * math.sin(a)],
           fill=(232, 160, 32), width=4)
d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(255, 200, 60))
d.line([60, top + 62, W - 60, top + 62], fill=INK, width=2)

# ---- Grid: six stories, 2 columns x 3 rows ----
stories = [
    ("CHINA", (0, 110, 110),
     "Kim ends first state visit to China in pomp",
     "A rare honour for the North Korean leader in Beijing."),
    ("SOUTH KOREA", (31, 78, 140),
     "Court cuts ex-president Yoon's jail term to 23 years",
     "Appeal judges rule on the North Korea drone case."),
    ("MARKETS", (110, 50, 140),
     "Bitcoin sinks to a two-year low near $50,000",
     "AI encryption fears rattle crypto investors."),
    ("ECONOMY", (40, 60, 120),
     "OECD warns of an AI-driven market crash",
     "World growth lifted to 3.2%, but risks stay high."),
    ("INDIA", (170, 90, 20),
     "At least 15 dead in Odisha after fake liquor",
     "Dozens more in hospital; police make arrests."),
    ("MIDDLE EAST", (30, 120, 60),
     "Israel says it struck armed suspects in Syria",
     "Army reports a strike in the south of the country."),
]
col_w, row_h = 442, 148
gx, gy = 60, 436
for i, (label, colour, head, deck) in enumerate(stories):
    x0 = gx + (i % 2) * (col_w + 20)
    y0 = gy + (i // 2) * row_h
    tag(d, x0, y0, label, colour)
    hl = wrap(d, head, fnt(SANS_B, 23), col_w)
    yy = lines(d, hl[:2], fnt(SANS_B, 23), x0, y0 + 34, INK, gap=1)
    dl = wrap(d, deck, fnt(SANS, 17), col_w)
    lines(d, dl[:2], fnt(SANS, 17), x0, yy + 2, DIM, gap=1)
    if i % 2 == 0:
        d.line([x0 + col_w + 10, y0 + 4, x0 + col_w + 10, y0 + row_h - 12],
               fill=RULE, width=1)
    if i < 4:
        d.line([x0, y0 + row_h - 8, x0 + col_w, y0 + row_h - 8],
               fill=RULE, width=1)

# ---- Bottom strip: sport ----
by = gy + 3 * row_h + 6
d.line([60, by, W - 60, by], fill=INK, width=2)
by += 12
tag(d, 60, by, "SPORT", (120, 70, 40))
d.text((232, by - 2), "Verstappen fastest in Abu Dhabi practice",
       font=fnt(SANS_B, 23), fill=INK)
d.text((232, by + 28), "Red Bull lead the way at the F1 season finale.",
       font=fnt(SANS, 17), fill=DIM)

# Footer
fy = 962
d.line([60, fy, W - 60, fy], fill=INK, width=1)
d.text((W // 2, fy + 10),
       "All stories first reported on 4 December 2026  \u00b7  Sources: Reuters, AP, The Guardian",
       font=fnt(SANS, 15), fill=DIM, anchor="mt")

img.save("entry.png", "PNG")
print("wrote entry.png", img.size)
