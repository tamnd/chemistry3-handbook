"""P7, Chapter 9, fig:way-paper-grid. The sheet for the lab, with its first two rows."""

from _p7 import METAL, STRUT, page, tint
from _p7_09 import cells, walk

from chb.figlib import FULL, figure

ROWS = walk(1)
assert ROWS[1][:3] == [0.0, 0.5, 1.0]


@figure("p7-09-paper-grid", size=(FULL, 3.1), kind="drawing",
        alt="A sheet with eleven columns, the metal and the boxes 1 to 10, and nine rows for the steps 0 to 8. The column of the metal has 0 in each row. Row 0 has 1 in all other boxes. Row 1 has 0.5 in box 1 and 1 "
            "in the others. The rows 2 to 8 are empty.")
def sheet(c):
    page(c, FULL, 3.1)
    x, w, h, top = 1.5, 1.05, 0.68, 6.3
    grey = tint(METAL, 0.5)
    c.text((x + w / 2, top + 0.95), STRUT + "metal", pos="center")
    for k in range(1, 11):
        c.text((x + w * (k + 0.5), top + 0.95), f"${k}$")
    c.text((0.2, top + 0.95), STRUT + "step", pos="right", gap=0)
    for n in range(9):
        y = top - h * n
        words = ["0"] + ([f"{v:g}" for v in ROWS[n][1:11]] if n < 2 else [""] * 10)
        cells(c, x, y, w, h, [grey] + ["white"] * 10, words)
        c.text((0.85, y + h / 2), f"${n}$")
