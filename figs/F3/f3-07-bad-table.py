"""F3, Chapter 7, fig:rep-bad-table. An invented table with six things that the reader has to ask about."""

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

ROWS = [("A", "20.9", "62.662175", "0.06"), ("B", "18.32", "55.0058", "0.05"), ("C", "24.86", "74.64215", "0.1"), ("D", "0", "0", "0")]
assert abs(20.87 * 0.1000 * 60.05 / 2.00 - 62.662175) < 1e-9 and abs(18.32 * 0.1000 * 60.05 / 2 - 55.0058) < 1e-9
assert abs(24.86 * 0.1000 * 60.05 / 2 - 74.64215) < 1e-9


@figure("f3-07-bad-table", size=(WIDE, 1.75), aspect="auto", kind="drawing",
        alt="A table with the heads sample, volume, acid and error. A has 20.9, 62.662175 and 0.06. B has 18.32, 55.0058 and 0.05. C has "
            "24.86, 74.64215 and 0.1. D has zeros in all three columns.")
def bad_table(c):
    f = ph.Frame(c, (0, 10), (0, 6))
    xs = (0.4, 2.6, 5.0, 8.2)
    for y, w in ((5.9, 1.1), (4.75, 0.6), (0.1, 1.1)):
        c.segment(tuple(f(0.1, y)), tuple(f(9.9, y)), width=w)
    for x, head in zip(xs, ("Sample", "Volume", "Acid", "Error")):
        c.text(f(x, 5.3), head, pos="right", gap=0)
    for i, row in enumerate(ROWS):
        for x, cell in zip(xs, row):
            c.text(f(x, 4.1 - 1.12 * i), cell, pos="right", gap=0)
