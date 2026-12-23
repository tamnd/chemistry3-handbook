"""O1, Chapter 9, fig:eli-bridge. 1-Bromobicyclo[2.2.1]heptane, and the tent at its head beside the flat place of an alkene."""

import numpy as np
from _o1_09 import CENTRE, OUT, WRONG, ball, cross, mark, page, put_sk, words

from chb import molecule as mo
from chb.figlib import FULL, figure, models
from _o1_09 import record


@figure("o1-09-not-on-the-bridge", size=(FULL, 2.1), kind="structure",
        alt="Left, the skeletal formula of 1-bromobicyclo[2.2.1]heptane. Middle, its model: the carbon atom at the head has its three carbon neighbours all on one side, like a "
            "tent. Right, the flat place of an alkene, where the three neighbours lie in one plane with the atom; a cross stands between the two.")
def bridge(c):
    page(c, FULL, 2.1)
    d, at = put_sk(c, "1-bromobicyclo-2-2-1-heptane", 0.6, 3.0, 0.9)
    n = 1 + next(i for i, a in enumerate(d.mol.atoms) if a.symbol == "Br")
    mark(c, at(n), OUT, 0.3)
    mol = record("1-bromobicyclo-2-2-1-heptane")
    models.molecule(c, mol, turn=20, tilt=10, scale=0.72, at=(6.3, 3.0))
    o = np.array([11.2, 3.0])
    ends = [o + [-1.3, 0.0], o + [0.75, 0.85], o + [0.75, -0.85]]
    c.polygon([o + [-2.0, -0.95], o + [0.7, -1.35], o + [1.95, 0.75], o + [-0.7, 1.35]], fill="#EEF2F7", color="light", width=0.8)
    for k, e in enumerate(ends):
        if k == 0:
            for s in (0.07, -0.07):
                c.segment(o + [0, s], e + [0, s], color="ink", width=1.3)
        else:
            c.segment(o, e, color="ink", width=1.4)
        ball(c, e, 0.24, "#9CA3AF")
    ball(c, o, 0.28, CENTRE)
    words(c, 1.8, 0.45, "the bromide")
    words(c, 6.3, 0.45, "a tent at the head")
    words(c, 11.2, 0.45, "flat, as an alkene needs it")
    cross(c, 8.75, 3.0, 0.22)
