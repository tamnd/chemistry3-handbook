"""A1, Chapter 5, fig:abt-check-will. Three points on the map of fig:abt-will-it-work."""

import math

from _a1_05 import AMMONIUM, ANALYTE, ETHANOIC, GREY, PRODUCT, STRUT, dot, page, will_map

from chb.figlib import FULL, figure

POINTS = (("A", AMMONIUM[0], 0.05), ("B", ETHANOIC[0], 0.0005), ("C", ETHANOIC[0], 0.05))


@figure("a1-05-check-will-it-work", size=(FULL, 2.7), aspect="auto", kind="map",
        alt="The map of constant and concentration with the lines 2 and 0.4 and three points. A lies far to the right in the grey part. C lies near the line for 2. B lies straight below C, near the line "
            "for 0.4.")
def points(c):
    page(c, FULL, 2.7)
    f = will_map(c, (1.75, 1.15, 13.0, 5.85))
    c.text(f(5.35, -0.2), STRUT + "2", pos="right", color=PRODUCT)
    c.text(f(7.2, -0.2), STRUT + "0.4", pos="right", color=GREY)
    for name, k, x in POINTS:
        p = f(k, math.log10(x))
        dot(c, p, ANALYTE, 0.14)
        c.text(p, STRUT + name, pos="left", color=ANALYTE, gap=6)
