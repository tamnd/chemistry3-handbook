"""F2, Chapter 8, fig:dis-vapour-is-a-mixture. Over a mixture of equal parts the vapour has five particles of the one liquid for two of the other."""

import math
import random

from _f2_08 import PALE, WATER

from chb.figlib import WIDE, figure

LIQUID, GAS = (14, 14), (10, 4)
assert GAS[0] / GAS[1] == 2.5


@figure("f2-08-vapour-is-a-mixture", size=(WIDE, 2.6), kind="particles",
        alt="A closed box, half full. In the liquid lie 14 light particles and 14 dark ones. Over it fly 10 light particles and 4 dark ones.")
def mixture(c):
    c.view(-0.4, 19.6, -0.4, 10.6)
    c.path([(0, 0), (12, 0), (12, 4.6), (0, 4.6)], closed=True, color=None, fill=PALE)
    c.segment((0, 4.6), (12, 4.6), color=WATER, width=0.8)
    c.path([(0, 0), (12, 0), (12, 10), (0, 10)], closed=True, width=1.0)
    rng, spots = random.Random(4), []

    def put(box, gap):
        for _ in range(40000):
            p = (rng.uniform(box[0], box[2]), rng.uniform(box[1], box[3]))
            if all(math.hypot(p[0] - q[0], p[1] - q[1]) > gap for q in spots):
                spots.append(p)
                return p
        raise ValueError("no room")
    for i in range(sum(LIQUID)):
        c.circle(put((0.55, 0.55, 11.45, 4.1), 1.0), 0.4, fill="series2" if i % 2 else "white", color="series2", width=1.3)
    for i in range(sum(GAS)):
        c.circle(put((0.6, 5.3, 11.4, 9.4), 1.25), 0.4, fill="white" if i < GAS[0] else "series2", color="series2", width=1.3)
    c.text((12.6, 7.4), "in the vapour: 10 and 4", pos="right")
    c.text((12.6, 2.2), "in the liquid: 14 and 14", pos="right")
