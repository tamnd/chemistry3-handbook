"""P3, Chapter 9, fig:ice-height. The pressure of the air by the formula of West (1999) and the boiling point of water against the height."""

import math

from _p3_09 import HEAT, ICE, boiling, curve, dot, draw, graph, page, words

from chb.figlib import FULL, figure


def air(h):
    """The pressure in bar at h km, for high mountains near the equator."""
    return math.exp(6.63268 - 0.1112 * h - 0.00149 * h * h) * 1.01325 / 760


@figure("p3-09-boil-at-height", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Two graphs against the height from 0 to 9 kilometres. Left: the pressure falls from 1.01 to 0.33 bar in a bent line. Right: the boiling point falls from 100 to 72 degrees, nearly in a straight line. The summit of Everest is marked on both.")
def height(c):
    page(c, FULL, 2.9)
    top_ = 8.85
    f = graph(c, (0, 9.5), (0, 1.2), (1.2, 1.15, 6.3, 6.6), (0, 2, 4, 6, 8), (0, 0.5, 1.0), "height in km", "pressure in bar", left=1.05, yticklabels=("0", "0.5", "1.0"))
    g = graph(c, (0, 9.5), (60, 105), (8.1, 1.15, 13.2, 6.6), (0, 2, 4, 6, 8), (60, 70, 80, 90, 100), "height in km", "boiling point in °C", left=0.95)
    draw(c, f, curve(air, 0, top_), ICE, 2.6)
    draw(c, g, curve(lambda h: boiling(air(h)) - 273.15, 0, top_, 60), HEAT, 2.6)
    p, t = air(top_), boiling(air(top_)) - 273.15
    assert abs(p - 0.337) < 0.001 and abs(t - 71.8) < 0.15 and abs(boiling(air(4)) - 273.15 - 87.3) < 0.1, (p, t)
    dot(c, f(top_, p), "ink", 0.1)
    dot(c, g(top_, t), "ink", 0.1)
    words(c, *f(9.2, 0.16), "Everest: 0.34 bar", pos="left")
    words(c, *g(8.0, 66.5), "Everest: 72 °C", pos="left")
    words(c, *f(1.4, 1.0), "the air gets thin", ICE, pos="right")
    words(c, *g(3.9, 92.5), "the pot gets cooler", HEAT, pos="right", size="small")
