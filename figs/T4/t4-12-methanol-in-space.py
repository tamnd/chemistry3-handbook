"""T4, Chapter 12, Section 2. Two molecules of methanol with a hydrogen bond; the still picture of the moving figure."""

import os

import numpy as np
import yaml

from _t4_12 import FULL, WATER, figure, page, says, words
from chb.figlib import models
from chb.figlib import molecules as mo

H = 2.6
OO = 2.8                                      # angstroms, a usual distance between two oxygen atoms that share a hydrogen bond


def unit_(v):
    return np.asarray(v, float) / np.linalg.norm(v)


def pair():
    """The places of the atoms (C, O, three H, H on O) of the two molecules in angstroms, with the middle at the origin. The first
    gives its hydrogen atom, and the second stands so that its C and its H lean away as the two other corners of a tetrahedron."""
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "structures", "methanol.yaml")
    a = np.array(yaml.safe_load(open(here, encoding="utf-8"))["space"]["xyz"], float)
    a = a - a[1]
    d = unit_(a[5])                                                       # from O to H, the hydrogen bond goes straight on
    n = unit_(np.cross(a[0], d))
    m = np.cross(n, d)                                                    # d, m, n: a frame at the second oxygen atom
    far = [unit_(d / 3 + np.sqrt(8) / 3 * (np.cos(t) * m + np.sin(t) * n)) for t in np.radians((150, 270))]
    u, h = unit_(a[0]), unit_(a[5])                                       # carry the frame (C, H) of the first onto the second
    e = np.column_stack((u, unit_(np.cross(u, h)), np.cross(u, unit_(np.cross(u, h)))))
    w = unit_(np.cross(far[0], far[1]))
    f = np.column_stack((far[0], w, np.cross(far[0], w)))
    b = (f @ e.T @ a.T).T + OO * d
    mid = (a[1] + b[1]) / 2
    side = np.column_stack((d, m, n))                                     # the hydrogen bond lies level, from left to right
    return (a - mid) @ side, (b - mid) @ side


@figure("t4-12-methanol-in-space", size=(FULL, H), kind="molecule-3d",
        alt="Two molecules of methanol as balls and sticks. Each has a carbon atom with three hydrogen atoms and an oxygen atom with one. The hydrogen atom on the oxygen of the left molecule points to the oxygen atom of the right one, and a dotted line joins them. The two oxygen atoms are 0.28 nanometres apart.")
def way(c):
    page(c, FULL, H)
    a, b = pair()
    g = mo.structure("structures/methanol.yaml")
    look = {"turn": 0, "tilt": 0, "scale": 1.3, "at": (6.7, 3.2)}
    models.molecule(c, g, xyz=a, more=models.pieces(c, g, xyz=b, **look), **look)
    p, q = (models._place(a[5] + s * (b[1] - a[5]), look["turn"], look["tilt"], look["at"], look["scale"])[0] for s in (0.2, 0.75))
    c.segment(p, q, color=WATER, width=2.0, dash="dotted")
    words(c, 6.7, 0.75, "hydrogen bond, 0.28 nm from oxygen to oxygen", colour=WATER)
    says(c, 13.3, 6.2, "measured shape, the place of the second one is a model")
