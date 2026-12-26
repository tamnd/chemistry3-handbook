"""B1, Chapter 9, fig:inh-lost. Two invented brakes that are washed away at 20 minutes: one comes and goes, one makes a bond."""

import math

from _b1 import page
from _b1_03 import graph
from _b1_08 import plain, say
from _b1_09 import BRAKE
from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

K, WASH = 0.1, 20


@figure("b1-09-lost-for-good", size=(FULL, 2.9), kind="graph",
        alt="The rate as a share of the full rate against time from 0 to 40 minutes. The brake that comes and goes sets the rate to 0.3 at once and back to 1 at 20 minutes. The brake that makes a bond "
            "pulls it down along a curve to 0.14 at 20 minutes, and there it stays.")
def draw(c):
    page(c, FULL, 2.9)
    at = graph(c, 1.35, 1.35, 8.6, 5.0, (0, 40), (0, 1.05), (0, 10, 20, 30, 40), (0, 0.25, 0.5, 0.75, 1), "time in minutes", "rate as a share of the full rate", fx=plain, fy=plain)
    c.polygon([at(0, 0), at(WASH, 0), at(WASH, 1.05), at(0, 1.05)], fill="#FDF3E7", color=None, layer=FILL)
    say(c, (at(WASH / 2, 0)[0], at(0, 0.9)[1]), "brake in the tube", "center", "mutedtext")
    say(c, (at(1.5 * WASH, 0)[0], at(0, 0.9)[1]), "washed away", "center", "mutedtext")
    c.path([at(0, 1), at(0.15, 0.3), at(WASH, 0.3), at(WASH + 0.15, 1), at(40, 1)], color="#1D4ED8", width=2.2)
    left = math.exp(-K * WASH)
    assert round(left, 2) == 0.14
    c.path([at(t, math.exp(-K * t)) for t in [WASH * k / 60 for k in range(61)]] + [at(40, left)], color=BRAKE, width=2.2)
    x = at(40, 0)[0] + 0.15
    say(c, (x, at(0, 1)[1]), "it comes and goes", "right", "#1D4ED8")
    say(c, (x, at(0, left)[1]), "it makes a bond", "right", BRAKE)
    say(c, (at(30, 0)[0], at(0, left)[1]), "14 percent", "above", BRAKE, gap=3)
