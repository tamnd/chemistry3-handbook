"""F2, Chapter 13, fig:was-kitchen. Cleaning products behind doors with locks; the bleach stands in a cupboard of its own."""

from _f2_01 import HOT, WOOD
from _f2_13_store import ACID, GOOD, OXIDIZER, SOLID, STEEL, bottle, pot, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"


def door(c, x, top):
    """An open door, hinged at x, with a lock on it."""
    c.polygon([(x, 0.4), (x + 0.85, 0.15), (x + 0.85, top + 0.25), (x, top)], fill=tint(WOOD, 0.75), color=WOOD, width=1.6)
    y = 0.5 * top + 0.1
    c.rounded_rect(x + 0.4, y, x + 0.76, y + 0.36, 0.04, fill=STEEL, color=None)
    c.path([(x + 0.47, y + 0.36), (x + 0.47, y + 0.58), (x + 0.69, y + 0.58), (x + 0.69, y + 0.36)], color=STEEL, width=1.8)


@figure("f2-13-kitchen-cupboard", size=(FULL, 2.6), kind="drawing",
        alt="Two cupboards that stand apart, each with a door and a lock. In the left one stands only a bottle of bleach. Its label says: do not use together with other products. In the right one stand a limescale "
            "remover with an acid, dish soap, washing powder and a window cleaner with ammonia.")
def cupboard(c):
    c.view(0, 13.4, 0, 5.68)
    c.polygon([(0.2, 0.4), (2.4, 0.4), (2.4, 3.3), (0.2, 3.3)], fill=tint(WOOD, 0.9), color=WOOD, width=2.2)
    door(c, 2.45, 3.3)
    c.polygon([(4.5, 0.4), (12.3, 0.4), (12.3, 3.3), (4.5, 3.3)], fill=tint(WOOD, 0.9), color=WOOD, width=2.2)
    door(c, 12.35, 3.3)
    bottle(c, 1.3, 0.5, ["bleach"], OXIDIZER, w=1.3, h=2.2, level=0.0)
    c.rounded_rect(4.5, 3.75, 11.6, 5.55, 0.05, fill="white", color=OXIDIZER, width=1.1)
    c.path([(4.5, 4.6), (2.2, 4.6), (2.2, 1.3), (2.03, 1.3)], color=OXIDIZER, width=0.9)
    words(c, 4.7, 5.25, r"\textbf{Warning!}", pos="right", color=HOT)
    words(c, 4.7, 4.82, ["Do not use together with other products.", "May release dangerous gases (chlorine)."], pos="right", step=0.38, size="scriptsize")
    words(c, 4.7, 4.0, "words from the label", pos="right", color="muted", size="scriptsize")
    for x, name, colour, kind in ((5.55, ["limescale", "remover"], ACID, bottle), (7.45, ["dish", "soap"], STEEL, bottle), (9.35, ["washing", "powder"], SOLID, pot), (11.25, ["window", "cleaner"], GOOD, bottle)):
        if kind is pot:
            pot(c, x, 0.5, name, colour, w=1.4, h=1.75)
        else:
            bottle(c, x, 0.5, name, colour, w=1.3, h=2.1, level=0.0)
