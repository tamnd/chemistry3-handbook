"""F1, Chapter 4, fig:slo-tablet-two-ideas. The slope over what is left, for two ideas of how a tablet dissolves."""

import math

from _f1_04 import OTHER, SLOPE, TABLET_END, THIRD, tablet_slope

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

SIGMA, RUN = 0.007, 20                                 # g, and the time between the two readings in s


def error(middle):
    """The error of the quotient in 1/s, from the slope and from what is left."""
    s, left, q = tablet_slope(22, middle, RUN)
    return q * math.hypot(math.sqrt(2) * SIGMA / RUN / s, SIGMA / left)


def ball(x):
    return 0.025 * x ** (-1 / 3)


assert round(ball(0.5) / 0.025, 2) == 1.26 and round(ball(0.25) / 0.025, 2) == 1.59
assert round(error(10) / tablet_slope(22, 10, RUN)[2], 2) == 0.05 or round(error(10) / tablet_slope(22, 10, RUN)[2], 2) == 0.06


@figure("f1-04-tablet-two-ideas", size=(WIDE, 2.9), kind="graph",
        alt="The slope divided by what is left, against the part that is left, from all of it on the left to nothing on the "
            "right. One idea is a level line at 0.025 per second. The other, a ball that dissolves at its surface, rises from "
            "0.025 to more than 0.05. Five simulated points with error bars lie around the level line; the bars grow from "
            "left to right.")
def tablet_two_ideas(c):
    f = ph.Frame(c, (0, 1), (0, 0.06), box=(0, 0, 11.5, 6.6))
    f.axes("", "", "", "", xticks=(0, 0.25, 0.5, 0.75, 1), xticklabels=("1", "3/4", "1/2", "1/4", "0"),
           yticks=(0, 0.02, 0.04, 0.06), yticklabels=("0", "0.02", "0.04", "0.06"), over=0.3)
    c.segment(f(0, 0.025), f(0.97, 0.025), color=OTHER, width=1.4)
    c.curve(f.fn(lambda u: ball(1 - u), 0, 0.92), color=SLOPE, width=1.4)
    middles = (10, 30, 50, 70, 90)
    q = [tablet_slope(22, m, RUN) for m in middles]
    f.errorbars([1 - left / TABLET_END[22] for _, left, _ in q], [v for _, _, v in q], yerr=[error(m) for m in middles],
                color=THIRD, r=2.2)
    c.text(f(0.62, 0.0415), "a ball that dissolves", pos="left", color=SLOPE, gap=0)
    c.text(f(0.03, 0.0150), "proportional to what is left", pos="right", color=OTHER, gap=0)
    c.text((0.1, 7.2), "slope divided by what is left (1/s)", pos="right", gap=0)
    c.text((11.5, -1.25), "part of the gas that is still to come", pos="left", gap=0)
