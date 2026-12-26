"""T1, Chapter 5, Section 1. One arrow that leaves a box and comes back."""

from _t1 import ROUND, arrow, page, words
from _t1_05 import block, joint

from chb.figlib import FULL, figure

H = 1.75


@figure("t1-05-look-here-first", size=(FULL, H), kind="drawing",
        alt="One box. A stream comes in from the left and one leaves on the right. From the stream on the right one arrow turns up, runs back over the box and comes down to the stream on the left.")
def way(c):
    page(c, FULL, H)
    arrow(c, [(1.2, 1.2), (3.83, 1.2)])
    arrow(c, [(4.17, 1.2), (5.7, 1.2)])
    block(c, 6.7, 1.2, "", 2.0, 1.4)
    arrow(c, [(7.7, 1.2), (9.23, 1.2)])
    arrow(c, [(9.57, 1.2), (12.2, 1.2)])
    arrow(c, [(9.4, 1.37), (9.4, 3.3), (4.0, 3.3), (4.0, 1.37)], "round", width=2.4)
    joint(c, 4.0, 1.2)
    joint(c, 9.4, 1.2)
    words(c, 6.7, 3.75, "back to the beginning", colour=ROUND)
