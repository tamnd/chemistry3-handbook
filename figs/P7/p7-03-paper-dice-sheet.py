"""P7, Chapter 3, fig:com-paper-dice-sheet. The sheet of the dice lab, and the list."""

from _p7 import STRUT, page
from _p7_03_dice import sheet

from chb.figlib import FULL, figure


@figure("p7-03-paper-dice-sheet", size=(FULL, 2.9), kind="drawing",
        alt="Left: a square of 6 by 6 fields with the numbers 1 to 6 above and at the left, and a dot in the middle. Thick lines go round 4 fields, ring 1, "
            "then round the next 12, ring 2, and round the last 20, ring 3. Right: an empty list with the rings 1, 2, 3 and columns for minus "
            "and plus.")
def paper(c):
    page(c, FULL, 2.9)
    a, x, y = 1.0, 0.85, 6.55
    sheet(c, x, y, a)
    c.text((x + 6.35, 6.95), STRUT + "column", pos="right", gap=0)
    c.text((0.35, 0.2), STRUT + "row", pos="right", gap=0)
    for n in (1, 2, 3):
        py = y - (3 - n) * a - 0.5
        c.segment((x + (3 + n) * a, py), (7.35, py), width=0.6, color="muted")
        c.text((7.4, py), STRUT + f"ring {n}", pos="right", gap=0)
    x0, y0, w, h = 9.0, 4.4, 1.35, 0.85
    c.text((x0 + 1.5 * w, y0 + 0.35), STRUT + "twenty moments")
    for k in range(5):
        c.segment((x0, y0 - k * h), (x0 + 3 * w, y0 - k * h), width=0.9 if k in (0, 1, 4) else 0.5)
    for k in range(4):
        c.segment((x0 + k * w, y0), (x0 + k * w, y0 - 4 * h), width=0.9 if k in (0, 3) else 0.5)
    for k, t in enumerate(("ring", "minus", "plus")):
        c.text((x0 + w * (k + 0.5), y0 - 0.5 * h), STRUT + t)
    for k in (1, 2, 3):
        c.text((x0 + 0.5 * w, y0 - (k + 0.5) * h), STRUT + str(k))
