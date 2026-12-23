"""E1, Chapter 10, fig:glu-wall-on-a-scale. The mass of wall paint on one square metre while it dries."""

import math

from _e1_10 import CHAIN, WATER, frame, page, words

from chb.figlib import FULL, figure

SOLID, WET, FIRST, TAU = 75, 60, 20, 40            # g, g, minutes at one gram for each minute, minutes


def mass(t):
    """The mass in g after t minutes: one gram for each minute at first, and then a rate that falls with the water left."""
    left = WET - t if t <= FIRST else (WET - FIRST) * math.exp(-(t - FIRST) / TAU)
    return SOLID + left


@figure("e1-10-wall-on-a-scale", size=(FULL, 2.6), kind="graph",
        alt="A curve of mass against time over four hours. It begins at 135 g, falls steeply in the first hour to about 90 g, and then more and more slowly to 75 g, where "
            "it stays level. A dashed line marks 75 g with the words: the wall. An arrow from 135 g down to it has the words: 60 g go into the air.")
def scale(c):
    assert mass(0) == 135 and abs(mass(240) - 75) < 0.2
    page(c, FULL, 2.6)
    at = frame(c, 1.6, 1.15, 8.6, 4.6, range(0, 5), range(60, 141, 20), "time in hours", "mass on one square metre, in g")
    c.path([at(t / 60, mass(t)) for t in range(0, 241, 2)], color=CHAIN, width=1.8)
    for t in range(0, 241, 15):
        c.point(at(t / 60, mass(t)), color=CHAIN)
    c.segment(at(0, 75), at(4, 75), color="ink", width=0.8, dash="dashed")
    words(c, *at(2.0, 67.5), "what stays: the wall")
    x = at(4, 0)[0] + 0.45
    c.segment((x - 0.2, at(0, 135)[1]), (x + 0.2, at(0, 135)[1]), color="ink", width=0.8)
    c.segment((x - 0.2, at(0, 75)[1]), (x + 0.2, at(0, 75)[1]), color="ink", width=0.8)
    c.arrow((x, at(0, 135)[1]), (x, at(0, 75)[1]), color=WATER, width=1.4)
    words(c, x + 0.3, at(0, 105)[1], ["60 g go into", "the air, nearly", "all of it water"], pos="right")
