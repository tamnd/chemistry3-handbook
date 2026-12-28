"""T6, Chapter 13, section 4. Output against flow."""

from _t6 import TANK, WRONG, mark, page, plot, says, under, words
from _t6_13 import FEED, KS, LIVE, MUMAX, cells_at

from chb.figlib import FULL, figure

H = 2.6


@figure("t6-13-most-stands-at-the-edge", size=(FULL, H), kind="graph",
        alt="Cells made in an hour and a litre of tank against the dilution rate. The output climbs in a straight line, reaches its top of 2.05 grams at 0.450 per hour and falls to zero at 0.495. A point at 0.40 has 94 percent of the top.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.35, 10.4, 5.4), (0, 0.6), (0, 2.5), (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6), (0, 0.5, 1.0, 1.5, 2.0, 2.5), "dilution rate, 1/h", "made, g/(L h)", grid=True)
    last = MUMAX * FEED / (KS + FEED)
    under(c, at, lambda d: d * cells_at(d), 0, last, LIVE, share=0.9)
    c.path([at(d, d * cells_at(d)) for d in [0.44 * i / 40 for i in range(41)] + [0.44 + (last - 0.44) * i / 60 for i in range(1, 60)]] + [at(last, 0), at(0.6, 0)], color=LIVE, width=2.6)
    mark(c, *at(0.45, 0.45 * cells_at(0.45)), WRONG, r=0.11)
    mark(c, *at(0.40, 0.40 * cells_at(0.40)), TANK, r=0.11)
    words(c, at(0.505, 0)[0], at(0, 2.05)[1], "the top, beside the cliff", pos="right", colour=WRONG)
    words(c, at(0.385, 0)[0], at(0, 1.97)[1], r"a safer place: 94 \% of it", pos="left", colour=TANK)
    says(c, 13.35, 0.2, "model with invented cells")
