"""T6, Chapter 13, section 4. Flat, and then a cliff."""

from _t6 import WRONG, mark, page, plot, rect, says, tint, words
from _t6_13 import FEED, FOOD, KS, LIVE, MUMAX, cells_at, food_at

from chb.figlib import BACK, FULL, figure

H = 2.7


@figure("t6-13-cells-against-flow", size=(FULL, H), kind="graph",
        alt="Cells and leftover food in the steady tank against the dilution rate. The cells stay near 5 grams per litre up to 0.45 per hour and then fall to zero at 0.495. The food is close to zero for a long way and then shoots up to 10 grams per litre. Beyond 0.495 the tank has no cells.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.35, 10.4, 5.6), (0, 0.6), (0, 10), (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6), (0, 2, 4, 6, 8, 10), "dilution rate, 1/h", "g/L", grid=True)
    last = MUMAX * FEED / (KS + FEED)
    rect(c, *at(last, 0), *at(0.6, 10), colour=None, width=0, fill=tint(WRONG, 0.92), layer=BACK)
    c.path([at(d, cells_at(d)) for d in [0.46 * i / 60 for i in range(61)] + [0.46 + (last - 0.46) * i / 60 for i in range(1, 60)]] + [at(last, 0), at(0.6, 0)], color=LIVE, width=2.6)
    c.path([at(d, food_at(d)) for d in [0.46 * i / 60 for i in range(61)] + [0.46 + (last - 0.46) * i / 60 for i in range(1, 60)]] + [at(last, 10), at(0.6, 10)], color=FOOD, width=2.2, dash="dashed")
    words(c, *at(0.2, 5.55), "cells", colour=LIVE)
    words(c, *at(0.2, 0.75), "leftover food", colour=FOOD)
    words(c, *at(0.548, 5), ["washed", "out"], colour=WRONG)
    for d in (0.30, 0.45):
        mark(c, *at(d, cells_at(d)), LIVE)
        mark(c, *at(d, food_at(d)), FOOD)
        words(c, at(d, 0)[0] - 0.1, at(0, cells_at(d))[1] - 0.35, f"{cells_at(d) + 1e-9:.2f}", pos="left", gap=0)
    words(c, 10.65, 4.2, ["the last flow:", "0.495 1/h"], pos="right")
    says(c, 13.35, 0.2, "model with invented cells")
