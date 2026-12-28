"""B3, Chapter 10, fig:swi-free-against-copies. The free share K/(c + K) for K = 1 nmol/L and 1.66 nmol/L for each copy."""

from _b3 import page
from _b3_01 import words
from _b3_10 import BRAKE, ONE, dot, logplot, span
from chb.figlib import FULL, figure


@figure("b3-10-free-against-copies", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The free share of a place against the number of copies, both in steps of ten. One copy leaves 38 percent free, ten leave 5.7 percent and a hundred 0.60 percent. From about five copies on the curve is a straight line that falls.")
def free_copies(c):
    page(c, FULL, 2.9)
    at = logplot(c, 1.7, 1.2, 11.2, 5.4, (-1, 3), (-4, 0), "copies in a cell", "free share")
    f = lambda n: 1 / (1 + n * ONE)
    c.path([at(n, f(n)) for n in span(0.1, 1000)], color=BRAKE, width=2.0)
    for n, t in ((1, "38 percent"), (10, "5.7 percent"), (100, "0.60 percent")):
        p = at(n, f(n))
        dot(c, p, BRAKE, 0.11)
        words(c, p[0] + 0.2, p[1] + 0.25, t, "right")
