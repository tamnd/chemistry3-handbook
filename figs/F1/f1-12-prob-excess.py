"""F1, Chapter 12, fig:apx-prob-excess. Equal amounts, and ten times as much B, before and after half of A has gone."""

import random

from _f1_12 import SHORT, THIRD
from _f1_12d import excess

from chb.figlib import FULL, figure, tint

assert round(excess(10), 2) == 0.51
BOXES = (("20 A, 20 B", 20, 20), ("10 A, 10 B", 10, 10), ("4 A, 40 B", 4, 40), ("2 A, 38 B", 2, 38))


@figure("f1-12-prob-excess", size=(FULL, 2.0), kind="particles",
        alt="Four boxes with small balls. The first has 20 A and 20 B, the second 10 A and 10 B: both have halved. The third has 4 A and 40 B, the fourth "
            "2 A and 38 B: A has halved, and B is nearly the same.")
def prob_excess(c):
    rng = random.Random(12)
    for k, (words, na, nb) in enumerate(BOXES):
        x = 5.35 * k + (0.35 if k > 1 else -0.35)
        c.path([(x, 0), (x + 4.6, 0), (x + 4.6, 4.6), (x, 4.6), (x, 0)], color="ink", width=1.0)
        places = []
        while len(places) < na + nb:
            p = (x + rng.uniform(0.35, 4.25), rng.uniform(0.35, 4.25))
            if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.50 ** 2 for q in places):
                places.append(p)
        for i, p in enumerate(places):
            col = SHORT if i < na else THIRD
            c.circle(p, 0.21, fill=col if i < na else tint(THIRD, 0.6), color=col, width=0.8)
        c.text((x + 2.3, 5.2), words, pos="center")
        if k % 2 == 0:
            c.arrow((x + 4.7, 2.3), (x + 5.25, 2.3), color="ink", width=1.0)
