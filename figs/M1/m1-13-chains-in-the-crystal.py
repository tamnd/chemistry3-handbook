"""M1, Chapter 13, fig:hrd-chains-in-the-crystal. The zigzag of polyethylene from the side, and the chains from their end."""

import math

from _m1_13 import CRYSTAL, FILL, MARK, TWO, chain, page, tint, words

from chb.figlib import FULL, figure


STEP, ANGLE, DENSITY = 0.154, 109.5, 1.000                                   # nm, degrees, g/cm3
UNIT_NM = 2 * STEP * math.sin(math.radians(ANGLE / 2))
AREA = 28.054 / 6.02214e23 / DENSITY * 1e21 / UNIT_NM
assert round(UNIT_NM, 2) == 0.25 and round(AREA, 3) == 0.185


@figure("m1-13-chains-in-the-crystal", size=(FULL, 2.5), kind="crystal",
        alt="Left: four zigzag chains of carbon atoms side by side, with 0.25 nanometres marked from one carbon atom to the next but one. Right: the same chains seen from their ends as short strokes "
            "in a regular pattern, with one place of 0.185 square nanometres shaded.")
def crystal(c):
    page(c, FULL, 2.5)
    for k in range(4):
        y = 1.35 + 0.95 * k
        pts = [(0.5 + 0.8 * i, y + (0.42 if i % 2 else 0)) for i in range(8)]
        c.path(pts, color=CRYSTAL, width=1.6)
        for p in pts:
            c.circle(p, 0.13, fill=CRYSTAL, color=CRYSTAL, width=0.6, layer=MARK)
    c.brace((3.7, 1.15), (2.1, 1.15), color="ink")
    words(c, 2.9, 0.45, "0.25 nm")
    words(c, 3.3, 5.9, "from the side")
    a, b = 0.74 * 2.6, 0.50 * 2.6                                            # two chains stand in a field of 0.74 times 0.50 nm
    assert abs(0.74 * 0.50 / 2 - AREA) < 0.001
    x0, y0 = 8.3, 1.2
    for i in range(6):
        for j in range(4 - i % 2):
            x, y = x0 + i * a / 2, y0 + (j + 0.5 * (i % 2)) * b
            w = math.radians(45 if i % 2 == 0 else -45)
            if (i, j) == (2, 1):
                c.polygon([(x - a / 4, y - b / 2), (x + a / 4, y - b / 2), (x + a / 4, y + b / 2), (x - a / 4, y + b / 2)], fill=tint(TWO, 0.75), color=TWO, width=1.0, layer=FILL)
            c.segment((x - 0.2 * math.cos(w), y - 0.2 * math.sin(w)), (x + 0.2 * math.cos(w), y + 0.2 * math.sin(w)), color=CRYSTAL, width=3.0)
    words(c, x0 + 5 * a / 4, 0.3, "one chain takes 0.185 nm²", TWO)
    words(c, x0 + 5 * a / 4, 5.9, "along the chains")
