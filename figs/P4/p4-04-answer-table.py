"""P4, Chapter 4, fig:ste-answer-table. The table for the problem with one row, with the row of B marked."""

from _p4_04 import HIDDEN, WIDE, page, sums, table

from chb.figlib import figure

ROWS = ((r"\mathrm{A}", (-1, 1, 0)), (r"\mathrm{B}", (-1, 1, -1)), (r"\mathrm{I}", (1, -1, -1)), (r"\mathrm{C}", (0, 0, 1)))
assert sums(ROWS, (1, 0, 1, 1)) == [0, 0, 0] and sums(ROWS, (0, 1, 1, 2)) == [0, 0, 0]


@figure("p4-04-answer-table", size=(WIDE, 1.55), kind="mechanism",
        alt="The table with the rates k1 A B, k-1 I and k2 I B. A: minus 1, plus 1, empty. B, marked: minus 1, plus 1, minus 1. I: plus 1, minus 1, minus 1. C: empty, empty, plus 1.")
def answer(c):
    page(c, WIDE, 1.55)
    table(c, 0.9, 3.75, (r"k_1[\mathrm{A}][\mathrm{B}]", r"k_{-1}[\mathrm{I}]", r"k_2[\mathrm{I}][\mathrm{B}]"), ROWS, first=1.4, cw=2.5, rh=0.7,
          colors={2: HIDDEN}, mark={1})
