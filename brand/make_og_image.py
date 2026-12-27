# -*- coding: utf-8 -*-
"""Share image (Open Graph) for paperbank.pk: the picture WhatsApp, Facebook and X show when a
paperbank.pk link is shared. 1200x630, brand colours from make_brand.py. Writes public/og-image.png.
Run: python3 brand/make_og_image.py"""
from PIL import Image, ImageDraw, ImageFont

GREEN_D = (23, 54, 44)
GREEN_L = (35, 74, 61)
YELLOW = (242, 201, 76)
INKY = (29, 26, 12)
PAPER = (255, 255, 255)
LINE = (210, 221, 214)
SUB = (185, 207, 196)
BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
W, H, S = 1200, 630, 2  # S = supersample


def f(path, px):
    return ImageFont.truetype(path, px * S)


def box(*c):
    return [v * S for v in c]


img = Image.new("RGB", (W * S, H * S), GREEN_D)
d = ImageDraw.Draw(img)

# soft background shapes
d.ellipse(box(1010, 40, 1150, 180), fill=GREEN_L)
d.rounded_rectangle(box(1010, 400, 1260, 700), radius=28 * S, fill=GREEN_L)

# paper sheet with a yellow check badge
d.rounded_rectangle(box(70, 170, 330, 400), radius=22 * S, fill=PAPER)
for i, w in enumerate([190, 190, 150, 120]):
    y = 215 + i * 42
    d.rounded_rectangle(box(105, y, 105 + w, y + 14), radius=7 * S, fill=LINE)
d.ellipse(box(240, 300, 390, 450), fill=YELLOW)
d.line([(282 * S, 376 * S), (309 * S, 402 * S), (353 * S, 346 * S)], fill=INKY, width=22 * S, joint="curve")

# text
x = 420
d.text((x * S, 150 * S), "PaperBank", font=f(BOLD, 96), fill=PAPER, anchor="ls")
d.text((x * S, 205 * S), "Board-pattern papers, guess papers", font=f(REG, 36), fill=SUB, anchor="ls")
d.text((x * S, 250 * S), "and online tests for the 2027 exams", font=f(REG, 36), fill=SUB, anchor="ls")

chips = ["Class 6–12", "English & Urdu", "PDF & Word"]
cx, cy = x, 300
for c in chips:
    font = f(BOLD, 28)
    tw = d.textlength(c, font=font) / S
    d.rounded_rectangle(box(cx, cy, cx + tw + 44, cy + 56), radius=28 * S, fill=YELLOW)
    d.text(((cx + 22) * S, (cy + 28) * S), c, font=font, fill=INKY, anchor="lm")
    cx += tw + 44 + 16

d.text((x * S, 430 * S), "Punjab · Federal · Sindh · KPK · Balochistan", font=f(REG, 28), fill=SUB, anchor="ls")
d.text((x * S, 520 * S), "paperbank.pk", font=f(BOLD, 52), fill=YELLOW, anchor="ls")
d.text((x * S, 565 * S), "First paper free, no sign-up", font=f(REG, 28), fill=PAPER, anchor="ls")

img = img.resize((W, H), Image.LANCZOS)
img.save("public/og-image.png", optimize=True)
print("public/og-image.png", img.size)
