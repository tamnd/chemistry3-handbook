"""T3, Chapter 1, fig:www-a-store-with-a-hole. The content of a store that is filled for 30 years and leaks 3 percent a year."""

from _t3 import BACK, GONE, GREY, page, says, tint, words
from _t3_01 import HELD, graph
from chb.figlib import FULL, figure


@figure("t3-01-www-a-store-with-a-hole", size=(FULL, 2.9), kind="graph",
        alt="A graph over 100 years. The content of the store climbs from zero to 20 thousand tonnes in the year 30, bends as it "
            "climbs, and then falls to a half each 23 years. A dashed line at 33 thousand tonnes is the level where as much escapes"
            " as comes in. A dotted line marks the last filling.")
def views(c):
    page(c, FULL, 2.9)
    f = graph(c, (1.4, 1.25, 12.8, 6.0), (0, 100), (0, 40), range(0, 101, 20), range(0, 41, 10), "years", "thousand tonnes in the store")
    ys = [h / 1000 for h in HELD]
    c.path([f(0, 0), *f.pts(range(101), ys), f(100, 0)], closed=True, color=None, fill=tint(GONE, 0.82), layer=BACK)
    f.curve((range(101), ys), color=GONE, width=1.8)
    f.curve(((0, 100), (100 / 3, 100 / 3)), color=GREY, dash="dashed", width=1.0)
    f.curve(((30, 30), (0, 36)), color=GREY, dash="dotted", width=1.0)
    f.point(30, ys[30], color=GONE, r=2.6)
    words(c, *f(31.5, 37.6), "the last filling", pos="right", colour=GREY)
    words(c, *f(99, 31), "here as much escapes as comes in", pos="left", colour=GREY)
    words(c, *f(32, 22), "20 thousand tonnes in the year 30", pos="right", colour=GONE)
    words(c, *f(66, 12.6), "a half every 23 years", pos="right")
    says(c, 13.2, 0.25, "computed")
