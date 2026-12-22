"""P1, Chapter 1, fig:ato-car-and-grain. The way of a car and the typical distance of a grain, against the time."""

import math

from _p1_01 import GRAIN, MARK

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

T0, D0 = 30, 6.0


def grain(t):
    return D0 * math.sqrt(t / T0)


assert grain(120) == 12 and D0 * 120 / T0 == 24


@figure("p1-01-car-and-grain", size=(WIDE, 2.6), kind="graph",
        alt="Distance against time from 0 to 120 seconds. Both lines go through 6 at 30 seconds. The straight line of the "
            "car reaches 24 at 120 seconds, the curve of the grain only 12.")
def car_and_grain(c):
    f = ph.Frame(c, (0, 130), (0, 26), box=(0, 0, 7.6, 4.6))
    f.axes("t", "", "s", "", xticks=(0, 30, 60, 90, 120), yticks=(0, 6, 12, 18, 24), grid=False)
    c.text((-0.1, 5.15), "distance (µm)", pos="right")
    f.curve(lambda t: D0 * t / T0, 0, 125, color=MARK, width=1.4, dash="dashed")
    f.curve(grain, 0, 125, color=GRAIN, width=1.6)
    for t, d, col in ((30, 6, "ink"), (120, 24, MARK), (120, 12, GRAIN)):
        c.point(f(t, d), r=2.6, color=col)
    c.segment(f(120, 0), f(120, 24), color="muted", dash="dotted", width=0.8)
    c.text(f(78, 19.4), "like a car", pos="left", color=MARK)
    c.text(f(88, 7.9), "like a grain", pos="right", color=GRAIN)
