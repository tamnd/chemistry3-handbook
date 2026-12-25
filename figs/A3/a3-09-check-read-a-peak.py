"""A3, Chapter 9, fig:clm-check-read. Four arrows at one peak."""

from _a3_09 import FIRST, GREY, hills, model, page, plot, span, spot, words
from chb.figlib import FULL, figure

H = 2.9


@figure("a3-09-check-read-a-peak", size=(FULL, H), kind="graph",
        alt="A trace with a hump at 1.5 minutes and a peak at 5.0 minutes. Arrow A runs from zero to the top of the peak. Arrow B is the width at "
            "half the height. Arrow C is the distance of the two feet of the flanks. Arrow D runs from zero to the hump.")
def draw(c):
    page(c, FULL, H)
    f = plot(c, (0.7, 1.35, 13.0, 6.75), (0, 7.5), (0, 1.25), range(8), x="time in minutes")
    s = 0.3
    hills(c, f, (0, 7.5), [(1.5, 0.1, 0.18, 0, GREY), (5.0, s, 1.0, 0, FIRST)], k=0.78)
    for d in (-1, 1):
        c.segment(spot(f, 5 + 2 * d * s, 0), spot(f, 5 + 0.36 * d * s, 1.0), color=GREY, width=0.9, dash="dashed")
    span(c, spot(f, 0, 1.1), spot(f, 5, 1.1), "ink", 1.3)
    c.segment(spot(f, 5.0, 1.0), spot(f, 5.0, 1.14), color=GREY, width=0.7, dash="dashed")
    words(c, *spot(f, 2.6, 1.18), "A")
    span(c, spot(f, 5 - 1.1774 * s, 0.5), spot(f, 5 + 1.1774 * s, 0.5), "ink", 1.3)
    words(c, *spot(f, 5.0, 0.58), "B")
    span(c, spot(f, 5 - 2 * s, 0.05), spot(f, 5 + 2 * s, 0.05), "ink", 1.3)
    words(c, *spot(f, 5.0, 0.14), "C")
    span(c, spot(f, 0, 0.3), spot(f, 1.5, 0.3), "ink", 1.3)
    words(c, *spot(f, 0.75, 0.39), "D")
    model(c, 13.0, 7.0)
