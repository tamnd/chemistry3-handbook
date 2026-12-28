"""M3, Chapter 9, fig:lum-spot. A cut through paper with a dry part and an oily part."""

import math

import numpy as np
from _m3_09 import BACK, FILL, page, ray, rect, words

from chb.figlib import FULL, figure

H = 2.7
COLOURS = "real"


def fibres(x0, x1, y0, y1, rows, wide, seed):
    """Flat ovals in rows: the cut ends of fibres. Gives (x, y, a, b) of each."""
    g = np.random.default_rng(seed)
    out = []
    step = (y1 - y0) / rows
    for j in range(rows):
        x = x0 + 0.5 * wide * g.uniform(0.5, 1.1)
        while x < x1:
            a = wide * g.uniform(0.40, 0.52)
            if x + a > x1 + 0.1:
                break
            out.append((x, y0 + (j + 0.5) * step + 0.02 * g.normal(), a, 0.36 * step * g.uniform(0.85, 1.1)))
            x += 2 * a + 0.1 * g.uniform(0.6, 1.6)
    return out


@figure("m3-09-spot-from-both-sides", size=(FULL, H), kind="drawing",
        alt="A cut through a sheet of paper made of rows of flat clear fibres. On the left air lies between the fibres: thick rays come from above, most of the light turns back up, and a thin "
            "ray goes on below. On the right oil fills the space: most of each ray goes straight through, and thin rays turn back.")
def spot(c):
    page(c, FULL, H)
    y0, y1, mid = 2.35, 4.35, 6.73
    rect(c, 0.6, y0, mid, y1, colour=None, width=0, fill="#FFFFFF", layer=BACK)
    rect(c, mid, y0, 12.9, y1, colour=None, width=0, fill="#F2D27A", layer=BACK)
    for x, y, a, b in fibres(0.65, 12.85, y0, y1, 6, 0.95, 4):
        t = [2 * math.pi * k / 40 for k in range(40)]
        c.polygon([(x + a * math.copysign(abs(math.cos(u)) ** 0.7, math.cos(u)), y + b * math.copysign(abs(math.sin(u)) ** 0.7, math.sin(u))) for u in t], color="#A08A5B", width=0.6, fill="#F6EEDB", layer=FILL)
    c.segment((mid, y0 - 0.35), (mid, y1 + 0.35), color="muted", width=0.9, dash="dashed")
    ray(c, [(3.55, 6.0), (3.55, 4.1)], width=4.6)
    ray(c, [(3.2, 4.0), (2.05, 5.75)], width=2.6)
    ray(c, [(3.9, 4.0), (5.05, 5.75)], width=2.6)
    ray(c, [(3.55, 2.6), (3.75, 1.35)], width=0.9)
    ray(c, [(9.7, 6.0), (9.7, 1.3)], width=4.6)
    ray(c, [(9.45, 4.2), (8.85, 5.6)], width=0.9)
    ray(c, [(9.95, 4.2), (10.55, 5.6)], width=0.9)
    words(c, 3.6, 6.4, "dry: air between the fibres")
    words(c, 9.8, 6.4, "oily: oil between the fibres")
    words(c, 3.6, 0.85, "little light comes through")
    words(c, 9.8, 0.85, "most light comes through")
