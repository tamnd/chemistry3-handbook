"""A3, Chapter 11: other ion at the wall."""

from _a3_11 import ANALYTE, DISTURB, GLASS, WATER, ion, other, page, tint, words
from chb.figlib import FULL, figure


@figure("a3-11-other-ion-at-the-wall", size=(FULL, 2.7), aspect="auto", kind="particles",
        alt="The skin of the glass with ten places in a row. Eight hold a blue hydrogen ion, one is empty, and one holds an orange "
            "sodium ion with hatching that is too large for it. Above it is the solution with many sodium ions and few hydrogen "
            "ions. Below it the glass and a wire that reads one charge like the other.")
def other_ion_at_the_wall(c):
    page(c, FULL, 2.7)
    c.polygon([(0.5, 2.5), (13.0, 2.5), (13.0, 6.2), (0.5, 6.2)], fill=WATER, color=None, layer=0)
    c.polygon([(0.5, 1.2), (13.0, 1.2), (13.0, 2.6), (0.5, 2.6)], fill=tint(GLASS, 0.65), color=GLASS, width=1.2, layer=1)
    for k in range(10):
        x = 1.3 + 1.21 * k
        c.circle((x, 2.6), 0.33, fill="white" if k in (3, 6) else tint(ANALYTE, 0.8), color=GLASS, width=1.2, layer=2)
        if k == 6:
            other(c, x, 2.72, 0.32)
        elif k != 3:
            ion(c, x, 2.6, 0.2)
    for p in ((1.2, 5.2), (2.6, 4.2), (3.8, 5.5), (5.1, 4.5), (6.5, 5.4), (7.7, 4.4), (9.0, 5.5), (10.2, 4.6), (11.4, 5.4), (12.4, 4.3)):
        other(c, *p, 0.3)
    ion(c, 4.4, 3.6, 0.2)
    ion(c, 11.4, 3.8, 0.2)
    words(c, 6.75, 1.65, "the glass: one plus is like the other")
    ion(c, 1.3, 0.6, 0.2)
    words(c, 1.65, 0.6, "hydrogen ion", ANALYTE, "right")
    other(c, 5.4, 0.6, 0.26)
    words(c, 5.85, 0.6, "sodium ion, in the wrong place", DISTURB, "right")
