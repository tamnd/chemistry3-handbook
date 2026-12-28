"""T6, Chapter 12, Section 12.4. Two vessels against the Hatta number."""

import math

from _t6 import LINE, TANK, mark, page, plot, says, words
from _t6_12 import COLUMN, FILMS, REACT, k_of, rate

from chb.figlib import FULL, figure

H = 3.0


@figure("t6-12-choice-by-ha", size=(FULL, H), kind="graph",
        alt="The rate in one cubic metre against the Hatta number, both on scales of factors of ten, for two model vessels. Below 0.34 the bubble column lies higher, above it the column with a film. The two lines cross there at a rate of 0.020 for each second.")
def way(c):
    page(c, FULL, H)
    ten = {-4: r"0.0001", -3: "0.001", -2: "0.01", -1: "0.1", 0: "1", 1: "10"}
    at = plot(c, (1.6, 1.35, 12.6, 6.2), (-2, 1.5), (-4.8, 0.3), (-2, -1, 0, 1), (-4, -3, -2, -1, 0), xlabel="Hatta number", ylabel="rate over concentration at the skin, 1/s", grid=True, tick=ten.get, ytick=ten.get)
    for (a, share), col, dash in ((COLUMN, TANK, "solid"), (FILMS, REACT, "dashed")):
        c.path([at(-2 + i * 3.4 / 170, math.log10(rate(k_of(10 ** (-2 + i * 3.4 / 170)), a, share))) for i in range(171)], color=col, width=2.6, dash=dash)
    u = math.log10(0.34)
    v = math.log10(rate(k_of(0.34), *COLUMN))
    mark(c, *at(u, v))
    c.segment(at(u, -4.8), at(u, v), color=LINE, width=1.0, dash="dotted")
    words(c, at(u, 0)[0] + 0.12, 1.65, "0.34", pos="right")
    words(c, *at(-1.35, -1.3), "bubble column, much liquid", colour=TANK)
    words(c, *at(0.38, -0.25), ["column with a film,", "much surface"], colour=REACT, pos="left")
    words(c, *at(-0.55, -3.7), ["slow reaction:", "liquid counts"], colour="mutedtext", pos="left")
    words(c, *at(-0.05, -3.7), ["fast reaction:", "surface counts"], colour="mutedtext", pos="right")
    says(c, 13.35, 0.2, "model, computed for the two vessels of the text")
