"""F7, Chapter 4, fig:mtb-mattress-table. The sixteen products of the four moves of a mattress."""

from _f7 import page
from _f7_04 import BED, ROLL, SAME, SOFT, grid, roll

from chb.figlib import WIDE, figure


@figure("f7-04-mattress-table", size=(WIDE, 2.2), kind="drawing",
        alt="A table with four rows and four columns for E and the half turns about x, y and z. E stands on the whole diagonal, in grey boxes. Two different half turns give the third one.")
def bed(c):
    page(c, WIDE, 2.2)
    names = tuple(ROLL)
    entries = [[roll(q, r) for r in names] for q in names]
    assert all(entries[k][k] == "E" for k in range(4))
    grid(c, 2.3, 5.4, names, entries, 1.2, tex=BED, shade=lambda i, j, n: SOFT[SAME] if n == "E" else None, head=0.75)
