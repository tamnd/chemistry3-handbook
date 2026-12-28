"""B3, Chapter 10, fig:swi-check-copies. Two repressors with K = 5 and 50 nmol/L in a cell of 1 fL."""

from _b3 import note, page
from _b3_01 import words
from _b3_10 import BRAKE, ONE, WORKER, halflog, span
from chb.figlib import FULL, figure


@figure("b3-10-check-copies", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The free share against the number of copies for two repressors. The curve of P falls through one half at 3 copies, and that of Q at 30 copies.")
def check_copies(c):
    page(c, FULL, 2.7)
    at = halflog(c, 1.3, 1.25, 11.6, 4.8, (-1, 3), (0, 1), [0, 0.25, 0.5, 0.75, 1], "copies in a cell", "free share")
    for k, ink, name, n in ((5, BRAKE, "P", 2), (50, WORKER, "Q", 20)):
        c.path([at(u, k / (k + u * ONE)) for u in span(0.1, 1000)], color=ink, width=2.0)
        p = at(n, k / (k + n * ONE))
        words(c, p[0] + 0.35, p[1] + 0.25, name, colour=ink)
    for m in (0.3, 3, 30, 300):
        c.segment(at(m, 0), (at(m, 0)[0], at(m, 0)[1] + 0.12), color="#4B5563", width=0.8)
        c.segment(at(m, 0), at(m, 1), color="#E2E5E9", width=0.6)
        words(c, at(m, 0)[0], at(m, 0)[1] - 0.12, str(m), "below", gap=1)
    note(c, 13.3, 6.45)
