"""T2, Chapter 1, fig:stw-lab-striped-page. The lab from the side and from the front: eye, cup, page against a book, ruler."""

from _t2 import GREY, SUGAR, tint, words
from _t2_01 import BACK, glass, math, page, rect, steep, striped

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("t2-01-lab-striped-page", size=(FULL, 3.1), kind="apparatus",
        alt="On the left the lab from the side: an eye looks through a cup with a syrup layer and water at a page that leans on a "
            "book. On the right the view from the front: slanted stripes behind the cup, bent in one narrow zone, and a ruler beside "
            "the cup.")
def views(c):
    page(c, FULL, 3.1)
    words(c, 3.4, 7.2, "from the side")
    words(c, 10.3, 7.2, "from the front")
    c.segment((0.3, 1.3), (6.9, 1.3), color=GREY, width=1.6)
    # the eye, looking to the right
    c.path([(0.95, 2.75), (0.45, 2.95), (0.45, 2.55), (0.95, 2.75)], color="ink", width=1.1)
    c.circle((0.62, 2.75), 0.09, fill="ink", color="ink", width=0.5)
    c.segment((1.05, 2.75), (5.05, 2.75), color="ink", width=0.7, dash="dashed")
    # the cup from the side
    rect(c, 2.6, 1.35, 4.5, 2.35, colour=None, fill="#C8D6DF", k=0.1, width=0, layer=BACK)
    rect(c, 2.6, 2.35, 4.5, 5.2, colour=None, fill="#C8D6DF", k=0.6, width=0, layer=BACK)
    glass(c, 2.6, 1.35, 1.9, 4.5)
    words(c, 3.55, 1.85, "syrup")
    words(c, 3.55, 4.1, "water")
    # the page and the book
    c.path([(5.1, 1.35), (5.45, 6.3)], color="ink", width=2.0)
    c.polygon([(5.6, 1.35), (6.6, 1.35), (6.6, 6.0), (5.6, 6.0)], fill=tint("#7A4A2B", 0.45), color="#7A4A2B", width=1.0)
    words(c, 6.1, 3.6, "book")
    c.segment((5.3, 6.1), (4.75, 6.5), color="ink", width=0.6)
    words(c, 4.7, 6.6, "page", pos="left")
    words(c, 0.4, 3.35, "one eye", pos="right")
    # from the front
    x, y, w = 8.9, 1.35, 2.8
    striped(c, x, y, w, 3.85, lambda v: 0.62 * math.tanh(steep(max(v, 0) / 0.95 / 100, 3 * 3600, 0.0106) / 60), step=0.5, side=0.55, water="#C8D6DF")
    glass(c, x, y, w, 4.35)
    c.segment((8.0, 1.3), (13.1, 1.3), color=GREY, width=1.6)
    rect(c, 12.45, 1.35, 12.95, 6.1, colour="#8A6D3B", fill="#E3C878", k=0.3, width=0.9)
    for k in range(1, 10):
        c.segment((12.45, 1.35 + 0.475 * k), (12.45 + (0.28 if k % 2 == 0 else 0.17), 1.35 + 0.475 * k), color="ink", width=0.6)
    words(c, 12.7, 0.75, "ruler")
    c.arrow((8.15, 2.4), (8.82, 2.4), color=SUGAR, width=1.2)
    words(c, 8.1, 2.4, ["bent", "zone"], pos="left", colour=SUGAR)
