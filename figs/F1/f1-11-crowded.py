"""F1, Chapter 11, fig:cha-crowded. A net flow without a push: half of each side steps across."""

import math
import random

from _f1_11 import HEAVY, LIGHT, MARK

from chb.figlib import FULL, figure, tint

LEFT, RIGHT = 100, 40
W, H = 4.3, 3.6


def spots(rng, count, x0):
    out = []
    while len(out) < count:
        p = (x0 + rng.uniform(0.15, W - 0.15), rng.uniform(0.15, H - 0.15))
        if all(math.dist(p, q) > 0.25 for q in out):
            out.append(p)
    return out


@figure("f1-11-crowded", size=(FULL, 2.5), kind="particles",
        alt="Left: a box with 100 molecules in its left half and 40 in its right half. In each half every second molecule is marked, 50 on the left and 20 on the right. "
            "Two arrows show 50 going right and 20 going left. Right: the box after the step, with 70 molecules in each half.")
def crowded(c):
    rng = random.Random(3)
    after = (LEFT // 2 + RIGHT // 2, RIGHT // 2 + LEFT // 2)
    assert after == (70, 70) and LEFT // 2 - RIGHT // 2 == 30
    for x, counts, crossed in ((0, (LEFT, RIGHT), (LEFT // 2, RIGHT // 2)), (2 * W + 1.6, after, (RIGHT // 2, LEFT // 2))):
        c.polygon([(x, 0), (x + 2 * W, 0), (x + 2 * W, H), (x, H)], fill=tint(LIGHT, 0.94), color="ink", width=1.0)
        c.segment((x + W, 0), (x + W, H), color="muted", width=0.8, dash="dashed")
        for side in (0, 1):
            mover = (HEAVY, MARK)[side if x == 0 else 1 - side]
            for i, p in enumerate(spots(rng, counts[side], x + side * W)):
                c.circle(p, 0.095, fill=mover if i < crossed[side] else tint(LIGHT, 0.35), color="none", width=0)
            c.text((x + (side + 0.5) * W, H + 0.35), str(counts[side]), pos="center")
    c.text((0, H + 1.1), "before the step", pos="right", gap=0)
    c.text((2 * W + 1.6, H + 1.1), "after it", pos="right", gap=0)
    c.arrow((W - 1.5, -0.5), (W + 1.5, -0.5), color=HEAVY, width=1.6)
    c.text((W - 1.6, -0.5), "50 go right", pos="left", color=HEAVY)
    c.arrow((W + 1.5, -1.15), (W - 1.5, -1.15), color=MARK, width=1.6)
    c.text((W + 1.6, -1.15), "20 go left", pos="right", color=MARK)
