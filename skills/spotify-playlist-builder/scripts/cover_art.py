#!/usr/bin/env python3
"""Original abstract playlist covers, drawn from scratch with NumPy and Pillow.
Author: msbrown74. Version 1.2.0.

Usage:
  python3 cover_art.py [output.jpg] [--theme NAME] [--seed N] [--title TEXT] [--text-style band|shadow]

Themes (all original shapes; no logos or existing artwork; lettering only with --title):
  brass   gold arcs radiating from a bell over a starfield (brass, fanfare, orchestral)
  drift   soft glowing orbs and flowing light bands on teal-to-violet (electronic, ambient, floating)
  ripple  concentric rings spreading over a deep blue-green field (echoes, water, world, acoustic)
  dusk    layered ridgelines under a low sun (folk, desert, road, landscape)

--title writes the playlist title on the cover (band: dark strip behind the words; shadow: words with a soft shadow only).
Other renders can call add_title(img, title, style) on a 640x640 RGB image.

Requires: numpy, pillow. Output: 640x640 JPEG (about 20-85 KB), suitable for
Spotify's playlist cover upload (keep it under 200 KB; JPEG recommended).
"""
import argparse
import math
import os
import random

try:
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
except ImportError as e:
    raise SystemExit("Missing package '%s'. Install with: pip install numpy pillow" % e.name)

S = 1600  # working size; downscaled to 640 at the end
FONTS = ["DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "Arial Bold.ttf", "arialbd.ttf",
         "/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]


def _font(size):
    for f in FONTS:
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    raise SystemExit("No bold TrueType font found; add a font path to FONTS in cover_art.py.")


def _wrap(d, text, font, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if cur and d.textlength(t, font=font) > width:
            lines.append(cur)
            cur = w
        else:
            cur = t
    return lines + [cur]


def add_title(img, title, style="band"):
    """Write the title on a 640x640 RGB image: largest size that fits in at most 3 lines."""
    img = img.convert("RGBA")
    d = ImageDraw.Draw(img)
    for size in range(76, 27, -4):
        font = _font(size)
        lines = _wrap(d, title, font, 540)
        if len(lines) <= 3 and all(d.textlength(t, font=font) <= 540 for t in lines):
            break
    lh = int(size * 1.2)
    h = lh * len(lines)
    y0 = 640 - 56 - h
    if style == "band":
        band = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(band).rectangle([0, y0 - 24, 640, 640], fill=(6, 8, 16, 175))
        img = Image.alpha_composite(img, band)
    else:
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
        sd = ImageDraw.Draw(sh)
        for i, t in enumerate(lines):
            sd.text((320 + 2, y0 + i * lh + 3), t, font=font, fill=(0, 0, 0, 255), anchor="ma")
        img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(5)))
    d = ImageDraw.Draw(img)
    for i, t in enumerate(lines):
        d.text((320, y0 + i * lh), t, font=font, fill=(255, 255, 255, 255), anchor="ma")
    return img.convert("RGB")


def gradient(top, mid, glow, cx, cy, glow_r, glow_k):
    y, x = np.mgrid[0:S, 0:S].astype(float)
    r = np.hypot(x - S * cx, y - S * cy) / S
    t = np.clip(r * 1.4, 0, 1)[..., None]
    bg = np.array(top) * t + np.array(mid) * (1 - t)
    g = np.exp(-((r) / glow_r) ** 2)[..., None]
    bg = bg + np.array(glow) * g * glow_k
    return Image.fromarray(np.clip(bg, 0, 255).astype("uint8")).convert("RGB")


def stars(img, n, frac, seed, tint=25):
    random.seed(seed)
    d = ImageDraw.Draw(img)
    for _ in range(n):
        sx, sy = random.randint(0, S), random.randint(0, int(S * frac))
        rr = random.choice([1, 1, 1, 2, 2, 3])
        a = random.randint(110, 230)
        d.ellipse([sx - rr, sy - rr, sx + rr, sy + rr], fill=(a, a, min(255, a + tint)))
    return img.filter(ImageFilter.GaussianBlur(0.8))


def theme_brass(seed):
    img = gradient((10, 12, 38), (22, 40, 84), (196, 128, 52), 0.5, 0.58, 0.22, 0.55)
    img = stars(img, 260, 0.62, seed)
    over = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    od = ImageDraw.Draw(over)
    bx, by = S * 0.5, S * 0.80
    for i in range(1, 15):
        R = i * S * 0.058
        w = max(3, int(14 - i * 0.6))
        a = int(255 * (1 - i / 17))
        col = (232 - i * 3, 176 - i * 4, 78 + i * 2, a)
        od.arc([bx - R, by - R, bx + R, by + R], start=200, end=340, fill=col, width=w)
    for k, (R, al) in enumerate([(70, 255), (46, 255), (22, 255)]):
        c = [(150, 98, 34), (214, 152, 60), (250, 214, 130)][k]
        od.ellipse([bx - R, by - R, bx + R, by + R], fill=c + (al,))
    over = over.filter(ImageFilter.GaussianBlur(1.2))
    img = Image.alpha_composite(img.convert("RGBA"), over)
    haze = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    hd = ImageDraw.Draw(haze)
    for j in range(120):
        a = int(70 * (1 - j / 120))
        hd.rectangle([0, int(S * 0.80) + j, S, int(S * 0.80) + j + 1], fill=(8, 10, 30, a))
    haze = haze.filter(ImageFilter.GaussianBlur(6))
    return Image.alpha_composite(img, haze)


