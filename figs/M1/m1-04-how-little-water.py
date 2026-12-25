"""M1, Chapter 4, fig:stg-how-little-water. The water that may be left against the mean length, for three constants."""

import math

from _m1_04 import dot, graph, page, words

from chb.figlib import FULL, figure


def water(x, k):
    """Molecules of water for each unit at the mean length x."""
    return k / (x * (x - 1))


@figure("m1-04-how-little-water", size=(FULL, 3.3), kind="graph",
        alt="The water that is left for each unit, from 1 down to one millionth, against the mean length from 1 to 1000 units, both in factors of ten. Three straight lines fall by two factors of ten for one "
            "factor of ten in length, for the constants 4, 40 and 400. Each line begins on the left with a dot at 3, 7.3 and 21 units, the closed vessel.")
def dry(c):
    page(c, FULL, 3.3)
    f = graph(c, (0, 3), (-6, 0), (1.75, 1.25, 11.4, 7.5), range(4), range(-6, 1), "mean length, units", "water that is left, molecules for each unit",
              xl=["1", "10", "100", "1000"], yl=[f"$10^{{{k}}}$" if k else "1" for k in range(-6, 1)])
    for k, colour, dash in ((400, "series2", "dashed"), (40, "series3", "solid"), (4, "series1", "solid")):
        x0 = 1 + math.sqrt(k)
        p = math.sqrt(k) / x0
        assert abs(water(x0, k) - p) < 1e-12                       # in the closed vessel each link has left one water
        f.curve(lambda u, k=k: math.log10(water(10 ** u, k)), math.log10(x0), 3, color=colour, dash=dash, width=1.8)
        dot(c, f(math.log10(x0), math.log10(p)), colour=colour, r=0.11)
        words(c, *f(3, math.log10(water(1000, k))), f"$K = {k}$", pos="right", gap=6, colour=colour)
