"""T6, Chapter 6, fig:rwy-problem-compost. Problem: the middle of a compost heap over three weeks, for a small and a large heap, invented readings."""

from _t6 import MADE, REMOVED, page, plot, ring, says, words

from chb.figlib import FULL, figure


@figure("t6-06-problem-compost", size=(FULL, 2.8), kind="graph",
        alt="Open rings for the temperature in the middle of two compost heaps over 20 days. The heap of 30 centimetres stays "
            "between 15 and 21 °C. The heap of 1.2 metres climbs from 15 to 58 °C in 6 days, stays near 58, and falls slowly to 41 "
            "after 20 days. On day 12 it drops to 38 and is back at 56 on day 14.")
def views(c):
    page(c, FULL, 2.8)
    at = plot(c, (1.6, 1.6, 9.2, 5.7), (0, 20), (0, 70), (0, 5, 10, 15, 20), (0, 20, 40, 60), "day", "temperature in the middle, °C")
    BIG = ((0, 15), (2, 34), (4, 51), (6, 58), (8, 59), (10, 57), (12, 38), (14, 56), (16, 52), (18, 46), (20, 41))
    LOW = ((0, 15), (2, 19), (4, 21), (6, 21), (8, 20), (10, 19), (12, 17), (14, 18), (16, 17), (18, 16), (20, 16))
    for rows, ink in ((BIG, MADE), (LOW, REMOVED)):
        c.path([at(*p) for p in rows], color=ink, width=0.9, dash="dashed")
        for p in rows:
            ring(c, *at(*p), colour=ink)
    words(c, 9.7, 4.9, ["heap P,", "1.2 m high"], pos="right", gap=0, colour=MADE)
    words(c, 9.7, 2.9, ["heap Q,", "0.3 m high"], pos="right", gap=0, colour=REMOVED)
    says(c, 13.2, 0.35, "invented readings")
