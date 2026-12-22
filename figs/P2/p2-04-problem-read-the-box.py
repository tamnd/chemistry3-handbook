"""P2, Chapter 4, fig:why-problem-read-the-box. Two N2 and six H2 before, four NH3 after; the reader writes the equation."""

import math
import random

from _p2_04 import SURR  # noqa: F401  (the checks of the numbers)

from chb.figlib import BACK, FULL, figure
from chb.figlib import chem as ch

W, H = 6.0, 4.0


def places(n, gap, seed):
    rnd = random.Random(seed)
    for _ in range(20000):
        out = []
        for _ in range(400):
            p = (rnd.uniform(0.75, W - 0.75), rnd.uniform(0.75, H - 0.75))
            if all(math.dist(p, q) > gap for q in out):
                out.append(p)
                if len(out) == n:
                    return out
    raise RuntimeError("no places found")


@figure("p2-04-problem-read-the-box", size=(FULL, 1.95), kind="particles",
        alt="Two boxes with an arrow between them. The left box has two molecules of two dark balls with a stripe and six molecules of two "
            "white balls. The right box has four molecules, each with one dark ball and three white ones.")
def problem_read_the_box(c):
    c.view(-0.2, 14.4, -0.2, 4.9)
    for x0, crowd, seed, gap, word in ((0, ["N2"] * 2 + ["H2"] * 6, 8, 1.25, "before"), (8.2, ["NH3"] * 4, 5, 1.7, "after")):
        c.path([(x0, 0), (x0 + W, 0), (x0 + W, H), (x0, H)], closed=True, width=0.9, layer=BACK)
        rnd = random.Random(seed)
        for name, p in zip(crowd, places(len(crowd), gap, seed), strict=True):
            ch.molecule(c, (x0 + p[0], p[1]), name, r=0.42, turn=rnd.uniform(0, 360))
        c.text((x0 + W / 2, H + 0.45), word, pos="center", color="muted")
    c.arrow((6.5, 2), (7.7, 2), width=1.4)
