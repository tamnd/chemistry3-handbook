"""B3, Chapter 9, fig:rbs-errors-against-price. Share of errors against the GTP paid for one right amino acid, with one, two and three tests. A nearly right partner falls off 100 times as fast."""

import math

from _b3 import EDGE, note, page
from _b3_01 import plot, words
from chb.figlib import FULL, figure

D = 100.0


def bill(tests, x):
    """x: how often a right one goes on for each time it falls off. Share of errors, and payments for one right partner at the end. The first test is without hurry."""
    p, q = x / (1 + x), x / (x + D)
    right, wrong, paid = 1.0, 1 / D, 0.0
    for _ in range(tests - 1):
        paid += right + wrong
        right, wrong = right * p, wrong * q
    return wrong / right, paid / right


@figure("b3-09-errors-against-price", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="The share of errors on a scale of powers of ten against the number of GTP for one right amino acid. One test stays at one in a hundred. With two tests the curve falls from one in a hundred at one GTP to nearly one in ten thousand. With three tests it falls to nearly one in a million, for more GTP.")
def price(c):
    page(c, FULL, 3.1)
    at = plot(c, 1.6, 1.4, 9.0, 5.3, (0, 8), (-6.3, -1.5), range(9), (-6, -5, -4, -3, -2), "GTP for one right amino acid", "share of errors", ywords=[f"$10^{{{k}}}$" for k in (-6, -5, -4, -3, -2)])
    c.segment(at(0, -2), at(8, -2), color=EDGE, width=1.6, dash="dashed")
    words(c, at(8, -2)[0] + 0.15, at(8, -2)[1], "one test", "right")
    for tests, ink, name in ((2, "#1D4ED8", "two tests"), (3, "#7C3AED", "three tests")):
        pts = []
        for k in range(400):
            f, g = bill(tests, 10 ** (3.5 - 4.5 * k / 399))
            if g <= 8:
                pts.append(at(g, math.log10(f)))
        c.path(pts, color=ink, width=2.4)
        words(c, pts[-1][0] + 0.15, pts[-1][1], name, "right", ink)
    f, g = bill(2, 1.0)
    p = at(g, math.log10(f))
    c.circle(p, 0.12, fill="#1D4ED8", color="white", width=0.8)
    note(c, 10.6, 7.45, "computed")
