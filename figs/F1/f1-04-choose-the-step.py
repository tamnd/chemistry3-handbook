"""F1, Chapter 4, fig:slo-choose-the-step. The error of a slope against the time between the two readings.

The still picture of interactive/slope-step.
"""

import math

from _f1_04 import OTHER, SLOPE, THIRD, bend_error, noise_error

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def both(h):
    return math.hypot(noise_error(h), bend_error(h))


BEST = min((0.01 * i for i in range(100, 1000)), key=both)
assert abs(2 * BEST - 8.7) < 0.1 and round(both(BEST), 4) == 0.0020


@figure("f1-04-choose-the-step", size=(WIDE, 2.7), kind="graph",
        alt="The error of the slope against the time between the two readings, from 1 to 20 minutes. The part from the noise falls "
            "steeply, the part from the bend rises, and the two cross at 10 minutes. The error of both together is smallest "
            "near 9 minutes.")
def choose_the_step(c):
    f = ph.Frame(c, (0, 20), (0, 0.0085), box=(0, 0, 13, 6.4))
    f.axes("", "", "", "", xticks=(0, 5, 10, 15, 20), yticks=(0, 0.002, 0.004, 0.006, 0.008),
           yticklabels=("0", "0.002", "0.004", "0.006", "0.008"), over=0.4)
    c.curve(f.fn(lambda s: noise_error(s / 2), 1.7, 20), color=SLOPE, width=1.3)
    c.curve(f.fn(lambda s: bend_error(s / 2), 0.05, 20), color=OTHER, width=1.3)
    c.curve(f.fn(lambda s: both(s / 2), 1.7, 20), color=THIRD, width=2.2)
    c.point(f(2 * BEST, both(BEST)), color=THIRD, r=2.8)
    c.text(f(3.0, 0.0066), "noise", pos="right", color=SLOPE, gap=0)
    c.text(f(17.7, 0.0040), "bend", pos="right", color=OTHER, gap=0)
    c.text(f(12.3, 0.0057), "both together", pos="center", color=THIRD, gap=0)
    c.text((0.1, 7.1), "error of the slope (1/min)", pos="right", gap=0)
    c.text((13, -1.25), "time between the two readings (min)", pos="left", gap=0)
