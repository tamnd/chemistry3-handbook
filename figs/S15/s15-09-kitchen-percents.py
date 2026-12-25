"""S15, Chapter 9, fig:mlr-kitchen-percents. Four solutions, their percents, and the grams in 200 g."""

from _s15 import page, table

from chb.figlib import FULL, figure

ROWS = [("sweet drink", "sugar", 10), ("vinegar", "acetic acid", 5), ("the open ocean", "salts", 3.5), ("a drip", "table salt", 0.9)]


@figure("s15-09-kitchen-percents", size=(FULL, 2.05), kind="drawing",
        alt="A table of four solutions. " + " ".join(f"{a}: {b}, {p} percent, {2 * p:g} g in 200 g." for a, b, p in ROWS))
def f(c):
    page(c, FULL, 2.05)
    rows = [(a, b, rf"{p}\,\%", f"{2 * p:g} g") for a, b, p in ROWS]
    table(c, 0.35, 4.95, [3.7, 3.3, 2.5, 3.1], rows, heads=["solution", "what is in it", "percent", "grams in 200 g"], high=0.95, head=0.62)
