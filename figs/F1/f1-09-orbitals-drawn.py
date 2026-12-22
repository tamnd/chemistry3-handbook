"""F1, Chapter 9, fig:eig-orbitals-drawn. The sum and the difference of the two orbitals of ethene; the places come from structures/ethene.yaml."""

import math

import numpy as np
from _f1_09 import KEEP, OTHER

from chb import molecule
from chb.figlib import FULL, figure, models, molecules, style

TURN, TILT, SCALE, SIZE = 12, 14, 0.6, 0.95 * math.sqrt(1.5)


def signs(mol, second):
    """The four balls of two orbitals side by side, each with its distance to the reader. The plane is the one of all six atoms."""
    places = np.array(molecule.solid(mol)[1])
    up = np.linalg.svd(places - places.mean(axis=0))[2][2]
    out = []
    for p, k in zip(places[:2], (1, second), strict=True):
        for side in (1, -1):
            q, z, f = models._place(p + side * (SIZE + 0.1) * up * np.sign(up[1]), TURN, TILT, (0.0, 0.0), SCALE)
            out.append((z, q, SIZE * SCALE * f, side * k > 0))
    return out


@figure("f1-09-orbitals-drawn", size=(FULL, 2.2), panels=2, kind="orbital",
        alt="Two models of ethene with a ball above and a ball below each carbon. In the sum both upper balls are teal and both lower ones are "
            "white. In the difference teal and white change places from the left carbon to the right one, and a dashed line between the "
            "carbons marks the plane without an electron.")
def orbitals_drawn(*cs):
    mol = molecules.structure("structures/ethene.yaml")
    for c, s, words, k in zip(cs, (1, -1), ("the sum (1, 1), the lower level", "the difference (1, −1), the higher level"), (KEEP, OTHER), strict=True):
        balls = [(z, lambda c=c, q=q, r=r, plus=plus: c.circle(q, r, n=48, fill="accent" if plus else "white", opacity=0.5, width=style.CONSTR))
                 for z, q, r, plus in signs(mol, s)]
        models.molecule(c, mol, TURN, TILT, SCALE, more=balls)
        if s < 0:
            c.path([(0, -1.35), (0, 1.35)], color=k, width=1.2, dash="dashed")
        c.view(-2.1, 2.1, -1.5, 1.5)
        c.caption = words
