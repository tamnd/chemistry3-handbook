"""F3, Chapter 7, fig:rep-problem-repair-table. An invented table by two authors with mixed units and empty results."""

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

ROWS = [("1", "20.9", "0.52", "0.04"), ("2", "294", "480", "40"), ("3", "21", "< 1", ""), ("4", "22.4", "0", "0")]
assert round(294 - 273.15, 2) == 20.85


@figure("f3-07-problem-repair-table", size=(WIDE, 1.75), aspect="auto", kind="drawing",
        alt="A table with the heads day, T, copper and plus-minus. Day 1 has 20.9, 0.52 and 0.04. Day 2 has 294, 480 and 40. Day 3 has 21, "
            "less than 1 and an empty cell. Day 4 has 22.4, 0 and 0.")
def repair_table(c):
    f = ph.Frame(c, (0, 10), (0, 6))
    xs = (0.4, 2.6, 5.0, 8.2)
    for y, w in ((5.9, 1.1), (4.75, 0.6), (0.1, 1.1)):
        c.segment(tuple(f(0.1, y)), tuple(f(9.9, y)), width=w)
    for x, head in zip(xs, ("Day", "T", "Copper", "±")):
        c.text(f(x, 5.3), head, pos="right", gap=0)
    for i, row in enumerate(ROWS):
        for x, cell in zip(xs, row):
            if cell:
                c.text(f(x, 4.1 - 1.12 * i), cell, pos="right", gap=0)
