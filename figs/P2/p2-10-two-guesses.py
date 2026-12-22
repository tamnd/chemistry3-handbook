"""P2, Chapter 10, fig:sto-two-guesses. Two ways in which a piece of shell could go: at an even speed, or slower and slower."""

import math

from _p2_10 import MARK

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

EVEN = [(t, 1 - t) for t in (0, 1)]
SLOWER = [(t / 40 * 1.2, math.exp(-4 * t / 40 * 1.2)) for t in range(41)]
HALF = (0.5, math.log(2) / 4)              # the time at which half is gone
assert abs(1 - HALF[0] - 0.5) < 1e-12 and abs(math.exp(-4 * HALF[1]) - 0.5) < 1e-12


@figure("p2-10-two-guesses", size=(FULL, 2.2), kind="graph",
        alt="Two graphs of the mass of a piece of shell against time. Left, a straight line falls to zero, and half is gone "
            "at half of the whole time. Right, a curve falls fast and then slower and slower, and half is gone early.")
def guesses(c):
    for x0, line, half, words in ((0, EVEN, HALF[0], "an even speed"), (14.0, SLOWER, HALF[1], "slower and slower")):
        f = pl.Frame(c, (0, 1.2), (0, 1.15), box=(x0, 0, x0 + 9.6, 5.0))
        f.axes("\\text{time}", "\\text{mass}", xticks=[], yticks=[], grid=False)
        c.path([f(*p) for p in line], color=MARK, width=2.0)
        c.segment(f(0, 0.5), f(half, 0.5), color="muted", width=0.8, dash="dashed")
        c.segment(f(half, 0.5), f(half, 0), color="muted", width=0.8, dash="dashed")
        c.circle(f(half, 0.5), 0.15, color=None, fill=MARK)
        c.text(f(half + 0.05, 0.56), "half is gone", pos="right", gap=0)
        c.text(f(0.75, 1.05), words)
