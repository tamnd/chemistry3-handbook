"""P1, Chapter 14, fig:sti-ice-lattice. Five molecules of ice, and a layer of the lattice seen from above."""

import math

import numpy as np
from _p1_14 import OO, held, ice, pull

from chb.figlib import FULL, elements, figure, models, molecules

VIEW = {"turn": 12, "tilt": 8, "scale": 0.95, "at": (3.4, 3.1)}
FIVE = ice()
for k in range(1, 5):
    assert abs(np.linalg.norm(FIVE[k][0] - FIVE[0][0]) - OO / 100) < 1e-9


@figure("p1-14-ice-lattice", size=(FULL, 2.7), kind="molecule-3d",
        alt="Left: a water molecule in the middle of four others. Its two hydrogens point at the oxygen atoms of two neighbours, "
            "and the other two neighbours each point a hydrogen at its oxygen. Right: oxygen atoms seen from above, joined "
            "by dashed lines to rings of six with an empty middle.")
def ice_lattice(c):                                     # one unit is 1 cm
    water = molecules.structure("structures/water.yaml")
    o = [m[0] for m in FIVE]
    more = [held(c, FIVE[0][1], o[1], VIEW), held(c, FIVE[0][2], o[2], VIEW), held(c, FIVE[3][1], o[0], VIEW), held(c, FIVE[4][1], o[0], VIEW)]
    for m in FIVE[1:]:
        more += models.pieces(c, water, xyz=m, **VIEW)
    models.molecule(c, water, xyz=FIVE[0], more=more, **VIEW)
    side = 0.42 * OO / 100 * 8 ** 0.5 / 3                                # a bond of the layer, seen from above
    points = set()
    for i, j in ((0, 0), (1, 0), (0, 1), (1, 1)):                        # four rings of six
        x, y = 8.7 + side * 3 ** 0.5 * (i + j / 2), 1.7 + 1.5 * side * j
        points |= {(round(x + side * math.cos(t), 6), round(y + side * math.sin(t), 6)) for t in np.radians(range(30, 390, 60))}
    assert len({(round(x, 3), round(y, 3)) for x, y in points}) == len(points) == 16
    points = sorted(points)
    for n, p in enumerate(points):
        for q in points[:n]:
            if abs(math.dist(p, q) - side) < 0.01:
                pull(c, p, q, width=1.6)
    for p in points:
        elements.atom(c, p, "O", 0.25, "symbol")
    c.view(0, 13.0, 0, 6.2)
