"""T1, Chapter 1. One kettle with three lines: round the water, round the kettle, round the kitchen."""

import math

from _t1 import ENERGY, GREY, MASS, WATER, arrow, dotted, dotted_box, page, tint, words

from chb.figlib import FILL, FULL, figure

H = 2.75


def kettle(c, x, y):
    """An electric kettle with its foot at (x, y). The body is a cup with sloping walls."""
    c.path([(x - 0.75, y), (x + 0.75, y), (x + 0.75, y + 0.16), (x - 0.75, y + 0.16)], closed=True, width=0.9, fill=tint(GREY, 0.6))
    c.path([(x - 0.68, y + 0.2), (x - 0.5, y + 1.8), (x + 0.45, y + 1.8), (x + 0.62, y + 0.2)], closed=True, width=1.1)
    c.path([(x - 0.655, y + 0.28), (x - 0.555, y + 1.15), (x + 0.505, y + 1.15), (x + 0.595, y + 0.28)], closed=True, color=None,
           fill=tint(WATER, 0.65), layer=FILL)
    c.path([(x - 0.535, y + 1.5), (x - 0.85, y + 1.86), (x - 0.5, y + 1.8)], width=1.1, fill="white")          # the spout
    c.path([(x + 0.46, y + 1.7), (x + 0.95, y + 1.6), (x + 0.95, y + 0.75), (x + 0.57, y + 0.6)], width=1.6)      # the handle
    c.path([(x - 0.4, y + 1.8), (x - 0.3, y + 1.93), (x + 0.25, y + 1.93), (x + 0.35, y + 1.8)], width=1.0)
    c.path([(x + 0.75, y + 0.08), (x + 1.05, y + 0.08), (x + 1.05, y - 0.35)], width=1.0)                      # the cable


def steam(c, x, y, top):
    for d in (-0.14, 0.1):
        c.path([(x + d + 0.06 * math.sin(7 * t), y + (top - y) * t) for t in [i / 24 for i in range(25)]], color=MASS, width=0.9,
               arrow="->")


@figure("t1-01-three-lines-round-a-kettle", size=(FULL, H), kind="drawing",
        alt="The same kettle three times. Left: the dotted line follows the water inside. Steam goes up across it, and heat comes in from below; 20 grams out. Middle: the line goes round the kettle. Steam crosses it at the spout, and electricity comes in through the cable; 20 grams out. Right: the line goes round the whole kitchen, and the steam stays inside. Electricity comes in and a little warmth goes out; no mass goes out.")
def way(c):
    page(c, FULL, H)
    xs, y = (1.9, 6.2, 11.2), 2.1
    for x, name, out in zip(xs, ("round the water", "round the kettle", "round the kitchen"), ("20 g out", "20 g out", "0 g out")):
        words(c, x, 6.65, name)
        words(c, x, 0.3, out)
    # the water
    x = xs[0]
    kettle(c, x, y)
    dotted(c, [(x - 0.655, y + 0.28), (x - 0.555, y + 1.15), (x + 0.505, y + 1.15), (x + 0.595, y + 0.28)])
    steam(c, x - 0.03, y + 0.98, y + 3.3)
    arrow(c, [(x, y - 0.95), (x, y + 0.5)], "energy")
    words(c, x + 0.25, y - 0.7, "heat", pos="right", colour=ENERGY)
    words(c, x + 0.4, y + 2.9, "steam", pos="right")
    # the kettle
    x = xs[1]
    kettle(c, x, y)
    dotted_box(c, x - 1.05, y - 0.18, x + 1.25, y + 2.2)
    steam(c, x - 0.75, y + 1.9, y + 3.3)
    words(c, x - 0.35, y + 2.9, "steam", pos="right")
    arrow(c, [(x + 1.05, y - 1.15), (x + 1.05, y - 0.2)], "energy")
    words(c, x + 0.85, y - 0.85, "electricity", pos="left", colour=ENERGY)
    # the kitchen
    x = xs[2]
    kettle(c, x, y)
    c.path([(x - 1.75, y - 0.35), (x + 1.75, y - 0.35), (x + 1.75, y + 3.6), (x - 1.75, y + 3.6)], closed=True, color=GREY, width=1.6)
    dotted_box(c, x - 1.95, y - 0.55, x + 1.95, y + 3.8)
    steam(c, x - 0.75, y + 1.9, y + 3.1)
    words(c, x - 0.35, y + 2.75, "steam", pos="right")
    arrow(c, [(x + 1.05, y - 1.25), (x + 1.05, y - 0.4)], "energy")
    words(c, x + 0.85, y - 0.95, "electricity", pos="left", colour=ENERGY)
    arrow(c, [(x - 1.4, y + 0.6), (x - 2.55, y + 0.6)], "energy")
    words(c, x - 2.6, y + 1.0, "warmth", pos="center", colour=ENERGY)
