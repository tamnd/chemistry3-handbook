"""F2, Chapter 10, fig:mel-stranger. The edge of a crystal under a melt of its own kind, and under a melt in which one molecule in five is a stranger."""

import math
import random

from _f2_04 import PUSH
from _f2_10 import CRYSTAL, MELT, STRANGER, oval, tint

from chb.figlib import FULL, figure

TURNS = (7.95, 4.55)       # the stranger that comes down and finds no seat


def places(seed, n):
    """Places in the melt that do not touch, away from the arrows and from the stranger that turns round."""
    rnd, out = random.Random(seed), []
    for _ in range(200000):
        p = (rnd.uniform(0.5, 8.7), rnd.uniform(3.9, 6.6))
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > 0.86 for q in out) and abs(p[0] - 2.75) > 0.55 and not (4.7 < p[0] < 8.6 and p[1] < 5.3):
            out.append(p)
        if len(out) == n:
            return out, rnd
    raise ValueError(len(out))


@figure("f2-10-stranger-in-the-melt", size=(FULL, 2.7), panels=2, kind="particles",
        alt="Two pictures of the edge of a crystal, whose molecules stand in rows, under its melt. In the first the melt holds only molecules of the same kind; a thick arrow "
            "leads out of the crystal and an arrow of the same thickness leads back. In the second one molecule in five of the melt is a stranger. The arrow out is as thick as "
            "before, the arrow back is thinner, and a stranger turns round at the edge.")
def stranger(a, b):
    spots, rnd = places(3, 14)
    spots.append(TURNS)
    turns = [rnd.uniform(0, 180) for _ in spots]
    odd = {1, 6, 14}
    for c, mixed in ((a, False), (b, True)):
        c.view(0, 9.2, 0, 7.0)
        for k in range(4):
            for i in range(9 if k % 2 == 0 else 8):
                oval(c, (0.6 + i + (0.5 if k % 2 else 0), 0.5 + 0.86 * k), 35, tint(CRYSTAL, 0.72), CRYSTAL)
        for i, (p, turn) in enumerate(zip(spots, turns, strict=True)):
            if mixed and i in odd:
                c.circle(p, 0.36, fill=tint(STRANGER, 0.45), color=STRANGER, width=0.8)
            else:
                oval(c, p, turn, tint(MELT, 0.6), MELT)
        c.arrow((2.6, 3.35), (2.8, 5.0), color=PUSH, width=2.2)
        c.arrow((5.5, 5.0), (5.9, 3.4), color=MELT, width=1.2 if mixed else 2.2)
    b.path([(6.85, 5.0), (6.95, 4.1), (7.35, 3.7), (7.75, 3.8), (7.9, 4.13)], color=STRANGER, width=1.2, arrow="->", smooth=True)
    a.caption = "one kind in the melt"
    b.caption = "one in five is a stranger"
