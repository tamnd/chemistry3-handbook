"""T6, Chapter 2, fig:rfd-three-tools. Batch, stirred tank and tube, and below each what one afternoon gives: a curve, points, and a sum. First order as the example."""

import math

from _t6 import REAL, TANK, TUBE, curve, page, plot, ring, under, words
from _vessels import batch, tank, tube

from chb.figlib import FULL, figure


@figure("t6-02-three-tools", size=(FULL, 3.6), kind="apparatus",
        alt="Three columns. A pot gives a curve with many readings over time. A stirred tank with a flow gives one point of the "
            "rate for each flow. A long tube gives one reading at its end, and the area under a falling curve is what this reading "
            "stands for.")
def views(c):
    page(c, FULL, 3.6)
    batch(c, 2.2, 5.6, w=1.7, h=1.7, left=0.6)
    tank(c, 6.75, 5.6, w=1.6, h=1.7, reach=0.65)
    tube(c, 10.1, 6.6, length=2.3, h=0.7, reach=0.35)
    for x, t in ((2.2, "batch"), (6.75, "stirred tank"), (11.25, "tube")):
        words(c, x, 8.75, t)
    at = plot(c, (0.8, 1.5, 3.6, 4.0), (0, 3), (0, 1), (), (), "time", "concentration")
    curve(c, at, lambda t: math.exp(-t), 0, 3, colour=REAL)
    for i in range(11):
        ring(c, *at(0.28 * i, math.exp(-0.28 * i)), r=0.075)
    at = plot(c, (5.2, 1.5, 8.0, 4.0), (0, 1), (0, 1), (), (), "concentration", "rate")
    curve(c, at, lambda v: v, 0, 1, colour=REAL, dash="dotted", width=1.2)
    for v in (0.3, 0.55, 0.8):
        ring(c, *at(v, v), colour=TANK, r=0.1)
    at = plot(c, (9.7, 1.5, 12.5, 4.0), (0, 3), (0, 1), (), (), "way in the tube", "rate")
    under(c, at, lambda t: math.exp(-t), 0, 3, TUBE)
    curve(c, at, lambda t: math.exp(-t), 0, 3, colour=REAL)
    words(c, *at(0.85, 0.2), "sum", colour="ink")
    for x, t in ((2.2, "a curve"), (6.6, "a point for each flow"), (11.1, "one sum")):
        words(c, x, 0.3, t)
