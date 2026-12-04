#!/usr/bin/env python3
"""Rebuild the image assets from the brand emblem.

    python3 make_assets.py "../Branding/Profile & Covers/KIDS Profile.png"

The source emblem is a 1024px square on a black field with no transparency.
This cuts it to a circle so it sits on any background, then writes every
size the site uses plus the 1200x630 share card.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
OUT = HERE / "assets"
NAVY, GOLD, GOLD_LT, CREAM = "#0b2c3d", "#c9861a", "#f0ac3c", "#f8f4ee"


def cut_circle(src: Image.Image, radius_frac=0.481) -> Image.Image:
    """Mask to a circle, drawn 4x oversize so the edge is smooth."""
    w, h = src.size
    ss = 4
    mask = Image.new("L", (w * ss, h * ss), 0)
    r = radius_frac * w * ss
    cx, cy = w * ss / 2, h * ss / 2
    ImageDraw.Draw(mask).ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
    mask = mask.resize((w, h), Image.LANCZOS)
    out = src.convert("RGBA")
    out.putalpha(mask)
    box = mask.getbbox()
    return out.crop(box)


def font(name, size):
    for p in (f"/System/Library/Fonts/Supplemental/{name}.ttf", f"/Library/Fonts/{name}.ttf"):
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


def share_card(emblem: Image.Image) -> Image.Image:
    card = Image.new("RGB", (1200, 630), NAVY)
    d = ImageDraw.Draw(card)
    for x in range(1200):  # gold bar, light in the middle
        t = 1 - abs(x - 600) / 600
        c = tuple(round(a + (b - a) * t) for a, b in zip((201, 134, 26), (240, 172, 60)))
        d.line([(x, 0), (x, 9)], fill=c)
    e = emblem.resize((400, 400), Image.LANCZOS)
    card.paste(e, (70, 115), e)
    d.text((530, 150), "KIDS", font=font("Georgia Bold", 104), fill=GOLD_LT)
    d.text((530, 262), "Future Fund", font=font("Georgia Bold", 84), fill=CREAM)
    d.rectangle((532, 378, 652, 383), fill=GOLD)
    body = font("Georgia", 34)
    d.text((530, 408), "Investing in children today.", font=body, fill=CREAM)
    d.text((530, 454), "Growing their future tomorrow.", font=body, fill=CREAM)
    return card


def main():
    src = Image.open(sys.argv[1])
    emblem = cut_circle(src)
    OUT.mkdir(exist_ok=True)
    for size, name in ((512, "emblem-512.png"), (192, "emblem-192.png"),
                       (180, "apple-touch-icon.png"), (32, "favicon-32.png")):
        emblem.resize((size, size), Image.LANCZOS).save(OUT / name, optimize=True)
    share_card(emblem).save(OUT / "share-card.png", optimize=True)
    for p in sorted(OUT.iterdir()):
        print(f"{p.name:24} {p.stat().st_size:>8,} bytes")


if __name__ == "__main__":
    main()
