"""M1, Chapter 4, fig:stg-summary-three-limits. Free ends of three reactions against time, both in factors of ten."""

import math

from _m1_04 import graph, lines, page

from chb.figlib import FULL, figure

BALANCE, STOP = 0.98, 0.10


def endless(t):
    return 1 / (1 + t)


def slip(t):
    """Free ends of both sorts, as a share of all ends at the start, with 2 percent too few of one sort. The time is counted as in the first one."""
    s = BALANCE
    r = s * math.exp(-(1 - s) * t)
    b = (1 - s) / (1 - r)
    return (r * b + b) / (1 + s)


def closed(t):
    """Second order with a way back that holds a tenth of the ends free: dp/dt = (1-p)^2 - p^2/K."""
    k = (1 / STOP - 1) ** 2
    root = 1 / math.sqrt(k)
    a, b = 1 + root, 1 - root                                # 1/p at the end is a, and the other root of the square is 1/b
    e = math.exp(-2 * root * t)
    return 1 - (1 - e) / (a - b * e)


@figure("m1-04-summary-three-limits", size=(FULL, 3.2), kind="graph",
        alt="The free ends in percent from 100 to 0.1 against the time from 0.1 to 1000, both in factors of ten. One curve falls without a limit. The second one follows it and stops near 1 percent: the slip. The third one stops at 10 percent: the "
            "water.")
def limits(c):
    page(c, FULL, 3.2)
    f = graph(c, (-1, 3), (-3, 0), (1.5, 1.25, 9.8, 7.25), range(-1, 4), range(-3, 1), "time, in units of the first half", "free ends, percent", xl=["0.1", "1", "10", "100", "1000"],
              yl=["0.1", "1", "10", "100"])
    h = 1e-4
    for t in (0.5, 5.0):
        p = 1 - closed(t)
        assert abs((closed(t - h) - closed(t + h)) / (2 * h) - (closed(t) ** 2 - p * p * STOP ** 2 / (1 - STOP) ** 2)) < 1e-6
    for g, colour, dash, end, text in ((closed, "series2", "dashed", STOP, ["the water:", "a closed vessel"]), (slip, "series1", "solid", (1 - BALANCE) / (1 + BALANCE), ["the slip:", "one sort too few"]),
                                       (endless, "series5", "solid", 0.001, ["no limit"])):
        assert abs(g(1000.0) / end - 1) < 0.02
        f.curve(lambda u, g=g: math.log10(g(10 ** u)), color=colour, dash=dash, width=1.9)
        q = f(3, math.log10(g(1000.0)))
        lines(c, q[0] + 0.3, q[1], text, colour, pos="right")
