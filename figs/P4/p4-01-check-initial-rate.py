"""P4, Chapter 1, fig:rat-check-initial-rate. A decay of order one with 0.080 mol/L at the start; its tangent meets zero at 20 min."""

import math

from _p4_01 import USED, WIDE, frame, page

from chb.figlib import figure

C0, K = 80.0, 0.05                                     # mmol/L, 1/min; invented
assert round(C0 * K, 1) == 4.0 and round(1 / K) == 20
assert round(100 * (1 - math.exp(-K * 2))) == 10 and round(C0 * (1 - math.exp(-K * 2)) / 2, 1) == 3.8


@figure("p4-01-check-initial-rate", size=(WIDE, 2.5), kind="graph",
        alt="A concentration in mmol/L against the time in minutes, with a fine grid. The curve starts at 80 and falls ever more slowly: "
            "about 48 after 10 minutes, 29 after 20, 11 after 40 and 4 after 60.")
def read(c):
    page(c, WIDE, 2.5)
    f = frame(c, (0, 60), (0, 80), (1.25, 0.95, 9.3, 5.6))
    for x in range(5, 60, 10):
        c.segment(f(x, 0), f(x, 80), color="#DDE1E6", width=0.4)
    for y in range(10, 80, 20):
        c.segment(f(0, y), f(60, y), color="#DDE1E6", width=0.4)
    f.axes("t", "c", "min", "mmol/L", xticks=range(0, 61, 10), yticks=range(0, 81, 20), over=0.25)
    f.curve(lambda t: C0 * math.exp(-K * t), 0, 60, color=USED)
