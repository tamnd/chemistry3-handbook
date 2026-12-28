"""T2, Chapter 4, fig:mfx-data-lab-drops. The square of the diameter of three floating drops against the time, read from the figures of Niimura and Hasegawa (2019)."""

from _t2 import BACK, GREY, HEAT, MARK, SUGAR, WATER, page, says, tint, words
from _t2_04 import graph, points

from chb.figlib import FULL, figure

DATA = points()


@figure("t2-04-data-lab-drops", size=(FULL, 3.0), kind="graph",
        alt="The square of the diameter against the time from 0 to 300 seconds. Hexane falls on a steep line to 0.17 in 41 seconds. "
            "Water falls slowly on a line to 0.81 in 300 seconds. Ethanol falls fast at first and then slowly, on a bent line, to "
            "0.35.")
def views(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.6, 1.5, 10.6, 6.6), (0, 300), (0, 1.1), [0, 50, 100, 150, 200, 250, 300], [0, 0.2, 0.4, 0.6, 0.8, 1], "time in seconds", "square of the diameter, share of the start")
    for v in (0.2, 0.4, 0.6, 0.8, 1):
        c.segment(g(0, v), g(300, v), color=tint(GREY, 0.75), width=0.5, layer=BACK)
    for name, colour, at in (("hexane", HEAT, (47, 0.16)), ("ethanol", SUGAR, (307, 0.35)), ("water", WATER, (307, 0.81))):
        for p in DATA[name]:
            c.circle(g(*p), 0.07, fill=colour, color=colour, width=0.3, layer=MARK)
        words(c, *g(*at), name, pos="right", colour=colour)
    says(c, 13.2, 0.4, "measured")
