"""P3, Chapter 11, fig:osm-check-pieces. Four beakers A to D with units that stay whole or fall into ions."""

from _p3_11 import beaker, ion, page, places, sugar, words

from chb.figlib import FULL, figure


@figure("p3-11-check-pieces", size=(FULL, 2.2), aspect="auto", kind="particles",
        alt="Four beakers. A has 6 whole molecules. B has 3 positive and 3 negative ions. C has 4 positive ions with two charges and 8 negative ions. D has 4 positive and 4 negative ions with two charges each.")
def four(c):
    page(c, FULL, 2.2)
    for k, (name, n) in enumerate((("A", 6), ("B", 6), ("C", 12), ("D", 8))):
        x = 1.75 + 3.32 * k
        y = beaker(c, x, 0.8, 2.75, 4.0, 0.85)
        for i, (u, v) in enumerate(places(n, (x - 0.98, 1.2, x + 0.98, y - 0.42), 0.68, seed=31 + k)):
            if name == "A":
                sugar(c, u, v, 0.18, 35 * i)
            elif name == "B":
                ion(c, u, v, 0.23, i < 3)
            elif name == "C":
                ion(c, u, v, 0.24, i < 4, 2 if i < 4 else 1)
            else:
                ion(c, u, v, 0.25, i < 4, 2)
        words(c, x, 0.35, name, size="normalsize")
