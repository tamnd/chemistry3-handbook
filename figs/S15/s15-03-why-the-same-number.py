"""S15, Chapter 3, fig:tbl-why-the-same-number. From one atom in u to one mole in g the number on the display stays."""

from _s15 import MARK, page
from _s15_03 import N_A, WALL, pyramid, sci, weigh

from chb.figlib import FULL, elements, figure

assert abs(WALL["O"] * 1.66053907e-24 * N_A - WALL["O"]) < 1e-4   # u in grams times the number of a mole is 1


@figure("s15-03-why-the-same-number", size=(FULL, 2.1), kind="drawing",
        alt="On the left one oxygen atom on a scale that shows 16.00 u. On the right a pile, one mole of oxygen atoms, on a scale that shows 16.00 g. Two arrows go from left to right: the number of atoms times 6.02 times ten to the 23, and the unit times 6.02 times ten to the 23.")
def f(c):
    page(c, FULL, 2.1)
    big = sci(N_A)
    top = weigh(c, 2.0, 0.65, "16.00 u", "one atom of O", w=3.0)
    elements.atom(c, (2.0, top + 0.5), "O", r=0.5)
    top = weigh(c, 11.4, 0.65, "16.00 g", "one mole of O atoms", w=3.0)
    pyramid(c, 11.4, top, "O", n=5, r=0.25)
    for y, word in ((3.7, "more atoms"), (1.75, "a larger unit")):
        c.arrow((4.3, y), (9.1, y), color=MARK, width=1.2)
        c.text((6.7, y + 0.1), word, pos="above", color=MARK)
        c.label((6.7, y - 0.1), r"{\times}\," + big, pos="below", color=MARK)
    c.text((6.7, 0.35), "the 16.00 stays", pos="center")
