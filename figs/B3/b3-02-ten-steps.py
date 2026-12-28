"""B3, Chapter 2, fig:dhm-ten-steps. The ten steps as bars, from the weakest to the strongest. The numbers are those of the table in Volume B1."""

from _b3 import DNA, page, tint
from _b3_01 import plot, words
from _b3_02 import WORTH
from chb.figlib import FULL, figure


@figure("b3-02-ten-steps", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Ten bars. The steps TA, AT and AA, without G and C, are worth 2.5 to 4.3 kilojoules per mole. CT, GA, GT and CA, with one such pair, are worth 5.4 to 6.1. GG, CG and GC, with two, are worth 7.7 to 9.4.")
def ten_steps(c):
    page(c, FULL, 2.9)
    at = plot(c, 1.1, 1.05, 12.2, 5.2, (0, 10), (0, 10), [], [0, 2, 4, 6, 8, 10], "", "what the step gives when it closes, kJ/mol")
    ink = {0: tint(DNA, 0.7), 1: tint(DNA, 0.4), 2: DNA}
    order = sorted(WORTH, key=lambda k: -WORTH[k])
    for k, two in enumerate(order):
        n = sum(a in "GC" for a in two)
        (a, y), (b, v) = at(k + 0.17, 0), at(k + 0.83, -WORTH[two])
        c.polygon([(a, y), (b, y), (b, v), (a, v)], fill=ink[n], color=DNA, width=0.8)
        words(c, (a + b) / 2, v + 0.23, f"{-WORTH[two]:.1f}")
        words(c, (a + b) / 2, y - 0.3, two)
    if [sum(a in "GC" for a in t) for t in order] != [0] * 3 + [1] * 4 + [2] * 3:
        raise ValueError("the colours do not come in groups")
    for x, n, t in ((1.3, 0, "no pair of G with C"), (5.9, 1, "one"), (8.0, 2, "two")):
        c.polygon([(x, 0.12), (x + 0.4, 0.12), (x + 0.4, 0.4), (x, 0.4)], fill=ink[n], color=DNA, width=0.7)
        words(c, x + 0.55, 0.26, t, "right")
