"""S2, Chapter 2, fig:thw-problem-order. Four blocks that were equal at the start and were out for different times."""

from _s2 import cards, page
from _s2_02 import plate
from _s2_ice import block

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-02-problem-order", size=(FULL, 1.7), kind="drawing",
        alt=("Four cards, each with a block of ice on a plate. A: a block of middle size in a puddle. B: a large block with corners and a "
             "small puddle. C: a tiny block in a large puddle. D: a small round block in a puddle."))
def problem_order(c):
    page(c, FULL, 1.7)
    for a, m in zip(cards(c, 1.7, "ABCD"), (0.42, 0.06, 0.965, 0.8), strict=True):
        plate(a.sub((0, 0.62)), 1.42)
        block(a.sub((-0.06, 0.46), 0.7), m)
