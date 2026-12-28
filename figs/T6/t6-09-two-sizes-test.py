"""T6, Chapter 9, section 6. Two tests: halve the bead and measure the rate for each gram again."""

# names
from _t6 import REAL, TUBE, block, page, plot, says, words
from _t6_09 import work

from chb.figlib import FULL, figure
# end

H = 2.7


@figure("t6-09-two-sizes-test", size=(FULL, H), kind="graph",
        alt="Two pairs of bars, the rate for each gram, with the larger bead set to 1. First pair: 0.1 millimetres 1, 0.05 millimetres 1.11, the reaction is in charge. Second pair: 4 millimetres 1, 2 millimetres 1.97, the pores are in charge.")
def way(c):
    page(c, FULL, H)
    for x0, a, b, t, colour in ((1.2, 0.1, 0.05, "the reaction is in charge", REAL), (7.9, 4, 2, "the pores are in charge", TUBE)):
        at = plot(c, (x0, 2.1, x0 + 4.9, 5.6), (0, 1), (0, 2), (), (0, 1, 2), "", "rate for each gram", grid=True)
        for u, d, v in ((0.12, a, 1), (0.56, b, work(b) / work(a))):
            block(c, at, u, u + 0.32, v, colour)
            words(c, at(u + 0.16, 0)[0], 1.75, f"{d} mm")
            words(c, at(u + 0.16, v)[0], at(0, v)[1] + 0.27, "1" if v == 1 else f"{v:.2f}")
        words(c, x0 + 2.45, 1.15, t)
    says(c, 13.35, 0.4, "computed, for our bead")
