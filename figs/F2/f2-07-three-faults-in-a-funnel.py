"""F2, Chapter 7, fig:cry-three-faults. Three funnels with one fault each: a free stem, too much liquid, and the solid first."""

import random

from _f2_07 import DEEP, SAND, TAN, WATER, beaker, bed, cone, dots, falling, funnel

from chb.figlib import FULL, figure


def filled(c, at, top, inset=0.65):
    c.path(cone(at, top - inset, inset=inset), closed=True, color=None, fill=DEEP)
    r = (top - inset) * TAN
    c.segment((at[0] - r, at[1] + top), (at[0] + r, at[1] + top), color=WATER, width=0.8)


@figure("f2-07-three-faults-in-a-funnel", size=(FULL, 2.75), panels=3, cols=3, kind="apparatus",
        alt="Three funnels with paper over beakers. A: the stem ends high over the middle of the beaker, and drops fall and splash, some of them over the rim. B: the liquid stands above the "
            "edge of the paper, and there are grains in the filtrate. C: the paper is full of fine solid with liquid on top, and one drop hangs at the stem over an almost empty beaker.")
def faults(a, b, c):
    for k in (a, b, c):
        k.view(-6.2, 6.2, -7.6, 7.4)
    up = (0, 1.4)
    filled(a, up, 4.0)
    bed(a, up, 1.5, n=50)
    funnel(a, up, stem=4.0)
    beaker(a, (0, -7.2), 6.4, 4.6, 1.3)
    for y in (-3.5, -4.6):
        falling(a, (0.35, y))
    rnd = random.Random(5)
    for x, y in ((-1.6, -4.6), (-2.5, -3.1), (-3.9, -1.9), (-4.7, -3.2), (2.2, -4.2), (3.0, -2.6), (4.1, -1.7), (4.9, -3.3)):
        falling(a, (x, y), 0.13 + 0.05 * rnd.random())
    a.path([(-0.3, -5.8), (-1.2, -4.9)], color=WATER, width=0.8)
    a.path([(1.0, -5.8), (1.9, -4.8)], color=WATER, width=0.8)
    at = (0, 0)
    b.path(cone(at, 5.25, low=0.7), closed=True, color=None, fill=DEEP)
    b.segment((-5.25 * TAN, 5.25), (5.25 * TAN, 5.25), color=WATER, width=0.8)
    bed(b, at, 1.6, n=50)
    funnel(b, at, paper=4.3)
    beaker(b, (-2.62, -7.2), 6.0, 6.2, 2.4)
    dots(b, lambda x, y: True, (-5.4, 0.1, -7.0, -5.0), 34, 0.09, 4, SAND, 0.4)
    filled(c, at, 4.9)
    bed(c, at, 3.1, r=0.08, n=600)
    funnel(c, at)
    beaker(c, (-2.62, -7.2), 6.0, 6.2, 0.25)
    falling(c, (0.36, -5.75))
