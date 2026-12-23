"""E1, Chapter 10, fig:glu-peel-and-shear. A strip of tape that is lifted at its end, and one that is pulled flat."""

import math

from _e1_10 import GLUE_EDGE, WATER, area, page, tint, words

from chb.figlib import FULL, MAIN, figure

LOAD = "#B91C1C"


def dark(c, x0, x1, y0, y1):
    area(c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], LOAD, None, layer=MAIN)


@figure("e1-10-peel-and-shear", size=(FULL, 2.75), kind="drawing",
        alt="Two tapes on glass, each from the side and from above. Left, peel: the right end of the tape is lifted, and an arrow points up. Only a narrow stripe at the place where the tape leaves the "
            "glass is dark. Right, shear: an arrow pulls the tape flat to the right, and the whole area on the glass is dark.")
def pulls(c):
    page(c, FULL, 2.75)
    for x, peel in ((0.2, True), (7.2, False)):
        area(c, [(x, 3.35), (x + 6.1, 3.35), (x + 6.1, 3.75), (x, 3.75)], tint(WATER, 0.75), "ink", 0.8)
        a, b = x + 0.6, x + 3.6
        if peel:
            way = [(a, 3.89), (b, 3.89)] + [(b + 1.35 * math.sin(math.radians(t)), 3.89 + 1.35 * (1 - math.cos(math.radians(t)))) for t in range(6, 85, 6)]
            c.path(way, color=GLUE_EDGE, width=5.0)
            dark(c, b - 0.03, b + 0.15, 3.76, 3.98)
            q = way[-1]
            c.arrow((q[0] + 0.02, q[1] + 0.1), (q[0] + 0.05, q[1] + 1.0), color="ink", width=1.8)
            words(c, x + 1.9, 5.6, ["peel: the end", "is lifted"])
        else:
            c.path([(a, 3.96), (b + 1.3, 3.96)], color=GLUE_EDGE, width=5.0)
            dark(c, a, b, 3.76, 3.88)
            c.arrow((b + 1.4, 3.96), (b + 2.45, 3.96), color="ink", width=1.8)
            words(c, x + 2.6, 5.6, ["shear: it is pulled", "flat along the glass"])
        area(c, [(x, 0.95), (x + 6.1, 0.95), (x + 6.1, 2.75), (x, 2.75)], tint(WATER, 0.75), "ink", 0.8)
        area(c, [(a, 1.35), (b, 1.35), (b, 2.35), (a, 2.35)], "#FDE9C8", GLUE_EDGE, 1.0, MAIN)
        if peel:
            dark(c, b - 0.12, b, 1.35, 2.35)
        else:
            dark(c, a + 0.04, b - 0.04, 1.39, 2.31)
        words(c, x + 0.05, 3.03, "from above", pos="right", gap=0, size="footnotesize")
        words(c, x + 3.05, 0.45, "a line carries" if peel else "the whole area carries")
