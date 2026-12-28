"""T6, Chapter 13, problems. A tank that is emptied by its flow."""

import math

from _t6 import mark, page, plot, says
from _t6_13 import LIVE

from chb.figlib import BACK, FULL, figure

H = 2.8


@figure("t6-13-problem-washout-line", size=(FULL, H), kind="graph",
        alt="Seventeen points for the cells in a tank, one for each hour, on an axis with a factor of ten for each step. They start at 1.95 grams per litre, fall fast in the first two hours and then lie on a straight line: 0.250 after 6 hours, 0.100 after 9, 0.0301 after 13 and 0.0122 after 16.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.8, 1.35, 11.4, 5.95), (0, 16), (-2, 0.5), (0, 2, 4, 6, 8, 10, 12, 14, 16), (-2, -1, 0), "hours", "cells, g/L", grid=True, ytick=lambda v: {-2: "0.01", -1: "0.1", 0: "1"}[v])
    for k in (-2, -1, 0):
        for m in range(2, 10):
            v = k + math.log10(m)
            if v <= 0.5:
                c.segment(at(0, v), at(16, v), color="light", width=0.4, layer=BACK)
    for k, x in enumerate((1.95, 1.250, 0.883, 0.637, 0.464, 0.340, 0.250, 0.184, 0.136, 0.100, 0.0742, 0.0549, 0.0406, 0.0301, 0.0223, 0.0165, 0.0122)):
        mark(c, *at(k, math.log10(x)), LIVE, r=0.09)
    says(c, 13.35, 0.2, "computed with invented cells")
