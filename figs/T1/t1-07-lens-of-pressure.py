"""T1, Chapter 7, Section 3. The lens of propane and butane at 20 degrees Celsius, and the way of a squeeze."""

from _t1 import arrow, page, words
from _t1_07 import GREY, LIQ, VAP, B, bubble, dew, lens, ring

from chb.figlib import FULL, figure

H = 3.35


@figure("t1-07-lens-of-pressure", size=(FULL, H), kind="graph",
        alt="Pressure in bar against the share of propane, at 20 degrees Celsius. A straight blue line and a brown curve below it start together at 2.08 bar for pure butane and end together at 8.36 bar for pure propane. Above them: all liquid. Below them: all vapour. Between them, in a shaded lens: two layers. A dashed arrow goes straight up at the share one half. It meets the curve at 3.33 bar, the last drop, and the line at 5.22 bar, the first bubble.")
def way(c):
    page(c, FULL, H)
    at = lens(c, (1.3, 1.35, 11.6, 7.35), ylim=(1, 9), yticks=(1, 2, 3, 4, 5, 6, 7, 8, 9))
    arrow(c, [at(0.5, 2.3), at(0.5, 6.6)], colour=GREY, width=1.1, dash="dashed")
    for p, colour, text, dx, side in ((bubble(0.5), LIQ, "first bubble, 5.22", -0.2, "left"), (dew(0.5), VAP, "last drop, 3.33", 0.2, "right")):
        ring(c, at(0.5, p), colour)
        x, y = at(0.5, p)
        words(c, x + dx, y + (0.25 if dx < 0 else -0.25), text, pos=side, colour=colour)
    words(c, *at(0.2, 7.2), "all liquid")
    words(c, *at(0.82, 2.6), "all vapour")
    words(c, *at(0.67, 4.95), "two layers")
    assert B[20] < dew(0.5) < bubble(0.5)
