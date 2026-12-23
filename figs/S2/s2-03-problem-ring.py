"""S2, Chapter 3, fig:bck-problem-ring. The ring of water and ice with a letter in place of each word."""

from _s2 import CM, INK, WORD, Art, ground, page, the_sun
from _s2_03 import COLD, WARM, bend, ice, pot
from _s2_fridge import crystal
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-03-problem-ring", size=(FULL, 3.0), kind="drawing",
        alt="On the left is a bowl with water, on the right a block of ice of the same shape. Arrow A goes over the top from the water to the ice. Arrow B goes "
            "back under them from the ice to the water.")
def problem_ring(c):
    page(c, FULL, 3.0)
    h = CM * 3.0 - 0.05
    ground(c, 0.05, 0.05, 13.41, h)
    pot(Art(c, (2.6, 2.85), 1.35), "bowl")
    ice(Art(c, (10.7, 2.85), 1.35), "bowl")
    bend(c, (3.2, 5.0), (6.7, 6.45), (10.1, 5.1), COLD, 6.0)
    bend(c, (10.1, 2.3), (6.7, 1.0), (3.2, 2.3), WARM, 6.0)
    crystal(Art(c), (6.7, 5.25), 0.62, COLD, 2.6)
    the_sun(Art(c, (6.7, 2.15), 0.55))
    for y, word in ((7.08, "A"), (0.45, "B")):
        c.text((6.7, y), word, size=WORD, color=INK)
