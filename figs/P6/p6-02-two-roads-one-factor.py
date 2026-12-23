"""P6, Chapter 2, fig:bol-two-roads. The two derivations of the chapter side by side."""

from _p6_02 import FACTOR, FULL, MANY, STORE, arrow, page, rect, words

from chb.figlib import figure


@figure("p6-02-two-roads-one-factor", size=(FULL, 2.6), kind="map",
        alt="Two roads that lead to one box. On the left road stand one molecule, a large store, and the store "
            "pays. On the right road stand a closed crowd, one exchange, and at the top it brings nothing. Both "
            "arrive at the Boltzmann factor.")
def f(c):
    page(c, FULL, 2.6)
    for x, color, rows in ((0.4, STORE, ("one molecule, large store", "each unit takes one share")),
                           (7.3, MANY, ("a large crowd, no store", "at the top, no exchange pays"))):
        for j, s in enumerate(rows):
            y = 5.0 - 1.75 * j
            rect(c, x, y, x + 5.75, y + 0.95, color=color, fill=color, k=0.88)
            words(c, x + 2.87, y + 0.47, s)
        arrow(c, (x + 2.87, 4.9), (x + 2.87, 4.3))
    rect(c, 4.2, 0.4, 9.25, 1.6, color=FACTOR, fill=FACTOR, k=0.85, width=1.2)
    words(c, 6.72, 1.0, "$n_j/n_i = \\mathrm{e}^{-(\\varepsilon_j-\\varepsilon_i)/(kT)}$", color=FACTOR)
    arrow(c, (3.27, 3.15), (4.8, 1.75))
    arrow(c, (10.17, 3.15), (8.65, 1.75))
