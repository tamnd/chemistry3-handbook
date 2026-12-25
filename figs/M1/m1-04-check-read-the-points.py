"""M1, Chapter 4, fig:stg-check-read-the-points. Free ends of three invented batches against time on a scale in factors of ten."""

import math

from _m1_04 import dot, graph, page, words

from chb.figlib import FULL, figure

W = FULL * 0.9
TIMES = (0, 1, 2, 4, 8, 16, 24)


def free(name, t):
    """The free ends in percent of all ends at the time t."""
    if name == "L":
        return 100 / (1 + 4 * t)                             # second order, and nothing stops it
    if name == "M":                                          # one sort of ends is there with 4 percent too much
        s, k = 0.96, 4.0
        r = s * math.exp(-k * (1 - s) * t)
        b = (1 - s) / (1 - r)
        return 100 * (r * b + b) / (1 + s)
    return 100 * (1 / 3 + 2 / 3 * math.exp(-1.2 * t))        # stops where a third of the ends is free, as with K = 4


@figure("m1-04-check-read-the-points", size=(W, 2.95), kind="graph",
        alt="The free ends in percent on a scale in factors of ten, from 100 to 1, against the time from 0 to 24 hours. The batch L falls all the time, to 1 percent at 24 hours. The batch M falls at first in the same "
            "way and then stays near 2 percent. The batch N stops near 33 percent after a few hours.")
def read(c):
    page(c, W, 2.95)
    f = graph(c, (0, 24), (0, 2), (1.5, 1.25, 10.9, 6.6), range(0, 25, 4), range(3), "time, h", "free ends, percent", yl=["1", "10", "100"])
    for name, colour, kind in (("N", "series2", "square"), ("M", "series1", "circle"), ("L", "series5", "triangle")):
        f.curve(lambda t, name=name: math.log10(free(name, t)) if t else 2.0, 1e-6, 24, color=colour, width=1.4, n=600)
        for t in TIMES[1:]:
            dot(c, f(t, math.log10(free(name, t))), kind, colour, 0.1)
        words(c, *f(24, math.log10(free(name, 24))), name, colour, pos="right", gap=9)
    assert abs(free("M", 24) - 2.08) < 0.05 and abs(free("L", 24) - 1.03) < 0.01
