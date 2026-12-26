"""A3, Chapter 11: three views electrode."""

from _a3_11 import (
    ANALYTE,
    GLASS,
    INK,
    METAL,
    cup,
    ion,
    page,
    ring,
    screen,
    stick,
    tint,
    words,
)
from chb.figlib import FULL, figure


@figure("a3-11-three-views-electrode", size=(FULL, 2.3), aspect="auto", kind="three-views",
        alt="Three frames. (a) On the table: a stick stands in a cup, and a box shows a number. (b) At the glass: a wall with three "
            "ions on its left and nine on its right. (c) On paper: a falling line of millivolts against pH with one marked point.")
def three_views_electrode(c):
    page(c, FULL, 2.3)
    for k, t in enumerate(("(a) on the table", "(b) at the glass", "(c) on paper")):
        x = 0.15 + 4.45 * k
        c.rounded_rect(x, 0.75, x + 4.2, 5.6, 0.15, color=METAL, width=0.8)
        words(c, x + 2.1, 0.38, t)
    cup(c, 0.6, 2.6, 1.1, 3.2, 0.7)
    stick(c, 1.6, 1.7, 4.3, 0.5)
    c.path([(1.6, 4.3), (1.6, 4.75), (3.3, 4.75), (3.3, 4.4)], color=INK, width=1.0)
    screen(c, 3.3, 3.9, "4.00", 1.7, 0.95)
    c.polygon([(6.4, 1.1), (6.85, 1.1), (6.85, 5.2), (6.4, 5.2)], fill=tint(GLASS, 0.6), color=GLASS, width=1.2)
    for p in ((5.1, 1.9), (5.7, 3.3), (5.0, 4.5)):
        ion(c, *p, 0.17)
    for p in ((7.2, 1.5), (7.15, 2.6), (7.2, 3.7), (7.15, 4.8), (7.9, 2.0), (7.95, 3.2), (7.9, 4.4), (8.5, 2.7), (8.5, 3.9)):
        ion(c, *p, 0.17)
    c.path([(9.9, 4.9), (9.9, 1.5), (12.9, 1.5)], color=INK, width=0.9)
    c.segment((10.1, 4.6), (12.7, 1.8), color=ANALYTE, width=1.6)
    ring(c, 10.75, 3.9, 0.13)
    words(c, 9.75, 5.2, "mV", pos="right")
    words(c, 12.9, 1.16, "pH", pos="left")
