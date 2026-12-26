"""T2, Chapter 8, fig:eqs-look-here-first. One stage: two streams in, two streams out."""

from _t2 import GREY, STILL, WATER
from _t2_08 import page, rect, words

from chb.figlib import FULL, figure


@figure("t2-08-look-here-first", size=(FULL, 2.2), kind="drawing",
        alt="One box. Two arrows go in from the left with the words: comes in, may be anything. Two arrows go out on the right with a "
            "double arrow between them and the words: goes out, the two agree.")
def views(c):
    page(c, FULL, 2.2)
    rect(c, 5.0, 1.2, 8.4, 4.2, colour="ink", fill=GREY, k=0.9, width=1.6)
    words(c, 6.7, 2.7, ["they touch", "until nothing", "changes"])
    for y, k in ((3.55, WATER), (1.85, STILL)):
        c.arrow((2.6, y), (4.95, y), color=k, width=2.2)
        c.arrow((8.45, y), (10.8, y), color=k, width=2.2)
    words(c, 1.35, 2.7, ["comes in:", "may be", "anything"])
    c.arrow((10.95, 1.85), (10.95, 3.55), color="ink", width=1.4, both=True)
    words(c, 11.2, 2.7, ["goes out:", "the two", "agree"], pos="right")
    words(c, 6.7, 4.75, "a stage")
