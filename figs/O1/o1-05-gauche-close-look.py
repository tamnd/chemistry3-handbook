"""O1, Chapter 5, fig:trn-gauche-close. Gauche and anti butane, and the two hydrogen atoms of the ends that are nearest."""

import numpy as np
from _o1_05 import DEAR, chain, page, words

from chb.figlib import FULL, figure, models, molecules

COLOURS = "real"
H = 2.15


def nearest(xyz):
    """The nearest pair of hydrogen atoms of the two CH3 groups, and their distance."""
    pairs = [(float(np.linalg.norm(xyz[i] - xyz[j])), i, j) for i in (4, 5, 6) for j in (11, 12, 13)]
    return min(pairs)


GAUCHE_GAP, ANTI_GAP = nearest(chain([60]))[0], nearest(chain([180]))[0]
assert round(GAUCHE_GAP, 2) == 1.87 and round(ANTI_GAP, 2) == 4.32


@figure("o1-05-gauche-close-look", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Two models of butane. In the gauche shape a dashed line joins two hydrogen atoms of the two ends, 1.87 ångströms from "
            "each other. In the anti shape the nearest two are 4.32 ångströms from each other.")
def gauche_close(c):
    page(c, FULL, H)
    mol = molecules.structure("structures/butane.yaml")
    for x, turn, a, b, name in ((3.4, 60, 205, 38, "gauche"), (10.0, 180, 15, 15, "anti")):
        xyz = chain([turn])
        xyz = xyz - xyz.mean(0)
        gap, i, j = nearest(xyz)
        models.molecule(c, mol, a, b, 0.78, (x, 3.3), xyz=xyz)
        p, q = (models._place(xyz[k], a, b, (x, 3.3), 0.78)[0] for k in (i, j))
        u = (q - p) / np.linalg.norm(q - p)
        c.segment(p + 0.24 * u, q - 0.24 * u, color=DEAR, width=1.4, dash="dashed")
        words(c, x, 0.5, f"{name}: {gap:.2f} Å")
