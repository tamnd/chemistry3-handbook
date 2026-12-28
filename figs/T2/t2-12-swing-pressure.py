"""T2, Chapter 12, fig:mbr-swing-pressure. Two beds in a swing of the pressure, before and after the change."""

from _t2 import GREY, MOLECULES, WATER, page, words
from _t2_12 import CARBON, bed, first, held

from chb.figlib import FULL, figure


@figure("t2-12-swing-pressure", size=(FULL, 2.9), kind="drawing",
        alt="Two beds side by side, drawn twice. First the left bed has full pressure and cleans the gas while the right bed is "
            "open to low pressure and gives its gas back. Then the two change their work.")
def views(c):
    page(c, FULL, 2.9)
    for x, left in ((0.9, True), (7.8, False)):
        for i, a in enumerate((x, x + 2.6)):
            on = left == (i == 0)
            bed(c, a + 0.2, 2.3, a + 1.6, 4.9, (lambda s: 1.0 if s < 0.55 else 0.15) if on else (lambda s: 0.45 if s < 0.5 else 0.1), r=0.13)
            ink = MOLECULES if on else GREY
            if on:
                c.arrow((a + 0.9, 1.35), (a + 0.9, 2.2), color=CARBON, width=1.8)
                c.arrow((a + 0.9, 5.0), (a + 0.9, 5.85), color=WATER, width=1.8)
                words(c, a + 0.9, 6.15, "clean gas", colour=WATER)
                words(c, a + 0.9, 0.98, "mixture", colour=CARBON)
                words(c, a + 0.9, 0.5, "high pressure", colour="mutedtext")
            else:
                c.arrow((a + 0.9, 2.2), (a + 0.9, 1.35), color=MOLECULES, width=1.8)
                words(c, a + 0.9, 0.98, "held gas", colour=MOLECULES)
                words(c, a + 0.9, 0.5, "low pressure", colour="mutedtext")
                c.segment((a + 0.6, 5.1), (a + 1.2, 5.1), color="ink", width=2.2)
                words(c, a + 0.9, 5.5, "shut")
    words(c, 3.1, 6.95, "first")
    words(c, 10.0, 6.95, "then")
    c.arrow((6.05, 3.6), (7.25, 3.6), color="ink", width=1.6)
