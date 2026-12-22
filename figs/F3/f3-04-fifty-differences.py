"""F3, Chapter 4, fig:tru-fifty-differences. First result minus second result, spot by spot."""

from math import sqrt

from _f3_04 import DIFFERENCES, LATER, MEAN, READ, deviation, mean

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

M, U = mean(DIFFERENCES), deviation(DIFFERENCES) / sqrt(50)
assert abs(M - 2.20) < 1e-9 and abs(deviation(DIFFERENCES) - 3.65) < 0.005 and abs(U - 0.52) < 0.005


@figure("f3-04-fifty-differences", size=(WIDE, 2.2), aspect="auto", kind="graph",
        alt="Fifty dots in columns over an axis from minus 0.010 to plus 0.010 percent. Eight brown dots lie left of zero, "
            "four grey ones on it and 38 blue ones to the right. A short bar under the axis marks the mean, 0.0022, with its "
            "uncertainty of 0.0005; it does not reach zero.")
def fifty_differences(c):
    f = ph.Frame(c, (-11, 11), (-1.6, 9))
    c.segment(f(-11, 0), f(11, 0), width=0.6)
    for k in range(-10, 11, 5):
        c.segment(f(k, 0), f(k, -0.2), width=0.6)
        c.text(f(k, -1.95), "0" if k == 0 else f"{k / 1000:+.3f}".replace("-", "\u2212"), size="footnotesize", pos="center")
    c.segment(f(0, 0), f(0, 9.3), color="muted", width=0.8, dash="dashed")
    seen = {}
    for d in DIFFERENCES:
        seen[d] = seen.get(d, 0) + 1
        c.point(f(d, seen[d] - 0.4), color=READ if d > 0 else LATER if d < 0 else "muted", r=2.9)
    c.segment(f(M - U, -0.95), f(M + U, -0.95), color=MEAN, width=2.6)
    c.point(f(M, -0.95), color=MEAN, r=2.4)
    c.text(f(M + U + 0.3, -0.95), "mean 0.0022 ± 0.0005", pos="right", gap=0, color=MEAN)
    c.text(f(-6, 6.4), "second is higher", color=LATER, pos="center")
    c.text(f(7.6, 8.4), "first is higher", color=READ, pos="center")
    c.text(f(0, -2.95), "first result minus second, in percent of magnesium", pos="center")
