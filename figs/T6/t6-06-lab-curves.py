"""T6, Chapter 6, fig:rwy-lab-curves. The model for the home lab: two cubes of water that cool."""

import math

from _t6 import GREY, MADE, REMOVED, curve, mark, page, plot, says, words
from _t6_06 import THROUGH, same

from chb.figlib import FULL, figure


@figure("t6-06-lab-curves", size=(FULL, 3.0), kind="graph",
        alt="A graph of the temperature against the time from 0 to 40 minutes. Both curves start at 45 °C. The curve for 50 mL "
            "falls to 30.4 °C, the curve for 400 mL to 36.0 °C. A level line at 36 °C meets the small one after 20 minutes and the "
            "large one after 40 minutes.")
def views(c):
    page(c, FULL, 3.0)
    at = plot(c, (1.6, 1.6, 9.2, 6.2), (0, 40), (20, 46), (0, 10, 20, 30, 40), (20, 25, 30, 35, 40, 45), "time, minutes", "temperature, °C")
    cool = lambda edge: (lambda t: 21 + 24 * math.exp(-t * 60 * 6 * THROUGH / (4186 * 1000 * edge)))
    little, much = cool(0.0368403), cool(0.0736806)
    for t, a, b in ((0, 45, 45), (5, 42.4, 43.6), (10, 40.0, 42.4), (15, 37.9, 41.1), (20, 36.0, 40.0), (25, 34.4, 38.9), (30, 32.9, 37.9), (35, 31.6, 37.0), (40, 30.4, 36.0)):
        same(little(t), a, 1)
        same(much(t), b, 1)
    curve(c, at, little, 0, 40, colour="#B45309", width=2.4)
    curve(c, at, much, 0, 40, colour=MADE, width=2.4)
    c.path([at(20, 36.0), at(40, 36.0)], color=GREY, width=1.0, dash="dashed")
    for t in (20, 40):
        c.path([at(t, 36.0), at(t, 20)], color=GREY, width=1.0, dash="dashed")
        mark(c, *at(t, 36.0))
    c.path([at(0, 21), at(40, 21)], color=REMOVED, width=1.2, dash="dashed")
    words(c, at(9, 0)[0], at(0, 22.2)[1], "the room", colour=REMOVED)
    words(c, at(33.5, 0)[0], at(0, 30.0)[1], "50 mL", colour="#B45309")
    words(c, at(30, 0)[0], at(0, 40.2)[1], "400 mL", colour=MADE)
    words(c, 9.7, 5.2, ["The same 36 °C", "after 20 and", "after 40 minutes"], pos="right", gap=0)
    words(c, 9.7, 3.2, ["Your points", "will lie lower."], pos="right", gap=0)
    says(c, 13.2, 0.35, "model, two cubes of water in a room at 21 °C")
