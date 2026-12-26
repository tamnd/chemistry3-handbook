"""P7, Chapter 9, fig:way-walk-the-row. The row of boxes after 0, 1, 4 and 16 steps. The moving figure is p7-walk-the-row."""

from _p7 import STRUT, page, tint
from _p7_09 import PARTNER, metal, walk

from chb.figlib import FULL, figure

STEPS, BOXES = (0, 1, 4, 16), 14
ROWS = walk(16)
assert [round(v, 3) for v in ROWS[4][:5]] == [0, 0.375, 0.625, 0.875, 0.938] and round(ROWS[16][1], 3) == 0.196


@figure("p7-09-walk-the-row", size=(FULL, 3.4), kind="graph",
        alt="Four pictures with a metal at the left and fourteen columns beside it. After 0 steps all columns are full. After 1 step the first one is half full. After 4 steps the first "
            "four are lower than full: 0.38, 0.63, 0.88 and 0.94. After 16 steps the first column holds 0.20, and about nine are visibly lower.")
def row(c):
    page(c, FULL, 3.4)
    for k, n in enumerate(STEPS):
        x0, y0 = 0.75 + 6.55 * (k % 2), (4.85, 0.85)[k // 2]
        w, high = 0.36, 2.6
        metal(c, x0 - 0.35, y0, x0, y0 + high + 0.2)
        c.segment((x0, y0), (x0 + BOXES * w, y0), width=0.8)
        c.segment((x0, y0 + high), (x0 + BOXES * w, y0 + high), color="muted", width=0.7, dash="dashed")
        for m in range(1, BOXES + 1):
            a, v = x0 + (m - 1) * w, ROWS[n][m]
            c.path([(a, y0), (a + w, y0), (a + w, y0 + high * v), (a, y0 + high * v)], closed=True, color=PARTNER, width=0.7, fill=tint(PARTNER, 0.55))
        c.text((x0 + BOXES * w / 2, y0 + high + 0.45), STRUT + ("before the first step" if n == 0 else f"after {n} step" + "s" * (n > 1)))
        c.text((x0 + BOXES * w / 2, y0 - 0.35), STRUT + "boxes 1 to 14", color="mutedtext")
