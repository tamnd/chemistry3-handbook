"""A3, Chapter 14: case tea."""

import math

from _a3_14 import (
    ANALYTE,
    DISTURB,
    GREY,
    INK,
    PART,
    RIGHT,
    TEA,
    lines,
    page,
    rect,
    tea,
    tint,
    words,
)
from chb.figlib import FULL, figure


@figure("a3-14-case-tea", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Six stations in a row: a cup of tea with a ruler for its volume, a pipette with a small part, a filter, a column in a "
            "box, a hill on a screen, and a line of standards. Arrows go from left to right. A long arrow below goes back from the "
            "line of standards to the cup.")
def case_tea(c):
    page(c, FULL, 2.5)
    for k, rows in enumerate((["the cup,", "its volume"], ["a small", "part"], ["a", "filter"], ["the liquid", "column"], ["the area"], ["the line of", "standards"])):
        x = 1.25 + 2.18 * k
        lines(c, x, 2.35, rows)
        if k:
            c.arrow((x - 1.35, 4.2), (x - 0.98, 4.2), color="ink", width=1.1)
    tea(c, 1.0, 3.6, 0.95)
    c.path([(3.35, 5.1), (3.35, 3.7), (3.43, 3.3), (3.51, 3.7), (3.51, 5.1)], color=INK, width=1.1, closed=True, fill="white")
    c.polygon([(3.37, 4.4), (3.49, 4.4), (3.49, 3.7), (3.43, 3.4), (3.37, 3.7)], fill=TEA, color=None, layer=3)
    c.polygon([(5.05, 4.9), (6.15, 4.9), (5.68, 4.1), (5.68, 3.4), (5.52, 3.4), (5.52, 4.1)], fill="white", color=INK, width=1.1)
    c.segment((5.2, 4.55), (6.0, 4.55), color=DISTURB, width=2.0, dash="dashed")
    rect(c, 7.0, 3.35, 8.6, 5.05, tint(GREY, 0.88))
    rect(c, 7.55, 3.6, 8.05, 4.8, tint(PART["selector"], 0.7), PART["selector"])
    rect(c, 9.17, 3.35, 10.77, 5.05, "white")
    c.polygon([(9.3 + 1.34 * i / 60, 3.6 + 1.2 * math.exp(-((i - 32) / 5) ** 2)) for i in range(61)], fill=tint(ANALYTE, 0.6), color=ANALYTE, width=1.2)
    c.path([(11.4, 5.05), (11.4, 3.4), (12.95, 3.4)], color=INK, width=0.9)
    c.segment((11.4, 3.4), (12.85, 4.9), color=ANALYTE, width=1.3)
    for d in (0.35, 0.7, 1.05):
        c.circle((11.4 + d, 3.4 + d * 1.5 / 1.45), 0.08, fill=ANALYTE, color=ANALYTE, width=0.5, layer=3)
    c.arrow((12.3, 1.25), (1.15, 1.25), color=RIGHT, width=1.6)
    words(c, 6.7, 0.75, "back: from the small part to the whole cup", RIGHT)
    words(c, 6.7, 5.85, "forth: each step brings its own error")
