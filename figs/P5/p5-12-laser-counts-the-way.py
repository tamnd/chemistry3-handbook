"""P5, Chapter 12, fig:ftr-red. The red signal gives the places for the readings of the infrared signal."""

import math

from _p5_10 import FULL, GREY, INK, Graph, W, figure, page, say, says

H = 2.9
RED = "#B91C1C"


@figure("p5-12-laser-counts-the-way", size=(FULL, H), kind="drawing",
        alt="Above, a regular red wave with fourteen tops. From each top a thin line goes down to a slow, uneven black curve and ends in a dot on it. The dots are equally far apart along the way.")
def draw(c):
    page(c, FULL, H)
    a = Graph(c, (0.6, 5.0, W - 0.4, 6.4), (0, 13.6), (-1, 1))
    b = Graph(c, (0.6, 1.1, W - 0.4, 4.4), (0, 13.6), (-1.75, 1.75))

    def infrared(t):
        return math.cos(2 * math.pi * t / 6.1) + 0.6 * math.cos(2 * math.pi * t / 3.7)

    v = [t / 40 for t in range(545)]
    a.line([(t, math.cos(2 * math.pi * t)) for t in v], RED, 1.5)
    b.line([(t, infrared(t)) for t in v], INK, 1.5)
    for k in range(14):
        c.segment((a.x(k), a.y(1) + 0.08), (a.x(k), b.y(infrared(k))), color=RED, width=0.6)
        b.dot(k, infrared(k), 0.1, INK)
    say(c, 0.6, 6.95, "red light: one wave after another, all of the same length", pos="right", color=RED)
    say(c, 0.6, 0.65, "infrared light: read at each top of the red wave", pos="right")
    c.arrow((9.9, 0.65), (W - 0.4, 0.65), color=GREY, width=1.0)
    say(c, 9.7, 0.65, "way", pos="left", color=GREY)
    says(c, W - 0.4, 0.2, "drawn, not to scale")
