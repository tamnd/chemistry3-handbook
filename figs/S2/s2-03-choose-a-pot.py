"""S2, Chapter 3, fig:bck-choose-a-pot. Five pots with water, and the ice from each pot under it."""

from _s2 import CM, Art, ground, page
from _s2_03 import COLD, bend, ice, pot
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-03-choose-a-pot", size=(FULL, 2.9), kind="drawing",
        alt="Five clear pots with water stand in a row: a bowl, a long box, a thin cup, a pan like a star and a pan like a heart. An arrow goes down from each pot "
            "to its ice. Each block of ice has the shape of its pot.")
def choose_a_pot(c):
    page(c, FULL, 2.9)
    h = CM * 2.9 - 0.05
    ground(c, 0.05, 0.05, 13.41, h)
    for x, kind, s in ((1.6, "bowl", 0.98), (4.4, "box", 0.86), (6.9, "cup", 0.98), (9.2, "star", 1.0), (11.95, "heart", 1.0)):
        lift = 1.0 if kind in ("star", "heart") else 0.0
        pot(Art(c, (x, 4.55 + lift), s), kind)
        ice(Art(c, (x, 0.45 + lift), s), kind)
        bend(c, (x, 4.0), (x, 3.5), (x, 3.0), COLD)
