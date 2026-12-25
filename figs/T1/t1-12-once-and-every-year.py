"""T1, Chapter 12, Section 2. The same plant as one sum and as ten yearly sums at 10 percent, on one scale."""

from _t1 import arrow, page
from _t1_12 import GREY, PLANT, rect, share, tint, words

from chb.figlib import FULL, figure

H = 2.75
YEARLY = 100 * share(0.10, 10)
assert round(YEARLY, 1) == 16.3


@figure("t1-12-once-and-every-year", size=(FULL, H), kind="graph",
        alt="Two pictures with one scale. On the left stands one tall bar, 100 million, on the day on which the plant is built. On the right stand ten low bars of 16.3 million, one at the end of each year from 1 to 10.")
def way(c):
    page(c, FULL, H)
    y, per = 1.15, 21.0
    rect(c, 1.15, y, 2.05, y + 100 / per, colour=PLANT, fill=tint(PLANT, 0.62))
    c.segment((0.4, y), (2.8, y), width=1.0)
    words(c, 1.6, y + 100 / per + 0.3, "100")
    words(c, 1.6, y - 0.35, "today")
    words(c, 1.6, 0.35, "paid once", colour="mutedtext")
    arrow(c, [(2.75, 3.4), (4.0, 3.4)], "mass", colour=GREY)
    words(c, 3.35, 3.85, "or", colour="mutedtext")
    c.segment((4.4, y), (13.2, y), width=1.0)
    for k in range(1, 11):
        x = 4.0 + 0.87 * k
        rect(c, x - 0.3, y, x + 0.3, y + YEARLY / per, colour=PLANT, fill=tint(PLANT, 0.62))
        words(c, x, y + YEARLY / per + 0.27, f"{YEARLY:.1f}")
        words(c, x, y - 0.35, str(k))
    words(c, 8.8, 0.35, "paid at the end of each year", colour="mutedtext")
    words(c, 13.2, 6.5, "millions of dollars", pos="left", colour="mutedtext")
