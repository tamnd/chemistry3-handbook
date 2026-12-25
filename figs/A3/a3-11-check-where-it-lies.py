"""A3, Chapter 11: check where it lies."""

from _a3_11 import cup, page, screen, table
from chb.figlib import FULL, figure


@figure("a3-11-check-where-it-lies", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="A table of four cups. Cup 1 has pH 6.00 and 1 mole of sodium in a litre, cup 2 pH 10.00 and 0.01, cup 3 pH 12.50 and "
            "0.001, cup 4 pH 13.00 and 1. The column for the pH on the screen is empty.")
def check_where_it_lies(c):
    page(c, FULL, 2.0)
    table(c, 0.6, 4.75, [2.2, 2.8, 3.8, 3.4], [["cup", "true pH", "sodium, mol/L", "on the screen"], ["1", "6.00", "1", "?"], ["2", "10.00", "0.01", "?"], ["3", "12.50", "0.001", "?"], ["4", "13.00", "1", "?"]], row=0.8)
