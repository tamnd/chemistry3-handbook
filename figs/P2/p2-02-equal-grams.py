"""P2, Chapter 2, fig:sol-equal-grams. One gram of vitamin C and one gram of sugar, counted in molecules."""

import random

from _p2_02 import ACID, SUGAR, sugar, tint, view_box

from chb.figlib import FULL, figure

M_C, M_S = 176.12, 342.30
MMOL = (1000 / M_C, 1000 / M_S)
assert [round(v, 1) for v in MMOL] == [5.7, 2.9] and round(MMOL[0] / MMOL[1], 2) == 1.94
DRAWN = [round(4 * v) for v in MMOL]          # four signs for each millimole
assert DRAWN == [23, 12]


@figure("p2-02-equal-grams", size=(FULL, 1.95), panels=2, kind="particles",
        alt="Two boxes of the same size. The left box has 23 small molecules of vitamin C, the right one 12 larger molecules "
            "of sugar. Each box stands for one gram: 5.7 and 2.9 millimoles.")
def equal_grams(a, b):
    for c, n, words, seed in ((a, DRAWN[0], "1.0 g of vitamin C: 5.7 mmol", 2), (b, DRAWN[1], "1.0 g of sugar: 2.9 mmol", 8)):
        rnd = random.Random(seed)
        cols, rows = (6, 4) if n > 12 else (4, 3)
        view_box(c, 0, 0, 10.4, 5.4)
        for k in range(n):
            x = (k % cols + 0.5) * 10.4 / cols + rnd.uniform(-0.2, 0.2)
            y = (k // cols + 0.5) * 5.4 / rows + rnd.uniform(-0.12, 0.12)
            if c is b:
                sugar(c, (x, y), 0.62, rnd.uniform(0, 180))
            else:
                c.circle((x, y), 0.4, width=0.5, fill=tint(ACID, 0.35))
        c.text((5.2, -0.6), words)
