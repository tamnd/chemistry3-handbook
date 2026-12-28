"""B3, Chapter 4, fig:rpl-check-two-tests. Four imaginary kinds of cells: 2, 200, 40 and 4000 errors in a billion letters. P is worth a factor of 100 and Q one of 20, with and without the other."""

import math

from _b3 import note, page
from _b3_01 import plot, words
from chb.figlib import FULL, figure

CELLS = (("P and Q", 2), ("without P", 200), ("without Q", 40), ("neither", 4000))


@figure("b3-04-check-two-tests", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Four bars on an axis with factors of ten: 2 errors with both tests, 200 without P, 40 without Q and 4000 without both.")
def two_tests(c):
    page(c, FULL, 2.3)
    at = plot(c, 1.9, 0.95, 10.6, 4.1, (0, 4), (0, 4), (), (0, 1, 2, 3, 4), "", "errors in a billion letters", ywords=["1", "10", "100", "1000", "10,000"])
    for k, (name, n) in enumerate(CELLS):
        a, b = at(k + 0.25, 0), at(k + 0.75, math.log10(n))
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill="#1E3A8A", color=None)
        words(c, (a[0] + b[0]) / 2, b[1] + 0.25, str(n))
        words(c, (a[0] + b[0]) / 2, a[1] - 0.35, name)
    note(c, 13.3, 5.5)
