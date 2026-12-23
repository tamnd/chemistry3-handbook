"""A2, Chapter 14, fig:cld-case-solved. The letters of the nine carbon lines on the structure of the first case."""

import numpy as np
from _a2 import CARBON, GREY, PROTON, page
from _a2_14 import carbon_lines, small, words

from chb.figlib import FULL, figure

H = 2.6


@figure("a2-14-case-solved", size=(FULL, H), aspect="auto", kind="drawing",
        alt="The skeletal formula of 3-hydroxy-5-methylphenyl ethanoate with the letters A to I on its nine carbon atoms, and a table with the letter, "
            "the shift and the kind of atom of each line.")
def case_solved(c):
    page(c, FULL, H)
    d = small(c, "3-hydroxy-5-methylphenyl-ethanoate", 3.9, 3.3, 6.6, 4.9, most=0.98)
    # the letters in the order of the lines, on the atoms of the record: C=O, C-OH, C-O-CO, C-CH3, two CH, the CH between two O, two CH3
    where = dict(zip("ABCDEFGHI", (2, 7, 5, 10, 9, 12, 6, 11, 1), strict=True))
    at = {k: np.asarray(d.atom(n)) for k, n in where.items()}
    ring = sum(np.asarray(d.atom(n)) for n in (5, 6, 7, 9, 10, 12)) / 6
    for k, p in at.items():
        if k in "BCDEFG":
            q = p + 0.36 * (ring - p) / np.linalg.norm(ring - p)
        else:
            near = np.asarray(d.atom({"A": 1, "H": 10, "I": 2}[k]))
            q = p + 0.34 * (p - near) / np.linalg.norm(p - near) if k != "A" else p + np.array([0.0, 0.36]) * (1 if p[1] > d.atom(3)[1] else -1)
        words(c, *q, k, CARBON)
    kinds = ("C=O of the ester", "C with OH", "C with O-CO", "C with CH$_3$", "CH", "CH", "CH between two O", "CH$_3$", "CH$_3$")
    for x, say, pos in ((8.35, "line", "center"), (9.55, "ppm", "center"), (10.4, "atom", "right")):
        words(c, x, 6.2, say, "mutedtext", pos)
    c.segment((7.9, 5.92), (13.3, 5.92), color=GREY, width=0.8)
    for k, (letter, (shift, _, _), kind) in enumerate(zip("ABCDEFGHI", carbon_lines("first"), kinds, strict=True)):
        y = 5.55 - 0.59 * k
        words(c, 8.35, y, letter, CARBON)
        words(c, 9.55, y, f"{shift:.1f}")
        words(c, 10.4, y, kind, pos="right")
    for a, b in ((4, 5), (7, 8)):
        c.path([(12.75, 5.55 - 0.59 * a), (12.95, 5.55 - 0.59 * a), (12.95, 5.55 - 0.59 * b), (12.75, 5.55 - 0.59 * b)], color=PROTON, width=1.0)
        words(c, 13.18, 5.55 - 0.59 * (a + b) / 2, "?", PROTON)
