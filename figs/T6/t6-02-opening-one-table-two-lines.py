"""T6, Chapter 2, fig:rfd-opening-one-table-two-lines. Nine invented readings, two laws through them, and the two tanks for 90 percent that the laws ask for."""

import math

from _t6 import FILL, TANK, curve, mol, page, plot, rect, says, tint, words
from _t6_02 import EARLY, K1, K2, ONE, TWO, law, readings, tank90
from _vessels import tank

from chb.figlib import FULL, figure


@figure("t6-02-opening-one-table-two-lines", size=(FULL, 3.2), kind="graph",
        alt="On the left a graph of concentration against time from 0 to 24 minutes. Nine open rings fall from 1.00 to 0.66, and a "
            "dashed and a plain curve both pass through them. On the right two stirred tanks drawn as areas: a small one of 5.1 "
            "cubic metres for first order, and a large one of 44 for second order.")
def views(c):
    page(c, FULL, 3.2)
    at = plot(c, (1.2, 1.5, 6.6, 6.7), (0, 25), (0.6, 1.0), (0, 6, 12, 18, 24), (0.6, 0.7, 0.8, 0.9, 1.0), "time, min", "concentration, mol/L", ytick=lambda v: f"{v:.1f}")
    curve(c, at, law(1, K1), 0, 25, colour=ONE, dash="dashed", width=1.6)
    curve(c, at, law(2, K2), 0, 25, colour=TWO, width=1.6)
    readings(c, at, EARLY)
    c.segment(at(13.2, 0.955), at(15.2, 0.955), color=ONE, width=1.6, dash="dashed")
    words(c, *at(15.4, 0.955), "first order", pos="right", colour=ONE)
    c.segment(at(13.2, 0.92), at(15.2, 0.92), color=TWO, width=1.6)
    words(c, *at(15.4, 0.92), "second order", pos="right", colour=TWO)
    v1, v2 = tank90(1, K1) / 100, tank90(2, K2) / 100
    big = 3.6
    small = big * math.sqrt(v1 / v2)
    for x, a, ink in ((8.7, small, ONE), (11.4, big, TWO)):
        y = 1.5
        rect(c, x - a / 2, y, x + a / 2, y + 0.8 * a, colour=None, width=0, fill=tint(TANK, 0.8), layer=FILL)
        c.path([(x - a / 2, y + a), (x - a / 2, y), (x + a / 2, y), (x + a / 2, y + a)], color=TANK, width=2.0)
        c.segment((x - a / 2, y + 0.8 * a), (x + a / 2, y + 0.8 * a), color=TANK, width=0.8)
    words(c, 8.55, 3.55, ["5.1 cubic", "metres"], colour=ONE)
    words(c, 11.4, 2.9, ["44 cubic", "metres"], colour=TWO)
    words(c, 10.7, 6.7, "the tank for 90 percent")
    words(c, 10.7, 6.25, "at 10 litres a minute", colour="mutedtext")
    says(c, 13.2, 0.4, "invented readings; areas drawn to one scale")
