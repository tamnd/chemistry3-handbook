"""S15, Chapter 5, fig:pct-one-mole-taken-apart. One mole of carbon dioxide as a block of 44.01 g, cut into carbon and oxygen."""

from _s15 import MARK, page
from _s15_05 import WALL, ball, hue, molar, words

from chb.figlib import FULL, figure

CM = 0.092                                        # cm on the page for one gram
C, O = WALL["C"], WALL["O"]
assert round(molar({"C": 1, "O": 2}), 2) == 44.01


def block(c, x, y, grams, fill, lines):
    """A block with its lower left corner at (x, y), 2.5 cm wide, with words in it."""
    c.path([(x, y), (x + 2.5, y), (x + 2.5, y + CM * grams), (x, y + CM * grams)], closed=True, width=0.9, fill=fill)
    words(c, x + 1.25, y + CM * grams / 2, lines)


@figure("s15-05-one-mole-taken-apart", size=(FULL, 2.15), kind="drawing",
        alt="A tall block, one mole of carbon dioxide, 44.01 g, with a molecule of one C and two O beside it. An arrow. Then the block in two piles: one mole of C atoms, 12.01 g, and two moles of O atoms, two times 16.00 g.")
def f(c):
    page(c, FULL, 2.15)
    y = 0.95
    block(c, 2.2, y, C, hue("C", 0.6), "carbon")
    block(c, 2.2, y + CM * C, 2 * O, hue("O", 0.6), "oxygen")
    words(c, 3.45, 0.5, r"one mole of $\mathrm{CO_2}$, 44.01 g")
    for dx, s in ((-0.5, "O"), (0.5, "O"), (0, "C")):
        ball(c, 1.1 + dx, 3.0, s, r=0.31)
    c.arrow((5.05, 3.0), (6.55, 3.0), color=MARK, width=1.2)
    c.text((5.8, 3.1), "taken apart", pos="above", color=MARK)
    block(c, 6.9, y, C, hue("C", 0.6), "12.01 g")
    words(c, 8.15, 0.5, "one mole of C atoms")
    block(c, 10.4, y, O, hue("O", 0.6), "16.00 g")
    block(c, 10.4, y + CM * O, O, hue("O", 0.6), "16.00 g")
    words(c, 11.65, 0.5, "two moles of O atoms")
