"""P2, Chapter 5, fig:far-misconception-equal-amounts. 24 molecules in three mixtures: which one is at equilibrium?"""

import random

from chb.figlib import FULL, figure

COLUMNS, ROWS = 6, 4
MIXTURES = ((12, 1.0), (16, 2.0), (4, 0.2))            # molecules of B, and the K for which the mixture is at rest
assert all(round(b / (24 - b), 6) == k for b, k in MIXTURES)


@figure("p2-05-misconception-equal-amounts", size=(FULL, 1.75), kind="particles",
        alt="Three boxes with 24 molecules each. The first has 12 light and 12 dark ones. The second has 8 light and 16 dark ones. "
            "The third has 20 light and 4 dark ones.")
def misconception_equal_amounts(c):
    rnd = random.Random(3)
    for k, (b, _k) in enumerate(MIXTURES):
        x0 = 7.6 * k
        kinds = ["B"] * b + ["A"] * (24 - b)
        rnd.shuffle(kinds)
        c.path([(x0, 0), (x0 + COLUMNS + 0.4, 0), (x0 + COLUMNS + 0.4, ROWS + 0.4), (x0, ROWS + 0.4)], closed=True, width=0.9)
        for i, kind in enumerate(kinds):
            spot = (x0 + 0.7 + i % COLUMNS + rnd.uniform(-0.16, 0.16), 0.7 + i // COLUMNS + rnd.uniform(-0.16, 0.16))
            c.circle(spot, 0.29, color="ink", fill="accent" if kind == "B" else "#E8EDF1", width=0.7)
        c.text((x0 + COLUMNS / 2 + 0.2, ROWS + 0.95), f"{24 - b} A and {b} B", pos="center")
