"""F7, Chapter 14, fig:flx-two-places. The shape of phosphorus pentafluoride from the side and from above."""

from _f7_14 import BLUE, ORANGE, around, five, mark, page

from chb.figlib import FULL, figure

FILLS = (ORANGE, ORANGE, BLUE, BLUE, BLUE)


@figure("f7-14-two-places-in-pf5", size=(FULL, 2.7), kind="molecule-3d",
        alt="Phosphorus pentafluoride twice. From the side: atoms 1 and 2 stand above and below on the axis, and 3, 4 and 5 stand round the middle in a flat triangle. From above: atom 1 hides the middle, and 3, 4 and 5 follow each other against the clock.")
def places(c):
    page(c, FULL, 2.7)
    five(c, (24, 16, 1.25, (2.7, 3.65)), fills=FILLS, r=0.32)
    for y, fill, word in ((5.6, ORANGE, "on the axis"), (5.0, BLUE, "in the triangle")):
        c.circle((5.25, y), 0.15, fill=fill, color="ink", width=0.7)
        c.text((5.55, y), word, size="small", pos="right", gap=0)
    five(c, (-90, 90, 1.25, (10.4, 3.65)), fills=FILLS, r=0.32)
    around(c, (10.4, 3.65), 2.45, 5, 50)
    c.text((2.7, 0.65), "from the side", size="small")
    c.text((10.4, 0.65), "from above", size="small")
    mark(c, (12.7, 1.4), 3)
