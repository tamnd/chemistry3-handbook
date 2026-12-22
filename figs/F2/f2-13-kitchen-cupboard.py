"""F2, Chapter 13, fig:was-kitchen. Cleaning products behind a door with a lock; the bleach stands apart."""

from _f2_01 import HOT, WOOD
from _f2_13_store import ACID, GOOD, OXIDIZER, SOLID, STEEL, bottle, pot, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-13-kitchen-cupboard", size=(0.88 * FULL, 2.75), kind="drawing",
        alt="An open cupboard with two boards and a door with a lock. Above, in a box of its own, stands a bottle of bleach. Its label says: do not use together with other products. Below, away from it, stand a limescale "
            "remover with an acid, a window cleaner with ammonia, washing powder and dish soap. The lock keeps a small child out.")
def cupboard(c):
    c.view(0, 11.79, 0.05, 6.05)
    c.polygon([(0.4, 0.4), (8.6, 0.4), (8.6, 5.7), (0.4, 5.7)], fill=tint(WOOD, 0.9), color=WOOD, width=2.2)
    c.polygon([(8.65, 0.4), (10.1, 0.1), (10.1, 6.0), (8.65, 5.7)], fill=tint(WOOD, 0.75), color=WOOD, width=1.6)
    c.segment((0.4, 2.95), (8.6, 2.95), color=WOOD, width=2.0)
    c.rounded_rect(9.55, 2.85, 9.95, 3.25, 0.04, fill=STEEL, color=None)
    c.path([(9.62, 3.25), (9.62, 3.5), (9.88, 3.5), (9.88, 3.25)], color=STEEL, width=2.0)
    words(c, 10.35, 3.2, "a lock", pos="right", color=GOOD)
    c.segment((10.3, 3.2), (10.0, 3.15), color=GOOD, width=0.8)
    bottle(c, 1.65, 3.1, ["bleach"], OXIDIZER, w=1.3, h=2.2, level=0.0)
    c.path([(0.75, 4.2), (0.75, 3.05), (2.55, 3.05), (2.55, 4.2)], color=STEEL, width=2.4)
    c.rounded_rect(3.0, 3.25, 8.35, 5.3, 0.05, fill="white", color=OXIDIZER, width=1.1)
    c.segment((3.0, 4.35), (2.38, 4.1), color=OXIDIZER, width=0.9)
    words(c, 3.2, 4.95, r"\textbf{Warning!}", pos="right", color=HOT)
    words(c, 3.2, 4.55, ["Do not use together with other", "products. May release dangerous", "gases (chlorine)."], pos="right", step=0.36, size="scriptsize")
    words(c, 3.2, 3.48, "words from the label", pos="right", color="muted", size="scriptsize")
    for x, name, colour, kind in ((1.5, ["limescale", "remover"], ACID, bottle), (3.55, ["window", "cleaner"], GOOD, bottle), (5.6, ["washing", "powder"], SOLID, pot), (7.6, ["dish", "soap"], STEEL, bottle)):
        if kind is pot:
            pot(c, x, 0.5, name, colour, w=1.4, h=1.75)
        else:
            bottle(c, x, 0.5, name, colour, w=1.3, h=2.1, level=0.0)
