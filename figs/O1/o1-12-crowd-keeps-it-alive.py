"""O1, Chapter 12, fig:rad-crowd. The triphenylmethyl radical seen from the front and from the side."""

import math

import numpy as np
from _o1_12 import mol, page, words

from chb import molecule as mo
from chb.figlib import FULL, figure, models

H = 2.6


def twist():
    """The angle between a ring and the plane of the three bonds, from the places of the record."""
    full, xyz = mo.solid(mol("triphenylmethyl-radical"))
    p = np.asarray(xyz, float)
    flat = np.cross(p[1] - p[0], p[7] - p[0])
    ring = np.cross(p[2] - p[1], p[6] - p[1])
    k = abs(flat @ ring) / np.linalg.norm(flat) / np.linalg.norm(ring)
    return math.degrees(math.acos(k))


@figure("o1-12-crowd-keeps-it-alive", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Two views of a model of the triphenylmethyl radical. From the front, three benzene rings stand round one carbon atom like the blades "
            "of a propeller. From the side, the three bonds of the middle carbon lie in one plane and every ring is turned out of it.")
def crowd(c):
    page(c, FULL, H)
    m = mol("triphenylmethyl-radical")
    models.molecule(c, m, turn=0, tilt=0, scale=0.5, at=(3.4, 3.65))
    models.molecule(c, m, turn=0, tilt=78, scale=0.5, at=(10.0, 3.65))
    words(c, 3.4, 0.45, "from the front")
    words(c, 10.0, 0.45, "from the side")
