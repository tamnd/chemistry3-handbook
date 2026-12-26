"""F7, Chapter 6, fig:chr-grow. The table of ammonia in three steps."""

from _f7 import RIGHT, page
from _f7_06 import HEAD, KIND, ROWS, move, numbers, row

from chb.figlib import FULL, figure


@figure("f7-06-first-row-second-row", size=(FULL, 1.75), kind="drawing",
        alt="The same table three times. First only the row of ones is written, and two rows have question marks. Then the row 1, 1, minus 1 is there too. In the third step the last row has the name x and y beside its three question marks.")
def grow(c):
    page(c, FULL, 1.75)
    rows = list(ROWS["C3v"])
    for k in range(3):
        x = 1.15 + 4.55 * k
        full = min(k + 1, 2)
        at = numbers(c, x, 3.55, list(ROWS["C3v"].values()), cell=(0.95, 0.68), heads=[move(n, m) for m, n in HEAD["C3v"]], head_colours=[KIND[n[0]] for _, n in HEAD["C3v"]],
                     hidden=[(i, j) for i in range(full, 3) for j in range(3)])
        for i, r in enumerate(rows):
            y = at(i, 0)[1]
            c.label((x - 0.5, y), row(r) if i < full else "x,\\,y" if k == 2 else "?", pos="center", size="small", color=RIGHT if i == full - 1 or (k == 2 and i == 2) else "ink")
        c.text((x + 1.2, 0.55), ("ones", "ones and signs", "now ask $x$ and $y$")[k], size="small")
