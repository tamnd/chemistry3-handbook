"""E1, Chapter 3, fig:tee-lab-graph. The nine points with their amounts and with their logarithms."""

import math

from _e1_03 import CALCIUM, STRUT, TABLE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LOGS = [(p, math.log10(v)) for p, v, _ in TABLE]
SLOPE = (LOGS[6][1] - LOGS[2][1]) / (LOGS[6][0] - LOGS[2][0])
assert round(10 ** -SLOPE, 1) == 9.7


@figure("e1-03-lab-both-ways-graph", size=(FULL, 2.5), kind="graph",
        alt="The nine points in two graphs. On the left, with the amounts, they climb from near zero to 36 at the acid end. On the right, with the logarithms, they lie close to a "
            "straight grey line from 1.6 down to minus 1.")
def both(c):
    a = ph.Frame(c, (3.5, 6.6), (0, 40), box=(0, 0, 5.4, 4.7))
    a.axes(None, None, xticks=[4, 5, 6], yticks=[0, 10, 20, 30, 40])
    c.points([a(p, v) for p, v, _ in TABLE], color=CALCIUM, r=3.0)
    b = ph.Frame(c, (3.5, 6.6), (-1.5, 2), box=(6.8, 0, 12.2, 4.7))
    b.axes(None, None, xticks=[4, 5, 6], yticks=[-1, 0, 1, 2])
    line = lambda x: LOGS[2][1] + SLOPE * (x - LOGS[2][0])
    c.path([b(x, line(x)) for x in (3.55, 6.55)], color="#6B7280", width=1.2)
    c.points([b(p, v) for p, v in LOGS], color=CALCIUM, r=3.0)
    c.text((0.1, 5.1), STRUT + "calcium, mmol/L", pos="right", gap=0)
    c.text((6.9, 5.1), STRUT + "log of the calcium", pos="right", gap=0)
    for x in (2.7, 9.5):
        c.text((x, -0.95), STRUT + "pH")
    c.view(-0.95, 12.5, -1.2, 5.4)
