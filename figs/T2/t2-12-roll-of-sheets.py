"""T2, Chapter 12, fig:mbr-roll-of-sheets. A spiral module from its end, and one pocket of it laid flat."""

import math

from _t2 import BACK, FILL, GREY, MARK, MOLECULES, STILL, WATER, hatch, page, tint, words
from _t2_12 import spiral

from chb.figlib import FULL, figure


@figure("t2-12-roll-of-sheets", size=(FULL, 3.0), kind="apparatus",
        alt="On the left a module seen from its end: a tube in the middle and sheets that wind around it. On the right a piece of "
            "the sheets laid flat: a net with sea water, a membrane, a net with fresh water and a second membrane. The fresh water "
            "runs to the tube.")
def views(c):
    page(c, FULL, 3.0)
    x, y = 3.0, 4.2
    c.circle((x, y), 2.35, color="ink", width=1.6, fill=tint(GREY, 0.93), layer=BACK)
    for s, ink, w in ((0.0, WATER, 1.6), (math.pi / 2, STILL, 1.0), (math.pi, MOLECULES, 1.6), (3 * math.pi / 2, STILL, 1.0)):
        spiral(c, x, y, 0.42, 2.2, 3.0, start=s, color=ink, width=w)
    c.circle((x, y), 0.36, color="ink", width=1.2, fill="white", layer=MARK)
    words(c, 3.0, 1.3, "the module from its end")
    c.segment((x + 0.05, y + 0.3), (3.0, 6.88), color=GREY, width=0.5, layer=MARK)
    words(c, 3.0, 7.1, "tube for the fresh water", colour=MOLECULES)
    # laid flat
    a, b = 7.0, 12.9
    hatch(c, a, 5.0, b, 5.25, step=0.16)
    hatch(c, a, 3.35, b, 3.6, step=0.16)
    for yy, ink in ((5.75, WATER), (4.3, MOLECULES)):
        for i in range(15):
            u = a + 0.2 + 0.39 * i
            for s in (-0.22, 0.22):
                c.circle((u + (0.19 if s > 0 else 0), yy + s), 0.055, fill=GREY, color=GREY, width=0.3, layer=FILL)
    c.arrow((a, 5.75), (b, 5.75), color=WATER, width=1.8)
    c.arrow((b, 4.3), (a, 4.3), color=MOLECULES, width=1.8)
    for i in range(4):
        c.arrow((a + 1.1 + 1.35 * i, 5.55), (a + 1.1 + 1.35 * i, 4.5), color=WATER, width=1.1)
        c.arrow((a + 1.1 + 1.35 * i, 2.85), (a + 1.1 + 1.35 * i, 4.1), color=WATER, width=1.1)
    words(c, a, 6.35, "sea water between two pockets", pos="right", colour=WATER)
    words(c, a, 2.4, "sea water on the other side", pos="right", colour=WATER)
    words(c, a, 1.8, "in the pocket: fresh water, to the tube", pos="right", colour=MOLECULES)
    words(c, a, 1.2, "hatched: the two membranes", pos="right", colour=STILL)
    words(c, 9.95, 7.1, "one pocket, laid flat")
