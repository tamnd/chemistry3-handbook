"""B3, Chapter 10, fig:swi-problem-curves. The free share against the sugar for four cells: whole (weight 60, two locks), no repressor, no pocket, and a pocket that holds the sugar 30 times less well."""

from _b3 import note, page
from _b3_01 import words
from _b3_10 import BRAKE, WORKER, halflog, open_share, span
from chb.figlib import FULL, figure


@figure("b3-10-problem-a-curve-with-no-end", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Four curves against the sugar in steps of ten. Curve 1 rises from 2 percent to 1. Curve 2 is level at 1, curve 3 level at 2 percent. Curve 4 begins like curve 1, but it rises only at the right side and is still rising at the edge.")
def no_end(c):
    page(c, FULL, 2.9)
    at = halflog(c, 1.3, 1.25, 11.2, 5.3, (-1, 3), (0, 1.05), [0, 0.25, 0.5, 0.75, 1], "sugar, in units of the constant of cell 1", "how far the gene is open")
    cells = ((lambda x: open_share(x, 2), BRAKE, 5.2, -0.28), (lambda x: 1.0, "#1D4ED8", 0.4, -0.3), (lambda x: 1 / 61 + 0.004, "#BE123C", 700, 0.3), (lambda x: open_share(x / 30, 2), WORKER, 170, -0.28))
    for k, (f, ink, u, up) in enumerate(cells):
        c.path([at(x, f(x)) for x in span(0.1, 1000)], color=ink, width=2.0)
        p = at(u, f(u))
        words(c, p[0] + (up if k in (0, 3) else 0), p[1] + (0.05 if k in (0, 3) else up), str(k + 1), colour=ink)
    note(c, 13.3, 6.95)
