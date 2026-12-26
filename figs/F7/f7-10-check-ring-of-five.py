"""F7, Chapter 10, fig:cmb-check-ring. A pattern on a hexagon and one on a ring of five."""

from _f7_10 import beads, page

from chb.figlib import WIDE, figure


@figure("f7-10-check-ring-of-five", size=(WIDE, 1.6), kind="drawing",
        alt="Left a hexagon. Its places have the numbers 1, minus 1, 0, 1, minus 1, 0. Right a ring of five with the signs plus, minus, plus, minus, plus. At one side of this ring two plus signs are neighbours.")
def rings(c):
    page(c, WIDE, 1.6)
    beads(c, (2.9, 2.0), 1.25, (1, -1, 0, 1, -1, 0), big=0.42, top=1, start=60)
    beads(c, (7.9, 1.95), 1.25, (1, -1, 1, -1, 1), big=0.42, top=1, start=90, words=["+", "-", "+", "-", "+"])
