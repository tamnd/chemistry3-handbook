"""P6, Chapter 2, fig:bol-temperature-slider. A hundred molecules on two ladders at three temperatures."""

from _p6_02 import FULL, SMALL, exp, levels, page, rounded, shares, words

from chb.figlib import figure


@figure("p6-02-temperature-slider", size=(FULL, 2.9), kind="drawing",
        alt="Three pairs of ladders with a hundred molecules each, for kT of 0.5, 1 and 3 steps. In the cold "
            "nearly all molecules are on the lowest level. In the heat they spread over both ladders, and the "
            "lowest level is still the fullest.")
def f(c):
    page(c, FULL, 2.9)
    for i, kt in enumerate((0.5, 1.0, 3.0)):
        x = 0.55 + 4.45 * i
        for x0, energies in ((x, range(7)), (x + 2.15, (0, 1, 3))):
            p = shares(range(60), exp(-1 / kt)) if len(energies) == 7 else shares(energies, exp(-1 / kt))
            n = rounded([100 * v for v in p], 100)[:len(energies)]
            assert n == sorted(n, reverse=True)
            levels(c, x0, x0 + 1.75, 1.3, 0.68, energies, n, r=0.045, across=16)
        words(c, x + 1.95, 6.65, ("$kT$ = half a step", "$kT$ = one step", "$kT$ = three steps")[i])
        words(c, x + 0.87, 0.55, "equal steps", size=SMALL)
        words(c, x + 3.0, 0.55, "0, 1 and 3", size=SMALL)
