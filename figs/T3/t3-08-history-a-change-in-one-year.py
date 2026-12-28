"""T3, Chapter 8, fig:dgr-history-a-change-in-one-year. The hard and the soft tail, and under each of them the weir with and without foam."""

from _t3 import GREY, MAIN, RIGHT, WRONG, arrow, page, tint, words
from _t3_08 import foam, head, math, tail, water

from chb.figlib import FULL, figure


@figure("t3-08-history-a-change-in-one-year", size=(FULL, 3.4), kind="story",
        alt="Two columns with an arrow between them. Left, up to the early 1960s: a tail with branches, and under it a weir with a "
            "high heap of foam. Right, after the change: a straight tail, and under it the same weir with a few bubbles.")
def views(c):
    page(c, FULL, 3.4)
    for x0, name, n, br, ink, high in ((0.4, "up to the early 1960s", 8, (0, 2, 4, 6), WRONG, 2.6), (7.5, "after the change", 11, (0,), RIGHT, 0.22)):
        words(c, x0 + 2.7, 8.0, name, colour="mutedtext")
        p = head(c, x0 + 1.9, 6.5, s=0.32, width=1.2)
        pts = tail(c, p[0] + 0.25, 6.5, n, step=0.31, branches=br, rise=0.1, up=0.32, width=1.4, colour=ink)
        c.segment(p, pts[0], width=1.4, color=ink)
        water(c, x0, x0 + 1.5, 0.6, 3.6)
        c.polygon([(x0 + 1.5, 0.5), (x0 + 1.95, 0.5), (x0 + 1.75, 3.55), (x0 + 1.5, 3.55)], fill=tint(GREY, 0.45), color=GREY, width=1.1, layer=MAIN)
        water(c, x0 + 1.95, x0 + 5.5, 0.6, 1.5, waves=False)
        foam(c, x0 + 2.05, x0 + 5.4, 1.5, lambda x, a=x0, h=high: h * math.sin(math.pi * (x - a - 1.5) / 4.6) ** 0.8, seed=6, n=300 if high > 1 else 26, r=(0.08, 0.2))
    arrow(c, [(6.15, 4.6), (7.25, 4.6)], colour=GREY, width=2)
    words(c, 3.1, 4.9, "hard: it is still there", colour=WRONG)
    words(c, 10.2, 4.9, "soft: it is eaten", colour=RIGHT)
