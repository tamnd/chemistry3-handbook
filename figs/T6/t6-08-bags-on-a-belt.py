"""T6, Chapter 8, Section 1. Five bags that came in together, with their times and what is left in each."""

import math

from _t6 import A, GREY, page, says, tint, words
from _t6_07 import clock
from _t6_08 import BAG, FULL, figure

H = 2.6
TIMES = (0.4, 0.9, 1.5, 2.4, 3.9)                         # in units of 1/k
LEFT = [math.exp(-t) for t in TIMES]
assert [round(100 * v) for v in LEFT] == [67, 41, 22, 9, 2]
assert round(sum(LEFT) / 5, 2) == 0.28


def bag(c, x, y, left, r=0.52):
    c.circle((x, y), r, color=BAG, width=1.8, fill=tint(A, 0.96 - 0.62 * left))


@figure("t6-08-bags-on-a-belt", size=(FULL, H), kind="particles",
        alt="Five bags that came into a vessel together, all dark violet with A. Each comes out after its own time, and the longer it was inside the paler it is: 67, 41, 22, 9 and 2 of 100 parts of A are left. All five are emptied into one bucket, with a mean of 28.")
def way(c):
    page(c, FULL, H)
    c.rounded_rect(2.0, 1.5, 9.9, 6.2, 0.15, color=GREY, width=1.6, fill=tint(GREY, 0.95))
    words(c, 5.95, 5.85, "inside the vessel")
    words(c, 0.95, 5.85, "in together")
    for k, (t, left) in enumerate(zip(TIMES, LEFT, strict=True)):
        y = 5.0 - 0.75 * k
        x = 2.75 + 1.52 * t
        bag(c, 0.95, y, 1.0, r=0.3)
        c.segment((1.3, y), (x - 0.35, y), color=GREY, width=1.0)
        bag(c, x, y, left, r=0.3)
        clock(c, 10.65, y, 0.29, t / 4.0)
        words(c, 11.15, y, f"{100 * left:.0f}", pos="right")
    words(c, 11.2, 5.85, "time and A left")
    c.path([(12.2, 5.2), (12.4, 5.2), (12.4, 1.85), (12.2, 1.85)], color=GREY, width=1.2)
    words(c, 12.95, 3.55, ["mean", "28"])
    words(c, 5.95, 1.0, "The longer a bag stays, the paler it is.")
    says(c, 13.3, 0.3, "computed for first order, five invented times, in parts of 100")
