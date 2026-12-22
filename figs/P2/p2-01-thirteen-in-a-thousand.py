"""P2, Chapter 1, fig:eqp-thirteen-in-a-thousand. How many molecules of acetic acid are split in weak vinegar."""

import math
import random

from _p2_01 import ACID, OXYGEN

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

ch.conserved({"CH3COOH": 1}, {"CH3COO-": 1, "H+": 1})
DG = -369.31 - (-396.46)                               # kJ/mol, NBS Technical Note 270-3, pages 132 and 133
K = math.exp(-DG * 1000 / (8.314462618 * 298.15))
C0 = 0.1                                               # mol/L
X = (-K + math.sqrt(K * K + 4 * K * C0)) / 2           # x^2/(c0 - x) = K, with no correction for the ions
assert round(1000 * X / C0) == 13 and round(X, 4) == 0.0013
ALT = ("A field of 1000 small dots, 50 in a row and 20 rows. Thirteen of them, spread over the field, are large and "
       "dark. The other 987 are pale.")


@figure("p2-01-thirteen-in-a-thousand", size=(FULL, 2.5), alt=ALT, kind="particles")
def thirteen(c):
    split, rnd = set(), random.Random(11)
    while len(split) < 13:
        i, j = rnd.randrange(1, 49), rnd.randrange(1, 19)
        if all(abs(i - a) + abs(j - b) > 4 for a, b in split):
            split.add((i, j))
    d, n = 0.264, 0
    for i in range(50):
        for j in range(20):
            n += 1
            if (i, j) in split:
                c.circle((d * i, d * j), 0.115, n=32, width=0.8, color=OXYGEN, fill=OXYGEN)
            else:
                c.circle((d * i, d * j), 0.075, n=20, width=0.5, color=ACID, fill=tint(ACID, 0.7))
    assert n == 1000 and len(split) == 13
    y = -0.6
    c.circle((1.2, y), 0.075, n=20, width=0.5, color=ACID, fill=tint(ACID, 0.7))
    c.text((1.4, y), "whole: 987", pos="right")
    c.circle((6.4, y), 0.115, n=32, width=0.8, color=OXYGEN, fill=OXYGEN)
    c.text((6.6, y), "split into two ions: 13", pos="right")
