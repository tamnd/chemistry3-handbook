"""A1, Chapter 2, fig:sep-look-here. The corners between the grains hold salt water with its ions, and the glass below holds the same."""

import math

import numpy as np
from _a1_02 import ANALYTE, TITRANT, brine, cup, funnel, go, grain, ion, lines, page

from chb.figlib import FULL, figure

H = 2.55


@figure("a1-02-look-here-first", size=(FULL, H), aspect="auto", kind="particles",
        alt="Left: a funnel with wet sand on its paper, and a glass with clear salt water below it. A circle marks a small place in the sand. Right: this place made "
            "large. Rounded grains touch each other, and blue water fills the corners between them. Ions with plus and minus signs swim in this water.")
def look(c):
    page(c, FULL, H)
    funnel(c, 2.3, 2.9, h=2.6, half=1.75, sand=0.72, film=1.0, seed=2, r=0.12)
    for y in (2.0, 1.75):
        c.circle((2.3, y), 0.05, n=16, fill=brine(1), color=ANALYTE, width=0.5)
    cup(c, 2.3, 0.35, w=2.3, h=1.4, level=0.62, colour=brine(1.0))
    rng = np.random.default_rng(9)
    for i in range(10):
        ion(c, 1.55 + 0.17 * i, 0.55 + 0.45 * rng.random(), "+-"[i % 2], ANALYTE if i % 2 == 0 else TITRANT, r=0.07)
    c.circle((2.65, 4.3), 0.3, n=40, color=TITRANT, width=1.5)
    c.segment((2.9, 4.5), (6.35, 6.05), color=TITRANT, width=0.8)
    c.segment((2.9, 4.1), (6.35, 0.45), color=TITRANT, width=0.8)
    x0, y0, x1, y1 = 6.35, 0.45, 13.2, 6.05
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=brine(0.9), color=TITRANT, width=1.4)
    big = ((7.55, 4.95, 1.02), (9.72, 5.0, 1.02), (11.95, 4.98, 1.02), (8.66, 3.12, 1.04), (10.85, 3.15, 1.06), (7.48, 1.42, 0.93), (9.75, 1.38, 0.9), (12.05, 1.4, 0.95), (6.92, 3.2, 0.5), (12.7, 3.2, 0.46))
    for x, y, r in big:
        grain(c, x, y, r, rng, width=1.0)
    n, k = 0, 0
    placed = []
    while n < 26 and k < 60000:
        k += 1
        x, y = rng.uniform(x0 + 0.2, x1 - 0.2), rng.uniform(y0 + 0.2, y1 - 0.2)
        if all(math.hypot(x - a, y - b) > r + 0.15 for a, b, r in big) and all(math.hypot(x - a, y - b) > 0.31 for a, b in placed):
            placed.append((x, y))
            ion(c, x, y, "+-"[n % 2], ANALYTE if n % 2 == 0 else TITRANT)
            n += 1
    assert n >= 20, n
    lines(c, 7.55, 4.95, ("grain",))
    lines(c, 10.85, 3.15, ("grain",))
    lines(c, 4.75, 1.15, ("the same", "salt water"), color=ANALYTE)
    go(c, (3.95, 0.9), (3.5, 0.75), color=ANALYTE, width=1.0)
    go(c, (5.6, 1.35), (6.6, 2.45), color=ANALYTE, width=1.0)
