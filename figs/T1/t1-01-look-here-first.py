"""T1, Chapter 1. Where to look first: at the arrows of a box, and not into it."""

from _t1 import MASS, page, words
from _t1_flowsheet import Sheet

from chb.figlib import WIDE, figure

H = 1.75


@figure("t1-01-look-here-first", size=(WIDE, H), kind="drawing",
        alt="A box with the words: one verb. Two arrows come in from the left, with the questions: What comes in? How much? Two arrows go out to the right, with the questions: What goes out? Where to?")
def way(c):
    page(c, WIDE, H)
    x, y = 1.27 * WIDE, 1.27 * H
    s = Sheet(c)
    s.unit("box", x, y, ["one", "verb"], w=2.4, h=2.2, colour=MASS)
    for k, (a, b) in enumerate((("What comes in?", "What goes out?"), ("How much?", "Where to?"))):
        d = 0.6 - 1.2 * k
        s.go(None, (x - 2.7, y + d), "box", enter=d)
        s.go(None, "box", (x + 2.7, y + d), leave=d)
        words(c, x - 2.8, y + d, a, pos="left")
        words(c, x + 2.8, y + d, b, pos="right")
