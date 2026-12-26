"""T2, Chapter 11, fig:scd-look-here-first. Three ways for water out of a solid: thrown out, pushed out by clean water, and as vapour."""

from _t2 import BACK, HEAT, MAIN, MARK, MOLECULES, WATER, flux, page, words
from _t2_01 import rect
from _t2_11 import bed, drop, grains
from chb.figlib import FULL, figure


@figure("t2-11-look-here-first", size=(FULL, 2.7), kind="drawing",
        alt="A box of wet grains with three doors on its right side. Through the first a liquid is pushed out, through the second "
            "clean water pushes the old liquid out, and through the third vapour leaves with much heat.")
def views(c):
    page(c, FULL, 2.7)
    rect(c, 0.6, 0.7, 4.4, 6.0, colour="ink", width=1.4, layer=MAIN)
    rect(c, 0.6, 0.7, 4.4, 6.0, colour=None, fill=WATER, k=0.75, width=0, layer=BACK)
    grains(c, bed(0.65, 0.72, 4.35, 5.95, 0.36, seed=3), 0.36)
    words(c, 2.5, 6.4, "a wet solid")
    for y, n, name, more, ink in ((5.1, "1", "pushed or thrown out, as a liquid", "costs a little work", WATER), (3.35, "2", "pushed out by clean water", "costs water", MOLECULES),
                                  (1.6, "3", "evaporated into the air", "costs much heat: the dear door", HEAT)):
        rect(c, 4.28, y - 0.45, 4.52, y + 0.45, colour="#FFFFFF", fill="#FFFFFF", k=0, width=1.5, layer=MARK)
        c.circle((5.05, y + 0.72), 0.24, color=ink, width=1.2, fill="#FFFFFF")
        words(c, 5.05, y + 0.72, n, colour=ink)
        words(c, 7.1, y + 0.24, name, pos="right", colour=ink)
        words(c, 7.1, y - 0.24, more, pos="right", colour="mutedtext")
    for k in range(5):
        drop(c, 4.8 + 0.42 * k, 5.05 - 0.02 * k * k, r=0.12)
    c.arrow((4.4, 3.35), (6.7, 3.35), color=MOLECULES, width=2.2)
    flux(c, (4.6, 1.6), (6.7, 1.6), "heat", width=1.8)
