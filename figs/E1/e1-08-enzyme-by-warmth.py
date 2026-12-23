"""E1, Chapter 8, fig:lau-by-warmth. A model enzyme: the speed doubles every 10 °C, and it falls apart faster above 40 °C."""

import math

from _e1_08 import ENZYME

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def cuts(temp, minutes):
    """Cuts up to a time: the speed at the start, times the time for which the enzyme lasts."""
    lost = 0.002 * math.exp((temp - 40) / 3.5)             # the part that falls apart in a minute
    return 2 ** (temp / 10) * (1 - math.exp(-lost * minutes)) / lost


def best(minutes):
    return max((cuts(10 + 0.1 * k, minutes), 10 + 0.1 * k) for k in range(651))


FIRST, HALF = best(1), best(30)
assert abs(FIRST[1] - 59.5) < 0.2 and abs(HALF[1] - 47.6) < 0.2, (FIRST, HALF)


@figure("e1-08-enzyme-by-warmth", size=(FULL, 2.45), kind="graph",
        alt="Two curves of a model enzyme between 10 and 75 °C. The cuts of the first minute, dashed, have their highest point near 60 °C. The cuts in half an "
            "hour have it near 48 °C and fall to a few percent at 65 °C.")
def warmth(c):
    f = ph.Frame(c, (10, 75), (0, 112), box=(0, 0, 11.6, 4.9))
    f.axes(None, None, xticks=[10, 20, 30, 40, 50, 60, 70], yticks=[0, 50, 100])
    for minutes, top, dash in ((1, FIRST, "dashed"), (30, HALF, "solid")):
        c.curve(f.fn(lambda t, m=minutes, b=top[0]: 100 * cuts(t, m) / b), color=ENZYME, width=1.7, dash=dash)
    c.text(f(41.5, 92), "in half an hour", pos="left", gap=2)
    c.text(f(64.5, 90), "in the first minute", pos="right", gap=2, halo=True)
    c.text((5.8, -0.95), "temperature in °C")
    c.text((0.1, 5.2), "cuts, highest point = 100", pos="right", gap=0)
    c.view(-0.8, 13.0, -1.15, 5.45)
