"""M1, Chapter 7: one hour of short lives."""

import random

from _m1_07 import LIVES, MARK, RADICAL, graph, lines, page

from chb.figlib import FULL, figure


H = 2.5


@figure("m1-07-one-hour-of-short-lives", size=(FULL, H), aspect="auto", kind="graph",
        alt="Forty rows under each other over an axis of 60 minutes. In each row lies one small red dot, and the dots are spread over the whole hour without any order.")
def one_hour(c):
    page(c, FULL, H)
    long = 11.5
    f = graph(c, (0, 60), (0, 40), (1.2, 1.1, 1.2 + long, 5.95), (0, 10, 20, 30, 40, 50, 60), (), "time in minutes", "", grid=False)
    dice = random.Random(7)
    size = 600 * LIVES["styrene"][1] / 3600 * long
    assert 0.07 < size < 0.09
    for k in range(40):
        a, b = f(0, k + 0.5), f(60, k + 0.5)
        c.segment(a, b, color="light", width=0.4)
        c.circle((f(60 * dice.random(), 0)[0], a[1]), size / 2, n=16, fill=RADICAL, color=RADICAL, width=0.2, layer=MARK)
    lines(c, 0.55, 3.5, ("40", "chains"))
