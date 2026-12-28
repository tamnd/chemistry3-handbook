"""T3, Chapter 6, fig:nrj-electron-without-a-partner. Two electrons from zinc and from a wire."""

from _t3 import (
    GONE,
    GREY,
    MARK,
    MASS,
    WATER,
    arrow,
    block,
    box,
    heap,
    page,
    ruler,
    words,
)
from _t3_06 import rect
from chb.figlib import FULL, figure


@figure("t3-06-electron-without-a-partner", size=(FULL, 3.0), kind="drawing",
        alt="Two rows. Above, zinc goes into a box with the words two electrons, one kilogram of product leaves as ten grey "
            "squares, and below the box lies a heap of nine ochre squares, zinc chloride. Below, a wire with a plug goes into the "
            "same box, the same ten squares leave, and the place for the heap is empty.")
def views(c):
    page(c, FULL, 3.0)
    if round(1000 / 150 * 136.28) != 909 or round(1000 / 150 * 65.38) != 436:
        raise ValueError("the zinc of the text")
    for y in (5.45, 1.95):
        box(c, 5.2, y, 3.0, 1.1, ["two electrons", "for each molecule"], strong=True)
        arrow(c, [(6.75, y), (7.5, y)])
        block(c, 7.6, y - 0.3, 1.0, 0.1, 0.3, 5, MASS)
        words(c, 8.35, y - 0.65, "1 kg", colour=MASS)
    words(c, 1.0, 6.3, "zinc 0.44 kg", colour=MASS)
    block(c, 0.55, 5.15, 0.436, 0.1, 0.3, 3, MASS)
    arrow(c, [(1.7, 5.45), (3.65, 5.45)])
    arrow(c, [(5.2, 4.85), (5.2, 4.0), (9.9, 4.0), (9.9, 4.55), (10.35, 4.55)], "gone")
    heap(c, 11.4, 4.35, 0.909, 0.1, 0.3)
    words(c, 11.4, 3.9, "zinc chloride 0.91 kg", colour=GONE)
    rect(c, 0.5, 1.6, 1.2, 2.3, "ink", None, width=1.3)
    for x in (0.72, 0.98):
        c.circle((x, 1.95), 0.05, fill="ink", color="ink", layer=MARK)
    c.path([(1.2, 1.95), (1.9, 1.95), (2.3, 2.25), (2.8, 1.65), (3.2, 1.95), (3.68, 1.95)], color=WATER, width=2.0)
    words(c, 1.9, 1.2, "from the socket", colour=WATER)
    c.segment((10.4, 1.65), (12.4, 1.65), color=GREY, width=0.8)
    words(c, 11.4, 1.2, "nothing", colour=GONE)
    ruler(c, 8.6, 0.35, "100 g")
