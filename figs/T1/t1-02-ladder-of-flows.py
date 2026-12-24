"""T1, Chapter 2, Section 1. Five volume flows on a ruler of powers of ten."""

import math

from _t1 import MASS, WATER, page, words

from chb.figlib import FULL, figure

H = 2.1
FLOWS = (("a drip", 1 * 0.05e-6, "4.3 L a day", 0), ("a kitchen tap", 7.5e-3 / 60, "7.5 L/min", 0), ("a pipeline", 80836.5 / 86400, "0.94 m³/s", 1),
         ("the Rhine", 2900.0, "2900 m³/s", 0), ("the Amazon", 209_000.0, "209,000 m³/s", 1))
X0, X1, A, B = 0.7, 12.7, -8, 6


def at(q):
    return X0 + (X1 - X0) * (math.log10(q) - A) / (B - A)


assert abs(FLOWS[0][1] * 86400 * 1000 - 4.32) < 1e-9


@figure("t1-02-ladder-of-flows", size=(FULL, H), kind="graph",
        alt="A ruler of powers of ten from 10 to the minus 8 to 10 to the 6 cubic metres per second. Marked are a drip at 5 times 10 to the minus 8, a kitchen tap at 1.25 times 10 to the minus 4, a pipeline at 0.94, the Rhine at 2900 and the Amazon at 209,000.")
def way(c):
    page(c, FULL, H)
    y = 1.55
    c.path([(X0 - 0.2, y), (X1 + 0.35, y)], arrow="->", width=1.1)
    for k in range(A, B + 1):
        x = X0 + (X1 - X0) * (k - A) / (B - A)
        c.segment((x, y - 0.1), (x, y + 0.1), width=0.8)
        if k % 2 == 0:
            c.label((x, y - 0.35), f"10^{{{k}}}", pos="center")
    words(c, 6.73, 0.4, "volume flow in cubic metres per second", colour="mutedtext")
    for name, q, unit, up in FLOWS:
        x, h = at(q), 1.0 + 1.15 * up
        c.segment((x, y), (x, y + h), color=MASS, width=0.9)
        c.circle((x, y), 0.13, fill=WATER, color=WATER)
        words(c, x, y + h + 0.45, [name, unit])
