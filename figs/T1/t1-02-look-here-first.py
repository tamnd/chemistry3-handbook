"""T1, Chapter 2, Section 1. A jug that stands, and a tap that runs."""

from _t1 import GREY, page, words
from _t1_02 import card, clock, jug, stream, tap

from chb.figlib import FULL, figure

H = 2.55


@figure("t1-02-look-here-first", size=(FULL, H), kind="drawing",
        alt="Two panels. Left: a measuring jug with water, and the words how much is in it, 0.5 litres. Right: a running tap with a stopwatch beside it, and the words how much each minute, 7.5 litres per minute.")
def way(c):
    page(c, FULL, H)
    card(c, 0.15, 0.15, 6.6, 6.3, "an amount", GREY)
    card(c, 6.85, 0.15, 13.3, 6.3, "a flow", GREY)
    jug(c, 2.2, 2.0, 2.1, 2.9, 0.5)
    words(c, 3.37, 1.25, "How much is in it?")
    words(c, 3.37, 0.65, "0.5 L", size="large")
    tap(c, 8.9, 4.1, 1.05, wall=1.5)
    stream(c, 8.9, 2.0, 4.1, 0.13)
    c.segment((7.7, 1.98), (10.1, 1.98), color=GREY, width=1.0)
    clock(c, 11.9, 3.2, 0.8, 1.0, hand=False)
    c.segment((11.9, 3.2), (11.9, 3.8), width=1.4)
    words(c, 10.07, 1.25, "How much each minute?")
    words(c, 10.07, 0.65, "7.5 L/min", size="large")
