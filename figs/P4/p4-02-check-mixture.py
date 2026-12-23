"""P4, Chapter 2, fig:fad-check-mixture. Two partners that start at 1.0 and 0.6 and react one for one."""

import math

from _p4_02 import WIDE, frame, page

from chb.figlib import figure

a = lambda t: 0.4 / (1.0 / 0.6 * math.exp(0.4 * t) - 1)      # noqa: E731


@figure("p4-02-check-mixture", size=(WIDE, 2.0), kind="graph",
        alt="Two curves against time. One starts at 1.0 and comes to rest at 0.4. The other starts at 0.6 and goes to zero.")
def mixture(c):
    page(c, WIDE, 2.0)
    f = frame(c, (0, 12), (0, 1), (1.6, 0.6, 8.6, 4.4))
    f.axes("t", "c", xticks=(), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), over=0.2)
    f.curve(a, 0, 12, color="ink", width=1.6)
    f.curve(lambda t: a(t) + 0.4, 0, 12, color="ink", width=1.6, dash="dashed")
