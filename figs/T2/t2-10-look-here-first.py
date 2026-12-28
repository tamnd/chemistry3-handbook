"""T2, Chapter 10, fig:abx-look-here-first. A tower as a box with four streams."""

from _t2 import GREY, WATER, page, words
from _t2_10 import left, rect

from chb.figlib import FULL, figure


@figure("t2-10-look-here-first", size=(FULL, 2.6), kind="drawing",
        alt="A tall box with four arrows. The gas goes in below, rich, and out above, clean. The liquid goes in above, clean, and "
            "out below, rich.")
def views(c):
    page(c, FULL, 2.6)
    rect(c, 5.4, 1.1, 8.0, 5.5, colour="ink", fill=GREY, k=0.93, width=1.6)
    words(c, 6.7, 3.6, ["the", "tower"])
    c.arrow((2.6, 1.75), (5.4, 1.75), color=GREY, width=2.2)
    c.arrow((5.4, 4.85), (2.6, 4.85), color=GREY, width=2.2)
    c.arrow((10.8, 4.85), (8.0, 4.85), color=WATER, width=2.2)
    c.arrow((8.0, 1.75), (10.8, 1.75), color=WATER, width=2.2)
    c.arrow((5.75, 2.3), (5.75, 4.4), color=GREY, width=1.2)
    c.arrow((7.65, 4.4), (7.65, 2.3), color=WATER, width=1.2)
    words(c, 2.4, 1.75, ["gas in,", "rich"], pos="left", colour=GREY)
    words(c, 2.4, 4.85, ["gas out,", "clean"], pos="left", colour=GREY)
    words(c, 11.0, 4.85, ["liquid in,", "clean"], pos="right", colour=WATER)
    words(c, 11.0, 1.75, ["liquid out,", "rich"], pos="right", colour=WATER)
    for x, y, t, k in ((4.0, 1.75, r"$\dot n_\mathrm{G},\ y_\mathrm{in}$", GREY), (4.0, 4.85, r"$\dot n_\mathrm{G},\ y_\mathrm{out}$", GREY),
                       (9.4, 4.85, r"$\dot n_\mathrm{L},\ x_\mathrm{in}$", WATER), (9.4, 1.75, r"$\dot n_\mathrm{L},\ x_\mathrm{out}$", WATER)):
        c.text((x, y), t, pos="above", gap=5, color=k)
    words(c, 6.7, 6.05, "top")
    words(c, 6.7, 0.55, "bottom")
