"""M1, Chapter 6, fig:gel-averages-near-the-point. The two averages before the gel point."""

import math

from _m1_06 import ONE, TWO, WRONG, dot, graph, mass_mean, number_mean, page, words

from chb.figlib import FULL, figure


@figure("m1-06-averages-near-the-point", size=(FULL, 2.9), kind="graph",
        alt="Mean number of units in factors of ten from 1 to 1000 against the conversion from 0 to 0.55. The mass average climbs without a top at 0.5. The number average is 4 there.")
def averages_near_the_point(c):
    page(c, FULL, 2.9)
    f = graph(c, (0, 0.55), (0, 3), (1.4, 1.25, 12.9, 6.6), [0, 0.1, 0.2, 0.3, 0.4, 0.5], range(4), "conversion of the arms", "units in a molecule, as a mean", yl=["1", "10", "100", "1000"])
    c.path([f(k / 1000, math.log10(mass_mean(k / 1000))) for k in range(499)], color=TWO, width=2.2)
    c.path([f(k / 1000, math.log10(number_mean(k / 1000))) for k in range(501)], color=ONE, width=2.2, dash="dashed")
    c.segment(f(0.5, 0), f(0.5, 3), color=WRONG, width=1.4, dash="dotted")
    dot(c, f(0.5, math.log10(number_mean(0.5))), "circle", ONE, 0.1)
    assert abs(number_mean(0.5) - 4) < 1e-9 and round(mass_mean(0.45), 1) == 14.5
    words(c, *f(0.44, 1.55), "mass average", TWO, "left")
    words(c, *f(0.36, 0.22), "number average", ONE, "right")
    words(c, f(0.505, 0)[0], f(0, 0.5)[1], "4", ONE, "right")
    words(c, *f(0.47, 2.6), "gel point", WRONG, "left")
