"""S14, Chapter 8, fig:met-pool-or-pairs. The same 24 electrons as pairs with a place and as a pool."""

import math

from _s14_08 import STRUT, core, electron, page, pool

from chb.figlib import FULL, figure

PLACES = [(sx * a, sy * a) for a in (2.0, 0.85) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
BONDS = [(k, (k + 1) % 4) for k in range(4)] + [(4 + k, 4 + (k + 1) % 4) for k in range(4)] + [(k, k + 4) for k in range(4)]


@figure("s14-08-pool-or-pairs", size=(FULL, 2.6), kind="particles",
        alt="Two drawings with eight cores of 3+ and 24 electrons each. On the left twelve pairs of electrons stand on the lines between two cores. On the right the "
            "electrons stand at random places on a green ground between all cores.")
def pool_or_pairs(c):
    page(c, FULL, 2.6)
    x, y = 3.3, 3.75
    at = [(x + p[0], y + p[1]) for p in PLACES]
    for a, b in BONDS:
        (px, py), (qx, qy) = at[a], at[b]
        c.segment(at[a], at[b], color="muted", width=0.7)
        m, long = ((px + qx) / 2, (py + qy) / 2), math.dist(at[a], at[b])
        ux, uy = 0.13 * (qx - px) / long, 0.13 * (qy - py) / long
        for s in (-1, 1):
            electron(c, m[0] - s * uy, m[1] + s * ux, 0.1)
    for p in at:
        core(c, p, 3, 0.3)
    c.text((x, 0.5), STRUT + "pairs: each has its place")
    x = 10.0
    box = (x - 2.65, y - 2.65, x + 2.65, y + 2.65)
    rows = [(x + 1.6 * i + (0.0 if abs(j) else 0.0), y + 1.6 * j) for j in (-1, 1) for i in (-1, 0, 1)] + [(x - 0.8, y), (x + 0.8, y)]
    pool(c, box, rows, 24, 3, r=0.3, re=0.1, seed=4, gap=0.12)
    c.text((x, 0.5), STRUT + "pool: it belongs to all")
