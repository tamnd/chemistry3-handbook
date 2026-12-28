"""T6, Chapter 7, section 6. The rough table of the EPA as bars, for a tank with four hours of space time."""

from _t6 import TANK, block, page, plot, says, words
from _t6_07 import FULL, figure, same

H = 3.0
ROWS = (("no walls", 0.1, "24 min"), ("more inlets", 0.3, "1.2 h"), ("better", 0.5, "2 h"), ("good", 0.7, "2.8 h"), ("a tube", 1.0, "4 h"))
same(4 * 0.1 * 60, 24, 9)
same(4 * 0.7, 2.8, 9)


@figure("t6-07-baffle-factors", size=(FULL, H), kind="graph",
        alt="Five bars for the part of the space time that the first tenth of the water stays: 0.1 for a tank without inner walls, 0.3 with more than one inlet and no walls inside, 0.5 for a better one, 0.7 for a good one, 1.0 for a tube. For a space time of four hours that is 24 minutes, 1.2, 2, 2.8 and 4 hours.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.6, 12.9, 6.0), (0, 5), (0, 1.15), (), (0, 0.5, 1), "", r"$t_{10}/\tau$")
    for k, (name, f, time) in enumerate(ROWS):
        block(c, at, k + 0.15, k + 0.8, f, TANK, share=0.55)
        x = at(k + 0.475, 0)[0]
        words(c, x, 1.25, name)
        words(c, x, at(0, f)[1] + 0.27, time)
    says(c, 13.3, 0.35, "computed, for a space time of 4 h, factors of the EPA, 2020")
