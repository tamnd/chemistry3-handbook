"""P2, Chapter 7, fig:cat-turns. One iodide ion and the 29 molecules of peroxide that fall to its share."""

import random

from _p2_07 import SHAPES

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch

COLOURS = "real"
MORE = {**SHAPES, "I-": [("I", 0, 0)]}
EACH = round((100 * 0.030 / 34.01) / (0.50 / 166.0))
assert EACH == 29 and round(97.0 / 18.015 / (3.0 / 34.01)) == 61      # molecules of water for one of peroxide


@figure("p2-07-turns", size=(WIDE, 2.3), kind="particles",
        alt="A box with one violet iodide ion in the middle and 29 molecules of hydrogen peroxide around it.")
def turns(c):
    rnd = random.Random(4)
    c.rounded_rect(-0.9, -0.9, 13.9, 6.9, 0.2, width=0.8, fill="white")
    # a grid of 6 by 5 places with the ion on one of them
    spots = [(i, j) for j in range(5) for i in range(6)]
    assert len(spots) == EACH + 1
    for i, j in spots:
        p = (0.4 + 2.44 * i + (0 if (i, j) == (3, 2) else rnd.uniform(-0.2, 0.2)), 0.1 + 1.45 * j)
        if (i, j) == (3, 2):
            ch.molecule(c, p, "I-", r=0.42, shapes=MORE)
        else:
            ch.molecule(c, p, "H2O2", r=0.36, turn=rnd.choice((0, 180)) + rnd.uniform(-22, 22), shapes=MORE)
