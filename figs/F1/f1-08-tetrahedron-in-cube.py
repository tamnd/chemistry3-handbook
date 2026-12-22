"""F1, Chapter 8, fig:vec-tetrahedron. Methane in a cube of the edge 2, with the coordinates of its four hydrogens."""

import itertools

import numpy as np
from _f1_08 import CORNERS, FIRST, HEAVY, atom

from chb.figlib import WIDE, figure, models

VIEW = {"turn": 25, "tilt": 15, "at": (0, 0), "scale": 1.35}


@figure("f1-08-tetrahedron-in-cube", size=(WIDE, 3.0), kind="molecule-3d",
        alt="A cube with a carbon atom in the middle. Hydrogen atoms sit at four of its eight corners, at 1, 1, 1; at 1, minus 1, minus "
            "1; at minus 1, 1, minus 1; and at minus 1, minus 1, 1. An arrow goes from the carbon to each of them.")
def tetrahedron_in_cube(c):
    c.fixed = 1.0

    def spot(p):
        return models._place(np.array(p, float), **VIEW)

    parts = []
    far = min(spot(p)[1] for p in itertools.product((-1, 1), repeat=3))
    for p, q in itertools.combinations(itertools.product((-1, 1), repeat=3), 2):
        if sum(i != j for i, j in zip(p, q, strict=True)) == 1:
            (u, z0, _), (v, z1, _) = spot(p), spot(q)
            back = min(z0, z1) < far + 1e-9                # an edge at the farthest corner is hidden
            parts.append(((z0 + z1) / 2 - 3, lambda u=u, v=v, back=back: c.segment(
                u, v, color="muted", width=0.8, dash="dashed" if back else "solid")))
    o = spot((0, 0, 0))[0]
    for p in CORNERS:
        q, z, f = spot(p)
        way = (q - o) / np.linalg.norm(q - o)
        parts.append((z / 2, lambda q=q, way=way, f=f: c.arrow(tuple(o), tuple(q - 0.28 * f * way), color=FIRST, width=HEAVY)))
        parts.append((z - 0.5, lambda q=q, f=f: atom(c, q, "H", 0.27 * f)))
    parts.append((0.0, lambda: atom(c, o, "C", 0.3)))
    for _, draw in sorted(parts, key=lambda t: t[0]):
        draw()
    for p, side in zip(CORNERS, ("right", "below", "left", "left"), strict=True):
        c.text(tuple(spot(p)[0]), "(" + ", ".join(f"{v:g}" for v in p).replace("-", "−") + ")", pos=side, gap=11, color=FIRST)
