"""O1, Chapter 8, fig:sub-check-doors. Five skeletons for the check questions, without names."""

import numpy as np
from _o1_08 import page, words

from chb.figlib import FULL, figure, molecules

FIVE = (("A", "1-bromo-2-2-dimethylbutane"), ("B", "1-bromobutane"), ("C", "2-bromobutane"), ("D", "bromomethane"), ("E", "bromoethane"))


@figure("o1-08-check-order-the-doors", size=(FULL, 1.25), kind="structure",
        alt="Five bromides. A: a chain with bromine at its first atom and two methyl groups at the next atom. B: a straight chain of four carbon atoms with bromine at "
            "the end. C: a chain of four with bromine at the second atom. D: CH3Br. E: a chain of two with bromine.")
def check_doors(c):
    page(c, FULL, 1.25)
    for x, (letter, name) in zip((1.7, 4.9, 8.0, 10.4, 12.3), FIVE, strict=True):
        mol = molecules.structure(f"structures/{name}.yaml")
        xy = np.array(mol.xy)
        middle = (xy.min(axis=0) + xy.max(axis=0)) / 2
        molecules.skeletal(c, mol, at=np.array([x, 1.75]) + molecules.BOND * (xy[0] - middle))
        words(c, x, 0.3, letter, "accent")
