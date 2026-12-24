"""P7, Chapter 2, fig:sit-opening-pile. Four pairs, one meter, and what it would say at each copper."""

from _p7 import COPPER, STRUT, WATER, ZINC, page
from _p7_02 import dial, slab

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
H = 0.36


@figure("p7-02-opening-pile", size=(FULL, 2.55), kind="apparatus",
        alt="A pile of four pairs. Each pair has a zinc strip below, wet paper on it and a copper strip on top. A meter for volts "
            "is joined to the lowest zinc and to the highest copper. Lines from the four coppers lead to the readings 0.8, 1.6, "
            "2.4 and 3.2 volts.")
def pile(c):
    page(c, FULL, 2.55)
    x0, x1, y = 4.6, 8.4, 0.35
    first = y
    for k in range(4):
        slab(c, x0 - 0.5, x1, y, y + H, ZINC, "zinc" if k == 0 else "")
        slab(c, x0, x1, y + H, y + 2 * H, WATER, "wet paper" if k == 0 else "", light=0.72)
        slab(c, x0, x1 + 0.5, y + 2 * H, y + 3 * H, COPPER, "copper" if k == 0 else "")
        level = y + 2.5 * H
        c.segment((x1 + 0.6, level), (x1 + 1.5, level), color="muted", width=0.8, dash="dashed")
        c.text((x1 + 1.6, level), f"{0.8 * (k + 1):.1f} V", pos="right", gap=1)
        y += 3 * H + 0.05
    top = y - 0.05 - H / 2
    ph.wire(c, [(x0 - 0.5, first + H / 2), (2.1, first + H / 2), (2.1, (first + top) / 2 - 0.45)])
    ph.wire(c, [(x0, top), (2.1, top), (2.1, (first + top) / 2 + 0.45)])
    dial(c, 2.1, (first + top) / 2, "", 0.45)
    c.text(((x0 + x1) / 2, top + 0.3), STRUT + "four pairs", pos="above", gap=2)
    c.text((x1 + 1.6, top + 0.3), STRUT + "invented readings", pos="above", gap=2)
