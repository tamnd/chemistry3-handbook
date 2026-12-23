"""O1, Chapter 5, fig:trn-anchor. tert-Butylcyclohexane from the side and from above: the large group is outward."""

import numpy as np
from _o1_05r import COST, page, ratio, words

from chb.figlib import FULL, figure, models, molecules

H = 2.05
assert round(ratio(COST["C(CH3)3"]) / 100) == 39


def turned(xyz, up, along):
    """The places with the direction up on the page and the direction along to the right."""
    y = up / np.linalg.norm(up)
    x = along - np.dot(along, y) * y
    x /= np.linalg.norm(x)
    return (xyz - xyz.mean(0)) @ np.array([x, y, np.cross(x, y)]).T


@figure("o1-05-tert-butyl-lock", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Two views of a model of tert-butylcyclohexane. From the side, the chair and at its right end the large group, which points outward. From "
            "above, the six corners of the ring and the group beside it, with three methyl groups.")
def anchor(c):
    page(c, FULL, H)
    mol = molecules.structure("structures/tert-butylcyclohexane.yaml")
    xyz = np.array(mol.record["space"]["xyz"], float)
    ring, center = xyz[4:10], xyz[1]                 # the record: CH3, C, CH3, CH3, then the ring
    up = np.linalg.svd(ring - ring.mean(0))[2][2]
    side = turned(xyz, up, center - ring.mean(0))
    models.molecule(c, mol, 20, 12, 0.6, (3.5, 2.9), xyz=side)
    models.molecule(c, mol, 0, 78, 0.6, (10.1, 2.9), xyz=side)
    words(c, 3.5, 0.45, "from the side")
    words(c, 10.1, 0.45, "from above")
