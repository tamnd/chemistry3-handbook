"""B3, Chapter 10, fig:swi-check-cases. Two invented genes and two small molecules S and T. X: a repressor that T takes off and a helper that needs S. Y: a repressor that holds only with S."""

from _b3 import cross, hook, note, page
from _b3_01 import panel, words
from _b3_10 import DNA, GREY, tint
from chb.figlib import FULL, figure

CASES = ((0, 0), (1, 0), (0, 1), (1, 1))
GENES = (("X", (1, 1, 7, 100)), ("Y", (100, 2, 100, 2)))


@figure("b3-10-check-four-cases", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Bars for two genes in four cases. Gene X makes next to nothing without T, a little with T and much with S and T. Gene Y makes much without S and next to nothing with S, whether T is there or not.")
def four_cases(c):
    page(c, FULL, 2.6)
    for k, (name, amounts) in enumerate(GENES):
        x = 0.9 + 6.45 * k
        panel(c, x, 0.8, x + 6.0, 6.45, GREY, 0.97)
        words(c, x + 3.0, 6.05, "gene " + name)
        c.segment((x + 0.3, 2.55), (x + 5.7, 2.55), color="#4B5563", width=0.9)
        for j, (s, t) in enumerate(CASES):
            u = x + 1.05 + 1.3 * j
            h = 0.03 * amounts[j]
            c.polygon([(u - 0.35, 2.55), (u + 0.35, 2.55), (u + 0.35, 2.55 + max(h, 0.03)), (u - 0.35, 2.55 + max(h, 0.03))], fill=tint(DNA, 0.45), color=DNA, width=0.8)
            for v, yes in ((2.05, s), (1.35, t)):
                (hook if yes else cross)(c, u, v, 0.15 if yes else 0.11)
    words(c, 0.45, 2.05, "S")
    words(c, 0.45, 1.35, "T")
    note(c, 13.35, 0.35)
