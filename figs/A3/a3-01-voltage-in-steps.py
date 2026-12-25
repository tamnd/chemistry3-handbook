"""A3, Chapter 1, fig:ins-voltage-steps. A voltage that rises smoothly, and a converter with eight steps (3 bits)."""

import math

from _a3 import ANALYTE, DISTURB, page
from _a3_01 import plot
from chb.figlib import FULL, figure


@figure("a3-01-voltage-in-steps", size=(FULL, 2.6), kind="graph",
        alt="A smooth grey curve rises from 0 to nearly 1 volt in ten seconds. A blue staircase with eight steps goes with it, and each step has a "
            "number from 0 to 7 on the right. One step is 0.125 volts high.")
def steps(c):
    page(c, FULL, 2.6)
    f = plot(c, (1.4, 1.35, 11.0, 5.5), (0, 10), (0, 1.0), (0, 2, 4, 6, 8, 10), (0, 0.25, 0.5, 0.75, 1), "time, s", "voltage, V",
             yl=("0", "0.25", "0.50", "0.75", "1.00"))
    smooth = lambda t: 0.98 * (1 - math.cos(math.pi * t / 10)) / 2          # noqa: E731
    f.curve(smooth, 0, 10, color="muted", width=1.6)
    pts, n = [tuple(f(0, 0))], 0
    for i in range(1, 2001):
        t = i / 200
        m = min(7, int(smooth(t) * 8))
        if m != n:
            pts += [tuple(f(t, n / 8)), tuple(f(t, m / 8))]
            n = m
    pts.append(tuple(f(10, n / 8)))
    c.path(pts, color=ANALYTE, width=1.7)
    for k in range(8):
        c.text((11.35, f(0, k / 8)[1]), str(k), color=ANALYTE)
    c.text((11.35, f(0, 1)[1] + 0.42), "number", color=ANALYTE)
    a, b = f(3.0, 0.375), f(3.0, 0.5)
    c.segment((a[0] - 0.3, a[1]), (f(4.2, 0)[0], a[1]), color=DISTURB, width=0.6, dash="dotted")
    c.segment((a[0] - 0.3, b[1]), (f(4.9, 0)[0], b[1]), color=DISTURB, width=0.6, dash="dotted")
    c.arrow(tuple(a), tuple(b), color=DISTURB, width=1.1, both=True)
    c.text((a[0] - 0.35, (a[1] + b[1]) / 2), "one step, 0.125 V", pos="left", color=DISTURB, gap=1)
