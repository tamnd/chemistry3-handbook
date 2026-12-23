"""T1, Chapter 2, Section 1. The water in the jug against the time, for a tap that is open and one that is half open."""

from _t1 import GREY, WATER, page, words
from _t1_02 import METAL

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.75
OPEN, HALF = 125.0, 62.5             # mL in each second
assert OPEN * 4 == 500


@figure("t1-02-jug-and-clock", size=(FULL, H), kind="graph",
        alt="The water in a jug in millilitres against the time in seconds, from 0 to 6. The points of an open tap lie on a straight line through zero, 125 millilitres higher after each second, and reach 500 at 4 seconds. A step triangle shows 1 second across and 125 millilitres up. The points of a half open tap lie on a second line that is half as steep and reaches 250 at 4 seconds.")
def way(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 6.5), (0, 850), box=(1.75, 1.2, 9.4, 6.2))
    f.axes("time", "water in the jug", "s", "mL", xticks=range(7), yticks=(0, 125, 250, 375, 500, 625, 750))
    for q, colour in ((OPEN, WATER), (HALF, GREY)):
        c.path([f(0, 0), f(6, 6 * q)], color=colour, width=1.3)
        for t in range(7):
            c.circle(f(t, q * t), 0.09, fill=colour, color=colour, width=0.5)
    c.path([f(2, 250), f(3, 250), f(3, 375)], width=1.0)
    words(c, f(2.5, 250)[0], f(2.5, 250)[1] - 0.25, "1 s")
    words(c, f(3, 312)[0] + 0.12, f(3, 312)[1] - 0.02, "125 mL", pos="right")
    words(c, 9.6, f(6, 750)[1] - 0.1, ["tap open:", "125 mL each second"], pos="right", colour=WATER)
    words(c, 9.6, f(6, 375)[1] - 0.1, ["tap half open:", "half as steep"], pos="right", colour="mutedtext")
    words(c, 9.6, 1.9, ["The steepness", "is the flow."], pos="right")
