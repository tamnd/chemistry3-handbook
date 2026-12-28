"""T3, Chapter 6, fig:nrj-check-colour-or-yield. Three bars without numbers."""

from _t3 import page, words
from _t3_06 import bar, lamp
from chb.figlib import FULL, figure


@figure("t3-06-check-colour-or-yield", size=(FULL, 2.2), kind="drawing",
        alt="Three lying bars: today, first offer, second offer. The bar of the first offer is half as long as the one of today. "
            "The bar of the second offer is seven tenths as long.")
def views(c):
    page(c, FULL, 2.2)
    for t, v, y in (("today", lamp(0.1, 0.5), 4.5), ("first offer", lamp(0.2, 0.5), 3.4), ("second offer", lamp(0.1, 0.7), 2.3)):
        words(c, 3.3, y, t, pos="left")
        bar(c, 3.5, y, v, 1.08, 0.6, "current")
    c.segment((3.5, 1.8), (3.5, 5.0), color="ink", width=1.1)
    words(c, 8.0, 1.2, "kilowatt hours for 1 kg")
