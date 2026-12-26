"""M1, Chapter 2, fig:gnt-check-ends. Three samples of two grams and their ends."""

from _m1_02 import FULL, bold, figure, page, table

ROWS = [[bold("sample"), bold("mass"), bold("ends found")], ["A", "2.0 g", "0.40 mmol"], ["B", "2.0 g", "0.10 mmol"], ["C", "2.0 g", "0.010 mmol"]]


@figure("m1-02-check-mass-from-ends", size=(FULL, 1.15), aspect="auto", kind="graph",
        alt="A table with three samples of 2.0 grams. Sample A has 0.40 millimoles of ends, B has 0.10 and C has 0.010.")
def check(c):
    page(c, FULL, 1.15)
    table(c, 1.7, 2.75, [2.8, 3.2, 4.0], ROWS, 0.64, align="lrr")
