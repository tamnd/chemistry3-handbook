"""B1, Chapter 1, fig:cel-34. All 34 free protons of the model bacterium at pH 7.2, and a small corner with the groups that hold the others.
A group with a pKa of 7.2 is half filled at this pH."""

import numpy as np
from _b1 import STRUT, page
from _b1_01 import frame, protons, rod
from _b1_numbers import BUFFER, CELL, PH_CELL, copies, with_proton

from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

FREE = copies(10 ** -PH_CELL, CELL["inside"] * 1e-15)
HALF = with_proton(PH_CELL, BUFFER["phosphate in a cell"])
assert round(FREE) == 34 and abs(HALF - 0.5) < 1e-9


@figure("b1-01-thirty-four-protons", size=(FULL, 2.0), kind="particles",
        alt="Left, a rod with 34 dots, the free protons of the whole cell. A small square in it is marked, and lines lead from it to a large square on the right. The large square is full of small circles, half of them filled and half empty. They are the groups that hold a proton or can take one. No free proton is in it.")
def f(c):
    page(c, FULL, 2.0)
    x, y, long, wide = 3.2, 2.7, 6.0, 3.0
    rod(c, x, y, long, wide, "#EEF5FB", "ink", width=1.2)
    places = protons(34, long, wide)
    for a, b in places:
        c.circle((x + a, y + b), 0.075, fill="ink", color=None)
    q, m = 0.09, (x + 2.28, y + 0.16)                 # the corner that the right part shows: no free proton in it
    assert min(np.hypot(m[0] - x - a, m[1] - y - b) for a, b in places) > 0.2
    frame(c, m[0] - q, m[1] - q, 2 * q, 2 * q, fill="#FFFFFF", color="accent", width=1.2)
    x0, y0, side = 8.35, 0.75, 3.95
    frame(c, x0, y0, side, side, fill="#EEF5FB", color="accent", width=1.2, layer=BACK)
    for s in (-1, 1):
        c.segment((m[0] + q, m[1] + s * q), (x0, y0 + side / 2 + s * side / 2), color="accent", width=0.7, dash="dashed")
    rng, n = np.random.default_rng(5), 10
    full = set(rng.permutation(n * n)[:round(HALF * n * n)].tolist())
    for k in range(n * n):
        a, b = divmod(k, n)
        p = (x0 + side * (a + 0.5) / n + rng.uniform(-0.05, 0.05), y0 + side * (b + 0.5) / n + rng.uniform(-0.05, 0.05))
        c.circle(p, 0.11, fill="#FFFFFF", color="ink", width=0.9)
        if k in full:
            c.circle(p, 0.065, fill="ink", color=None)
    c.text((x, 4.75), STRUT + "the whole cell: 34 free protons")
    c.text((x0 + side / 2, 4.9), STRUT + "a corner: groups")
    c.circle((x0 - 0.65, 0.3), 0.11, fill="#FFFFFF", color="ink", width=0.9)
    c.circle((x0 - 0.65, 0.3), 0.065, fill="ink", color=None)
    c.text((x0 - 0.45, 0.3), STRUT + "holds its proton", pos="right", gap=0)
    c.circle((x0 + 2.75, 0.3), 0.11, fill="#FFFFFF", color="ink", width=0.9)
    c.text((x0 + 2.95, 0.3), STRUT + "can take one", pos="right", gap=0)
