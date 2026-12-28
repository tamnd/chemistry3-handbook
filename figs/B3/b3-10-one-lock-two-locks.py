"""B3, Chapter 10, fig:swi-one-lock-two-locks. The free share 1/(1 + 60/(1 + x)^m) for one lock and for two. The moving figure is interactive/one-lock-two-locks."""

from _b3 import page
from _b3_01 import words
from _b3_10 import BRAKE, WORKER, dot, halflog, open_share, span
from chb.figlib import FULL, figure


@figure("b3-10-one-lock-two-locks", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The free share of a gene against the sugar in steps of ten. Both curves begin at 1.6 percent and end at 1. The curve with two locks rises between 1.6 and 22 times the constant, the one with one lock between 5.7 and 540 times.")
def locks(c):
    page(c, FULL, 2.9)
    at = halflog(c, 1.4, 1.25, 11.4, 5.3, (-1, 3), (0, 1), [0, 0.1, 0.5, 0.9, 1], "sugar, in units of its constant", "free share of the gene")
    for m, ink, u, t in ((1, WORKER, 90, "one lock"), (2, BRAKE, 5.6, "two locks")):
        c.path([at(x, open_share(x, m)) for x in span(0.1, 1000)], color=ink, width=2.0)
        for f in (0.1, 0.9):
            x = (60 * f / (1 - f)) ** (1 / m) - 1
            dot(c, at(x, f), ink, 0.09)
        p = at(u, open_share(u, m))
        words(c, p[0] + (0.25 if m == 1 else -0.2), p[1] + (-0.15 if m == 1 else 0.2), t, "right" if m == 1 else "left", ink)
