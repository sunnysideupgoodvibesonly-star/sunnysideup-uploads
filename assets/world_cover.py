#!/usr/bin/env python3
"""Dated World's Good News cover: python3 world_cover.py "6 - 12 DEC 2026" out.jpg"""
import sys, os
from PIL import Image, ImageDraw, ImageFont

date, out = sys.argv[1].upper(), sys.argv[2]
src = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "world_cover.png")).convert("RGB")
h = round(src.height * 1080 / src.width)
img = src.resize((1080, h), Image.LANCZOS)
top = (h - 1920) // 2
img = img.crop((0, top, 1080, top + 1920))

FONTS = ["/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
font = ImageFont.truetype(next(f for f in FONTS if os.path.exists(f)), 52)
if "Montserrat" in font.path:
    font.set_variation_by_name("Bold")
d = ImageDraw.Draw(img)
w = d.textlength(date, font=font)
cx, cy = 540, 1262
d.rounded_rectangle([cx - w / 2 - 40, cy - 44, cx + w / 2 + 40, cy + 44], radius=44,
                    fill=(11, 30, 63), outline=(255, 200, 61), width=4)
d.text((cx, cy), date, font=font, fill=(255, 255, 255), anchor="mm")
img.save(out, quality=92)
