"""T2, Chapter 1, fig:stw-map-of-part-one. Three fluxes, one rule and the way of five chapters."""

from _t2 import GREY, HEAT, MOLECULES, MOMENTUM, box, flux, link, words
from _t2_01 import page

from chb.figlib import FULL, figure


@figure("t2-01-map-of-part-one", size=(FULL, 2.95), kind="drawing",
        alt="On the left three boxes for the first three chapters: molecules with a dotted arrow, momentum with a plain arrow and "
            "heat with a wavy arrow. All three lead to one box with the rule that a flux is a coefficient times a slope. From there "
            "arrows lead to Chapter 4 and to Chapter 5.")
def views(c):
    page(c, FULL, 2.95)
    rows = ((6.0, "Chapter 1: Why stir?", "molecules", MOLECULES), (3.9, "Chapter 2: syrup on a spoon", "momentum", MOMENTUM), (1.8,
            "Chapter 3: a wall in winter", "heat", HEAT))
    left = [box(c, 2.75, y, 4.7, 1.45, "", colour=ink, strong=k == 0) for k, (y, _, _, ink) in enumerate(rows)]
    for k, (y, name, kind, ink) in enumerate(rows):
        words(c, 2.75, y + 0.35, name)
        flux(c, (1.0, y - 0.3), (2.6, y - 0.3), kind, width=1.6)
        words(c, 2.85, y - 0.3, kind, pos="right", colour=ink)
    mid = box(c, 7.35, 3.9, 2.6, 2.2, ["one rule:", "flux", "= coefficient", "× slope"], colour="ink", strong=True)
    for b in left:
        link(c, b, mid)
    one = box(c, 11.35, 5.6, 3.4, 1.9, ["Chapter 4:", "a drop dries, and", "still air holds back"], colour=MOLECULES)
    two = box(c, 11.35, 2.2, 3.4, 1.9, ["Chapter 5:", "the fluid moves,", "and one curve"], colour=GREY)
    link(c, mid, one)
    link(c, mid, two)
