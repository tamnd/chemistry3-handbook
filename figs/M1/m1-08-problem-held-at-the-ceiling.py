"""M1, Chapter 8, fig:cei-problem-held. 2000 chains of 100 units after 2500 steps up or down, simulated."""

import random

from _m1 import says
from _m1_08 import FULL, HOT, ONE, W, figure, graph, page, tint, words


def held(n=2000, start=100, steps=2500):
    dice, out = random.Random(8), []
    for _ in range(n):
        x = start
        for _ in range(steps):
            x += 1 if dice.random() < 0.5 else -1
            if x == 0:
                break
        out.append(x)
    return out


@figure("m1-08-problem-held-at-the-ceiling", size=(FULL, 2.6), kind="graph",
        alt="Number of chains against their length in steps of 20 units. Before, one tall bar: all 2000 chains have 100 units. After, a broad hill from 0 to about 280 with its top near 100, and at zero a bar of 87 chains that are gone.")
def f(c):
    page(c, FULL, 2.6)
    out = held()
    assert (round(sum(out) / len(out), 1), out.count(0), max(out)) == (100.6, 87, 288)
    g = graph(c, (-20, 300), (0, 400), (1.5, 1.15, W - 0.4, 5.75), [0, 50, 100, 150, 200, 250, 300], [0, 100, 200, 300, 400], "units in the chain", "chains")
    for a in range(1, 300, 20):
        n = sum(a <= x < a + 20 for x in out)
        if n:
            c.polygon([g(a, 0), g(a + 20, 0), g(a + 20, n), g(a, n)], fill=tint(ONE, 0.6), color=ONE, width=0.8)
    c.polygon([g(-14, 0), g(-3, 0), g(-3, 87), g(-14, 87)], fill="white", color=HOT, width=1.2)
    words(c, *g(-15, 165), "87 gone", HOT, "right")
    c.arrow(g(100, 0), g(100, 400), color="ink", width=1.6)
    words(c, *(g(100, 375) + (0.2, 0)), "before: all 2000", "ink", "right")
    words(c, *g(222, 170), "after", ONE)
    says(c, W - 0.4, 6.2, "simulated")
