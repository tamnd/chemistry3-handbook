"""S15, Chapter 9, fig:mlr-lab-red-table. The table of the home lab, with two empty columns."""

from _s15 import page, table

from chb.figlib import FULL, figure



def number(n):
    """A comma only from five digits on, as in the text."""
    return f"{n:,}" if n >= 10000 else str(n)


ROWS = [(str(k), "1 of " + number(10 ** k), number(10 ** (6 - k)), None, None) for k in range(1, 7)]
assert ROWS[1][2] == "10,000"


@figure("s15-09-lab-red-table", size=(FULL, 2.4), kind="drawing",
        alt="A table with six rows for the cups 1 to 6. The share of the red colour is 1 of 10, 1 of 100 and so on to 1 of 1,000,000, and in ppm 100,000 down to 1. "
            "Two columns are empty: how often the helper was right in five rounds, and whether the cup counts as seen.")
def f(c):
    page(c, FULL, 2.4)
    table(c, 0.35, 5.85, [1.5, 3.2, 2.5, 3.2, 2.2], ROWS, heads=["cup", "share of the red", "in ppm", "right, of 5 times", "seen?"], high=0.8, head=0.62)
