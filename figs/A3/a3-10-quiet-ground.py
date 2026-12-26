"""A3, Chapter 10: quiet ground."""

import random

from _a3_10 import ANALYTE, Graph, hill, many, page, words
from chb.figlib import FULL, figure


@figure("a3-10-quiet-ground", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Two records against time. Above, one mass is watched: a peak of 10,000 on a ground that trembles by 250. Below, a pair "
            "of masses is watched: a peak of 2,000 on a ground that looks flat, because it trembles by 5.")
def quiet_ground(c):
    page(c, FULL, 3.2)
    rnd = random.Random(11)
    for k, (t, high, noise, top, ticks) in enumerate((("one mass: 10,000 against 250, 40 to 1", 10000, 250, 12000, (0, 5000, 10000)), ("a pair of masses: 2,000 against 5, 400 to 1", 2000, 5, 2400, (0, 1000, 2000)))):
        g = Graph(c, (0, 10), (-0.06 * top, top), (1.7, 4.9 - 3.6 * k, 11.3, 2.5), range(0, 11, 2) if k else [], ticks, "time, min" if k else "", "")
        c.path([g(u, hill(u, 6, 0.5, high) + rnd.gauss(0, noise)) for u, _ in many(lambda u: 0, 0, 10, 330)], color=ANALYTE, width=1.2)
        words(c, 1.9, g(0, top)[1] + 0.05, t, pos="right")
    words(c, 13.1, 0.35, "model", "mutedtext", "left")
