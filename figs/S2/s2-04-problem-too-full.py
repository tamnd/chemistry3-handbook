"""S2, Chapter 4, fig:boa-problem-too-full. Three open cups before the night."""

from _s2 import cards, page
from _s2_04 import cup

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-04-problem-too-full", size=(FULL, 1.9), kind="drawing",
        alt="Three open clear cups with water. A: a little water. B: the cup is half full. C: the cup is full to the edge.")
def problem_too_full(c):
    page(c, FULL, 1.9)
    for a, level in zip(cards(c, 1.9, "ABC", 3), (0.4, 1.0, 1.96), strict=True):
        cup(a.sub((0, 0), 1.2), level, False, None)
