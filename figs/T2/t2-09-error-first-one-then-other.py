"""T2, Chapter 9, fig:dst-error-first-one-then-other. The idea of a wall in the tower, and the computed shares."""

from _t2 import says
from _t2_09 import FEED, FULL, GREY, LIQUID, MOLECULES, OUR, cross, hook, page, rect, tint, words

from chb.figlib import figure


@figure("t2-09-error-first-one-then-other", size=(FULL, 3.5), kind="graph",
        alt="Twice twelve bars from top to bottom. On the left with a cross the first six are all benzene and the other six all toluene. On the "
            "right with a hook the share of benzene falls bar by bar: 88, 80, 70, 61, 53, 47, 40, 32, 22, 14, 8 and 4 percent.")
def views(c):
    page(c, FULL, 3.5)
    shares = [x for x, _ in OUR.floors]
    assert [round(100 * x) for x in shares] == [88, 80, 70, 61, 53, 47, 40, 32, 22, 14, 8, 4]
    long, high = 4.2, 0.40
    for x0, xs, name in ((1.5, [1] * 6 + [0] * 6, "the idea"), (8.0, shares, "our column")):
        words(c, x0 + long / 2, 8.15, name)
        for i, x in enumerate(xs):
            y = 7.35 - 0.53 * i
            m = x0 + long * x
            if x > 0:
                rect(c, x0, y - high / 2, m, y + high / 2, colour=MOLECULES, fill=MOLECULES, k=0.55, width=0.7)
            if x < 1:
                rect(c, m, y - high / 2, x0 + long, y + high / 2, colour=LIQUID, fill=LIQUID, k=0.7, width=0.7)
            words(c, x0 - 0.15, y, str(i + 1), pos="left", colour=FEED if i + 1 == OUR.feed else "ink")
            if name != "the idea":
                words(c, x0 + long + 0.12, y, f"{100 * x:.0f} \\%", pos="right")
        y = 7.35 - 0.53 * (OUR.feed - 1)
        c.arrow((x0 - 1.2, y), (x0 - 0.55, y), color=FEED, width=1.6)
        words(c, x0 - 0.9, y + 0.28, "feed", colour=FEED)
    cross(c, 5.1, 8.15, r=0.14)
    hook(c, 12.0, 8.15)
    for x, ink, t in ((1.5, MOLECULES, "benzene"), (4.0, LIQUID, "toluene")):
        c.polygon([(x, 0.4), (x + 0.4, 0.4), (x + 0.4, 0.75), (x, 0.75)], fill=tint(ink, 0.6), color=ink, width=0.7)
        words(c, x + 0.55, 0.57, t, pos="right")
    words(c, 6.9, 0.57, "stage 1 is the highest", pos="right", colour=GREY)
    says(c, 13.2, 0.57, "computed")
