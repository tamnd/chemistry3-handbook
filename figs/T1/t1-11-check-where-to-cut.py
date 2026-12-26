"""T1, Chapter 11, Section 1, check question. Five boxes and two loops that share a box but no arrow."""

from _t1 import ROUND, arrow, page, words
from _t1_11 import block

from chb.figlib import FULL, figure

H = 1.95
LOOPS = [{"23", "32"}, {"34", "45", "53"}]
assert not LOOPS[0] & LOOPS[1]


@figure("t1-11-check-where-to-cut", size=(FULL, H), kind="drawing",
        alt="Five boxes 1 to 5 in a row, with an arrow from each one to the next. One arrow runs back over the top from box 3 to box 2. Another one runs back along the bottom from box 5 to box 3. Something comes in at box 1 and leaves at box 5.")
def way(c):
    page(c, FULL, H)
    y, xs = 2.45, (1.9, 4.3, 6.7, 9.1, 11.5)
    for k, x in enumerate(xs):
        block(c, x, y, str(k + 1), 1.1, 0.85)
        if k:
            arrow(c, [(xs[k - 1] + 0.55, y), (x - 0.55, y)])
    arrow(c, [(0.4, y), (1.35, y)])
    arrow(c, [(12.05, y), (13.1, y)])
    arrow(c, [(6.7, y + 0.425), (6.7, y + 1.35), (4.3, y + 1.35), (4.3, y + 0.425)], "round")
    arrow(c, [(11.5, y - 0.425), (11.5, y - 1.35), (6.7, y - 1.35), (6.7, y - 0.425)], "round")
    words(c, 5.5, y + 1.75, "back to 2", colour=ROUND)
    words(c, 9.1, y - 1.75, "back to 3", colour=ROUND)
