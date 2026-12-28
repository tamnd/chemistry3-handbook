"""T3, Chapter 9, fig:dlt-price-in-function. An invented trade-off: as a molecule is pushed further out of the uptake window to
make it safer, it does its own job less well. The art is to find a change that buys much safety for little lost function."""

from _t3 import RIGHT, WATER, page, says, words
from _t3_09 import ASK, Paper
from chb.figlib import figure


@figure("t3-09-price-in-function", size=(5.3, 2.8), kind="graph", aspect="auto",
        alt="A graph. Across: how far the molecule is pushed toward safety, from none to far. Up: how well it still does its job, "
            "from full down to little. A curve falls from top left to bottom right. A marked point low on the across axis sits where "
            "the curve is still high: a small push buys real safety for little lost function. Invented, as the note says.")
def price(c):
    page(c, 5.3, 2.8)
    p = Paper(c, (2.2, 12.6), (1.6, 6.6), (0.0, 1.0), (0.0, 1.0))
    p.bottom([0.0, 0.5, 1.0], names=["none", "some", "far"], says="push toward safety")
    p.left([0.0, 0.5, 1.0], names=["little", "half", "full"], says="job still done")
    # function falls as the molecule is pushed out of the window
    p.line(lambda x: 1.0 - 0.95 * x ** 2, colour=ASK, width=1.6)
    # the good corner: a small push, little lost
    gx = 0.25
    gy = 1.0 - 0.95 * gx ** 2
    px, py = p.at(gx, gy)
    c.circle((px, py), 0.12, fill=RIGHT, color=RIGHT, width=1.0)
    words(c, px + 0.25, py + 0.55, "a small push, little lost", colour=RIGHT, size="small", pos="right")
    # the costly end
    fx, fy = p.at(0.9, 1.0 - 0.95 * 0.9 ** 2)
    c.circle((fx, fy), 0.11, fill=WATER, color=WATER, width=1.0)
    words(c, *p.at(0.60, 0.30), ["safe, but", "barely works"], colour=WATER, size="small")
    says(c, 12.6, 0.5, "invented to show the shape of the trade")
