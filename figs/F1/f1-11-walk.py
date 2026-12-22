"""F1, Chapter 11, fig:cha-walk. Ten simulated walks of 100 steps, and the ends of 2000 walks with the bell."""

import math
import random

from _f1_11 import HEAVY, LIGHT, MARK
from _f1_11b import COINS100, bars
from _f1_11e import bell

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

SEED = 5


@figure("f1-11-walk", size=(FULL, 2.5), aspect="auto", panels=2, share=False, kind="graph",
        alt="Left: ten jagged lines that all start at zero and spread out over 100 steps. They end between 14 below and 20 above. A shaded band, open to the right, shows the root of "
            "the number of steps. Right: bars for the ends of 2000 such walks, highest at zero, with a bell curve over them.")
def walk(a, b):
    rng = random.Random(SEED)
    root = [(n, math.sqrt(n)) for n in range(101)]
    a.caption = "ten walks"
    pl.plot_frame(a, 0, 100, -32, 32, x=r"\text{steps}", y=r"\text{place}", xticks=(0, 50, 100), yticks=(-20, 0, 20))
    a.polygon(root + [(n, -y) for n, y in reversed(root)], fill=tint(MARK, 0.8), color="none", width=0)
    for i in range(10):
        place, line = 0, [(0, 0)]
        for n in range(1, 101):
            place += rng.choice((-1, 1))
            line.append((n, place))
        assert -14 <= place <= 20
        a.path(line, color=(LIGHT, HEAVY)[i % 2], width=0.6)
    ends = {}
    for _ in range(2000):
        end = 2 * sum(rng.random() < 0.5 for _ in range(100)) - 100
        ends[end] = ends.get(end, 0) + 1
    assert abs(math.sqrt(sum(e * e * n for e, n in ends.items()) / 2000) - 10) < 0.5
    assert abs(ends[0] - 2000 * COINS100[50]) < 40
    b.caption = "the ends of 2000 walks"
    pl.plot_frame(b, -34, 34, 0, 190, x=r"\text{place}", y=r"\text{walks}", xticks=(-30, -20, -10, 0, 10, 20, 30), yticks=(0, 50, 100, 150))
    for e, n in ends.items():
        if abs(e) < 34:
            bars(b, [n], tint(LIGHT, 0.4), first=e, width=1.6)
    b.path([(x / 2, 2 * 2000 * bell(x / 2, 10)) for x in range(-68, 69)], color=HEAVY, width=1.6)
