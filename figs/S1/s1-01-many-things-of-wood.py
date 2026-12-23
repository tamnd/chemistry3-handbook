"""S1, Chapter 1, fig:cho-many-things-of-wood. One material, four things."""

from _s1 import Art, box, card, page, thing

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-01-many-things-of-wood", size=(FULL, 1.75), kind="drawing",
        alt="Four things of wood, all brown with grain: a spoon, a chair, a door and a table. The knob of the door is of wood too.")
def many_things(c):
    page(c, FULL, 1.75)
    Art(c).shape(box(0.05, 0.05, 13.41, 4.4, 0.3), "#FFF6E3", None)
    for k, n in enumerate(("spoon", "chair", "door", "table")):
        x = 0.35 + 3.24 * k
        thing(card(c, x, 0.3, x + 3.04, 4.15, n), n, "wood")
