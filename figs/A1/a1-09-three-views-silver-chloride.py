"""A1, Chapter 9, fig:grv-three-views. A white cloud as one sees it, as ions, and as an equation."""

import math

import numpy as np
from _a1_09 import ANALYTE, STRUT, TITRANT, W, glass, head, ion, lines, page, salt, snow

from chb.figlib import FULL, figure

H = 2.35


@figure("a1-09-three-views-silver-chloride", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three pictures. What you see: a glass with a white cloud. What the ions do: silver and chloride ions sit side by side in two small crystals, a few swim near them, "
            "and some more are on their way. What you write: silver ion plus chloride ion gives solid silver chloride.")
def views(c):
    page(c, FULL, H)
    s = W / 3
    head(c, [(i + 0.5) * s for i in range(3)], 5.55, ("What you see", "What the ions do", "What you write"))
    for i in (1, 2):
        c.segment((i * s, 0.2), (i * s, 5.7), color="light", width=0.8)
    top = glass(c, s / 2, 1.2, 2.8, 3.4, 0.8, "#EEF2F7")
    snow(c, s / 2 - 1.37, 1.23, s / 2 + 1.37, top, 330, 0.075, 8, width=0.3)
    c.text((s / 2, 0.55), STRUT + "white, and nothing to see in it", color="mutedtext")
    a, blocks = 0.34, ((s + 0.7, 3.2, 5, 4), (s + 2.55, 1.75, 4, 4))
    for x, y, nx, ny in blocks:
        salt(c, x, y, nx, ny, a)
    rng, placed = np.random.default_rng(12), []
    for _ in range(20000):
        x, y = rng.uniform(s + 0.25, 2 * s - 0.25), rng.uniform(1.15, 4.9)
        far = all(not (u - 0.5 < x < u + (nx - 1) * a + 0.5 and v - 0.5 < y < v + (ny - 1) * a + 0.5) for u, v, nx, ny in blocks)
        if far and all(math.hypot(x - p, y - q) > 0.75 for p, q in placed):
            ion(c, x, y, "+-"[len(placed) % 2], TITRANT if len(placed) % 2 == 0 else ANALYTE, 0.13 if len(placed) % 2 == 0 else 0.17)
            placed.append((x, y))
        if len(placed) == 8:
            break
    assert len(placed) == 8
    c.text((1.5 * s, 0.55), STRUT + "small grains grow, ion by ion", color="mutedtext")
    x = 2.5 * s
    c.text((x, 3.7), r"$\mathrm{Ag^+(aq) + Cl^-(aq)}$")
    c.arrow((x, 3.3), (x, 2.75), color="muted", width=1.4)
    c.text((x, 2.35), r"$\mathrm{AgCl(s)}$")
    lines(c, x, 0.78, ("one of each for one unit",), color="mutedtext")