def theme_drift(seed):
    rnd = random.Random(seed)
    img = gradient((8, 14, 36), (18, 58, 84), (120, 70, 150), 0.62, 0.38, 0.3, 0.5)
    img = stars(img, 180, 0.9, seed, tint=40).convert("RGBA")
    # flowing light bands: stacked sine curves, thin and bright toward the middle
    bands = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bands)
    for b in range(26):
        phase = rnd.uniform(0, math.tau)
        amp = 70 + 9 * b
        base = S * (0.30 + 0.018 * b)
        freq = rnd.uniform(0.9, 1.5)
        pts = [(x, base + amp * math.sin(freq * x / S * math.tau + phase) * (0.35 + 0.65 * math.sin(x / S * math.pi)))
               for x in range(0, S + 1, 8)]
        mix = b / 25
        col = (int(90 + 150 * mix), int(210 - 70 * mix), int(235 - 20 * mix), int(40 + 120 * (1 - abs(mix - 0.5) * 2)))
        bd.line(pts, fill=col, width=3 if b % 3 else 5)
    img = Image.alpha_composite(img, bands.filter(ImageFilter.GaussianBlur(1.4)))
    # soft orbs
    orbs = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    od = ImageDraw.Draw(orbs)
    for _ in range(9):
        cx, cy = rnd.randint(150, S - 150), rnd.randint(150, S - 150)
        R = rnd.randint(40, 150)
        c = rnd.choice([(150, 230, 255), (220, 170, 255), (255, 200, 150)])
        for k in range(12):
            rr = R * (1 - k / 12)
            od.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=c + (int(10 + 12 * k),))
    return Image.alpha_composite(img, orbs.filter(ImageFilter.GaussianBlur(10)))


def theme_ripple(seed):
    rnd = random.Random(seed)
    img = gradient((6, 22, 34), (12, 70, 86), (230, 190, 110), 0.5, 0.5, 0.18, 0.35).convert("RGBA")
    over = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    od = ImageDraw.Draw(over)
    centres = [(S * 0.5, S * 0.5)] + [(rnd.uniform(0.2, 0.8) * S, rnd.uniform(0.2, 0.8) * S) for _ in range(2)]
    for ci, (cx, cy) in enumerate(centres):
        for i in range(1, 22 if ci == 0 else 11):
            R = i * S * (0.034 if ci == 0 else 0.03)
            a = int((200 if ci == 0 else 90) * (1 - i / (23 if ci == 0 else 12)))
            col = (200 + 3 * (i % 9), 235, 235, a)
            od.ellipse([cx - R, cy - R, cx + R, cy + R], outline=col, width=max(2, 8 - i // 3))
    od.ellipse([S * 0.5 - 22, S * 0.5 - 22, S * 0.5 + 22, S * 0.5 + 22], fill=(250, 225, 160, 255))
    return Image.alpha_composite(img, over.filter(ImageFilter.GaussianBlur(1.2)))


def theme_dusk(seed):
    rnd = random.Random(seed)
    img = gradient((40, 24, 56), (150, 70, 70), (255, 190, 100), 0.5, 0.52, 0.28, 0.7).convert("RGBA")
    sx, sy, R = S * 0.5, S * 0.52, 120
    halo = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    for k in range(10):
        rr = R + (10 - k) * 14
        hd.ellipse([sx - rr, sy - rr, sx + rr, sy + rr], fill=(255, 215 - k * 3, 140 + k * 3, 14 + k * 6))
    img = Image.alpha_composite(img, halo.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(img)
    d.ellipse([sx - R, sy - R, sx + R, sy + R], fill=(255, 236, 190, 255))
    for layer in range(6):
        base = S * (0.55 + 0.075 * layer)
        amp = 70 - layer * 6
        ph = rnd.uniform(0, math.tau)
        pts = [(0, S)]
        for x in range(0, S + 1, 10):
            h = base - amp * math.sin(x / S * math.tau * (1.1 + 0.3 * layer) + ph) - 25 * math.sin(x / S * 17 + layer)
            pts.append((x, h))
        pts.append((S, S))
        t = layer / 5
        d.polygon(pts, fill=(int(90 - 70 * t), int(44 - 34 * t), int(80 - 55 * t), 255))
    return img


THEMES = {"brass": theme_brass, "drift": theme_drift, "ripple": theme_ripple, "dusk": theme_dusk}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("output", nargs="?", default="cover.jpg")
    ap.add_argument("--theme", choices=sorted(THEMES), default="brass")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--title")
    ap.add_argument("--text-style", choices=["band", "shadow"], default="band")
    a = ap.parse_args()
    img = THEMES[a.theme](a.seed).convert("RGB").resize((640, 640), Image.LANCZOS)
    if a.title:
        img = add_title(img, a.title, a.text_style)
    img.save(a.output, quality=90, optimize=True)
    print(a.output, os.path.getsize(a.output), "bytes")
