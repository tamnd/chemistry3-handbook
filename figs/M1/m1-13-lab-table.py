"""M1, Chapter 13, fig:hrd-lab-table. The empty table of the lab."""

from _m1_13 import ONE, TWO, page

from chb.figlib import FULL, figure
from chb.figlib import table


@figure("m1-13-lab-table", size=(FULL, 3.0), kind="drawing",
        alt="A table with the columns sheets, mass of the paper, length on the way up, and length on the way back. The rows are 0, 4, 8 and so on to 32 sheets. The other cells are empty. An arrow at the left points down and "
            "an arrow at the right points up.")
def lab(c):
    page(c, FULL, 3.0)
    t = table.Table(c, [[str(4 * k), "", "", ""] for k in range(9)], head=["sheets", "mass of the paper, g", "up: length, mm", "back: length, mm"], widths=(1.9, 3.7, 3.1, 3.1), height=0.68, at=(0.9, 7.2))
    for k in range(1, 9):
        c.segment((t.x[0], t.bottom + 0.68 * k), (t.x[-1], t.bottom + 0.68 * k), color="light", width=0.6)
    for x in t.x[1:-1]:
        c.segment((x, t.bottom), (x, 7.2), color="light", width=0.6)
    c.arrow((0.45, t.top - 0.3), (0.45, t.bottom + 0.3), color=ONE, width=1.6)
    c.arrow((13.15, t.bottom + 0.3), (13.15, t.top - 0.3), color=TWO, width=1.6)
