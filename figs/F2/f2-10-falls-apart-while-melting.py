"""F2, Chapter 10, fig:mel-falls-apart. A crystal under its melt, early and late; in the melt some molecules have broken in two."""

import math
import random

from _f2_10 import CRYSTAL, MELT, STRANGER, oval, tint

from chb.figlib import FULL, figure


def places(seed, n, low):
    rnd, out = random.Random(seed), []
    for _ in range(400000):
        p = (rnd.uniform(0.5, 8.7), rnd.uniform(low, 6.5))
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > 0.9 for q in out):
            out.append(p)
        if len(out) == n:
            return out, rnd
    raise ValueError(len(out))


@figure("f2-10-falls-apart-while-melting", size=(FULL, 2.6), panels=2, kind="particles",
        alt="Two pictures of a crystal, whose molecules stand in rows, under its melt. Early, all molecules of the melt are whole. Later the crystal is lower by two rows, and in the "
            "melt four molecules have broken into a large and a small piece of another colour.")
def apart(a, b):
    for c, rows, n, seed, broken, words in ((a, 4, 15, 8, (), "early: all molecules are whole"), (b, 2, 25, 12, (3, 9, 15, 21), "later: some have broken in two")):
        c.view(0, 9.2, 0, 7.0)
        for k in range(rows):
            for i in range(9 if k % 2 == 0 else 8):
                oval(c, (0.6 + i + (0.5 if k % 2 else 0), 0.5 + 0.86 * k), 35, tint(CRYSTAL, 0.72), CRYSTAL)
        spots, rnd = places(seed, n, 0.5 + 0.86 * rows + 0.1)
        for i, p in enumerate(spots):
            turn = rnd.uniform(0, 180)
            if i in broken:
                u = (math.cos(math.radians(turn)), math.sin(math.radians(turn)))
                c.circle((p[0] - 0.14 * u[0], p[1] - 0.14 * u[1]), 0.25, fill=tint(STRANGER, 0.45), color=STRANGER, width=0.8)
                c.circle((p[0] + 0.27 * u[0], p[1] + 0.27 * u[1]), 0.12, fill=tint(STRANGER, 0.1), color=STRANGER, width=0.8)
            else:
                oval(c, p, turn, tint(MELT, 0.6), MELT)
        c.caption = words
