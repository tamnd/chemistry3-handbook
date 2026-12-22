"""F1, Chapter 1, fig:uni-cell-as-area. The absorption coefficient of a dye as the constant of a cell and as an area."""

import math

from _f1_01 import NA, NUMBER, UNIT, WHOLE

from chb.figlib import FULL, figure, tint

AREA = 1.30e5 * 1000 / NA * 1e14            # nm² for one molecule
assert round(AREA, 3) == 0.022


@figure("f1-01-cell-as-area", size=(FULL, 2.4), panels=2, kind="drawing",
        alt="Left: a square cell with a blue solution of the concentration c. A strong ray of light goes in and a weak one comes out, and "
            "the way through the cell is marked l. Right: a square of one nanometre by one nanometre, about the size of a molecule. In its "
            "middle is a small disc with an area of 0.022 square nanometres.")
def cell_as_area(cell, area):
    for c in (cell, area):
        c.fixed = 1.0
        c.view(0, 6.2, -0.2, 4.6)
    cell.polygon([(1.7, 0.6), (4.3, 0.6), (4.3, 3.4), (1.7, 3.4)], fill=tint(NUMBER, 0.65), color="none", width=0)
    cell.path([(1.7, 4.0), (1.7, 0.6), (4.3, 0.6), (4.3, 4.0)], color="ink", width=1.4)
    cell.arrow((0.1, 2.2), (1.65, 2.2), color=UNIT, width=3.0)
    cell.arrow((4.35, 2.2), (5.9, 2.2), color=UNIT, width=1.0)
    cell.text((3.0, 2.8), "$c$", pos="center")
    cell.segment((1.7, 0.2), (4.3, 0.2), color="ink", width=1.0)
    for x in (1.7, 4.3):
        cell.segment((x, 0.05), (x, 0.35), color="ink", width=1.0)
    cell.text((4.55, 0.2), "$l$", pos="right", gap=0)
    s = 3.4
    area.polygon([(0.3, 0.6), (0.3 + s, 0.6), (0.3 + s, 0.6 + s), (0.3, 0.6 + s)], fill="#F6F4EE", color="muted", width=1.0)
    m = (0.3 + s / 2, 0.6 + s / 2)
    area.circle(m, s * math.sqrt(AREA / math.pi), fill=WHOLE, color="none")
    area.segment((m[0] + 0.32, m[1]), (4.0, m[1]), color=WHOLE, width=0.9)
    area.text((4.1, m[1]), "0.022 nm²", pos="right", gap=0, color=WHOLE)
    area.text((m[0], 0.2), "1 nm", pos="center")
