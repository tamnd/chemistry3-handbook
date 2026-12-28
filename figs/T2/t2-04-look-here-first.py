"""T2, Chapter 4, fig:mfx-look-here-first. The picture behind the chapter: a still layer, a wet side, a dry side and one arrow."""

from _t2 import BACK, FILL, MOLECULES, STILL, WATER, flux, hatch, page, tint, words
from _t2_04 import ROOM, measure, rect

from chb.figlib import FULL, figure


@figure("t2-04-look-here-first", size=(FULL, 2.2), kind="drawing",
        alt="A still layer between a wet side and a dry side. One arrow of molecules goes through it. Above it a straight line "
            "falls from the wet to the dry side.")
def views(c):
    page(c, FULL, 2.2)
    rect(c, 1.4, 1.0, 4.4, 4.6, colour=None, fill=WATER, k=0.7, width=0, layer=BACK)
    hatch(c, 4.4, 1.0, 9.0, 2.6)
    c.polygon([(4.4, 2.6), (9.0, 2.6), (9.0, 4.6), (4.4, 4.6)], color=None, fill=tint(STILL, 0.95), layer=BACK)
    rect(c, 9.0, 1.0, 12.0, 4.6, colour=None, fill=ROOM, k=0.9, width=0, layer=BACK)
    c.segment((4.4, 1.0), (4.4, 4.6), color=STILL, width=0.9)
    c.segment((9.0, 1.0), (9.0, 4.6), color=STILL, width=0.9)
    c.path([(1.4, 4.3), (4.4, 4.3), (9.0, 2.95), (12.0, 2.95)], color=MOLECULES, width=2.0)
    rect(c, 5.0, 1.45, 8.4, 2.15, colour=None, fill="#FFFFFF", k=0.0, width=0, layer=FILL)
    flux(c, (5.1, 1.8), (8.3, 1.8), "molecules", width=1.6)
    words(c, 2.9, 1.8, "wet side")
    words(c, 10.5, 1.8, "dry side")
    words(c, 6.7, 5.0, "a still layer", colour=STILL)
    words(c, 6.6, 3.05, "the slope", pos="center", colour=MOLECULES)
    measure(c, (4.4, 0.65), (9.0, 0.65), "", colour="ink")
    c.text((6.7, 0.65), r"$\delta$", pos="below", gap=3)
