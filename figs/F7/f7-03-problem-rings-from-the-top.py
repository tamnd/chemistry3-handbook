"""F7, Chapter 3, fig:fbd-rings. Five rings of four carbon atoms with two chlorine atoms, from the top."""

import math

import numpy as np
from _f7_02 import ce
from _f7_03 import page

from chb.figlib import FULL, figure

CORNERS = [(-1, 1), (1, 1), (1, -1), (-1, -1)]                          # carbon atoms 1 to 4, seen from the top
ROWS = [("1,1", ((0, 1), (0, -1)), 4), ("cis-1,2", ((0, 1), (1, 1)), 2), ("trans-1,2", ((0, 1), (1, -1)), 2),
        ("cis-1,3", ((0, 1), (2, 1)), 4), ("trans-1,3", ((0, 1), (2, -1)), 4)]


def moves(chlorine):
    """How many moves of a flat square ring leave the set of chlorine places as it is."""
    places = {(*CORNERS[k], up) for k, up in chlorine}
    count = 0
    for m in ([[a, 0], [0, b]] for a in (1, -1) for b in (1, -1)):
        for swap in (False, True):
            for up in (1, -1):
                g = np.array(m) @ (np.array([[0, 1], [1, 0]]) if swap else np.eye(2, dtype=int))
                count += {(*(int(t) for t in g @ np.array(p[:2])), up * p[2]) for p in places} == places
    return count


def bond(c, p, q, up):
    """A wedge from p to q for up, short cross lines that grow for down."""
    (x, y), (u, v) = p, q
    n = math.dist(p, q)
    a, b = -(v - y) / n * 0.11, (u - x) / n * 0.11
    if up > 0:
        c.path([p, (u + a, v + b), (u - a, v - b)], closed=True, color=None, fill="ink")
        return
    for k in range(1, 7):
        t = k / 6
        c.segment((x + t * (u - x) - t * a, y + t * (v - y) - t * b), (x + t * (u - x) + t * a, y + t * (v - y) + t * b), color="ink", width=1.3)


@figure("f7-03-problem-rings-from-the-top", size=(FULL, 1.7), kind="structure",
        alt="Five squares, each a ring of four carbon atoms with two chlorine atoms. 1,1: a wedge and a dashed line at the same corner. cis-1,2: wedges at two neighbouring corners. trans-1,2: a wedge and a dashed line at neighbouring corners. cis-1,3: wedges at two opposite corners. trans-1,3: a wedge and a dashed line at opposite corners.")
def rings(c):
    page(c, FULL, 1.7)
    for k, (name, chlorine, many) in enumerate(ROWS):
        assert moves(chlorine) == many, (name, moves(chlorine))
        x, y, r = 1.55 + 2.6 * k, 2.35, 0.46
        put = lambda p, x=x, y=y, r=r: (x + r * p[0], y + r * p[1])
        c.path([put(p) for p in CORNERS], closed=True, color="ink", width=1.5)
        for place, up in chlorine:
            px, py = CORNERS[place]
            way = (px * 0.71, py * 0.71)
            if name == "1,1":
                way = (-0.35, 0.94) if up > 0 else (-0.94, 0.35)
            a = put((px, py))
            b = (a[0] + 0.56 * way[0], a[1] + 0.56 * way[1])
            bond(c, a, b, up)
            c.label((a[0] + 0.79 * way[0], a[1] + 0.78 * way[1]), ce("Cl"), pos="center", size="small")
        c.text((x, 0.45), name, size="small")
