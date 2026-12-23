"""S2, Chapter 6, fig:dew-problem-mixed-story. Four pictures of one can in the wrong order."""

from _s2 import cards, page
from _s2_can import can, ring

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-06-problem-mixed-story", size=(FULL, 1.9), kind="drawing",
        alt=("Four cards with the same can. A: large drops on the can. B: the can is dry. C: a drop runs down, and the can stands in a wet "
             "ring. D: small drops on the can."))
def problem_mixed_story(c):
    page(c, FULL, 1.9)
    for a, wet in zip(cards(c, 1.9, "ABCD"), (0.65, 0.0, 1.0, 0.15), strict=True):
        a = a.sub((0, 0.15), 1.05)
        if wet == 1.0:
            ring(a, 1.15)
        can(a, wet=wet)
