"""F7, Chapter 5, fig:mtx-write-it. Four atoms, a move that exchanges two of them, and an empty square."""

from _f7 import MIRROR, page
from _f7_05 import DARK, square

from chb.figlib import WIDE, figure


@figure("f7-05-check-write-the-matrix", size=(WIDE, 1.95), kind="drawing",
        alt="Left, four atoms with the numbers 1 to 4 at the corners of a square: 1 above on the left, 2 above on the right, 3 below on the left, 4 below on the right. A double orange arrow joins 2 and 3. Right, an empty square of 4 by 4 boxes with the heads 1 to 4 over the columns and beside the rows.")
def write_it(c):
    page(c, WIDE, 1.95)
    x, y, s = 2.7, 2.35, 1.15
    spots = [(x - s, y + s), (x + s, y + s), (x - s, y - s), (x + s, y - s)]
    c.path([(x + s - 0.33, y + s - 0.33), (x - s + 0.33, y - s + 0.33)], color=MIRROR, width=1.6, arrow="<->")
    for k, p in enumerate(spots):
        c.circle(p, 0.36, color=DARK, fill="white", width=1.3)
        c.text(p, str(k + 1))
    x0, y0, w = 6.6, 3.95, 0.82
    for i in range(4):
        c.text((x0 + (i + 0.5) * w, y0 + 0.32), str(i + 1), size="small", color="mutedtext")
        c.text((x0 - 0.35, y0 - (i + 0.5) * w), str(i + 1), size="small", color="mutedtext")
        for j in range(4):
            square(c, (x0 + j * w, y0 - (i + 1) * w), (x0 + (j + 1) * w, y0 - i * w), color="light", width=0.7)
    square(c, (x0, y0 - 4 * w), (x0 + 4 * w, y0), color=DARK, width=1.1)
