"""M1, Chapter 6, fig:gel-check-which-average-runs. Two averages for units with four arms."""

import math

from _m1_06 import ONE, TWO, graph, mass_mean, number_mean, page, words

from chb.figlib import FULL, figure


@figure("m1-06-check-which-average-runs", size=(FULL, 2.6), kind="graph",
        alt="Mean number of units in factors of ten from 1 to 1000 against the conversion from 0 to 0.4. Curve A climbs without a top at 0.33. Curve B is 3 there and goes on slowly.")
def check_which_average_runs(c):
    page(c, FULL, 2.6)
    f = graph(c, (0, 0.4), (0, 3), (1.4, 1.2, 12.9, 5.85), [0, 0.1, 0.2, 0.3, 0.4], range(4), "conversion of the arms", "units in a molecule, as a mean", yl=["1", "10", "100", "1000"])
    c.path([f(k / 1000, math.log10(mass_mean(k / 1000, 4))) for k in range(333)], color=TWO, width=2.2)
    c.path([f(k / 1000, math.log10(number_mean(k / 1000, 4))) for k in range(334)], color=ONE, width=2.2, dash="dashed")
    words(c, *f(0.3, 1.45), "A", TWO)
    words(c, *f(0.3, 0.2), "B", ONE)
