"""A1, Chapter 9, fig:grv-from-inside. A drop from outside makes a crowded place; a reagent that is born in the whole glass makes none."""

import math

import numpy as np
from _a1_09 import STRUT, TITRANT, W, glass, head, lines, page, snow, tint

from chb.figlib import FULL, figure

H = 2.6


@figure("a1-09-reagent-from-inside", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two glasses. Left: a drop falls in, and below that place the reagent is dense and many tiny grains stand close together; the rest of the glass is empty. Right: small dots of the reagent are "
            "spread evenly over the whole glass, and a few larger grains grow far from each other.")
def inside(c):
    page(c, FULL, H)
    s, rng = W / 2, np.random.default_rng(6)
    head(c, (0.5 * s, 1.5 * s), 6.2, ("a drop from outside", "made in the whole glass"))
    x = 0.5 * s
    top = glass(c, x, 1.15, 4.6, 3.9, 0.82)
    for k, r in enumerate((1.05, 0.8, 0.55)):
        c.circle((x, top - 0.72), r * 0.62, n=40, fill=tint(TITRANT, 0.85 - 0.12 * k), color=None)
    c.circle((x, 5.5), 0.13, n=24, fill=TITRANT, color=None)
    c.path([(x - 0.09, 5.58), (x, 5.83), (x + 0.09, 5.58)], fill=TITRANT, color=None)
    snow(c, x - 0.62, top - 1.36, x + 0.62, top - 0.12, 42, 0.075, 2, edge="#334155")
    x = 1.5 * s
    top = glass(c, x, 1.15, 4.6, 3.9, 0.82)
    kept = []
    for i in range(12):
        for j in range(8):
            kept.append((x - 2.1 + 0.382 * i + rng.uniform(-0.08, 0.08), 1.35 + 0.385 * j + rng.uniform(-0.08, 0.08)))
    big = snow(c, x - 1.9, 1.35, x + 1.9, top - 0.2, 7, 0.3, 9, edge="#334155", width=0.9)
    for u, v in kept:
        if v < top - 0.1 and all(math.hypot(u - p, v - q) > r + 0.06 for p, q, r in big):
            c.circle((u, v), 0.045, n=10, fill=TITRANT, color=None)
    lines(c, 0.5 * s, 0.55, ("crowded in one place,", "many tiny grains"), color="mutedtext")
    lines(c, 1.5 * s, 0.55, ("nowhere crowded,", "few grains, and they grow"), color="mutedtext")
