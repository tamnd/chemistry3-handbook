"""T3, Chapter 12, fig:gwr-check-repeat-or-not. Three changes, each from the old thing above to the new one below. The answers stand in the solutions."""

from _t3 import FILL, GONE, GREY, WATER, arrow, page, tint, words
from _t3_12 import bisphenol, tail

from chb.figlib import FULL, figure


@figure("t3-12-check-repeat-or-not", size=(FULL, 3.0), kind="drawing",
        alt="Three panels with an arrow down in each. 1: bisphenol A becomes bisphenol S, only the bridge changes. 2: a soap tail "
            "with four branches becomes a straight tail. 3: a slip with a coating that darkens becomes a slip that is printed with "
            "a pigment.")
def views(c):
    page(c, FULL, 3.0)
    for k, x in enumerate((2.25, 6.75, 11.2)):
        words(c, x, 7.25, f"change {k + 1}", colour="mutedtext")
        arrow(c, [(x, 4.55), (x, 3.65)], colour="ink")
        if k:
            c.segment((x - 2.22, 0.5), (x - 2.22, 7.3), color="light", width=0.8)
    bisphenol(c, 2.25, 5.75, "A", 0.36)
    bisphenol(c, 2.25, 2.35, "S", 0.36)
    words(c, 2.25, 1.0, "in the slip from the till", colour="mutedtext")
    for y, br in ((5.75, (2, 4, 6, 8)), (2.35, ())):
        pts = tail(c, 5.35, y, 11, step=0.3, rise=0.1, branches=br, width=1.4)
        c.circle((pts[0][0] - 0.2, pts[0][1]), 0.17, fill=tint(WATER, 0.5), color=WATER, layer=FILL)
    words(c, 6.75, 1.0, "the tail of a soap", colour="mutedtext")
    for y, coat in ((6.0, True), (2.4, False)):
        c.polygon([(10.4, y - 0.85), (12.0, y - 0.85), (12.0, y + 0.85), (10.4, y + 0.85)], fill=tint(GONE, 0.8) if coat else "white", color=GREY, width=1, layer=FILL)
        for i in range(5):
            c.segment((10.6, y + 0.55 - 0.27 * i), (11.8 - 0.22 * (i % 3), y + 0.55 - 0.27 * i), color="ink", width=1.6)
    words(c, 11.2, 4.88, "coating that darkens", colour="mutedtext")
    words(c, 11.2, 1.0, "pigment on paper", colour="mutedtext")
