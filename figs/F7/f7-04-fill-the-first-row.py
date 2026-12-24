"""F7, Chapter 4, fig:mtb-first-row. The table of ammonia at the start: what E gives, and the two boxes of the example."""

from _f7 import page
from _f7_04 import SAME, SIX, SOFT, grid, product, soft

from chb.figlib import WIDE, figure

KNOWN = [(3, 1), (1, 3)]


@figure("f7-04-fill-the-first-row", size=(WIDE, 2.5), kind="drawing",
        alt="A table with six rows and six columns for E, the two turns and the three mirrors. The first row and the first column are full and repeat the heads. The box in the row sigma 1 and the column C 3 holds sigma 2, and the box in the row C 3 and the column sigma 1 holds sigma 3. Twenty-three boxes are empty.")
def start(c):
    page(c, WIDE, 2.5)
    entries = product(SIX)
    hidden = [(i, j) for i in range(6) for j in range(6) if i and j and (i, j) not in KNOWN]
    assert len(hidden) == 23
    grid(c, 2.6, 5.55, SIX, entries, 0.78, shade=lambda i, j, n: soft(n) if (i, j) in KNOWN else SOFT[SAME], hidden=hidden)
    c.text((5.72, 5.95), "first this", size="small", tick=True)
    c.text((2.45, 2.44), "then this", pos="left", size="small", tick=True)
