"""T2, Chapter 8, fig:eqs-stage-in-four-machines. The same box as a pot, a tray, a funnel and a tub."""

from _t2 import GREY, MOLECULES, STILL, WATER
from _t2_08 import HEAVY, funnel, page, pot, rect, shirt, tint, tub, words

from chb.figlib import FULL, figure


@figure("t2-08-stage-in-four-machines", size=(FULL, 2.7), kind="apparatus",
        alt="Four sketches side by side. A closed pot with vapour above a liquid. A tray in a tower with a layer of liquid and "
            "bubbles. A funnel with two layers. A tub of water with a shirt in it.")
def views(c):
    page(c, FULL, 2.7)
    for x, name, two in ((1.7, "a pot", "liquid and vapour"), (5.05, "a tray", "liquid and vapour"), (8.4, "a funnel", "two liquids"), (11.75,
            "a tub", "water in and out")):
        words(c, x, 6.35, name)
        words(c, x, 0.55, two, colour="mutedtext")
    pot(c, 0.7, 1.9, 2.0, 3.6, 0.45)
    c.arrow((1.7, 5.5), (1.7, 6.0), color=WATER, width=1.3)
    # the tray
    c.segment((3.85, 1.4), (3.85, 5.7), color="ink", width=1.3)
    c.segment((6.25, 1.4), (6.25, 5.7), color="ink", width=1.3)
    rect(c, 3.85, 3.0, 5.7, 3.9, colour=None, fill=HEAVY, k=0.6)
    for i in range(9):
        c.segment((3.85 + 0.21 * i, 3.0), (3.97 + 0.21 * i, 3.0), color="ink", width=2.0)
    c.segment((5.7, 1.9), (5.7, 4.05), color="ink", width=1.3)
    for x, y, r in ((4.15, 3.25, 0.09), (4.55, 3.5, 0.12), (4.95, 3.3, 0.1), (5.35, 3.55, 0.12), (4.3, 3.75, 0.1), (5.1, 3.75, 0.09)):
        c.circle((x, y), r, color=GREY, width=0.9, fill="#FFFFFF")
    for x in (4.3, 5.2):
        c.arrow((x, 1.9), (x, 2.8), color=WATER, width=1.3)
        c.arrow((x, 4.3), (x, 5.2), color=WATER, width=1.3)
    c.arrow((5.98, 5.3), (5.98, 4.2), color=STILL, width=1.3)
    c.arrow((5.98, 3.0), (5.98, 1.7), color=STILL, width=1.3)
    funnel(c, 8.4, 1.3, 2.1, 4.4, tint(MOLECULES, 0.7), tint(WATER, 0.6))
    tub(c, 10.5, 1.9, 2.5, 2.7, 0.25)
    shirt(c, 11.75, 3.1, 1.5, 0.25)
