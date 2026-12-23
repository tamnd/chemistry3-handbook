"""O1, Chapter 3, fig:whe-problem-vitamin. Ascorbic acid with letters at its four groups O-H."""

import numpy as np
from _o1_03 import RIGHT, molecules, page, put

from chb.figlib import figure

W, H = 3.6, 1.9
MOL = molecules.structure("structures/ascorbic-acid.yaml")
GROUP = {"A": 12, "B": 11, "C": 9, "D": 10}
assert all(MOL.atoms[n - 1].symbol == "O" and MOL.atoms[n - 1].h == 1 for n in GROUP.values())


@figure("o1-03-problem-vitamin", size=(W, H), kind="structure",
        alt="The skeletal formula of ascorbic acid: a ring of four carbon atoms and one oxygen atom with a group C=O and a double bond C=C. The OH group A is at "
            "the end of the side chain, B on its middle carbon atom, C on the end of the double bond beside C=O, and D on the other end of the double bond.")
def vitamin(c):
    page(c, W, H)
    d = put(c, lambda cc, p: molecules.skeletal(cc, MOL, p, bond=0.8), 1.7, 2.4)
    for letter, n in GROUP.items():
        a, b = d.atom(n), d.atom(MOL.neighbours(n)[0])
        u = (a - b) / np.linalg.norm(a - b)
        p = a + 0.62 * u + np.array([0.28 if letter in "BD" else 0, 0])
        if letter == "C":
            p = a + np.array([0.95, 0.05])
        if letter == "A":
            p = a + np.array([-0.85, 0.0])
        c.circle(p, 0.24, fill="white", color=RIGHT, width=0.9)
        c.text(p, letter, color=RIGHT, pos="center", gap=0)
