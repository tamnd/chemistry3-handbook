"""P3, Chapter 11, fig:osm-least-work. The least work for a cubic metre of drinking water against the share that is taken."""

import math

from _p3_11 import BRINE, ICE, curve, dot, draw, graph, page, words

from chb.figlib import WIDE, figure

FIRST = 0.711                                        # kWh for a cubic metre, from 25.6 bar


def mean(r):
    return FIRST if r < 1e-6 else FIRST * math.log(1 / (1 - r)) / r


@figure("p3-11-least-work-of-water", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="Least work in kilowatt hours for a cubic metre against the share of the sea water that becomes drinking water. The curve starts at 0.71, passes 0.99 at half and 1.43 at eight tenths, and climbs ever more steeply.")
def least(c):
    page(c, WIDE, 2.9)
    f = graph(c, (0, 0.95), (0, 2.5), (1.3, 1.25, 10.2, 6.4), [0, 0.2, 0.4, 0.6, 0.8], [0, 0.5, 1.0, 1.5, 2.0, 2.5], "share of the sea water that is taken", "least work in kWh for a cubic metre", left=0.9)
    assert [round(mean(r), 2) for r in (0, 0.5, 0.8)] == [0.71, 0.99, 1.43]
    end = 0.948
    draw(c, f, curve(mean, 0, end), BRINE, 2.0)
    draw(c, f, [(0, FIRST), (0.95, FIRST)], ICE, 1.1, "dashed")
    for r, t, dy in ((0, "0.71 for the first drop", -0.27), (0.5, "0.99 for half", 0.27), (0.8, "1.43", 0.27)):
        dot(c, f(r, mean(r)), BRINE, 0.1)
        words(c, *f(r + (0.02 if r == 0 else -0.01), mean(r) + dy), t, pos="right" if r == 0 else "left")
