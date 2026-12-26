"""M1, Chapter 7: lab sheet of lives."""

from _m1_07 import page, sheet

from chb.figlib import FULL, figure


H = 2.9


@figure("m1-07-lab-sheet-of-lives", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two empty tables side by side with ten rows each and the columns pair, first life, second life and sum. The pairs have the numbers 1 to 20.")
def lab_sheet(c):
    page(c, FULL, H)
    for x, first in ((0.2, 1), (7.0, 11)):
        rows = [("pair", "first life", "second life", "sum"), *((str(first + k), "", "", "") for k in range(10))]
        sheet(c, x, 7.15, (1.1, 1.9, 1.9, 1.5), rows, high=0.63, left=0)
        for a in (1.1, 3.0, 4.9):
            c.segment((x + a, 7.15), (x + a, 7.15 - 11 * 0.63), color="light", width=0.7)
