"""P2, Chapter 5, fig:far-tagged-atoms. Two marked nitrogen atoms in a mixture at equilibrium: they change places, the count stays."""

import math

from _p2_05 import SHAPES

from chb.figlib import FULL, MAIN, figure
from chb.figlib import chem as ch

MARK = "#F59E0B"
R_MOL = 0.62
# (x, y, turn, marked) for the four pairs and the two single molecules in each of three pictures; marked is 0 or 1
PAIRS = (((2.0, 8.0, 20, None), (7.6, 7.4, 100, None), (3.0, 2.4, 150, None), (7.4, 2.6, 60, None)),
         ((2.0, 7.4, 65, None), (8.0, 7.2, 80, None), (2.4, 2.2, 110, 0), (7.6, 3.0, 145, None)),
         ((1.8, 8.0, 100, None), (8.0, 7.4, 75, 1), (2.6, 2.6, 30, None), (7.3, 2.2, 5, 0)))
SINGLES = (((4.9, 5.4, 15, True), (1.7, 5.2, 200, True)), ((5.0, 4.9, 80, True), (5.2, 8.3, 170, False)),
           ((4.9, 5.2, 120, False), (5.1, 8.5, 0, False)))
WORDS = ("at some moment", "a little later", "later still")


@figure("p2-05-tagged-atoms", size=(FULL, 2.35), panels=3, kind="particles",
        alt="Three pictures of one box with four pairs N2O4 and two single molecules NO2 in each. Two nitrogen atoms have a mark. "
            "In the first picture both are in single molecules, in the second one is in a pair, in the third both are in pairs.")
def tagged_atoms(*panels):
    for c, pairs, singles, words in zip(panels, PAIRS, SINGLES, WORDS, strict=True):
        c.path([(0, 0), (10, 0), (10, 10), (0, 10)], closed=True, color="muted", width=0.7)
        marks = []
        for x, y, a, m in pairs:
            ch.molecule(c, (x, y), "N2O4", r=R_MOL, turn=a, shapes=SHAPES)
            if m is not None:
                marks.append((x, y, a, SHAPES["N2O4"][m][1], 0))
        for x, y, a, m in singles:
            ch.molecule(c, (x, y), "NO2", r=R_MOL, turn=a)
            if m:
                marks.append((x, y, a, *ch.shape("NO2")[0][1:]))
        assert len(pairs) == 4 and len(singles) == 2 and len(marks) == 2
        for x, y, a, u, v in marks:
            k, w = 2 * R_MOL, math.radians(a)
            c.circle((x + k * (u * math.cos(w) - v * math.sin(w)), y + k * (u * math.sin(w) + v * math.cos(w))), 0.62,
                     color=MARK, width=2.2, layer=MAIN)
        c.caption = words
