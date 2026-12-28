"""T3, Chapter 7, fig:cgr-check-sign-of-a-kilogram. Check question: what do two bookkeepers write for three bags?"""

from _t3 import GREY, MASS, arrow, page, says, tint, words
from _t3_07 import YOUNG, bag, ground

from chb.figlib import FULL, figure


@figure("t3-07-check-sign-of-a-kilogram", size=(FULL, 2.9), kind="drawing",
        alt="Three bags from cane after ten years. One was burned in a plant with a chimney, one lies in a landfill under the "
            "ground, one is still in use. Below each stand two empty lines for bookkeeper A and bookkeeper B.")
def views(c):
    page(c, FULL, 2.9)
    for x, t in ((2.4, "burned in a plant"), (6.73, "in a landfill"), (11.0, "still in use")):
        words(c, x, 6.85, t)
        words(c, x - 1.0, 1.55, "A:", pos="right", colour=YOUNG)
        words(c, x - 1.0, 0.8, "B:", pos="right", colour=MASS)
        c.segment((x - 0.4, 1.4), (x + 1.2, 1.4), width=0.7)
        c.segment((x - 0.4, 0.65), (x + 1.2, 0.65), width=0.7)
    c.polygon([(1.2, 2.6), (3.6, 2.6), (3.6, 4.4), (1.2, 4.4)], fill=tint(GREY, 0.8), color=GREY, width=1.1)
    c.polygon([(2.9, 4.4), (3.3, 4.4), (3.3, 5.6), (2.9, 5.6)], fill=tint(GREY, 0.8), color=GREY, width=1.1)
    arrow(c, [(3.1, 5.7), (3.1, 6.4)], colour=GREY)
    words(c, 2.0, 5.4, "CO₂", pos="right")
    ground(c, 4.9, 8.6, 4.9)
    bag(c, 6.73, 3.0, 1.0)
    words(c, 6.73, 5.6, "under the ground")
    bag(c, 11.0, 2.8, 1.5)
    says(c, 13.2, 0.3, "our three bags, 1 kg each")
