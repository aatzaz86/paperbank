# -*- coding: utf-8 -*-
"""PaperBank brand assets: Facebook profile logo + cover photo. Brand colours from the app:
deep school green #17362c, green #1f6b4f, chalk-yellow accent #f2c94c, paper white #ffffff."""
from PIL import Image, ImageDraw, ImageFont

GREEN_D = (23, 54, 44)      # #17362c  deep green ground
GREEN   = (31, 107, 79)     # #1f6b4f
YELLOW  = (242, 201, 76)    # #f2c94c  chalk-yellow accent
INKY    = (29, 26, 12)      # accent ink
PAPER   = (255, 255, 255)
LINE    = (210, 221, 214)
SUB     = (185, 207, 196)   # light green-grey subtext
BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
REG  = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
S = 3  # supersample


def f(path, px): return ImageFont.truetype(path, px * S)


def rr(d, box, r, **kw):
    d.rounded_rectangle([c * S for c in box], radius=r * S, **kw)


def ctext(d, cx, y, text, font, fill, anchor="mm", ls=0):
    if ls:
        # letter spacing
        total = sum(d.textlength(ch, font=font) + ls * S for ch in text) - ls * S
        x = cx * S - total / 2
        for ch in text:
            d.text((x, y * S), ch, font=font, fill=fill, anchor="lm")
            x += d.textlength(ch, font=font) + ls * S
    else:
        d.text((cx * S, y * S), text, font=font, fill=fill, anchor=anchor)


def paper_icon(d, cx, cy, w, h, tilt_lines=True, check=True, line_px=None):
    """Draw a white document sheet centred at (cx,cy) with ruled lines and a yellow check badge."""
    x0, y0 = cx - w / 2, cy - h / 2
    rr(d, (x0, y0, x0 + w, y0 + h), int(w * 0.08), fill=PAPER)
    # ruled lines
    lw = max(2, int(w * 0.055))
    pad = w * 0.16
    ys = [y0 + h * p for p in (0.26, 0.44, 0.62, 0.80)]
    widths = [w - 2 * pad, w - 2 * pad, w - 2 * pad, (w - 2 * pad) * 0.6]
    for yy, ww in zip(ys, widths):
        d.rounded_rectangle([(x0 + pad) * S, (yy - lw / 2) * S, (x0 + pad + ww) * S, (yy + lw / 2) * S],
                            radius=lw * S / 2, fill=(205, 217, 210))
    if check:
        # yellow check badge, bottom-right corner
        br = w * 0.30
        bx, by = x0 + w - br * 0.35, y0 + h - br * 0.35
        d.ellipse([(bx - br) * S, (by - br) * S, (bx + br) * S, (by + br) * S], fill=YELLOW)
        cw = max(3, int(br * 0.30))
        p1 = ((bx - br * 0.42) * S, (by + br * 0.02) * S)
        p2 = ((bx - br * 0.08) * S, (by + br * 0.34) * S)
        p3 = ((bx + br * 0.45) * S, (by - br * 0.38) * S)
        d.line([p1, p2, p3], fill=INKY, width=cw * S, joint="curve")


# ─────────────── PROFILE LOGO 1000×1000 ───────────────
def logo():
    W = H = 1000
    img = Image.new("RGB", (W * S, H * S), GREEN_D)
    d = ImageDraw.Draw(img)
    # subtle inner ring to read well as a circle
    d.ellipse([40 * S, 40 * S, (W - 40) * S, (H - 40) * S], outline=(42, 74, 62), width=6 * S)
    paper_icon(d, 500, 430, 430, 360)
    ctext(d, 500, 760, "PaperBank", f(BOLD, 112), PAPER)
    ctext(d, 500, 848, "paperbank.pk", f(REG, 46), YELLOW, ls=2)
    img.resize((W, H), Image.LANCZOS).save("brand/paperbank_logo.png")
    # icon-only variant (favicon / app)
    img2 = Image.new("RGB", (W * S, H * S), GREEN_D)
    d2 = ImageDraw.Draw(img2)
    paper_icon(d2, 500, 500, 560, 470)
    img2.resize((W, H), Image.LANCZOS).save("brand/paperbank_icon.png")


# ─────────────── COVER 1640×624 (FB cover, 2×) ───────────────
def cover():
    W, H = 1640, 624
    img = Image.new("RGB", (W * S, H * S), GREEN_D)
    d = ImageDraw.Draw(img)
    # background motif: faint large paper shapes on the right
    for (ox, oy, w, h, rot, col) in [(1300, 150, 230, 300, 0, (30, 64, 52)), (1480, 360, 210, 280, 0, (34, 70, 57))]:
        rr(d, (ox, oy, ox + w, oy + h), 18, fill=col)
    # faint check motif far right
    bx, by, br = 1500, 150, 70
    d.ellipse([(bx - br) * S, (by - br) * S, (bx + br) * S, (by + br) * S], fill=(36, 74, 60))
    # left paper icon
    paper_icon(d, 250, 300, 300, 250)
    # wordmark + tagline (left aligned, within safe area)
    tx = 440
    d.text((tx * S, 150 * S), "PaperBank", font=f(BOLD, 128), fill=PAPER, anchor="lm")
    d.text((tx * S, 258 * S), "Board & PCTB pattern test papers — in minutes.", font=f(REG, 50), fill=SUB, anchor="lm")
    # feature chips
    chips = ["Class 6–12", "English & Urdu", "PDF & Word"]
    cx = tx
    for c in chips:
        tw = d.textlength(c, font=f(BOLD, 40)) / S
        w = tw + 56
        rr(d, (cx, 320, cx + w, 384), 32, fill=YELLOW)
        d.text(((cx + w / 2) * S, 352 * S), c, font=f(BOLD, 40), fill=INKY, anchor="mm")
        cx += w + 22
    # website line
    d.text((tx * S, 470 * S), "paperbank.pk", font=f(BOLD, 56), fill=YELLOW, anchor="lm")
    img.resize((W, H), Image.LANCZOS).save("brand/paperbank_cover.png")


if __name__ == "__main__":
    import os
    os.makedirs("brand", exist_ok=True)
    logo()
    cover()
    print("done")
