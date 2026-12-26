"""T1, Chapter 5, Section 1, check question. A loop that runs the other way round, with letters in place of names."""

from _t1 import arrow, page, words
from _t1_05 import block, joint

from chb.figlib import FULL, figure

H = 2.3


@figure("t1-05-check-name-the-points", size=(FULL, H), kind="drawing",
        alt="A loop without names. It runs from the right to the left. A stream comes in from the right and meets another stream at point B. From there it goes into box D, and then into box A. From box A one stream leaves at the bottom, and the other one goes to point C. There a little stream leaves to the left, and the rest turns up and goes back over the top to point B.")
def way(c):
    page(c, FULL, H)
    y = 2.15
    arrow(c, [(13.1, y), (10.77, y)], width=1.4)
    arrow(c, [(10.43, y), (8.95, y)], width=1.4)
    arrow(c, [(7.25, y), (5.85, y)], width=1.4)
    arrow(c, [(4.15, y), (2.67, y)], width=1.4)
    arrow(c, [(2.33, y), (0.4, y)], "gone", width=1.4)
    arrow(c, [(5.0, y - 0.55), (5.0, 0.35)], width=1.4)
    arrow(c, [(2.5, y + 0.17), (2.5, 4.6), (10.6, 4.6), (10.6, y + 0.17)], "round", width=1.4)
    block(c, 8.1, y, "")
    block(c, 5.0, y, "")
    joint(c, 10.6, y)
    joint(c, 2.5, y)
    for x, v, t in ((5.0, y, "A"), (10.6, y - 0.5, "B"), (2.5, y - 0.5, "C"), (8.1, y, "D")):
        words(c, x, v, t, size="large")
