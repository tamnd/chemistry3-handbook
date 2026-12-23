"""P4, Chapter 4, fig:ste-check-one-row. A list with a helper E and its table with one empty row."""

from _p4_04 import BACK, FULL, HIDDEN, page, step, sums, table

from chb.figlib import figure

ROWS = ((r"\mathrm{S}", (-1, 1, 0)), (r"\mathrm{ES}", (1, -1, -1)), (r"\mathrm{P}", (0, 0, 1)), (r"\mathrm{E}", (-1, 1, 1)))
assert sums(ROWS, (0, 1, 0, 1)) == [0, 0, 0] and sums(ROWS, (1, 1, 1, 0)) == [0, 0, 0]


@figure("p4-04-check-one-row", size=(FULL, 1.75), kind="mechanism",
        alt="Left three steps in frames: E and S give ES, ES gives E and S, ES gives E and P. Right the table with the rows S, ES, P and E. The row of E has a question mark in "
            "each box.")
def one_row(c):
    page(c, FULL, 1.75)
    step(c, 0.1, 3.05, 5.0, 0.75, "1", "E + S -> ES", "k_1")
    step(c, 0.1, 1.95, 5.0, 0.75, "-1", "ES -> E + S", "k_{-1}", color=BACK)
    step(c, 0.1, 0.85, 5.0, 0.75, "2", "ES -> E + P", "k_2")
    table(c, 5.8, 4.0, (r"k_1[\mathrm{E}][\mathrm{S}]", r"k_{-1}[\mathrm{ES}]", r"k_2[\mathrm{ES}]"), ROWS, first=1.3, cw=2.05, rh=0.72,
          colors={1: HIDDEN}, mark={3}, hide={3})
