"""T3, Chapter 6, fig:nrj-summary-energy-account. Four machines and a plug, each with the number that decides."""

from itertools import pairwise

from _t3 import (
    ENERGY,
    GREY,
    MASS,
    WATER,
    arrow,
    box,
    dotted_box,
    link,
    page,
    square,
    words,
)
from chb.figlib import FULL, figure


@figure("t3-06-summary-energy-account", size=(FULL, 2.8), kind="drawing",
        alt="A chain of five boxes: warm, stir, part, dry and plug. Under each one the number that decides: warm by the degrees, "
            "stir by the hours, part by the percent of product, dry by the water that is left in the cake, plug by the kilograms "
            "for one kilowatt hour.")
def views(c):
    page(c, FULL, 2.8)
    B = []
    for x, t, ink in ((1.6, "warm", ENERGY), (4.2, "stir", WATER), (6.8, "part", ENERGY), (9.4, "dry", ENERGY)):
        B.append(box(c, x, 4.5, 1.9, 1.0, [t], strong=True))
        arrow(c, [(x, 6.65), (x, 5.03)], "energy", colour=ink, width=1.5)
    for p, q in pairwise(B):
        link(c, p, q, colour=MASS, width=1.2)
    dotted_box(c, 0.35, 3.7, 10.65, 5.3)
    arrow(c, [(10.4, 4.5), (11.4, 4.5)])
    square(c, 11.55, 4.25, 0.5, MASS)
    words(c, 12.55, 4.5, "1 kg", colour=MASS)
    for x, t in ((1.6, ["how many", "degrees, and", "what comes back?"]), (4.2, ["how many", "hours?"]), (6.8, ["how many", "percent of", "product?"]), (9.4, ["how much water", "is left in", "the cake?"])):
        words(c, x, 2.75, t)
    box(c, 11.95, 6.6, 1.7, 0.7, ["plug"], colour=WATER, strong=True)
    c.path([(4.2, 6.6), (4.2, 6.85), (11.08, 6.85)], color=WATER, width=1.3, dash="dashed")
    words(c, 11.95, 5.7, ["which grid,", "which hour?"], colour=WATER)
    words(c, 6.0, 0.8, "one kilogram of dry product, and MJ at every arrow", colour=GREY)
