"""P4, Chapter 4, fig:ste-table. A list of three steps and its table."""

from _p4_04 import BACK, FULL, HIDDEN, page, step, sums, table

from chb.figlib import figure

ROWS = ((r"\mathrm{A}", (-1, 1, 0)), (r"\mathrm{I}", (1, -1, -1)), (r"\mathrm{B}", (0, 0, -1)), (r"\mathrm{P}", (0, 0, 1)))
assert sums(ROWS, (1, 1, 0, 1)) == [0, 0, 0]           # A + I + P never changes


@figure("p4-04-table-of-steps", size=(FULL, 1.75), kind="mechanism",
        alt="Left three steps in frames: A gives I, I gives A, and I with B gives P. Right their table. A has minus 1 and plus 1. I has plus 1, minus 1 and minus 1. "
            "B has minus 1 in the third column, and P has plus 1 there. The empty boxes are zeros.")
def the_table(c):
    page(c, FULL, 1.75)
    step(c, 0.1, 3.05, 4.7, 0.75, "1", "A -> I", "k_1")
    step(c, 0.1, 1.95, 4.7, 0.75, r"-1", "I -> A", "k_{-1}", color=BACK)
    step(c, 0.1, 0.85, 4.7, 0.75, "2", "I + B -> P", "k_2")
    table(c, 5.6, 4.0, (r"k_1[\mathrm{A}]", r"k_{-1}[\mathrm{I}]", r"k_2[\mathrm{I}][\mathrm{B}]"), ROWS, first=1.3, cw=2.1, rh=0.72,
          colors={1: HIDDEN})
