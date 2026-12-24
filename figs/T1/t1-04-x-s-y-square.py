"""T1, Chapter 4, Section 3. fig:rxb-x-s-y-square. The feed as a square with the side 1: conversion across, selectivity up."""

from _t1 import page, words
from _t1_04 import BAD, GREEN, split_square

from chb.figlib import FULL, figure

H = 3.3
X, S = 0.40, 0.90
assert round(X * S, 2) == 0.36


@figure("t1-04-x-s-y-square", size=(FULL, H), kind="graph",
        alt="A square with the side 1. A line goes up at the conversion, 0.40, and cuts off a strip on the left. In the strip a line goes across at the selectivity, 0.90. The large lower part of the strip is green: the product, with the area 0.36. The small upper part is lost. Everything on the right came through unchanged.")
def way(c):
    page(c, FULL, H)
    x0, y0, side = 2.6, 1.25, 6.0
    split_square(c, x0, y0, side, X, S)
    xc, yc = x0 + X * side, y0 + S * side
    c.brace((xc, y0 - 0.12), (x0, y0 - 0.12))
    words(c, (x0 + xc) / 2, y0 - 0.75, "$X = 0.40$")
    c.brace((x0 - 0.12, y0), (x0 - 0.12, yc))
    words(c, x0 - 0.5, (y0 + yc) / 2, "$S = 0.90$", pos="left")
    words(c, x0 - 0.35, y0 + side, "1", pos="left")
    words(c, x0 + side, y0 - 0.35, "1")
    words(c, x0 + side + 0.7, y0 + side - 0.3, "lost: 0.04", pos="right", colour=BAD)
    c.segment((x0 + side + 0.6, y0 + side - 0.3), (xc - 0.4, y0 + side - 0.3), color=BAD, width=0.8)
    words(c, x0 + side + 0.7, 3.6, ["the green area", "is the yield:"], pos="right", colour=GREEN)
    words(c, x0 + side + 0.7, 2.7, "$Y = X\\,S = 0.36$", pos="right")
