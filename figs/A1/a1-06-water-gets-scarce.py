"""A1, Chapter 6, fig:act-scarce. The water molecules for one plus ion and one minus ion at three strengths, counted."""

import numpy as np
from _a1_01 import places
from _a1_06 import STRUT, WATER, ion, page, panel, water

from chb.figlib import FULL, figure

MOL = 55.508                             # mol of water in one kilogram
COUNT = [MOL / m for m in (0.1, 1.0, 6.144)]
assert [round(n) for n in COUNT] == [555, 56, 9]


@figure("a1-06-water-gets-scarce", size=(FULL, 2.3), aspect="auto", kind="particles",
        alt="Three fields, each with one plus ion and one minus ion. At 0.1 mol/kg fifty-six large spots of ten water molecules each fill the field, at 1 mol/kg fifty-six single molecules, at 6.1 "
            "mol/kg only nine.")
def scarce(c):
    page(c, FULL, 2.3)
    for k, (salt, n, words) in enumerate((("0.1", 56, "555 water molecules"), ("1", 56, "56 water molecules"), ("6.1", 9, "9 water molecules"))):
        x0 = 0.1 + 4.48 * k
        x1, y0, y1 = x0 + 4.3, 0.75, 5.05
        panel(c, x0, y0, x1, y1)
        m, h = (x0 + x1) / 2, (y0 + y1) / 2
        pair = ((m - 0.75, h + 0.3, 1), (m + 0.75, h - 0.3, -1)) if k < 2 else ((m - 0.42, h + 0.1, 1), (m + 0.42, h - 0.1, -1))
        size = 0.19 if k == 0 else 0.12
        free = lambda x, y, p=pair, s=size: all(np.hypot(x - a, y - b) > 0.34 + s for a, b, _ in p)
        if k < 2:
            for x, y in places(n, free, (x0 + 0.28, y0 + 0.28, x1 - 0.28, y1 - 0.28), 0.4 if k == 0 else 0.38, 1 + k):
                water(c, x, y, size)
        else:
            for a in range(9):
                t = np.radians(12 + 40 * a)
                x, y = m + 0.95 * np.cos(t), h + 0.56 * np.sin(t)
                water(c, x, y, size)
        for a, b, z in pair:
            ion(c, a, b, z, 0.32, width=1.4)
        c.text((m, 5.42), STRUT + f"{salt} mol/kg")
        c.text((m, 0.35), STRUT + words, color="mutedtext")
    c.circle((0.48, 5.42), 0.19, n=20, fill=WATER, color="#3B6E91", width=0.45)
    c.text((0.74, 5.42), "10", pos="right", gap=1, color="mutedtext")
