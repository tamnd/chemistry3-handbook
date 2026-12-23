"""P4, Chapter 1, fig:rat-line-through-five. Five readings of the film, the line of least squares and its band."""

import math

from _p4_01 import G1, HIDDEN, USED, WIDE, frame, page, pl, tint

from chb.figlib import figure

TS = (10, 20, 30, 40, 50)
FIT = pl.linear_fit(TS, [G1[t] for t in TS])
U = math.sqrt(0.008 ** 2 + 0.01 ** 2 / 12)             # g, the uncertainty of a reading
US = U / (math.sqrt(10) * 10)
assert round(-1000 * FIT.slope, 1) == 4.6 and round(1000 * US, 1) == 0.3


@figure("p4-01-line-through-five", size=(WIDE, 2.4), kind="graph",
        alt="Mass against time. Five open points at 10, 20, 30, 40 and 50 seconds lie close to a straight line that falls by 4.6 "
            "milligrams per second. A light band around the line is narrow in the middle and wider at the ends.")
def five(c):
    page(c, WIDE, 2.4)
    f = frame(c, (0, 60), (148.6, 148.9), (1.35, 0.8, 9.2, 5.35))
    f.axes("t", "m", "s", "g", xticks=range(0, 61, 10), yticks=(148.6, 148.7, 148.8, 148.9), over=0.3)
    line = lambda t: FIT.intercept + FIT.slope * t     # noqa: E731
    half = lambda t: math.hypot(U / math.sqrt(5), US * (t - 30))  # noqa: E731
    ts = [3 + 0.5 * i for i in range(109)]
    c.region([*f.pts(ts, [line(t) + half(t) for t in ts]), *f.pts(ts, [line(t) - half(t) for t in ts])[::-1]], color=HIDDEN, k=0.8)
    c.segment(f(3, line(3)), f(57, line(57)), color=HIDDEN, width=1.2)
    for t in TS:
        c.point(f(t, G1[t]), color=USED, hollow=True, r=2.4)
    c.label(f(36, line(36)), r"4.6 \pm 0.3\ \mathrm{mg/s}", pos="above right", gap=8, color=HIDDEN)
