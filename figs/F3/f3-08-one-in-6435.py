"""F3, Chapter 8, fig:two-one-in-6435. One small square for each way to deal: 99 columns and 65 rows."""

from math import comb

from _f3_08 import GAP, tint

from chb.figlib import FULL, figure

COLUMNS, ROWS = 99, 65
assert COLUMNS * ROWS == 6435 == comb(15, 7)
REAL = (70, 41)


@figure("f3-08-one-in-6435", size=(FULL, 2.9), kind="drawing",
        alt="A field of 6435 small grey squares in 65 rows of 99. One square in it is violet, and an arrow points to it.")
def one_in_6435(c):
    grey = tint("muted", 0.25)
    c.view(-0.5, COLUMNS + 0.5, -0.5, ROWS + 0.5)
    c.polygon([(0, 0), (COLUMNS, 0), (COLUMNS, ROWS), (0, ROWS)], fill=grey, color=grey, width=0.1)
    x, y = REAL
    c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], fill=GAP, color=GAP, width=0.1)
    for i in range(COLUMNS + 1):
        c.path([(i, 0), (i, ROWS)], color="white", width=0.7)
    for j in range(ROWS + 1):
        c.path([(0, j), (COLUMNS, j)], color="white", width=0.7)
    c.arrow((x + 8, y + 8), (x + 1.6, y + 1.6), color=GAP, width=1.6)
