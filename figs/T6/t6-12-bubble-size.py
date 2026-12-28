"""T6, Chapter 12, section 1. Surface against size."""

# names
from _t6 import LINE, TANK, curve, mark, page, plot, says, words
from _t6_12 import bubble, crowd, liquid

from chb.figlib import FULL, figure
# end

H = 3.0


@figure("t6-12-bubble-size", size=(FULL, H), kind="graph",
        alt="Graph of the surface in one cubic metre against the diameter of the bubbles from 0.6 to 8 millimetres, for one tenth of gas. The curve falls from 1000 square metres, first steeply and then slowly. Squares mark 600 at 1 millimetre, 200 at 3 and 100 at 6. Two small squares of the mixture show many small and few large bubbles.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.3, 13.0, 6.5), (0, 8), (0, 1000), range(0, 9), (0, 200, 400, 600, 800, 1000), "diameter of the bubbles, mm", "surface in one cubic metre, square metres", grid=True)
    curve(c, at, lambda d: 600 / d, 0.6, 8, colour=TANK, width=2.2)
    for d, s in ((1, "600"), (3, "200"), (6, "100")):
        x, y = at(d, 600 / d)
        mark(c, x, y)
        words(c, x + 0.15, y + 0.28, s, pos="right", gap=0)
    for x0, sizes, seed in ((4.6, [0.09] * 38, 3), (9.6, [0.36] * 2 + [0.3], 7)):
        liquid(c, x0, 3.6, x0 + 2.2, 5.8)
        for x, y, r in crowd(sizes, x0, 3.6, x0 + 2.2, 5.8, seed=seed):
            bubble(c, x, y, r, width=0.8, shine=False)
    c.segment((4.55, 4.4), (3.35, 4.35), color=LINE, width=0.7)
    c.segment((10.4, 3.55), (10.2, 2.05), color=LINE, width=0.7)
    says(c, 13.35, 0.2, "computed, one tenth of gas")
