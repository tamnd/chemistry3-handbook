"""P2, Chapter 2, fig:sol-weak-not-thin. The same small volume of a strong solution of a weak acid and of a thin solution of an
acid that splits completely."""

import random

from _p2_02 import ACID, anion, cation, tint, view_box

from chb.figlib import FULL, figure
from chb.figlib import elements as el

WEAK, SPLIT, THIN = 75, 1, 8                    # 0.10 and 0.010 mol/L in the same volume; one molecule in 75 is split
assert 7.4 < 0.010 / 0.10 * WEAK < THIN and round(0.10 / WEAK, 4) == 0.0013


@figure("p2-02-weak-not-thin", size=(FULL, 1.25), panels=2, kind="particles",
        alt="Two boxes of the same volume. The left box has 74 whole acid molecules and one split one, so one free hydrogen "
            "ion. The right box has 8 hydrogen ions and 8 acid ions and no whole molecule.")
def weak_not_thin(a, b):
    rnd = random.Random(6)
    free = el.colour("H")
    for c, words in ((a, "0.10 mol/L, one in 75 is split"), (b, "0.010 mol/L, all are split")):
        view_box(c, 0, 0, 11.4, 3.2)
        c.text((5.7, -0.55), words)
    for k in range(WEAK):
        x, y = 0.5 + (k % 15) * 0.743 + rnd.uniform(-0.06, 0.06), 0.4 + (k // 15) * 0.6 + rnd.uniform(-0.05, 0.05)
        if k == 37:
            anion(a, (x - 0.1, y), 0.23, colour=tint(ACID, 0.35))
            cation(a, (x + 0.28, y + 0.3), 0.17, colour=free)
            continue
        a.circle((x + 0.17, y + 0.09), 0.1, width=0.35, fill="white")
        a.circle((x, y), 0.2, width=0.4, fill=tint(ACID, 0.35))
    for k in range(THIN):
        x = 1.4 + (k % 4) * 2.8 + rnd.uniform(-0.35, 0.35)
        y = 0.8 + (k // 4) * 1.55 + rnd.uniform(-0.25, 0.25)
        anion(b, (x - 0.55, y), 0.23, colour=tint(ACID, 0.35))
        cation(b, (x + 0.75, y + rnd.uniform(-0.3, 0.3)), 0.17, colour=free)
