"""M2, Chapter 7, fig:rtb-become. The levels of open chains with 2 to 40 atoms. The moving picture is interactive/levels-become-a-band."""

from _m2_bands import FULL, chain, figure, ladder, limits, page, say


@figure("m2-07-levels-become-a-band", size=(FULL, 3.0), kind="energy-profile",
        alt="Seven columns of levels for chains with 2, 3, 4, 6, 10, 20 and 40 atoms. All levels stay between two dashed lines at alpha plus 2 beta and alpha minus 2 "
            "beta. With 40 atoms the levels lie so close together, above all at the bottom and at the top, that they run into two dark edges.")
def become(c):
    page(c, FULL, 3.0)
    y0, s = 4.15, 1.45
    limits(c, 1.95, 13.2, y0, s)
    for n, x in zip((2, 3, 4, 6, 10, 20, 40), (2.8, 4.4, 6.0, 7.6, 9.2, 10.8, 12.4), strict=True):
        ladder(c, x, y0, s, chain(n), electrons=n, w=1.0, width=2.0 if n < 12 else 1.3 if n < 30 else 0.9, thin=True)
        say(c, x, 0.75, str(n))
    say(c, 7.6, 0.3, "atoms in the chain")
