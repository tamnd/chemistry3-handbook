"""T1, Chapter 4, Section 8. fig:rxb-error-conversion-is-yield. The strip of what reacted, and the part that is the yield."""

from _t1 import GREY, page, words
from _t1_04 import GREEN, block, cross, split_square

from chb.figlib import FULL, figure

H = 2.8
X, S = 0.90, 0.50
assert round(X * S, 2) == 0.45


@figure("t1-04-error-conversion-is-yield", size=(FULL, H), kind="graph",
        alt="Two squares of the same size, each cut at the conversion 0.90. Left, the whole strip is green with the words yield 0.90, crossed out by two grey strokes. Right, only the lower half of the strip is green, with the yield 0.45, and the upper half is lost.")
def way(c):
    page(c, FULL, H)
    side, y0 = 5.0, 1.3
    for x0, s in ((0.7, 1.0), (7.0, S)):
        if s == 1.0:
            block(c, x0 + X * side, y0, x0 + side, y0 + side, GREY, 0.88)
            block(c, x0, y0, x0 + X * side, y0 + side, GREEN, 0.75)
            words(c, x0 + X * side / 2, y0 + 3.9, "yield: 0.90?")
            cross(c, x0 + 0.5, y0 + 0.5, x0 + X * side - 0.5, y0 + 3.4)
        else:
            split_square(c, x0, y0, side, X, S, names=False)
            words(c, x0 + X * side / 2, y0 + 0.25 * side, "yield: 0.45")
            words(c, x0 + X * side / 2, y0 + 0.75 * side, "lost: 0.45", colour="ink")
        c.path([(x0, y0), (x0 + side, y0), (x0 + side, y0 + side), (x0, y0 + side)], closed=True, width=1.4)
        c.brace((x0 + X * side, y0 - 0.12), (x0, y0 - 0.12))
        words(c, x0 + X * side / 2, y0 - 0.75, "$X=0.90$")


