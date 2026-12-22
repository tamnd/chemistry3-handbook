"""F2, Chapter 7, fig:cry-lab-cups. The four pictures of the home lab with sugar and Epsom salt."""

import math

from _f2_07 import DEEP, PAPER, STEEL, WATER, beaker, dots, tint
from _f2_07_clean import crystals

from chb.figlib import FULL, figure

CRYSTAL = "#5C7F99"


def cup(c, at, level=0.0, solid=0.0, seed=3, n=16):
    """A plastic cup of 6 cm with a solution and crystals on its ground."""
    x, y = at
    beaker(c, at, 5.0, 6.5, level, fill=tint(WATER, 0.75))
    if solid:
        crystals(c, lambda u, v: v < y + solid - 0.25, (x - 2.0, x + 2.0, y + 0.3, y + solid), n, 0.55, seed, 60, CRYSTAL)


@figure("f2-07-lab-two-cups", size=(FULL, 2.1), panels=4, cols=4, kind="apparatus",
        alt="Four pictures. Two cups with spoons stand in a bowl of warm water. Some grains fall into a clear solution. A cup lies tilted over another cup, crystals stay in it, and the solution "
            "runs out. A cup with crystals under a round paper filter, with arrows that rise.")
def cups(a, b, c, d):
    for k in (a, b, c, d):
        k.view(-6.2, 6.2, -0.6, 11.8)
        k.segment((-5.9, -0.12), (5.9, -0.12), color=STEEL, width=2.4)
    a.path([(-5.6, 0.1), (5.6, 0.1), (5.6, 3.0), (-5.6, 3.0)], closed=True, color=None, fill=DEEP)
    a.path([(-5.8, 4.6), (-5.6, 0.05), (5.6, 0.05), (5.8, 4.6)], width=1.4)
    for x, s in ((-2.75, 4), (2.75, 8)):
        a.path([(x - 2.2, 0.3), (x + 2.2, 0.3), (x + 2.2, 4.2), (x - 2.2, 4.2)], closed=True, color=None, fill=tint(WATER, 0.75))
        dots(a, lambda u, v: True, (x - 2.0, x + 2.0, 0.45, 0.9), 14, 0.13, s, CRYSTAL)
        a.path([(x - 2.4, 6.6), (x - 2.2, 0.3), (x + 2.2, 0.3), (x + 2.4, 6.6)], width=1.1)
        a.segment((x - 0.4, 0.9), (x + 1.4, 9.0), color=STEEL, width=2.6)
    a.text((0, 10.9), "50 °C at most", gap=0, size="small")
    cup(b, (0, 0), 4.2)
    for p in ((-0.5, 7.6), (0.4, 8.3), (0.1, 5.2), (-0.3, 2.4)):
        b.circle(p, 0.17, fill=tint(CRYSTAL, 0.35), color=CRYSTAL, width=0.5)
    b.arrow((1.5, 9.4), (1.5, 6.9), color=CRYSTAL, width=1.3)
    b.text((0, 10.9), "seeds", gap=0, size="small")
    t = math.radians(-112)                                  # the cup leans over, with its mouth to the right and down
    x0, y0 = -4.6, 7.2

    def turn(u, v):
        return x0 + u * math.cos(t) - v * math.sin(t), y0 + u * math.sin(t) + v * math.cos(t)
    c.path([turn(*p) for p in ((-2.5, 6.5), (-2.3, 0), (2.3, 0), (2.5, 6.5))], width=1.1)
    crystals(c, lambda u, v: True, (0, 0, 0, 0), 0, 0.5)
    rows = [turn(u, v) for u, v in ((-1.7, 0.6), (-0.7, 0.7), (0.4, 0.6), (1.5, 0.6), (-1.2, 1.7), (0.0, 1.7), (1.2, 1.7), (1.7, 2.8), (0.7, 2.7), (1.7, 3.9))]
    for k, p in enumerate(rows):
        crystals(c, lambda u, v: True, (p[0], p[0] + 0.01, p[1], p[1] + 0.01), 1, 0.6, k, 70, CRYSTAL)
    lip = turn(2.5, 6.5)
    c.path([turn(2.2, 3.4), turn(2.42, 6.5), (lip[0] + 0.25, lip[1] - 0.6), (lip[0] + 0.3, 2.0)], color=WATER, width=1.8)
    beaker(c, (lip[0] + 0.2, 0), 5.0, 3.6, 1.6, fill=tint(WATER, 0.75))
    c.text((0, 10.9), "one hour", gap=0, size="small")
    cup(d, (0, 0), 0, 2.6, n=18)
    d.path([(-3.4, 6.75), (-1.2, 7.05), (1.2, 7.05), (3.4, 6.75)], color=PAPER, width=1.8)
    for x in (-1.2, 0, 1.2):
        d.arrow((x, 3.4), (x, 5.9), color=WATER, width=1.2)
    d.text((0, 10.9), "some days", gap=0, size="small")
