"""O1, Chapter 8, fig:sub-answer-six. The products of the six exchanges, laid like their starts."""

import math

import numpy as np
from _o1_08 import page, words

from chb.figlib import FULL, figure, molecules

# each molecule is laid like its start: a mirrored or turned layout, and the wedges follow from the record
SIX = (("A", 0.2, 2.0, 4.2, "1-iodobutane", "", 0, 1), ("B", 4.3, 6.0, 4.2, "2-methylbutanenitrile-r", "(R)", 120, 1),
       ("C", 8.0, 10.7, 4.2, "octan-2-ol-s", "(S)", 0, -1), ("D", 0.2, 2.0, 1.35, "1-methyl-4-methylsulfanylcyclohexane-trans", "trans", 0, -1),
       ("E", 4.3, 5.8, 1.35, "3-methylhexan-3-ol-r", "(R), a little more", 0, 1), ("", 0, 9.1, 1.35, "3-methylhexan-3-ol-s", "(S)", 0, 1),
       ("F", 11.4, 12.4, 1.35, None, "", 0, 1))


@figure("o1-08-answer-six-exchanges", size=(FULL, 2.3), kind="structure",
        alt="Seven products. A: 1-iodobutane. B: 2-methylbutanenitrile, (R). C: octan-2-ol, (S). D: a ring of six with a methyl group and SCH3 at opposite corners, on opposite sides, trans. "
            "E: both hands of 3-methylhexan-3-ol, with a little more of (R). F: the ion CH3NH3 plus.")
def answer_six(c):
    page(c, FULL, 2.3)
    for letter, left, x, y, name, note, angle, mirror in SIX:
        words(c, left, y + 1.1, letter, "accent", "right")
        if name is None:
            words(c, x, y, r"$\mathrm{CH_3NH_3^+}$")
            continue
        mol = molecules.structure(f"structures/{name}.yaml")
        s, k = math.sin(math.radians(angle)), math.cos(math.radians(angle))
        xy = np.array(mol.xy) * [mirror, 1] @ np.array([[k, s], [-s, k]])
        mol.xy = [tuple(p) for p in xy]
        middle = (xy.min(axis=0) + xy.max(axis=0)) / 2
        molecules.skeletal(c, mol, at=np.array([x, y]) + 0.55 * (xy[0] - middle), bond=0.55)
        words(c, x, y - 1.05, note, "mutedtext")
