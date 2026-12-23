"""E1, Chapter 5, fig:tea-exr-night. The caffeine of an invented person during one day, for a problem."""

from _e1_05 import CAFFEINE, day, left, page, say

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CUPS = [(9, 80), (15, 80)]
assert round(left(23, CUPS, 4)) == 27 and round(left(24, CUPS, 4)) == 23


@figure("e1-05-problem-night-curve", size=(FULL, 2.45), kind="graph",
        alt="Milligrams of caffeine against the hour of the day. At 9 the curve jumps from 0 to 80 and falls to 40 at 13 and 28 at 15. There it jumps to 108, and it falls to 54 at 19 and 27 at 23.")
def night(c):
    page(c, FULL, 2.45)
    f = ph.Frame(c, (7, 24.4), (0, 120), box=(1.1, 0.85, 11.8, 5.2))
    f.axes("", "", xticks=range(7, 25, 2), yticks=range(0, 121, 20))
    say(c, 1.3, 5.7, "mg of caffeine in the body", pos="right")
    say(c, 12.1, 0.85, "hour", pos="right")
    c.path([f(*q) for q in day(CUPS, 4, 7, 23)], color=CAFFEINE, width=2.0)
