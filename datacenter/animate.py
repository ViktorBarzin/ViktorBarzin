"""Animate the datacenter poster: blinking LEDs, packets in the pipes, fire, pager, z z z, bell."""
import math
import random
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import ndimage

SRC, OUT = sys.argv[1], sys.argv[2]
N = 24  # frames per loop
base = Image.open(SRC).convert("RGB")
W, H = base.size
A = np.asarray(base).astype(np.float32)
rng = random.Random(7)

# Blue LEDs: small saturated-blue blobs blink on their own phase.
r, g, b = A[..., 0], A[..., 1], A[..., 2]
blue = (b > 170) & (b - r > 90)
labels, n = ndimage.label(ndimage.binary_dilation(blue, iterations=2))
sizes = ndimage.sum(np.ones_like(labels), labels, range(1, n + 1))
leds = []
for i, s in enumerate(sizes, start=1):
    ys, xs = np.nonzero(labels == i)
    on_pipe = 990 <= xs.mean() <= 1380 and 330 <= ys.mean() <= 500
    if 6 <= s <= 600 and not on_pipe:
        period = rng.choice([4, 6, 8, 12, 24])
        off = set(rng.sample(range(period), k=max(1, period // 4)))
        leds.append((labels == i, period, rng.randrange(period), off))

# Fire regions (x0, y0, x1, y1).
FIRES = [(1283, 600, 1346, 684), (1452, 540, 1536, 600)]
PAGER = (1388, 720, 1416, 738)

# Pipe paths as polylines in image pixels; packets flow cabinet -> houses.
def crop2img(pts):
    return [(980 + x / 2, 300 + y / 2) for x, y in pts]

PIPES = [
    crop2img([(40, 240), (95, 255), (115, 310), (150, 368), (220, 374), (480, 366), (560, 345),
              (595, 290), (625, 250), (680, 238), (770, 238)]),
    crop2img([(270, 304), (480, 304), (530, 280), (555, 215), (590, 165), (630, 152), (720, 150),
              (752, 125), (760, 85)]),
]


def resample(path, step=1.0):
    out = []
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        d = math.hypot(x1 - x0, y1 - y0)
        for k in range(int(d / step)):
            t = k * step / d
            out.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t))
    out.append(path[-1])
    return out


PIPES = [resample(p) for p in PIPES]
PACKETS_PER_PIPE = 4
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 26)
INK = (58, 34, 18)
BELL = (392, 145)
HEAD = (1440, 600)

fire_noise = [rng.uniform(0.85, 1.25) for _ in range(N)]


def frame(f):
    a = A.copy()
    for mask, period, phase, off in leds:
        if (f + phase) % period in off:
            a[mask] = a[mask] * 0.35
    for x0, y0, x1, y1 in FIRES:
        reg = a[y0:y1, x0:x1]
        warm = (reg[..., 0] > 150) & (reg[..., 0] > reg[..., 2] + 60)
        shift = int(round(2 * math.sin(2 * math.pi * f / N * 3)))
        rolled = np.roll(reg, shift, axis=0)
        k = fire_noise[f]
        reg[warm] = np.clip(rolled[warm] * k, 0, 255)
    x0, y0, x1, y1 = PAGER
    if f % 6 < 3:
        a[y0:y1, x0:x1] = a[y0:y1, x0:x1] * 0.55
    im = Image.fromarray(a.astype(np.uint8))

    glow = Image.new("RGB", (W, H), 0)
    gd = ImageDraw.Draw(glow)
    top = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    td = ImageDraw.Draw(top)
    for path in PIPES:
        L = len(path)
        for p in range(PACKETS_PER_PIPE):
            pos = int((p / PACKETS_PER_PIPE + f / N / PACKETS_PER_PIPE) * L) % L
            x, y = path[pos]
            gd.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(60, 140, 255))
            td.rounded_rectangle((x - 8, y - 8, x + 8, y + 8), radius=3, outline=(170, 220, 255, 255),
                                 width=2, fill=(40, 110, 255, 220))
            td.rectangle((x - 3, y - 3, x + 3, y + 3), fill=(235, 245, 255, 255))
    glow = glow.filter(ImageFilter.GaussianBlur(7))
    im = Image.fromarray(np.clip(np.asarray(im).astype(np.int16) + np.asarray(glow).astype(np.int16), 0, 255)
                         .astype(np.uint8))

    # z z z rising from the sleeper's head, three staggered, fading out.
    for i in range(3):
        t = ((f / N) + i / 3) % 1.0
        x = HEAD[0] - 20 - 70 * t + 6 * math.sin(t * 6)
        y = HEAD[1] - 20 - 110 * t
        size = 26 + 22 * t
        alpha = int(255 * (1 - t) ** 0.7)
        font = FONT.font_variant(size=int(size))
        td.text((x, y), "z", font=font, fill=(250, 236, 200, alpha), stroke_width=3,
                stroke_fill=INK + (alpha,))

    # Alarm bell ripples on the beat.
    if f % 8 < 4:
        bx, by = BELL
        for rad in (34, 46):
            td.arc((bx - rad, by - rad, bx + rad, by + rad), 300, 340, fill=INK + (230,), width=3)
            td.arc((bx - rad, by - rad, bx + rad, by + rad), 200, 240, fill=INK + (230,), width=3)
    im = Image.alpha_composite(im.convert("RGBA"), top).convert("RGB")
    return im


for f in range(N):
    frame(f).save(f"{OUT}/f{f:02d}.png")
print("leds", len(leds))
