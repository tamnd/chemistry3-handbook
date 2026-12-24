"""T1, Chapter 2, Section 2. The water that passes a mark in one second is a round box."""

import math

from _t1 import FILL, GREY, MAIN, WATER, page, tint, words

from chb.figlib import FULL, figure

H = 2.1
Y, R, SQ = 2.95, 1.05, 0.34               # middle and radius of the pipe, and how narrow a round end looks


def end(x, a0=0, a1=360, r=R):
    return [(x + SQ * r * math.sin(math.radians(a)), Y + r * math.cos(math.radians(a))) for a in range(a0, a1 + 1, 5)]


@figure("t1-02-box-in-the-pipe", size=(FULL, H), kind="drawing",
        alt="A pipe drawn as if it were glass. A piece of the water in it is coloured: a round box. Its right end stands at a mark across the pipe and is labelled area A. Its length is labelled v times 1 second. An arrow shows that the water runs to the right.")
def way(c):
    page(c, FULL, H)
    x0, x1, a, b = 1.0, 12.4, 4.0, 9.0
    c.path([*end(x0, 180, 360), *end(x1, 0, 180)], closed=True, color=None, fill=tint(GREY, 0.92), layer=FILL)
    c.path([*end(a, 180, 360), *end(b, 0, 180)], closed=True, color=None, fill=tint(WATER, 0.7), layer=FILL)
    c.path(end(b), closed=True, color=WATER, width=1.2, fill=tint(WATER, 0.45), layer=FILL)
    c.path(end(a, 180, 360), color=WATER, width=1.2)
    c.path(end(a, 0, 180), color=WATER, width=0.7, dash="dashed")
    for s in (-1, 1):
        c.segment((x0, Y + s * R), (x1, Y + s * R), width=1.4)
    c.path(end(x0), closed=True, width=1.2, layer=MAIN)
    c.path(end(x1), closed=True, width=1.2, layer=MAIN)
    c.arrow((2.0, Y), (3.3, Y), color=WATER, width=1.6)
    c.arrow((10.0, Y), (11.3, Y), color=WATER, width=1.6)
    words(c, b + 0.35, Y + 0.6, "area A", pos="right")
    c.segment((b, Y + R), (b, Y + R + 0.5), width=1.0)
    words(c, b, Y + R + 0.8, "the mark")
    y = Y - R - 0.45
    for x in (a, b):
        c.segment((x, y - 0.14), (x, y + 0.14), width=0.9)
    c.arrow((6.5, y), (a, y), width=0.9)
    c.arrow((6.5, y), (b, y), width=0.9)
    words(c, 6.5, y - 0.4, "length = speed v × 1 s")
    words(c, 6.5, 0.32, "box = A × v × 1 s: this is what passes in one second", colour="mutedtext")
