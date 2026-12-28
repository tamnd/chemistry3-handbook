"""T6, Chapter 6, fig:rwy-summary-volume-against-surface. The chapter in one row: a small and a large cube, the two graphs that belong to them, and the six layers."""

import math

from _t6 import MADE, REMOVED, curve, page, panel, words
from _t6_06 import cube, wavy

from chb.figlib import FULL, figure


@figure("t6-06-summary-volume-against-surface", size=(FULL, 3.0), kind="drawing",
        alt="Three cards. The first shows a small cube and a cube twice as large with the words eight times the heat, four times "
            "the wall. The second shows a red curve with a steep blue line that crosses it and a flat blue line that does not. The "
            "third lists the six layers.")
def views(c):
    page(c, FULL, 3.0)
    panel(c, 0.1, 0.1, 4.2, 7.5, "The size")
    cube(c, 0.6, 4.6, 0.75, MADE)
    cube(c, 1.9, 4.0, 1.5, MADE)
    words(c, 2.15, 2.6, ["8 times the heat", "4 times the wall"])
    words(c, 2.15, 1.0, "The edge counts.", colour="mutedtext")
    panel(c, 4.4, 0.1, 8.7, 7.5, "The graph")
    at = lambda x, y: (4.9 + 1.0 * x, 2.4 + 1.15 * y)
    c.path([at(0, 3.2), at(0, 0), at(3.5, 0)], color="ink", width=1.2)
    f = lambda x: 0.3 * math.exp(0.8 * x)
    curve(c, at, f, 0, 2.95, colour=MADE, width=2.4)
    wavy(c, at(0, 0), at(2.6, 2.9))
    wavy(c, at(0, 0), at(3.3, 1.6), dash="solid")
    words(c, *at(1.0, 2.35), "crosses", colour=REMOVED)
    words(c, *at(2.6, 0.6), "misses", colour=REMOVED)
    words(c, 6.55, 1.0, ["The last one stands", "one step above the wall."], colour="mutedtext")
    panel(c, 8.9, 0.1, 13.35, 7.5, "The layers")
    for k, layer in enumerate(("know the danger", "small amount", "cooling, twice", "alarm and watch", "a way out", "people outside")):
        words(c, 9.75, 6.1 - 0.75 * k, layer, pos="right", gap=0)
        words(c, 9.35, 6.1 - 0.75 * k, str(k + 1), colour=REMOVED)
    words(c, 11.1, 1.0, "The first one is a question.", colour="mutedtext")
    assert f(1.0) < 2.9 / 2.6 and min(f(x / 50) - 1.6 / 3.3 * x / 50 for x in range(150)) > 0
