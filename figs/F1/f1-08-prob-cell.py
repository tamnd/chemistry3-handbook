"""F1, Chapter 8, fig:vec-prob-cell. A layer of graphite from above, with its cell (handbookgraphite)."""

import itertools

import numpy as np
from _f1_08 import FIRST, floor

from chb.figlib import WIDE, figure

A = 2.464
SITES = [np.array(p) for p in ((0, 0), (1 / 3, 2 / 3))]
assert round(float(np.linalg.norm(floor(-1 / 3, 1 / 3, A))), 3) == 1.423


@figure("f1-08-prob-cell", size=(WIDE, 2.7), kind="crystal",
        alt="A net of hexagons with a carbon atom at each corner. A slanting cell with the edge 2.464 angstrom is drawn into it. "
            "Its corner lies on one carbon atom, and a second carbon atom lies inside it, at one third and two thirds of the edges.")
def prob_cell(c):
    c.fixed = 1.0
    k = 1.05
    middle = floor(0.5, 0.5, A)
    atoms = []
    for (i, j), s in itertools.product(itertools.product(range(-4, 5), repeat=2), SITES):
        p = k * (floor(*(s + (i, j)), A) - middle)
        if abs(p[0]) < 4.4 and abs(p[1]) < 2.75:
            atoms.append(p)
    c.polygon([tuple(k * (floor(*p, A) - middle)) for p in ((0, 0), (1, 0), (1, 1), (0, 1))], fill="#E3ECF4", color=FIRST, width=1.6)
    for p, q in itertools.combinations(atoms, 2):
        if np.linalg.norm(p - q) < k * 1.5:
            c.segment(tuple(p), tuple(q), color="muted", width=1.3)
    c.points([tuple(p) for p in atoms], color="ink", r=3.0)
    for (x, y), name, side in (((0, 0), "(0, 0)", "left"), ((1 / 3, 2 / 3), "(1/3, 2/3)", "right")):
        p = tuple(k * (floor(x, y, A) - middle))
        c.point(p, r=4.4, color=FIRST)
        c.text(p, name, pos=side, gap=6, color=FIRST)
    p, q = (k * (floor(*w, A) - middle) for w in ((0, 0), (1, 0)))
    c.text(tuple((p + q) / 2), "2.464 Å", pos="above", gap=5, color=FIRST)
