"""B3, Chapter 10, fig:swi-two-shapes. The shape that holds and the shape that lets go, without a scale."""

from _b3 import page
from _b3_01 import words
from _b3_10 import BRAKE, dna, place, repressor
from chb.figlib import FULL, figure


@figure("b3-10-two-shapes", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Left: two chains stand upright, and their heads sit on the DNA; the pockets are empty. Right: the bodies lean, the heads are too far apart and hang above the DNA, and a sugar sits in each pocket. Two arrows go between them.")
def two_shapes(c):
    page(c, FULL, 2.6)
    for x, holds in ((3.2, True), (10.2, False)):
        dna(c, x - 2.6, 1.7, 5.2)
        place(c, x, 1.7, 1.8, BRAKE)
        repressor(c, x, 1.85 if holds else 2.0, 1.7, holds, 0 if holds else 2)
    words(c, 3.2, 6.2, "the shape that holds")
    words(c, 10.2, 6.2, "the shape that lets go")
    words(c, 3.2, 0.65, "The heads fit into two grooves.")
    words(c, 10.2, 0.65, "The heads are too far apart.")
    c.arrow((5.8, 4.1), (7.6, 4.1), width=1.0)
    c.arrow((7.6, 3.8), (5.8, 3.8), width=1.0)
    words(c, 6.7, 4.5, "by itself")
