"""F1, Chapter 8, fig:vec-mirror-molecules. The two alanines, with the arrows to N, COOH and CH3."""

import numpy as np
from _f1_08 import FIRST, SECOND, SUM

from chb.figlib import FULL, figure, molecules
from chb.figlib import models

TWO = [molecules.structure(f"structures/alanine-{hand}.yaml") for hand in "ld"]


def ways(mol):
    p = [np.array(q, float) for q in models.mo.solid(mol)[1]]
    return p, [p[2] - p[1], p[3] - p[1], p[0] - p[1]]


for _mol, _t in zip(TWO, ("2.57", "-2.57"), strict=True):
    _a, _b, _c = ways(_mol)[1]
    assert f"{_a @ np.cross(_b, _c):.2f}" == _t


@figure("f1-08-mirror-molecules", size=(FULL, 2.7), panels=2, kind="molecule-3d",
        alt="The two forms of alanine as balls and sticks, mirror images of each other. Arrows go from the carbon in the middle to the "
            "nitrogen, to the carbon of COOH and to the carbon of CH3. The triple products are plus 2.57 and minus 2.57.")
def mirror_molecules(left, right):
    for c, mol, turn, words in ((left, TWO[0], 20, "L-alanine, +2.57"), (right, TWO[1], 50, "D-alanine, −2.57")):
        places = np.array(ways(mol)[0])
        more = []
        for i, colour in ((2, FIRST), (3, SECOND), (0, SUM)):
            (u, z0, _), (v, z1, _) = (models._place(places[k], turn, 12, (0, 0), 0.8) for k in (1, i))
            way = (v - u) / np.linalg.norm(v - u)
            more.append(((z0 + z1) / 2 + 0.05, lambda u=u, v=v, way=way, colour=colour: c.arrow(
                tuple(u + 0.27 * way), tuple(v - 0.27 * way), color=colour, width=2.6)))
        models.molecule(c, mol, turn=turn, tilt=12, scale=0.8, more=more)
        c.view(-2.6, 2.6, *((-2.0, 2.0) if c is left else (-2.15, 1.85)))
        c.caption = words
