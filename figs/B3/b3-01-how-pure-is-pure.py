"""B3, Chapter 1, fig:tfp-how-pure. Molecules of a protein of 30,000 g/mol that are left in one microgram of DNA, for five purities. Computed."""

import math

from _b3 import PROTEIN, WRONG, page, tint
from _b3_01 import plot, words
from chb.figlib import FULL, figure

NA = 6.02214076e23


@figure("b3-01-how-pure-is-pure", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Bars on a scale by powers of ten. At 90 percent two million million molecules of protein are left, at 99 percent two hundred billion, at 99.9 percent twenty billion, at 99.98 percent four billion, at 99.99 percent two billion. A line far below marks one molecule for each of a million cells.")
def how_pure_is_pure(c):
    page(c, FULL, 2.75)
    at = plot(c, 1.5, 1.2, 11.7, 4.9, (0, 5), (5, 13), [], [6, 8, 10, 12], ylabel="molecules of protein that are left", ywords=["$10^{6}$", "$10^{8}$", "$10^{10}$", "$10^{12}$"])
    for b in (7, 9, 11, 13):
        c.segment(at(0, b), at(5, b), color="#EEF0F3", width=0.5)
    for k, (name, rest) in enumerate((("90\\%", 0.1), ("99\\%", 0.01), ("99.9\\%", 1e-3), ("99.98\\%", 2e-4), ("99.99\\%", 1e-4))):
        n = 1e-6 * rest / 3e4 * NA
        (a, y0), (b, y1) = at(k + 0.25, 5), at(k + 0.75, math.log10(n))
        c.polygon([(a, y0), (b, y0), (b, y1), (a, y1)], fill=tint(PROTEIN, 0.45), color=PROTEIN, width=1.0)
        e = math.floor(math.log10(n))
        words(c, (a + b) / 2, y1 + 0.24, f"${n / 10**e:.1f} \\times 10^{{{e}}}$")
        words(c, (a + b) / 2, 0.9, name)
    p, q = at(0, 6), at(5, 6)
    c.segment(p, q, color=WRONG, width=1.4, dash="dashed")
    c.segment((7.9, 5.95), (8.6, 5.95), color=WRONG, width=1.4, dash="dashed")
    words(c, 8.75, 5.95, "one for each of a million cells", "right", WRONG)
    words(c, 13.2, 0.35, "purity of the DNA by mass", "left")
