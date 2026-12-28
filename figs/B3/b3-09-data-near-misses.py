"""B3, Chapter 9, fig:rbs-data-misses. Five measured shares of errors for single words on one scale of powers of ten."""

import math

from _b3 import note, page, tint
from _b3_01 import plot, words
from chb.figlib import FULL, figure

BACTERIUM, YEAST, OTHER = "#1D4ED8", "#A16207", "#6B7280"
ROWS = (("a  UGG by Cys", 3e-3, 4e-3, BACTERIUM), ("b  CGU, CGC by Cys", 1e-3, 1e-3, BACTERIUM), ("c  GGA by Glu", 1e-4, 1e-4, YEAST),
        ("e  the rarest seen", 2e-6, 2e-6, OTHER), ("d  the rarest by Glu", 1e-6, 1e-6, YEAST))


@figure("b3-09-data-near-misses", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Five marks on a scale from 10 to the minus 7 to 10 to the minus 2. Row a at 3 to 4 times 10 to the minus 3, row b at 10 to the minus 3, row c at 10 to the minus 4, row e at 2 times 10 to the minus 6 and row d at 10 to the minus 6. A grey band from 10 to the minus 4 to 10 to the minus 3 is the usual range of means.")
def misses(c):
    page(c, FULL, 2.7)
    ticks = range(-7, -1)
    at = plot(c, 3.9, 1.3, 9.2, 4.7, (-7, -2), (0, 5), ticks, (), "errors for one word", xwords=[f"$10^{{{k}}}$" for k in ticks])
    p, q = at(-4, 0), at(-3, 5)
    c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill="#E5E7EB", color=None)
    words(c, (p[0] + q[0]) / 2, q[1] + 0.3, "means")
    for k in ticks:
        c.segment(at(k, 0), at(k, 5), color="#D5D9DE", width=0.6)
    for j, (name, a, b, ink) in enumerate(ROWS):
        u, v = at(math.log10(a), 4.5 - j), at(math.log10(b), 4.5 - j)
        words(c, 0.1, u[1], name, "right", ink)
        c.segment((at(-7, 0)[0], u[1]), u, color=tint(ink, 0.55), width=1.0)
        if v != u:
            c.segment(u, v, color=tint(ink, 0.3), width=9)
        for r in {u, v}:
            c.circle(r, 0.15, fill=ink, color="white", width=0.8)
    words(c, 4.1, 6.35, "E. coli", "right", BACTERIUM)
    words(c, 5.6, 6.35, "yeast", "right", YEAST)
    note(c, 13.1, 6.35, "measured")
