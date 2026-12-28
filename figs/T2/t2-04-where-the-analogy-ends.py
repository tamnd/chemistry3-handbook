"""T2, Chapter 4, fig:mfx-where-the-analogy-ends. Four differences between heat and molecules, as a table."""

from _t2 import BACK, COLOUR, STILL, flux, page, words
from _t2_04 import rect

from chb.figlib import FULL, figure

ROWS = (("one temperature at each place", "one concentration for each substance"),
        ("nothing is made on the way", "molecules can react on the way"),
        ("the gas stays where it is", "what walks is the gas itself"),
        ("equal on both sides of a boundary", "a jump at a boundary"))


@figure("t2-04-where-the-analogy-ends", size=(FULL, 2.5), kind="drawing",
        alt="A table with two columns, heat and molecules. Heat has one temperature at each place, molecules one concentration for "
            "each substance. Heat cannot react here, molecules can. Heat walks through a gas that stays, molecules move the gas. At "
            "a boundary the temperature is equal, and the concentration jumps.")
def views(c):
    page(c, FULL, 2.5)
    for x, kind, name in ((0.9, "heat", "heat"), (7.1, "molecules", "molecules")):
        c.rounded_rect(x, 0.25, x + 6.0, 5.95, 0.15, color=COLOUR[kind], width=1.1)
        flux(c, (x + 0.35, 5.45), (x + 1.75, 5.45), kind)
        words(c, x + 2.1, 5.45, name, pos="right", colour=COLOUR[kind])
    for k, row in enumerate(ROWS):
        y = 4.45 - 1.07 * k
        if k > 1:
            rect(c, 1.0, y - 0.45, 13.0, y + 0.45, colour=None, fill=STILL, k=0.85, width=0, layer=BACK)
        words(c, 0.45, y, str(k + 1))
        words(c, 1.2, y, row[0], pos="right")
        words(c, 7.4, y, row[1], pos="right")
