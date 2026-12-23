"""O1, Chapter 4, fig:psh-check-products. Four steps with their arrows and without their products, for the check questions."""

from _o1_04 import page, state, step, way, words

from chb.figlib import FULL, figure

H = 3.1
CELLS = [("oxonium-and-hydroxide", 1, 0.9, 6.3, 0.95, ()), ("tertiary-alcohol-loses-water", 2, 7.5, 6.3, 0.85, ()),
         ("ammonia-and-chloromethane", 1, 0.9, 2.0, 0.95, (5,)), ("tertiary-alcohol-loses-water", 3, 7.5, 2.0, 0.85, (4,))]


@figure("o1-04-check-draw-the-product", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four steps with arrows and an empty place for the product. A: a hydroxide ion and an oxonium ion, two arrows. B: a carbon "
            "atom with three groups and a water molecule bound to it by an oxygen atom with a plus sign, one arrow from the line "
            "C to O to oxygen. C: ammonia and chloromethane, two arrows. D: water, and a carbon atom with a plus sign beside a CH2 "
            "group with a hydrogen atom, one arrow from water to this hydrogen atom and one from its line to the place between "
            "the two carbon atoms.")
def check(c):
    page(c, FULL, H)
    c.segment((6.75, 0.2), (6.75, 7.7), color="light", width=0.8)
    c.segment((0.2, 4.0), (13.2, 4.0), color="light", width=0.8)
    for (name, k, x, y, b, letters), t in zip(CELLS, "ABCD", strict=True):
        state(c, step(name), k, x, y, bond=b, letters=letters)
        words(c, x - 0.4, y + 1.35, t, "accent")
