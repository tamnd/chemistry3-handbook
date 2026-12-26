"""P7, Chapter 9, fig:way-still-layer. Water that flows past a metal, and the simple picture of a still layer."""

import math

from _p7 import GREY, STRUT, WATER, page, tint
from _p7_09 import BACK, PARTNER, metal, water

from chb.figlib import FULL, figure


@figure("p7-09-still-layer", size=(FULL, 2.75), kind="drawing",
        alt="Two pictures of water above a metal floor. Left, the real flow: arrows to the right that are very short near the metal and longer farther out. Right, the simple picture: a layer without "
            "arrows on the metal, with the thickness delta, in which a line shows the concentration rising from zero to full; above it mixed water with equal arrows.")
def still(c):
    page(c, FULL, 2.75)
    base, top = 1.75, 6.5
    for x0 in (0.4, 7.0):
        metal(c, x0, base - 0.45, x0 + 6.0, base)
        c.text((x0 + 3.0, 0.75), STRUT + ("the real flow" if x0 < 1 else "the simple picture"))
        c.text((x0 + 0.2, base - 0.22), STRUT + "metal", pos="right", gap=0)
    water(c, 0.4, base, 6.4, top)
    for k in range(8):
        y = base + 0.3 + 0.58 * k
        c.arrow((1.0, y), (1.0 + 0.22 + 4.2 * (1 - math.exp(-((k / 3.2) ** 1.4))), y), color=WATER, width=1.5)
    edge = base + 1.7
    c.path([(7.0, base), (13.0, base), (13.0, edge), (7.0, edge)], closed=True, color=None, fill=tint(WATER, 0.93), layer=BACK)
    water(c, 7.0, edge, 13.0, top, 0.8)
    c.segment((7.0, edge), (13.0, edge), color=GREY, width=1.0, dash="dashed")
    for y in (edge + 0.55, edge + 1.3, edge + 2.05):
        c.arrow((7.3, y), (9.9, y), color=WATER, width=1.5)
    c.arrow((7.55, base), (7.55, edge), color="ink", width=1.0, both=True)
    c.text((7.6, (base + edge) / 2), r"$\delta$", pos="right", gap=2)
    c.text((8.15, (base + edge) / 2), STRUT + "still", pos="right", gap=0)
    c.text((8.6, top - 0.35), STRUT + "mixed")
    c.path([(10.5, base), (12.3, edge), (12.3, top - 0.15)], color=PARTNER, width=2.3)
    c.text((12.2, (edge + top) / 2 + 0.2), STRUT + "partner", pos="left", gap=0, color=PARTNER)
