"""T3, Chapter 1, fig:www-history-1998. Two authors, a small book and an office with a prize."""

from _t3 import GREY, MASS, page, tint, words
from _t3_01 import rect
from chb.figlib import FULL, figure


@figure("t3-01-history-1998", size=(FULL, 2.6), kind="story",
        alt="Two plain figures without faces hold a small closed book with the year 1998 on it. To the right stands a house with "
            "columns, and under it a cup with the words prizes since 1996. No face is a portrait.")
def views(c):
    page(c, FULL, 2.6)
    c.segment((0.4, 1.4), (13.0, 1.4), color=GREY, width=1.0)
    for x in (1.6, 5.3):
        c.circle((x, 4.75), 0.5, fill=tint(GREY, 0.7), color="ink", width=1.2)
        c.path([(x - 0.95, 1.4), (x - 0.85, 3.2), (x - 0.5, 3.95), (x + 0.5, 3.95), (x + 0.85, 3.2), (x + 0.95, 1.4)], closed=True, fill=tint(MASS, 0.7), color="ink", width=1.2)
    rect(c, 2.85, 2.2, 4.05, 3.8, "ink", "#B8860B", 0.55, 1.3)
    rect(c, 2.95, 2.2, 3.02, 3.8, "#8F6B00", "#8F6B00", 0.0, 0.4)
    words(c, 3.52, 3.2, "1998")
    c.segment((2.45, 2.75), (2.85, 2.85), color="ink", width=1.4)
    c.segment((4.45, 2.75), (4.05, 2.85), color="ink", width=1.4)
    words(c, 3.45, 0.85, "twelve principles in a small book")
    rect(c, 8.6, 1.4, 12.4, 1.65, "ink", GREY, 0.8, 1.0)
    for i in range(5):
        x = 8.95 + 0.76 * i
        rect(c, x - 0.12, 1.65, x + 0.12, 3.75, "ink", GREY, 0.9, 0.8)
    rect(c, 8.6, 3.75, 12.4, 4.0, "ink", GREY, 0.8, 1.0)
    c.polygon([(8.5, 4.0), (12.5, 4.0), (10.5, 5.1)], fill=tint(GREY, 0.8), color="ink", width=1.0)
    c.polygon([(7.25, 2.75), (7.95, 2.75), (7.8, 2.1), (7.65, 1.95), (7.55, 1.95), (7.4, 2.1)], fill=tint("#B8860B", 0.4), color="#8F6B00", width=1.1)
    c.segment((7.6, 1.95), (7.6, 1.6), color="#8F6B00", width=1.4)
    rect(c, 7.35, 1.4, 7.85, 1.6, "#8F6B00", "#B8860B", 0.4, 1.0)
    words(c, 10.0, 0.85, "an office gives prizes since 1996")
