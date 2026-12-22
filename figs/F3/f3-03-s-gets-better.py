"""F3, Chapter 3, fig:sca-s-gets-better. The relative uncertainty of s against the number of readings."""

import math

import numpy as np
from _f3_03 import SPREAD

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

# JCGM 100:2008, Table E.1: the number of readings and the relative standard deviation of s, in percent.
TABLE = {2: 76, 3: 52, 4: 42, 5: 36, 10: 24, 20: 16, 30: 13, 50: 10}
for _n, _p in TABLE.items():
    _c4 = math.sqrt(2 / (_n - 1)) * math.gamma(_n / 2) / math.gamma((_n - 1) / 2)
    assert abs(100 * math.sqrt(1 - _c4 ** 2) / _c4 - _p) < 0.6


@figure("f3-03-s-gets-better", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="A falling curve against the number of readings on a logarithmic axis, from 71 percent for 2 readings to 10 "
            "percent for 50. Dots for the exact values, 76, 52, 42, 36, 24, 16, 13 and 10 percent, lie on it, or a little "
            "above it for 2 and 3 readings.")
def s_gets_better(c):
    log = math.log10
    f = ph.Frame(c, (log(1.8), log(60)), (0, 82))
    xt = [2, 3, 5, 10, 20, 50]
    f.axes("N", "", xticks=[log(t) for t in xt], xticklabels=[str(t) for t in xt], yticks=[0, 20, 40, 60, 80],
           yticklabels=["0", r"20\,\%", r"40\,\%", r"60\,\%", r"80\,\%"], over=(0.03, 2))
    c.path([f(log(n), 100 / math.sqrt(2 * (n - 1))) for n in np.geomspace(2, 55, 100)], color=SPREAD, width=1.5)
    for n, p in TABLE.items():
        c.point(f(log(n), p), color="ink", r=2.4)
    c.text(f(log(1.8), 91), "uncertainty of the standard deviation", pos="right", gap=0)
    c.label(f(log(6.2), 34), r"\frac{1}{\sqrt{2(N-1)}}", pos="above right", color=SPREAD, gap=3)
    c.text(f(log(3), 52), "3 readings: one half", pos="above right", gap=4)
