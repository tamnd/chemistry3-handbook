"""P7, Chapter 7, fig:btv-check-what-is-zero. Five quantities of an electrode at rest."""

from _p7 import page
from _p7_07 import grid

from chb.figlib import FULL, figure

ROWS = [["an electrode at rest", "zero?"], ["the net current", ""], ["the current of the oxidation", ""], ["the overpotential", ""],
        ["the exchange current density", ""], ["the potential against the standard hydrogen electrode", ""]]


@figure("p7-07-check-what-is-zero", size=(FULL, 1.95), kind="drawing",
        alt="A table with one free column for the answer, zero or not. Its rows: the net current, the current of the oxidation, the overpotential, the "
            "exchange current density, the potential against the standard hydrogen electrode.")
def zero(c):
    page(c, FULL, 1.95)
    grid(c, 1.3, 4.7, (8.6, 2.4), ROWS)
