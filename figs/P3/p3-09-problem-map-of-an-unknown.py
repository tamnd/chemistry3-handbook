"""P3, Chapter 9, fig:ice-problem-unknown. The map of an invented substance with three marked places."""

import math

from _p3_09 import draw, graph, page, words

from chb.figlib import WIDE, figure

T3, L3 = 260.0, math.log10(0.2)
UP = -L3 / (1 / T3 - 1 / 295.0)            # the liquid boils at 295 K at 1 bar
SUB = 1.45 * UP


def boil(T): return L3 + UP * (1 / T3 - 1 / T)
def dry(T): return L3 + SUB * (1 / T3 - 1 / T)


@figure("p3-09-problem-map-of-an-unknown", size=(WIDE, 3.1), aspect="auto", kind="phase-map",
        alt="A map with three lines that meet at 260 kelvin and 0.2 bar. Place 1 is in the field at the left at 0.05 bar, place 2 in the field at the top, place 3 in the field at the right and below. The line between places 2 and 3 crosses 1 bar at 295 kelvin. The upright line leans to the right.")
def unknown(c):
    page(c, WIDE, 3.1)
    f = graph(c, (200, 340), (-2, 2), (1.35, 1.15, 10.4, 7.1), (200, 220, 240, 260, 280, 300, 320, 340), (-2, -1, 0, 1, 2), "temperature in K", "pressure in bar", left=1.2, yticklabels=("0.01", "0.1", "1", "10", "100"))
    assert abs(boil(295)) < 1e-9
    draw(c, f, [(T, dry(T)) for T in range(200, 261) if dry(T) > -2], "ink", 2.4)
    draw(c, f, [(T, boil(T)) for T in range(260, 341, 2)], "ink", 2.4)
    draw(c, f, [(T3, L3), (T3 + 9, 2)], "ink", 2.4)
    for n, T, y in (("1", 212, math.log10(0.05)), ("2", 285, 1.3), ("3", 315, -1.0)):
        p = f(T, y)
        assert n != "1" or y > dry(T)
        c.circle(tuple(p), 0.27, n=40, fill="white", color="#BE123C", width=1.4)
        words(c, *p, n, "#BE123C")
