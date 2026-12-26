"""P7, Chapter 7, fig:btv-check-which-form. Four overpotentials and three forms."""

from _p7 import page
from _p7_07 import grid

from chb.figlib import FULL, figure

ROWS = [["overpotential", "line", "whole equation", "one exponential"], ["5 mV", "", "", ""], ["40 mV", "", "", ""], ["200 mV", "", "", ""],
        [r"$-15$ mV", "", "", ""]]


@figure("p7-07-check-which-form", size=(FULL, 1.7), kind="drawing",
        alt="A table with free places. The rows are the overpotentials 5, 40, 200 and minus 15 millivolts. The columns are the three forms: line, whole "
            "equation, one exponential.")
def form(c):
    page(c, FULL, 1.7)
    grid(c, 0.7, 4.0, (3.0, 2.6, 3.2, 3.2), ROWS)
