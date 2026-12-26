"""P6, Chapter 12, fig:ups-ten-hundred. How likely each energy is for 10, 100 and 1000 atoms."""

from _p6_12 import ENERGY, FULL, MANY, WAY, exp, graph, log, page, sqrt, words

from chb.figlib import figure

from math import lgamma

@figure("p6-12-energy-of-10-100-1000", size=(FULL, 2.7), kind="graph",
        alt="Three curves over the energy divided by its mean, from 0 to 2.2. For 10 atoms it is low, wide and lopsided, for 100 "
        "atoms higher, for 1000 atoms a thin peak at 1.")
def f(c):
    page(c, FULL, 2.7)
    def chance_of(n):
        """The gamma law of the energy of n atoms, as a chance per part of the mean energy."""
        a = 1.5 * n
        return lambda x: exp((a - 1) * log(x) - a * x + a * log(a) - lgamma(a)) if x > 0 else 0.0

    g = graph(c, (1.3, 1.35, 13.0, 5.9), (0, 2.2), (0, 17), (0, 0.5, 1, 1.5, 2), [], "energy divided by its mean", "chance per part")
    for n, color, dash, at in ((10, WAY, "dashed", (1.55, 1.3)), (100, MANY, None, (1.13, 4.3)), (1000, ENERGY, None, (1.05, 14.5))):
        f = chance_of(n)
        pts = [(0.002 * i, f(0.002 * i)) for i in range(1, 1100)]
        assert abs(sum(y for _, y in pts) * 0.002 - 1) < 0.03
        c.path([g(*p) for p in pts], color=color, width=1.8, **({"dash": dash} if dash else {}))
        words(c, *g(*at), f"{n} atoms, wobble {100 * sqrt(2 / (3 * n)):.{0 if n == 10 else 1}f} \\%", pos="right", color=color)
