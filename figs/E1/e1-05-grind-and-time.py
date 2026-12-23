"""E1, Chapter 5, fig:tea-grind-time. The part that has come out of the inside of the grains, with the two times of Moroney and co-authors 2016."""

import math

from _e1_05 import AMBER, BLUE, page, say

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

FINE, COARSE = 42.2, 270.5                                      # seconds, for the way from the inside to the outside


def out(t, tau):
    return 100 * (1 - math.exp(-60 * t / tau))


assert [round(out(1, FINE)), round(out(1, COARSE)), round(out(10, COARSE))] == [76, 20, 89]


@figure("e1-05-grind-and-time", size=(FULL, 2.35), kind="graph",
        alt="Percent out of the inside of the grains against minutes. The fine powder is at 76 after one minute and near 100 after four. The coarse one is at 20 after one minute, "
            "59 after four and 89 after ten.")
def times(c):
    page(c, FULL, 2.35)
    f = ph.Frame(c, (0, 10), (0, 100), box=(1.1, 0.85, 10.6, 5.1))
    f.axes("", "", xticks=range(0, 11, 1), yticks=(0, 25, 50, 75, 100))
    say(c, 1.35, 5.62, "percent of the inside that has come out", pos="right")
    say(c, 10.95, 0.85, "minutes", pos="right")
    c.path([f(t / 20, out(t / 20, FINE)) for t in range(201)], color=AMBER, width=1.8)
    c.path([f(t / 20, out(t / 20, COARSE)) for t in range(201)], color=BLUE, width=1.8, dash="dashed")
    for t, tau, colour, dy in ((1, FINE, AMBER, 0.1), (1, COARSE, BLUE, 0.1), (10, COARSE, BLUE, 0)):
        c.point(f(t, out(t, tau)), color=colour)
        say(c, f(t, 0)[0] + 0.17, f(t, out(t, tau))[1] - 0.22 if t == 1 else f(t, out(t, tau))[1], f"{out(t, tau):.0f}", pos="right")
    say(c, f(4.6, 0)[0], f(0, 93)[1], "fine powder", pos="right")
    say(c, f(4.6, 0)[0], f(0, 55)[1], "coarse powder", pos="right")
