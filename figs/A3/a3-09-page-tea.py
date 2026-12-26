"""A3, Chapter 9, fig:clm-page-tea. From the cup to the number."""

from _a3_09 import EXTRA, FIRST, GREY, STREAM, box, cup, grains, hills, model, page, pl, spot, tint, tube, words
from chb.figlib import FULL, figure

H = 2.7


@figure("a3-09-page-tea", size=(FULL, H), kind="story",
        alt="Five pictures in a row with arrows. A cup of tea, a column, a trace with one marked hill, a straight line through the points of known "
            "solutions, and an empty label for the number.")
def draw(c):
    page(c, FULL, H)
    cup(c, 1.2, 3.2, 1.35, 1.1)
    tube(c, 2.95, 5.0, 3.8, 0.55, fill=tint(STREAM, 0.88))
    grains(c, 3.12, 4.84, 3.55, 4.05, 0.08)
    f = pl.Frame(c, (0, 8), (0, 1.15), box=(5.75, 2.9, 8.05, 4.9))
    hills(c, f, (0, 8), [(1.2, 0.1, 0.5, 0, GREY), (2.4, 0.14, 0.35, 0, GREY), (4.6, 0.2, 0.95, 0, FIRST), (6.3, 0.22, 0.2, 0, GREY)])
    g = pl.Frame(c, (0, 5), (0, 5), box=(8.8, 2.9, 10.75, 4.9))
    c.path([(8.8, 4.95), (8.8, 2.9), (10.85, 2.9)], color="ink", width=1.0)
    c.path(g.pts([0, 4.8], [0, 4.8]), color=EXTRA, width=1.3)
    for u in (1, 2, 3, 4):
        c.circle(spot(g, u, u), 0.07, fill="white", color=EXTRA, width=1.2)
    c.path([spot(g, 0, 2.6), spot(g, 2.6, 2.6), spot(g, 2.6, 0)], color=FIRST, width=1.2, dash="dashed")
    box(c, 11.5, 3.35, 13.2, 4.35, FIRST, 0.85, 1.2)
    words(c, 12.35, 3.85, "mg/mL", FIRST)
    for a, b in ((2.25, 2.7), (5.25, 5.65), (8.2, 8.65), (10.95, 11.4)):
        c.arrow((a, 3.8), (b, 3.8), color="ink", width=1.3)
    for x, a, b in ((1.2, "a tea", ""), (3.97, "a column", "parts it"), (6.9, "the hill", "of caffeine"), (9.8, "the line of", "known solutions"), (12.35, "a number", "")):
        words(c, x, 2.2, a)
        if b:
            words(c, x, 1.75, b)
    model(c, 13.1, 6.4)
