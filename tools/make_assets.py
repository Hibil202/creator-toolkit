#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the site's image assets (favicon + Open Graph cover).

  python3 tools/make_assets.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
os.makedirs(ASSETS, exist_ok=True)

BOLD = "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf"
REG = "/usr/share/fonts/truetype/freefont/FreeSans.ttf"


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def cover():
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), (10, 13, 19))
    d = ImageDraw.Draw(img)
    # diagonal gradient
    left, right = (14, 21, 38), (92, 18, 38)
    for x in range(W):
        t = x / (W - 1)
        d.line([(x, 0), (x, H)], fill=lerp(left, right, t ** 0.9))
    # soft glow
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([700, -180, 1360, 420], fill=(120, 40, 90))
    img = Image.blend(img, glow, 0.18)
    d = ImageDraw.Draw(img)

    f_brand = ImageFont.truetype(BOLD, 40)
    f_h1 = ImageFont.truetype(BOLD, 82)
    f_h2 = ImageFont.truetype(BOLD, 54)
    f_sm = ImageFont.truetype(REG, 30)
    f_tag = ImageFont.truetype(BOLD, 26)

    # brand mark
    d.rounded_rectangle([72, 62, 142, 132], radius=20, fill=(255, 51, 85))
    for i, (x0, y0, y1) in enumerate([(90, 88, 110), (103, 80, 118), (116, 84, 114)]):
        d.rounded_rectangle([x0, y0, x0 + 7, y1], radius=3, fill=(255, 255, 255))
    d.text((160, 76), "HookCraft", font=f_brand, fill=(255, 255, 255))

    d.text((72, 208), "Thumbnail preview.", font=f_h1, fill=(255, 255, 255))
    d.text((72, 300), "Title score. Shorts timing.", font=f_h2, fill=(255, 209, 102))
    d.text((72, 400), "Know how your video looks before you hit publish.", font=f_sm, fill=(196, 208, 226))

    # a small mock thumbnail with the badge zone
    bx, by, bw, bh = 790, 190, 340, 191
    d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=16, fill=(26, 18, 44), outline=(255, 255, 255, 60), width=2)
    d.ellipse([bx + 34, by + 40, bx + 114, by + 120], fill=(255, 255, 255))
    d.ellipse([bx + 54, by + 66, bx + 66, by + 78], fill=(17, 17, 17))
    d.ellipse([bx + 84, by + 66, bx + 96, by + 78], fill=(17, 17, 17))
    d.text((bx + 132, by + 46), "3 SECONDS", font=ImageFont.truetype(BOLD, 34), fill=(255, 255, 255))
    d.text((bx + 132, by + 88), "OR GONE", font=ImageFont.truetype(BOLD, 34), fill=(255, 209, 102))
    d.rectangle([bx + 250, by + 152, bx + 330, by + 180], outline=(255, 255, 255), width=2)
    d.text((bx + 274, by + 155), "9:16", font=ImageFont.truetype(BOLD, 18), fill=(255, 255, 255))

    # chips
    chips = ["Safe zones", "CTR score", "SRT captions"]
    x = 72
    for c in chips:
        w = d.textlength(c, font=f_tag) + 40
        d.rounded_rectangle([x, 500, x + w, 552], radius=26, fill=(255, 255, 255, 22), outline=(120, 140, 170), width=1)
        d.text((x + 20, 512), c, font=f_tag, fill=(220, 230, 245))
        x += w + 14

    img.save(os.path.join(ASSETS, "og-cover.png"), "PNG", optimize=True)


FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#ff3355"/>
      <stop offset="1" stop-color="#7b5cff"/>
    </linearGradient>
  </defs>
  <rect width="64" height="64" rx="15" fill="url(#g)"/>
  <g stroke="#fff" stroke-width="5.4" stroke-linecap="round">
    <path d="M16 16v32"/>
    <path d="M28 24v16"/>
    <path d="M40 17v30"/>
  </g>
  <circle cx="51" cy="32" r="3.6" fill="#fff"/>
</svg>
"""


def main():
    cover()
    with open(os.path.join(ASSETS, "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(FAVICON)
    for n in ("og-cover.png", "favicon.svg"):
        p = os.path.join(ASSETS, n)
        print("%-20s %6.1f KB" % (n, os.path.getsize(p) / 1024))


if __name__ == "__main__":
    main()
