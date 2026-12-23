"""S14, Chapter 4, fig:shr-lab-both-builds. The two clay models of C2H6O, drawn and not photographed."""

import numpy as np
from _s14_04 import ETHANOL, ETHER, MARK, page, words
from _s14_04_clay import SIZE, ball, stick
from chb.figlib import FULL, figure

COLOURS = "real"
K, BOND = 0.4, 1.22


@figure("s14-04-lab-both-builds", size=(FULL, 1.9), kind="drawing",
        alt="Two models of clay balls and toothpicks. Left: C, C and O in a row; the oxygen ball holds one C and one H. Right: C, O and C in "
            "a row; the oxygen ball holds two C. A ring marks the oxygen ball in both.")
def builds(c):
    page(c, FULL, 1.9)
    for d, x, name in ((ETHANOL, 2.0, "O holds C and H"), (ETHER, 8.9, "O holds C and C")):
        assert sorted(a[0] for a in d.atoms) == ["C"] * 2 + ["H"] * 6 + ["O"] and set(d.bonds.values()) == {1}
        p = [np.array([x + BOND * a[1], 2.75 + BOND * a[2]]) for a in d.atoms]
        for i, j in d.bonds:
            stick(c, p[i], p[j], K)
        for a, q in zip(d.atoms, p, strict=True):
            ball(c, q, a[0], K)
            if a[0] == "O":
                c.circle(q, K * SIZE["O"] + 0.12, color=MARK, width=1.6, dash="dashed")
        words(c, (x + BOND, 0.55), name, size="footnotesize")
