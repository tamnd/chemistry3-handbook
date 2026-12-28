"""T3, Chapter 1, fig:www-two-principles-disagree. One product on a balance between two good things."""

from _t3 import GONE, GREY, MASS, page, tint, words
from chb.figlib import FULL, figure


@figure("t3-01-two-principles-disagree", size=(FULL, 2.7), kind="drawing",
        alt="A balance with two pans. On the left pan stands lasts long, so few are made. On the right pan stands breaks down soon,"
            " so little stays behind. The beam is level, and a question mark stands over the middle.")
def views(c):
    page(c, FULL, 2.7)
    c.segment((3.0, 5.0), (10.4, 5.0), color="ink", width=2.0)
    c.segment((6.7, 5.0), (6.7, 1.2), color="ink", width=2.0)
    c.segment((5.5, 1.2), (7.9, 1.2), color="ink", width=2.4)
    c.circle((6.7, 5.0), 0.12, fill="ink", color="ink")
    for x, big, small, ink in ((3.0, "lasts long", "few are made", MASS), (10.4, "breaks down soon", "little stays behind", GONE)):
        for s in (-1.4, 1.4):
            c.segment((x, 5.0), (x + s, 2.9), color=GREY, width=0.8)
        c.path([(x - 1.75, 2.9), (x - 1.2, 2.5), (x + 1.2, 2.5), (x + 1.75, 2.9)], closed=True, fill=tint(ink, 0.7), color=ink, width=1.2)
        words(c, x, 2.05, big, colour=ink)
        words(c, x, 1.6, small)
    words(c, 6.7, 5.65, "the same product")
    c.arrow((6.2, 0.55), (4.2, 0.55), color=GREY, width=0.9)
    c.arrow((7.2, 0.55), (9.2, 0.55), color=GREY, width=0.9)
    words(c, 6.7, 0.55, "?")
    words(c, 2.4, 0.55, ["principle 1"], colour=MASS)
    words(c, 10.9, 0.55, ["principle 10"], colour=GONE)
