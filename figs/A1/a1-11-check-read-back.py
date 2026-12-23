"""A1, Chapter 11, fig:cal-check-read-back. Five standards, their best line and the height of a sample."""

import math

from _a1_11 import STRUT, TITRANT, best, dots, page, plot

from chb.figlib import FULL, figure

X = (0, 2, 4, 6, 8)
Q = 0.004 * math.sqrt(3 / 10)
Y = [0.010 + 0.040 * x + Q * d for x, d in zip(X, (-1, 2, 0, -2, 1), strict=True)]
a, b, s, *_ = best(X, Y)
assert (round(a, 6), round(b, 6), round(s, 6)) == (0.01, 0.04, 0.004)


@figure("a1-11-check-read-back", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Five points at 0, 2, 4, 6 and 8 milligrams per litre near a line that starts at 0.01 and reaches 0.33 at 8. A dashed level line shows the signal of the sample, 0.17.")
def check(c):
    page(c, FULL, 2.7)
    f = plot(c, (1.4, 1.3, 11.9, 6.0), (0, 9), (0, 0.4), range(0, 10), [k / 20 for k in range(9)], "mg/L", "signal", yl=[f"{k / 20:.2f}" for k in range(9)])
    f.curve(lambda t: 0.01 + 0.04 * t, 0, 9, color="ink", width=1.3)
    dots(f, X, Y)
    c.segment(tuple(f(0, 0.17)), tuple(f(9, 0.17)), color=TITRANT, width=1.4, dash="dashed")
    c.text(tuple(f(9, 0.17) + (0.15, 0)), STRUT + "sample", pos="right", color=TITRANT)
