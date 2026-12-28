"""Q2, Chapter 6, fig:ens-constant. The constant of the shift from our sums and one measured heat, and from the tables, against 1000/T."""

from _q2_06 import FULL, GREY, HYBRID, SMALL, figure, filled, graph, log10, page, words
from _q2_06_gases import book, constant, gibbs

H = 3.3
BOOK = book()
assert max(abs(gibbs(t) - v) for t, v in BOOK.items()) < 0.025
assert (f"{constant(gibbs(298.15), 298.15):.3g}", f"{constant(BOOK[298.15], 298.15):.3g}") == ("1.03e+05", "1.04e+05")


@figure("q2-06-constant-against-temperature", size=(FULL, H), kind="graph",
        alt="The constant of the shift on a scale of equal factors against 1000 K over T. It falls from 10 to the 5 at 298 K through 138 at 500 K and 4.2 at 800 K to 1.4 at 1000 K and 0.39 at 1500 K. "
            "A line from our sums runs through the points of the tables.")
def f(c):
    page(c, H)
    g = graph(c, (1.5, 1.35, 12.9, 7.2), (0.6, 3.5), (-1, 6), [1, 1.5, 2, 2.5, 3], [0, 2, 4, 6], r"1000 K$/T$",
              r"$K_p$ of CO + H$_2$O $\rightleftharpoons$ CO$_2$ + H$_2$", yticklabels=["1", "$10^2$", "$10^4$", "$10^6$"])
    c.segment(g(0.6, 0), g(3.5, 0), color=GREY, width=0.9)
    c.path([g(1000 / t, log10(constant(gibbs(t), t))) for t in range(290, 1621, 10)], color=HYBRID, width=1.4)
    for t in (298.15, 400, 500, 600, 800, 1000, 1500):
        p = g(1000 / t, log10(constant(BOOK[t], t)))
        filled(c, p)
        words(c, p[0] + 0.12, p[1] - 0.33, f"{t:.0f} K", pos="right", size=SMALL, color=GREY)
    c.segment(g(0.72, 5.5), g(0.84, 5.5), color=HYBRID, width=1.4)
    words(c, *g(0.9, 5.5), "line: our sums and one measured heat", pos="right", color=HYBRID)
    filled(c, g(0.78, 4.8))
    words(c, *g(0.9, 4.8), "points: the tables of 1998", pos="right")
