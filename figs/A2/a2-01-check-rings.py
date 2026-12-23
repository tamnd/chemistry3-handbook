"""A2, Chapter 1, fig:clu-check-rings. Five skeletons without names: count the rings and the extra bonds."""

from _a2 import GREY, page
from _a2_01 import draw, words
from _a2_numbers import unsaturation

from chb.figlib import FULL, figure

H = 1.55
FIVE = (("cyclohexene", 0.62), ("hex-2-yne", 0.5), ("styrene", 0.58), ("4-ethylpyridine", 0.52), ("camphor", 0.62))
assert [unsaturation(f) for f in ("C6H10", "C6H10", "C8H8", "C7H9N", "C10H16O")] == [2, 2, 5, 4, 3]


@figure("a2-01-check-rings", size=(FULL, H), aspect="auto", kind="structure",
        alt="Five skeletal formulas in a row, with a line for the answer under each: a ring of six with one double bond; a chain of six with a triple bond; a ring of benzene with a "
            "double bond beside it; a ring of six with a nitrogen atom and a chain of two; two rings with a bridge and a C=O.")
def rings(c):
    page(c, FULL, H)
    for k, (r, bond) in enumerate(FIVE):
        x = 1.4 + 2.67 * k
        draw(c, r, x, 2.4, bond=bond)
        words(c, x - 0.55, 0.35, "$D =$")
        c.segment((x - 0.1, 0.2), (x + 0.8, 0.2), color=GREY, width=0.8)
