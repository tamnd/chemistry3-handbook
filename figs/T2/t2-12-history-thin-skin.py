"""T2, Chapter 12, fig:mbr-history-thin-skin. A sheet that is dense all through beside a sheet with a thin skin on a sponge."""

from _t2 import BACK, FILL, GREY, MARK, STILL, WATER, hatch, page, tint, words
from _t2_12 import scatter

from chb.figlib import FULL, figure


@figure("t2-12-history-thin-skin", size=(FULL, 2.6), kind="story",
        alt="Two sheets of the same thickness, cut through. The left one is dense all through and one thin arrow of water passes. "
            "The right one has a thin dense skin on top and a sponge below it, and several thick arrows pass.")
def views(c):
    page(c, FULL, 2.6)
    hatch(c, 0.9, 2.2, 5.6, 4.6, step=0.2)
    hatch(c, 7.8, 4.35, 12.5, 4.6, step=0.2)
    c.polygon([(7.8, 2.2), (12.5, 2.2), (12.5, 4.35), (7.8, 4.35)], fill=tint(STILL, 0.86), color=STILL, width=0.8, layer=BACK)
    for i, (x, y) in enumerate(scatter(21, 8.1, 2.45, 12.2, 3.95, 26, 0.42)):
        r = 0.12 + 0.05 * (i % 3)
        c.circle((x, y), r, fill="white", color=tint(STILL, 0.4), width=0.5, layer=FILL)
    c.arrow((3.25, 5.4), (3.25, 1.5), color=WATER, width=0.9, layer=MARK)
    for x in (8.6, 9.6, 10.6, 11.6):
        c.arrow((x, 5.4), (x, 1.5), color=WATER, width=2.0, layer=MARK)
    words(c, 3.25, 5.9, "dense all through")
    words(c, 10.15, 5.9, "a skin on a sponge")
    words(c, 3.25, 1.0, "a little water", colour=WATER)
    words(c, 10.15, 1.0, "much more water", colour=WATER)
    words(c, 6.7, 4.95, "skin", colour=STILL)
    c.segment((7.05, 4.85), (7.8, 4.5), color=GREY, width=0.5)
    words(c, 6.7, 3.2, "sponge", colour=STILL)
    c.segment((7.25, 3.2), (7.8, 3.2), color=GREY, width=0.5)
