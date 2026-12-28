"""T4, Chapter 4, Section 4. Ammonia against time with two catalysts. A model with one end line."""

import math

from _t4_04 import FAR, FAST, FULL, GREY, curve, figure, page, plot, share, words

H = 2.6


@figure("t4-04-same-end-two-speeds", size=(FULL, H), kind="graph",
        alt="A graph of ammonia in percent against time in units of our own. Two curves rise to the same level line at 23.3 percent, the ammonia at equilibrium. The one with the better catalyst is there after 4 units, the other one after about 16.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.2, 1.2, 10.4, 5.6), (0, 20), (0, 30), (0, 5, 10, 15, 20), (0, 10, 20, 30), "time, in units of our own", "ammonia, percent", grid=True)
    end = share(450, 200)
    c.segment(at(0, end), at(20, end), color=FAR, width=1.4, dash="dashed")
    curve(c, at, lambda t: end * (1 - math.exp(-t)), 0, 20, FAST, width=2.0, n=160)
    curve(c, at, lambda t: end * (1 - math.exp(-t / 4)), 0, 20, GREY, width=2.0, n=100)
    words(c, 10.55, at(0, end)[1], ["23.3 at", "450 °C, 200 bar"], pos="right", colour=FAR)
    words(c, *at(1.0, 26.5), "four times as fast", pos="right", colour=FAST)
    words(c, *at(7.4, 16.5), "the old one", pos="right", colour=GREY)
    words(c, 13.3, 6.15, "model", pos="left", colour="mutedtext")
