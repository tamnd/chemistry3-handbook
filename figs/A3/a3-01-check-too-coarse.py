"""A3, Chapter 1, fig:ins-check-coarse. One signal and three converters with 4, 5 and 8 bits; the picture does not say which is which."""

import math

from _a3 import ANALYTE, page
from _a3_01 import plot
from chb.figlib import FULL, figure

ORDER = (("A", 5), ("B", 8), ("C", 4))


def wave(t):
    """The signal on a range from 0 to 1."""
    return 0.32 + 0.15 * math.sin(2 * math.pi * t) + 0.06 * math.sin(4 * math.pi * t + 1)


@figure("a3-01-check-too-coarse", size=(FULL, 2.05), kind="graph",
        alt="Three graphs of the same wave, named A, B and C. In A the staircase has steps of middle size, in B no steps can be seen, and in C the steps are "
            "twice as high as in A.")
def coarse(c):
    page(c, FULL, 2.05)
    for k, (name, n) in enumerate(ORDER):
        a = 0.8 + 4.3 * k
        f = plot(c, (a, 0.75, a + 3.85, 4.4), (0, 1), (0, 0.6), (), (0, 0.2, 0.4, 0.6), "time", "", yl=None if k == 0 else ("",) * 4, drop=0.4)
        c.text((a + 1.92, 4.8), name)
        pts, last = [], None
        for i in range(1201):
            t = i / 1200
            y = round(wave(t) * 2 ** n) / 2 ** n
            if last is not None and y != last:
                pts.append(tuple(f(t, last)))
            if y != last or i == 1200:
                pts.append(tuple(f(t, y)))
            last = y
        c.path(pts, color=ANALYTE, width=1.3)
