"""F2, Chapter 13, fig:was-which-end. Check question: six leftovers with their labels."""

from _f2_01 import number
from _f2_13 import ACID, BLUE, SOLVENT, WATER, beaker, words

from chb.figlib import FULL, figure

COLOURS = "real"
SIX = [(["salt in water"], WATER, 0.85), (["copper sulfate", "in water"], BLUE, 0.4), (["acetone, from", "a rinse"], SOLVENT, 0.93), (["frying oil,", "cold"], "#C08A1E", 0.35), (["blue food colour", "in water"], "#2B7FD0", 0.45),
       (["?"], ACID, 0.9)]


@figure("f2-13-check-which-end", size=(FULL, 1.75), kind="drawing",
        alt="Six beakers with a label under each: 1 salt in water, 2 copper sulfate in water, 3 acetone from a rinse, 4 cold frying oil, 5 blue food colour in water, 6 a question mark. "
            "The second and the fifth look alike.")
def which_end(c):
    c.view(0, 13.4, 0, 3.9)
    c.segment((0.1, 1.35), (13.3, 1.35), width=1.0)
    for i, (label, colour, k) in enumerate(SIX):
        x = 1.15 + 2.22 * i
        beaker(c, x, 1.35, 1.25, 1.5, (0.6, 0.55, 0.4, 0.45, 0.62, 0.5)[i], colour, k)
        number(c, (x, 3.45), i + 1)
        words(c, x, 0.95, label, step=0.4)
