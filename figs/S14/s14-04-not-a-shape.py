"""S14, Chapter 4, fig:shr-not-a-shape. One Lewis structure of water, drawn in three ways."""

from _s14_04 import WATER, Dots, draw, page, words
from chb.figlib import WIDE, figure

LINE = Dots([("O", 0, 0), ("H", -1, 0), ("H", 1, 0)], WATER.bonds, WATER.lone)
CORNER = Dots([("O", 0, 0), ("H", 0, -1), ("H", 1, 0)], WATER.bonds, WATER.lone)
assert LINE.full and CORNER.full


@figure("s14-04-not-a-shape", size=(WIDE, 1.05), aspect="auto", kind="drawing",
        alt="Water three times: with the two hydrogen atoms in a straight line, at a right angle, and bent downward. Each time oxygen "
            "has two lines and two lone pairs. Between the drawings stands the word same.")
def not_a_shape(c):
    page(c, WIDE, 1.05)
    draw(c, LINE, (1.75, 1.3), bond=1.0)
    draw(c, CORNER, (5.1, 1.75), bond=1.0)
    draw(c, WATER, (9.0, 1.75), bond=1.0)
    for x in (3.75, 7.2):
        words(c, (x, 1.3), "same as", "mutedtext")
