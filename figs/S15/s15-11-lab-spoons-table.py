"""S15, Chapter 11, fig:bur-lab-spoons-table. The table of the lab with one invented run, and an empty column for the reader."""

from _s15 import page, table

from chb.figlib import FULL, figure

FIZZ = ("weak", "weak", "weak", "weak", "I cannot say", "none", "none")
ROWS = [["1 to 5", "0.50 g each", "2.50", "strong", None]] + [[str(6 + k), "0.20 g", f"{2.5 + 0.2 * (k + 1):.2f}", w, None] for k, w in enumerate(FIZZ)]
assert [r[2] for r in ROWS] == ["2.50", "2.70", "2.90", "3.10", "3.30", "3.50", "3.70", "3.90"]


@figure("s15-11-lab-spoons-table", size=(FULL, 2.5), kind="drawing",
        alt="A table with the columns portion, how much, sum so far, fizz in the invented run, and fizz in your run. Portions 1 to 5: 0.50 g each, 2.50 g, strong. Then portions of 0.20 g: 2.70, 2.90, 3.10 and 3.30 g weak, 3.50 g cannot say, 3.70 g none, 3.90 g none. The last column is empty.")
def f(c):
    page(c, FULL, 2.5)
    table(c, 0.1, 6.25, [2.0, 2.5, 2.7, 3.4, 2.66], ROWS, heads=["portion", "how much", "sum so far, g", "fizz, invented run", "fizz, your run"], high=0.68, head=0.66)
