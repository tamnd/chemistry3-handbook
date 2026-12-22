"""F1, Chapter 11, fig:cha-prob-boxes. Twelve molecules in two joined boxes, one twice as large as the other."""

import math
import random

from _f1_11 import LIGHT, binomial

from chb.figlib import FULL, figure, tint

H, WIDE_BOX, SMALL_BOX, HOLE = 2.4, 3.2, 1.6, 0.35
CASES = (("(a)", 12, 0), ("(b)", 8, 4), ("(c)", 6, 6))
P = binomial(12, 1 / 3)
assert [f"{100 * P[k]:.2g}" for k in (0, 4, 6)] == ["0.77", "24", "11"]


@figure("f1-11-prob-boxes", size=(FULL, 1.9), kind="particles",
        alt="Three pictures of the same two boxes, joined by a short tube. The left box is twice as large as the right one. (a) has 12 molecules on the left and none on the right, "
            "(b) has 8 and 4, (c) has 6 and 6.")
def prob_boxes(c):
    rng = random.Random(2)
    for i, (name, large, small) in enumerate(CASES):
        x = i * (WIDE_BOX + SMALL_BOX + 1.6)
        r = x + WIDE_BOX + 0.5
        y0, y1 = H / 2 - HOLE / 2, H / 2 + HOLE / 2
        c.polygon([(x, 0), (x + WIDE_BOX, 0), (x + WIDE_BOX, y0), (r, y0), (r, 0), (r + SMALL_BOX, 0), (r + SMALL_BOX, H), (r, H), (r, y1),
                   (x + WIDE_BOX, y1), (x + WIDE_BOX, H), (x, H)], fill=tint(LIGHT, 0.92), color="ink", width=1.1)
        for left, width, count in ((x, WIDE_BOX, large), (r, SMALL_BOX, small)):
            spots = []
            while len(spots) < count:
                p = (left + rng.uniform(0.2, width - 0.2), rng.uniform(0.2, H - 0.2))
                if all(math.dist(p, q) > 0.4 for q in spots):
                    spots.append(p)
            for p in spots:
                c.circle(p, 0.12, fill=LIGHT, color="none", width=0)
        c.text((x, H + 0.45), name, pos="right", gap=0)
