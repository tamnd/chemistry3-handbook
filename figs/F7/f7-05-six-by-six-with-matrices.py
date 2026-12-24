"""F7, Chapter 5, fig:mtx-six-by-six. The table of ammonia with a small coloured square for each matrix."""

import numpy as np
from _f7 import page
from _f7_05 import BELOW, DARK, ONE, PART, SIX, TWO, square, tiles

from chb.figlib import FULL, figure


@figure("f7-05-six-by-six-with-matrices", size=(FULL, 3.1), kind="drawing",
        alt="A table with six rows and six columns. Over the columns, beside the rows and in each of the 36 boxes stands a small square of four coloured boxes. Only six different small squares are in the table, and each row and each column has each of them once. A legend says: dark blue is 1, light blue is one half or 0.87, white is 0, orange is below zero.")
def table(c):
    page(c, FULL, 3.1)
    cell, x0, y0, s = 1.0, 1.9, 7.45, 0.3
    seen = set()
    for i, q in enumerate(SIX):
        tiles(c, (x0 + 0.5, y0 - 1.5 - i * cell), TWO[q], s)
        tiles(c, (x0 + 1.6 + i * cell, y0 - 0.45), TWO[q], s)
        for j, r in enumerate(SIX):
            m = TWO[q] @ TWO[r]
            seen.add(tuple(np.round(m, 4).flatten() + 0.0))
            tiles(c, (x0 + 1.6 + j * cell, y0 - 1.5 - i * cell), m, s)
    assert len(seen) == 6
    c.segment((x0, y0 - 0.95), (x0 + 7.15, y0 - 0.95), color=DARK, width=1.1)
    c.segment((x0 + 1.03, y0), (x0 + 1.03, y0 - 7.0), color=DARK, width=1.1)
    for k, (fill, words) in enumerate(((ONE, r"1"), (PART, r"\tfrac12\;\text{ or }\;0.87"), ("white", "0"), (BELOW, r"\text{below }0"))):
        y = 5.2 - 0.75 * k
        square(c, (9.95, y - 0.2), (10.35, y + 0.2), color=DARK, fill=fill, width=0.7)
        c.label((10.55, y), words, pos="right", gap=0, size="small")
