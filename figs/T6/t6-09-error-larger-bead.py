"""T6, Chapter 9, wrong ideas. A larger bead has more catalyst, but it does not do more for each gram."""

# names
from _t6 import TUBE, curve, mark, page, plot, says, words
from _t6_09 import CLAY, same, work

from chb.figlib import FULL, figure
# end

H = 2.9


@figure("t6-09-error-larger-bead", size=(FULL, H), kind="graph",
        alt="One bead of 1 millimetre is set to 1. Against the width from 1 to 4 millimetres the mass, dashed, rises to 64. The work of one bead rises only to 17. Beside it: 64 grams give 64 times the work only if the width stays the same.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.65, 9.2, 6.0), (0, 4), (0, 64), (0, 1, 2, 3, 4), (0, 16, 32, 48, 64), "width of the bead in mm", "one bead of 1 mm is set to 1", grid=True)
    f = lambda d: d ** 3 * work(d) / work(1) if d > 0 else 0
    same(f(4), 16.8, 1)
    same(f(2), 4.1, 1)
    curve(c, at, lambda d: d ** 3, 0, 4, colour=CLAY, width=2.0, dash="dashed")
    curve(c, at, f, 0, 4, colour=TUBE, width=2.6)
    for d in (1, 2, 4):
        mark(c, *at(d, f(d)), colour=TUBE)
        mark(c, *at(d, d ** 3), colour=CLAY)
    words(c, 9.5, at(4, 64)[1], "mass: 64", pos="right", colour=CLAY, gap=0)
    words(c, 9.5, at(4, 16.8)[1], "work: 17", pos="right", colour=TUBE, gap=0)
    words(c, 11.3, 4.3, ["More catalyst,", "but each gram", "does less."])
    says(c, 13.35, 0.4, "computed, for our bead")
