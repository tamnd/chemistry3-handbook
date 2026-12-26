"""F7, Chapter 6, fig:chr-missing. For the check: the table of D3 with one hidden number."""

from _f7 import page, table
from _f7_06 import ROWS

from chb.figlib import WIDE, figure


@figure("f7-06-check-missing-number", size=(WIDE, 1.45), kind="drawing",
        alt="The table of the group D3 with the classes E, 2 C3 and 3 C2. The first row has 1, 1, 1. The second row has 1, 1 and a question mark. The third row has 2, minus 1, 0.")
def missing(c):
    page(c, WIDE, 1.45)
    assert ROWS["D3"]["A2"] == (1, 1, -1)
    table(c, 2.4, 3.35, "D3", w=1.5, h=0.75, first=1.5, more=False, hidden=[("A2", 2)])
