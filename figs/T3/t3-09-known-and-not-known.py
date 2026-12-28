"""T3, Chapter 9, fig:dlt-known-and-not-known. Of all the substances people make and sell, only a small part has a full account of
its harm; a larger part has some; most has little or none. The shares here are invented to show the shape, not counted: a source
for the true count is still wanted. This is why "nothing found" is so often "nobody looked"."""

from _t3 import GREY, RIGHT, page, says, tint, words
from chb.figlib import FILL, figure


@figure("t3-09-known-and-not-known", size=(5.3, 2.6), kind="drawing",
        alt="A single wide bar standing for all the substances in trade. A small part on the left is full data, a larger middle part "
            "is some data, and most of the bar on the right is little or none. The shares are invented to show the shape: most "
            "substances have no full account of their harm.")
def known(c):
    page(c, 5.3, 2.6)
    x0, x1, y0, y1 = 1.5, 12.4, 2.6, 3.8
    cuts = [x0, x0 + 0.9, x0 + 3.1, x1]                       # full data, some data, little or none
    fills = [RIGHT, tint(RIGHT, 0.55), tint(GREY, 0.7)]
    labs = [["full", "data"], ["some", "data"], ["little or none"]]
    cols = [RIGHT, GREY, GREY]
    words(c, (x0 + x1) / 2, y1 + 0.5, "of all the substances people make and sell", colour="ink")
    for a, b, f in zip(cuts[:-1], cuts[1:], fills):
        c.polygon([(a, y0), (b, y0), (b, y1), (a, y1)], fill=f, color="ink", width=0.8, layer=FILL)
    for a, b, lab, col in zip(cuts[:-1], cuts[1:], labs, cols):
        words(c, (a + b) / 2, y0 - 0.55, lab, colour=col, size="small")
    says(c, 13.2, 0.4, "invented shares to show the shape; a source for the true count is wanted")
