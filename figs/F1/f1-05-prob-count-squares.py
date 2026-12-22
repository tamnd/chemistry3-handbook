"""F1, Chapter 5, fig:are-prob-count-squares. A falling rate on squared paper."""

import math

from _f1_05 import CURVE

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def rate(t):
    return math.exp(-t / 5)


@figure("f1-05-prob-count-squares", size=(WIDE, 3.0), kind="graph",
        alt="A rate in millimoles per litre and minute against the time from 0 to 10 minutes, on squared paper. Each square is "
            "1 minute wide and 0.1 high. The curve falls from 1.0 at the start over 0.37 at 5 minutes to 0.14 at 10 minutes.")
def prob_count_squares(c):
    assert round(rate(5), 2) == 0.37 and round(rate(10), 2) == 0.14 and round(5 * (1 - math.exp(-2)), 2) == 4.32
    f = ph.Frame(c, (0, 10), (0, 1.1), box=(0, 0, 11.6, 6.8))
    for i in range(1, 11):
        c.segment(f(i, 0), f(i, 1.1), color="#C6CBD6", width=0.6)
    for j in range(1, 12):
        c.segment(f(0, 0.1 * j), f(10, 0.1 * j), color="#C6CBD6", width=0.6)
    f.axes("", "", "", "", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), over=0.3)
    c.curve([f(0.1 * i, rate(0.1 * i)) for i in range(101)], color=CURVE, width=1.8)
    c.text((0.1, 7.5), "rate (mmol/L per minute)", pos="right", gap=0)
    c.text((11.6, -1.25), "time (min)", pos="left", gap=0)
