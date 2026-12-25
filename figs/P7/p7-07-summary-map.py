"""P7, Chapter 7, fig:btv-summary-map. From a hill to three regions of one equation."""

from _p7 import OXIDIZED, REDUCED, page
from _p7_ideas import box, link

from chb.figlib import FULL, figure


@figure("p7-07-summary-map", size=(FULL, 3.4), kind="story",
        alt="A map with arrows. The hill at rest gives the exchange current density j zero. A voltage and the place of the top, alpha, give the tilted hill. "
            "Both lead to the equation of Butler and Volmer. From the equation three arrows go down: far to the minus side one exponential of the "
            "reduction, close to rest a straight line, far to the plus side one exponential of the oxidation. j zero and alpha have thick frames.")
def summary(c):
    page(c, FULL, 3.4)
    rest = box(c, 2.4, 8.0, 3.8, 0.75, "the hill at rest")
    volts = box(c, 11.1, 8.0, 3.8, 0.75, r"a voltage $\eta$")
    jo = box(c, 2.4, 5.95, 3.8, 1.1, ["traffic at rest", r"$j_0$"], strong=True)
    tilt = box(c, 11.1, 5.95, 3.8, 1.1, ["the tilted hill", r"left side by $F\eta$"])
    alpha = box(c, 6.75, 7.0, 2.9, 1.1, ["place of the top", r"$\alpha$"], strong=True)
    law = box(c, 6.75, 3.8, 8.6, 0.95, r"$j = j_0\,[\mathrm{e}^{(1-\alpha)F\eta/RT} - \mathrm{e}^{-\alpha F\eta/RT}]$")
    left = box(c, 2.4, 1.1, 3.9, 1.5, ["far to the minus side:", "one exponential,", "the reduction"], REDUCED)
    middle = box(c, 6.75, 1.1, 3.9, 1.5, ["close to rest:", "a straight line,", r"$\alpha$ drops out"])
    right = box(c, 11.1, 1.1, 3.9, 1.5, ["far to the plus side:", "one exponential,", "the oxidation"], OXIDIZED)
    link(c, rest, jo)
    link(c, volts, tilt)
    link(c, alpha, tilt)
    link(c, jo, law)
    link(c, tilt, law)
    for b in (left, middle, right):
        link(c, law, b)
