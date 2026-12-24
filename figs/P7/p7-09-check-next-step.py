"""P7, Chapter 9, fig:way-check-next-step. A row between two metals, and two empty rows for question 1."""

from _p7 import METAL, STRUT, page, tint
from _p7_09 import cells

from chb.figlib import FULL, figure

FIRST = (0, 1, 1, 1, 1, 1, 0)


def after(row):
    return (0, *((row[k - 1] + row[k + 1]) / 2 for k in range(1, len(row) - 1)), 0)


assert after(FIRST) == (0, 0.5, 1, 1, 1, 0.5, 0) and after(after(FIRST)) == (0, 0.5, 0.75, 1, 0.75, 0.5, 0)


@figure("p7-09-check-next-step", size=(FULL, 2.1), kind="drawing",
        alt="Three rows of seven boxes. The two outer columns are metals and always hold 0. In the first row the five boxes between them hold 1. The other two rows are empty, for the "
            "reader to fill in.")
def step(c):
    page(c, FULL, 2.1)
    x, w, h = 2.6, 1.45, 0.95
    grey = tint(METAL, 0.45)
    for k, y in enumerate((3.35, 2.15, 0.95)):
        cells(c, x, y, w, h, (grey, *((FIRST[1:-1]) if k == 0 else ["white"] * 5), grey), ("0", *(("1",) * 5 if k == 0 else ("",) * 5), "0"))
        c.text((x - 0.3, y + h / 2), STRUT + ("start", "step 1", "step 2")[k], pos="left", gap=0)
    for m in (0, 6):
        c.text((x + w * (m + 0.5), 4.65), STRUT + "metal")
    c.text((x + w * 3.5, 4.65), STRUT + "five boxes of liquid", color="mutedtext")
    c.text((x + w * 3.5, 0.45), STRUT + "Each box becomes the mean of its two neighbours.", color="mutedtext")
