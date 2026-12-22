"""F3, Chapter 7, fig:rep-width-of-the-range. Half of the 95 percent range of a mean against N, in standard deviations."""

import math

from _f3_07 import RANGE, T95, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

WIDTH = {n: T95[n - 1] / math.sqrt(n) for n in range(2, 11)}
assert [round(WIDTH[n], 1) for n in (2, 3, 4, 5, 10)] == [9.0, 2.5, 1.6, 1.2, 0.7]


@figure("f3-07-width-of-the-range", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="Bars for 2 to 10 readings that show half the width of the range: 9.0 standard deviations for two readings, 2.5 for three, "
            "1.6 for four, 1.2 for five, and then slowly down to 0.7 for ten.")
def width_of_the_range(c):
    f = ph.Frame(c, (1.4, 10.6), (0, 10))
    f.axes("", "", xticks=list(WIDTH), yticks=[0, 2, 4, 6, 8], over=(0.1, 0.1), grid=False)
    for n, w in WIDTH.items():
        c.polygon([f(n - 0.32, 0), f(n + 0.32, 0), f(n + 0.32, w), f(n - 0.32, w)], fill=tint(RANGE, 0.5), color=RANGE, width=0.8)
        c.text(f(n, w), f"{w:.1f}", pos="above", gap=3, size="footnotesize", color=RANGE)
    c.text(f(1.4, 10.9), "half of the range, in units of s", pos="right", gap=0)
    c.text(f(10.6, -2.0), "number of readings N", pos="left", gap=0)
