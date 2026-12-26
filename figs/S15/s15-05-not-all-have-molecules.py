"""S15, Chapter 5, fig:pct-not-all-have-molecules. Water with a ring round one molecule, and a layer of a crystal of salt with no ring."""

import math

from _s15 import MARK, page
from _s15_05 import ball, words

from chb.figlib import FULL, figure

WATER_AT = ((1.3, 4.0, 20), (3.0, 4.35, 200), (4.7, 3.9, 95), (1.5, 2.5, 300), (3.3, 2.75, 35), (5.0, 2.35, 150), (2.4, 1.45, 250), (4.1, 1.35, 60))


@figure("s15-05-not-all-have-molecules", size=(FULL, 2.1), kind="particles",
        alt="Left: eight water molecules, each with one O and two H, and a ring round one of them. Right: a layer of a salt crystal, sodium ions and chloride ions in turn, with no ring.")
def f(c):
    page(c, FULL, 2.1)
    for x, y, a in WATER_AT:
        for d in (-52, 52):
            u = math.radians(a + d)
            ball(c, x + 0.36 * math.cos(u), y + 0.36 * math.sin(u), "H", r=0.24, show="none")
        ball(c, x, y, "O", r=0.32)
    x, y, a = WATER_AT[4]
    c.circle((x + 0.1 * math.cos(math.radians(a)), y + 0.1 * math.sin(math.radians(a))), 0.72, color=MARK, width=1.4, dash="dashed")
    words(c, 3.1, 0.4, "water: molecules")
    for i in range(7):
        for j in range(5):
            na = (i + j) % 2 == 0
            ball(c, 7.9 + 0.76 * i, 1.3 + 0.76 * j, "Na" if na else "Cl", r=0.31 if na else 0.44, charge=1 if na else -1, show="symbol")
    words(c, 10.2, 0.4, "salt: ions in one large pattern")
