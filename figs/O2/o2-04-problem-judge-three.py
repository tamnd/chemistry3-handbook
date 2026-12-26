"""O2, Chapter 4, fig:gri-problem-judge. Three drawings of a hydride and acetone; two of them have an error."""

import numpy as np
from _o2 import bent, page, state
from _o2_04 import tag

from chb.figlib import FULL, figure, molecules

H = 1.6


@figure("o2-04-problem-judge-three", size=(FULL, H), kind="mechanism",
        alt="Three drawings of the ion BH4 minus beside acetone. A: an arrow from a B-H bond to the carbon atom of C=O, and an arrow from the second bond of C=O to oxygen. B: the first arrow starts at the "
            "minus sign on boron, and the second is as in A. C: only the arrow from the B-H bond to carbon, and none to oxygen.")
def judge(c):
    page(c, FULL, H)
    m = molecules.mechanism("mechanisms/tetrahydroborate-and-acetone.yaml")
    y = 1.85
    for letter, x in (("A", 0.3), ("B", 4.8), ("C", 9.3)):
        d, at = state(c, m, 1, x, y, bond=0.8, arrows=letter == "A")
        tag(c, letter, x + 0.15, 3.75)
        if letter == "A":
            continue
        b, h, k, o = (np.asarray(at(n), float) for n in (2, 1, 7, 8))
        if letter == "B":
            s = d.signs[0]
            bent(c, ((s[0] + s[2]) / 2 + 0.12, (s[1] + s[3]) / 2 + 0.05), k + [-0.12, 0.1], 0.5)
            bent(c, (k + o) / 2 + [-0.1, 0.0], o + [-0.17, 0.12], 0.35)
        else:
            bent(c, (b + h) / 2 + [0.0, 0.08], k + [-0.12, 0.1], 0.45)
