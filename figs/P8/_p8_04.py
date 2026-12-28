"""Shared by the figures of P8, Chapter 4: water with ripples, a fatty acid drawn to scale, a trough with its strip, and the numbers of
the chapter.

A head is red and stands in the water, a tail is a yellow zigzag above it, and a molecule seen from above is a green circle. Water is
blue with a dark blue edge. A word stands beside each colour, so that a figure reads in grey too. Lengths are in centimetres on the
page unless a function says nanometres.
"""

import math
import random

from _p8 import ATTRACT, EDGE, GLASS, GREY, HEAD, METAL, OIL, OILEDGE, REPEL, SEAT, STRUT, TAIL, WATER, ball, body, page, smooth
from _p8_08 import TENSION, cross, curve, fit, hook, panel, plot, poly, table, words
from _p8_ball import bend_of, chain, glass, head, polar, pool, sign, soap, sodium, surface, tail

from chb.figlib import BACK, FILL, FULL, MAIN, MARK, figure, tint

COAT = "#7A4A22"
SKIN = "#D9A77A"
WOOD = "#A9825A"
KT = 4.116e-21                                               # J, at 25 °C
CH2 = 0.127                                                  # nm, the way of one carbon along a stretched chain
LAYER = [(int(r["t_C"]), float(r["area_nm2_per_molecule"]), float(r["pressure_mN_per_m"]))
         for r in table("P8", "palmitic-layer-1917", "extract", "curves.csv")]
assert len(LAYER) == 38


def quad(c, x0, y0, x1, y1, colour, k=0.75, layer=BACK, edge=None, width=1.0):
    """A rectangle with a light fill."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=edge, width=width, fill=tint(colour, k) if k else colour, layer=layer)


def ripple(x0, x1, y, high, n, m=24, start=0.0):
    """n waves on a line from x0 to x1."""
    k = max(2, round(n * m))
    return [(x0 + (x1 - x0) * i / k, y + high * math.sin(2 * math.pi * (n * i / k + start))) for i in range(k + 1)]


def acid(c, p, angle, carbons, s, bend=0.0, kink=0.0, width=1.2, r=0.17):
    """A fatty acid to scale: s centimetres of the page are one nanometre. The head at p, then the stretched chain in the direction
    `angle`. kink turns the chain once in its middle, in degrees. Gives the end of the chain."""
    n, step = carbons - 1, CH2 * s
    pts, q, a = [p], p, angle - bend / 2
    for k in range(1, n + 1):
        q = polar(q, a, step)
        pts.append(polar(q, a + 90, (0.04 if k % 2 else -0.04) * s))
        a += bend / n + (kink if k == n // 2 else 0)
    c.path(pts, color=TAIL, width=width, layer=MAIN)
    c.circle(p, r * s, fill=HEAD, color="white", width=0.5, layer=MARK)
    return q


def scale(c, x, y, s, words_="1 nm", length=1.0):
    """A bar of `length` nanometres (or other units of s) with its words above."""
    b = x + length * s
    c.segment((x, y), (b, y), width=1.4)
    for v in (x, b):
        c.segment((v, y - 0.07), (v, y + 0.07), width=1.0)
    c.text(((x + b) / 2, y + 0.24), STRUT + words_)


def spoon(c, x, y, s=1.0):
    """A spoon with oil from the side, its bowl at (x, y) and its handle to the right."""
    pts = [(x - 0.55 * s, y)] + [(x - 0.55 * s * math.cos(math.pi * i / 20), y - 0.34 * s * math.sin(math.pi * i / 20)) for i in range(21)]
    c.path(pts, closed=True, color=METAL, width=1.1, fill=tint(OIL, 0.35), layer=MAIN)
    c.path(smooth([(x + 0.55 * s, y), (x + 0.95 * s, y + 0.1 * s), (x + 2.0 * s, y + 0.42 * s)]), color=METAL, width=2.4, layer=MAIN)


def spread(n, x0, y0, x1, y1, gap, seed, tries=20000):
    """n places in a rectangle by chance, no two nearer than gap."""
    rnd, out = random.Random(seed), []
    for _ in range(tries):
        p = (rnd.uniform(x0, x1), rnd.uniform(y0, y1))
        if all(math.dist(p, q) >= gap for q in out):
            out.append(p)
            if len(out) == n:
                return out
    raise ValueError(f"only {len(out)} of {n} places")


def seen(c, p, r):
    """A molecule from above."""
    c.circle(p, r, color=SEAT, width=0.7, fill=tint(SEAT, 0.6), layer=MARK)


__all__ = ["ATTRACT", "BACK", "CH2", "COAT", "EDGE", "FILL", "FULL", "GLASS", "GREY", "HEAD", "KT", "LAYER", "MAIN", "MARK", "METAL", "OIL",
           "OILEDGE", "REPEL", "SEAT", "SKIN", "STRUT", "TAIL", "TENSION", "WATER", "WOOD", "acid", "ball", "bend_of", "body", "chain", "cross",
           "curve", "figure", "fit", "glass", "head", "hook", "math", "page", "panel", "plot", "polar", "poly", "pool", "quad", "random",
           "ripple", "scale", "seen", "sign", "smooth", "soap", "sodium", "spoon", "spread", "surface", "table", "tail", "tint", "words"]
