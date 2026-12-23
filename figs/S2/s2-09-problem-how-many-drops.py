"""S2, Chapter 9, fig:drp-problem-how-many-drops. Seven drops on baking paper: three touch, two touch, and two lie far from the rest."""

from _s2 import CM, Art, box, page
from _s2_09 import BAKING, BAKING_LINE, hill

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-09-problem-how-many-drops", size=(FULL, 1.8), kind="drawing",
        alt="Seven drops of water on baking paper. Three drops in a group touch each other. Two other drops touch. Two more drops lie far from the rest.")
def problem_how_many_drops(c):
    page(c, FULL, 1.8)
    a = Art(c)
    a.shape(box(0.05, 0.05, 13.41, CM * 1.8 - 0.05, 0.3), BAKING, BAKING_LINE, 1.0)
    for x, y in ((2.2, 2.35), (1.6, 1.55), (2.85, 1.5), (9.0, 2.6), (10.28, 2.45), (6.0, 3.0), (12.1, 1.1)):
        hill(Art(c, (x, y)), 1.25, 0.56, 0.42)
