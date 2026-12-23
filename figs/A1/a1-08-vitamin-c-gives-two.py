"""A1, Chapter 8, fig:rdx-ring. The skeleton of vitamin C and what it becomes, with the two groups that change."""

import numpy as np
from _a1_08 import STRUT, TITRANT, ce, electron, page, tint

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
H = 2.35
BEFORE = molecules.structure("structures/ascorbic-acid.yaml")
AFTER = molecules.structure("structures/dehydroascorbic-acid.yaml")
assert (BEFORE.formula, AFTER.formula) == ("C6H8O6", "C6H6O6")
BOND, SPOTS = 0.87, (8, 9)                             # the oxygen atoms of the two OH groups on the double bond


@figure("a1-08-vitamin-c-gives-two", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two skeletons with an arrow between them. In vitamin C, two OH groups on the double bond of the ring are marked. In the product both are double-bonded "
            "oxygen atoms, and the double bond of the ring is gone. Over the arrow two electrons and two protons leave.")
def ring(c):
    page(c, FULL, H)
    first = np.asarray(BEFORE.xy, float)
    marks = [first[i] for i in SPOTS]
    for x, mol, name, formula in ((2.68, BEFORE, "vitamin C", "C6H8O6"), (10.55, AFTER, "dehydroascorbic acid", "C6H6O6")):
        xy = np.asarray(mol.xy, float)
        at = np.array([x, 3.4]) - BOND * ((xy.min(0) + xy.max(0)) / 2 - xy[0])
        for m in marks:
            assert min(np.hypot(*(p - m)) for p in xy) < 0.02     # the same places in both drawings
            c.circle(tuple(at + BOND * (m - xy[0]) + (0.06, 0)), 0.45, n=48, fill=tint(TITRANT, 0.75), color=TITRANT, width=0.9, layer=0)
        molecules.skeletal(c, mol, at=at, bond=BOND)
        c.text((x, 0.95), STRUT + name)
        c.text((x, 0.42), ce(formula), color="mutedtext")
    c.arrow((5.7, 3.2), (7.45, 3.2), width=1.2)
    for x in (6.38, 6.78):
        electron(c, x, 3.65, 0.13)
    c.text((6.58, 4.25), STRUT + "2 electrons")
    c.text((6.58, 2.75), "$\\mathrm{2\\,H^{+}}$")
