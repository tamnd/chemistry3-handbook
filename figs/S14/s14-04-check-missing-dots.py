"""S14, Chapter 4, fig:shr-check-missing-dots. PH3, HBr and HOCl, with fewer dots than the atoms bring."""

from _s14_04 import Dots, draw, page, words
from chb.figlib import WIDE, figure

PH3 = Dots([("P", 0, 0), ("H", -1, 0), ("H", 0, -1), ("H", 1, 0)], {(0, 1): 1, (0, 2): 1, (0, 3): 1})
HBR = Dots([("H", 0, 0), ("Br", 1.1, 0)], {(0, 1): 1})
HOCL = Dots([("O", 0, 0), ("H", -1, 0), ("Cl", 1.1, 0)], {(0, 1): 1, (0, 2): 1}, [4, 0, 0])
assert [(d.brought, d.drawn) for d in (PH3, HBR, HOCL)] == [(8, 6), (8, 2), (14, 8)]


@figure("s14-04-check-missing-dots", size=(WIDE, 1.2), kind="drawing",
        alt="Three drawings without all their dots. A: phosphorus with three lines to H and no dots. B: H and Br with one line and no dots. "
            "C: H, O and Cl in a row with two lines and two lone pairs on O, and no dots at Cl.")
def missing(c):
    page(c, WIDE, 1.2)
    for d, x, dx, name in ((PH3, 1.75, 0, "A"), (HBR, 5.2, -0.5, "B"), (HOCL, 8.8, -0.05, "C")):
        draw(c, d, (x + dx, 2.1), bond=0.98)
        words(c, (x, 0.4), name, colour="muted")
