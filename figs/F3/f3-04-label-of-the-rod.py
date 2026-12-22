"""F3, Chapter 4, fig:tru-label-of-the-rod. The mean of the rod with two uncertainties."""

from math import sqrt

from _f3_04 import FIRST, LATER, MEAN, READ, SECOND, deviation, mean

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

ALL = FIRST + SECOND
M, U, HALF = mean(ALL), deviation(ALL) / sqrt(100), (mean(FIRST) - mean(SECOND)) / 2
assert abs(M - 67.76) < 1e-9 and abs(U - 0.30) < 0.005 and abs(HALF - 1.10) < 1e-9


@figure("f3-04-label-of-the-rod", size=(WIDE, 1.7), aspect="auto", kind="graph",
        alt="An axis from 0.066 to 0.070 percent. Two dots at 0.0667 and 0.0689 are the means of the rounds. The mean of all, 0.0678, "
            "with a short bar of 0.0003 reaches neither of them. The same mean with a bar of 0.0011 reaches from one to the other.")
def label_of_the_rod(c):
    f = ph.Frame(c, (65.7, 71.6), (0, 3))
    c.segment(f(65.9, 0), f(70.1, 0), width=0.6)
    for k in range(66, 71):
        c.segment(f(k, 0), f(k, -0.09), width=0.6)
        c.text(f(k, -0.33), f"{k / 1000:.3f}", size="footnotesize", pos="center")
    c.text(f(68, -0.78), "magnesium, in percent", pos="center")
    for v, colour, name in ((mean(SECOND), LATER, "second round"), (mean(FIRST), READ, "first round")):
        c.segment(f(v, 0), f(v, 2.6), color=colour, width=0.8, dash="dashed")
        c.point(f(v, 2.6), color=colour, r=2.8)
        c.text(f(v, 2.95), name, pos="center", color=colour)
    for y, u, words in ((1.7, U, "± 0.0003, scatter only"), (0.8, HALF, "± 0.0011, half of the shift")):
        c.segment(f(M - u, y), f(M + u, y), color=MEAN, width=1.8)
        c.point(f(M, y), color=MEAN, r=2.6)
        c.text(f(69.15, y), words, pos="right", gap=0, color=MEAN)
