#!/usr/bin/env python3
"""Studio finish: cut product from white background, place on a soft backdrop with a contact shadow.
usage: studio.py <in_dir> <out_dir>"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops, ImageOps

W, H = 1200, 900

def cutout(im):
    im = im.convert("RGB")
    g = im.convert("L")
    # near-white & low-saturation pixels are candidate background
    r, gg, b = im.split()
    mx = ImageChops.lighter(ImageChops.lighter(r, gg), b)
    mn = ImageChops.darker(ImageChops.darker(r, gg), b)
    sat = ImageChops.subtract(mx, mn)
    cand = Image.eval(mn, lambda v: 255 if v > 232 else 0)
    cand = ImageChops.multiply(cand, Image.eval(sat, lambda v: 255 if v < 14 else 0))
    # flood fill from the border so white parts inside the product stay
    m = cand.copy()
    pad = Image.new("L", (m.width + 2, m.height + 2), 255)
    pad.paste(m, (1, 1))
    ImageDraw.floodfill(pad, (0, 0), 128, thresh=0)
    bg = pad.crop((1, 1, m.width + 1, m.height + 1)).point(lambda v: 255 if v == 128 else 0)
    alpha = ImageOps.invert(bg)
    alpha = alpha.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.1))
    return im, alpha

def backdrop():
    bg = Image.new("RGB", (W, H), (236, 235, 231))
    glow = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(glow)
    d.ellipse((-W * .15, -H * .35, W * 1.15, H * 1.05), fill=255)
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    light = Image.new("RGB", (W, H), (252, 252, 250))
    bg = Image.composite(light, bg, glow)
    # floor: slightly darker band at the bottom
    floor = Image.new("L", (W, H), 0)
    ImageDraw.Draw(floor).rectangle((0, int(H * .78), W, H), fill=70)
    floor = floor.filter(ImageFilter.GaussianBlur(70))
    bg = Image.composite(Image.new("RGB", (W, H), (222, 221, 216)), bg, floor)
    return bg

def finish(src, dst):
    im = Image.open(src)
    rgb, a = cutout(im)
    box = a.point(lambda v: 255 if v > 40 else 0).getbbox() or (0, 0, rgb.width, rgb.height)
    rgb, a = rgb.crop(box), a.crop(box)
    # tone: a touch of contrast & clarity
    rgb = ImageEnhance.Contrast(rgb).enhance(1.06)
    rgb = ImageEnhance.Color(rgb).enhance(1.04)
    s = min(W * .74 / rgb.width, H * .70 / rgb.height)
    nw, nh = round(rgb.width * s), round(rgb.height * s)
    rgb = rgb.resize((nw, nh), Image.LANCZOS)
    a = a.resize((nw, nh), Image.LANCZOS)
    rgb = rgb.filter(ImageFilter.UnsharpMask(radius=1.6, percent=60, threshold=2))
    canvas = backdrop()
    x = (W - nw) // 2
    y = int(H * .84) - nh
    y = max(int(H * .08), y)
    base = y + nh
    # contact shadow
    sh = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(sh)
    d.ellipse((x + nw * .06, base - nh * .035, x + nw * .94, base + nh * .045), fill=120)
    sh = sh.filter(ImageFilter.GaussianBlur(max(10, nw * .025)))
    canvas = Image.composite(Image.new("RGB", (W, H), (150, 148, 142)), canvas, sh)
    tight = Image.new("L", (W, H), 0)
    ImageDraw.Draw(tight).ellipse((x + nw * .15, base - 6, x + nw * .85, base + 8), fill=110)
    tight = tight.filter(ImageFilter.GaussianBlur(5))
    canvas = Image.composite(Image.new("RGB", (W, H), (120, 118, 112)), canvas, tight)
    canvas.paste(rgb, (x, y), a)
    canvas.save(dst, quality=86, optimize=True, progressive=True)

if __name__ == "__main__":
    i, o = sys.argv[1], sys.argv[2]
    os.makedirs(o, exist_ok=True)
    for f in sorted(os.listdir(i)):
        if f.lower().endswith((".png", ".jpg")):
            finish(os.path.join(i, f), os.path.join(o, os.path.splitext(f)[0] + ".jpg"))
    print("done", len(os.listdir(o)))
