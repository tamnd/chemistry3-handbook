"""M1, Chapter 9, fig:cop-problem-unknown-pair. Six computed points of the pair 2 and 0.4. The third one is set wrong on purpose (0.47 instead of 0.59)."""

from _m1_09 import TWO, dot, page, square
from chb.figlib import FULL, figure


@figure("m1-09-problem-unknown-pair", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Six points in the square diagram with a grid: 0.10 and 0.21, 0.25 and 0.43, 0.40 and 0.47, 0.55 and 0.72, 0.70 and 0.83, 0.85 and 0.92.")
def problem_unknown_pair(c):
    page(c, FULL, 3.2)
    f = square(c, (4.0, 1.25, 9.4, 6.65), "share of monomer 1 in the mixture", "share of monomer 1 in the chain")
    for x, y in ((0.10, 0.21), (0.25, 0.43), (0.40, 0.47), (0.55, 0.72), (0.70, 0.83), (0.85, 0.92)):
        dot(c, f(x, y), "open", TWO)
