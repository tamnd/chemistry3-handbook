"""F1, Chapter 3, fig:bal-prob-slip. An elimination with a slip in a sign, for iron ore and carbon."""

from fractions import Fraction as F

from _f1_03 import check, excess, grid, reduced, table

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

SPECIES, ROWS = ("Fe2O3", "C", "Fe", "CO2"), ("Fe", "O", "C")
START = table(SPECIES, ROWS)
check(SPECIES, (-2, -3, 4, 3), ROWS)
SECOND = [[1, 0, F(1, 2), 0], [0, 1, 0, 1], [0, 0, F(-3, 2), 2]]
assert reduced(SECOND)[0] == reduced(START)[0]
THIRD = [[1, 0, F(1, 2), 0], [0, 1, 0, 1], [0, 0, 1, F(4, 3)]]      # the slip: the sign of 4/3
LAST = [[a - F(1, 2) * b for a, b in zip(THIRD[0], THIRD[2], strict=True)], THIRD[1], THIRD[2]]
WRONG = (2, -3, -4, 3)
assert not any(excess(LAST, WRONG)) and excess(START, WRONG) == [0, 12, 0]


@figure("f1-03-prob-slip", size=(FULL, 1.7), kind="drawing",
        alt="Four tables of three rows and four columns with arrows between them. The first is the atom table of Fe2O3, C, Fe and CO2. The last has 1 0 0 -2/3, "
            "0 1 0 1 and 0 0 1 4/3.")
def prob_slip(c):
    for k, A in enumerate((START, SECOND, THIRD, LAST)):
        x = 0.9 + 5.35 * k
        grid(c, (x, 3.2), A, dx=0.98, dy=0.95, heads=[ch.tex(s) for s in SPECIES], names=[rf"\mathrm{{{e}}}" for e in ROWS] if k == 0 else None,
             gap=0.4, head_gap=0.95, size="footnotesize")
        if k:
            c.arrow((x - 1.55, 2.25), (x - 0.7, 2.25), width=1.1)
    c.view(-0.5, 20.6, 0.6, 4.6)
