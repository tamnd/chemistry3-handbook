"""F1, Chapter 11, fig:cha-snapshots. Six simulated pictures of the cell, with their free ions counted."""

import random

from _f1_11 import HEAVY, IONS, MARK
from _f1_11b import draw, in_rod, rod, spread

from chb.figlib import FULL, figure, tint

RNG = random.Random(2)
COUNTS = [draw(RNG, IONS) for _ in range(6)]


@figure("f1-11-snapshots", size=(FULL, 2.5), kind="particles",
        alt="Six rods with round ends, the same cell at six moments. The dots inside are its free ions: 25, 18, 25, 32, 30 and 29. The dots "
            "sit at other places each time.")
def snapshots(c):
    assert COUNTS == [25, 18, 25, 32, 30, 29]
    many = [draw(RNG, IONS) for _ in range(20000)]
    mean, sigma = spread([many.count(k) for k in range(80)])
    assert abs(mean - IONS) < 0.15 and abs(sigma - IONS ** 0.5) < 0.1    # the way of drawing against the exact result
    rng, k = random.Random(5), 1.5
    for i, n in enumerate(COUNTS):
        x, y = 4.75 * (i % 3), -2.3 * (i // 3)
        rod(c, x, y, k, MARK, tint(MARK, 0.85))
        for u, v in in_rod(rng, n):
            c.circle((x + k * u, y + k * v), 0.07, fill=HEAVY, color="none", width=0)
        c.text((x + k * 1.33, y - 0.35), f"{n} free ions", pos="center")
