"""S13, Chapter 11, fig:fam-near-and-far-electron. The place of the outer electron in the smallest and a large member of two families."""

from _s13 import page, shells
from _s13_11 import SALT, SOFT, core

from chb.figlib import FULL, figure

FOUR = (("lithium", 3, (2, 1), SOFT, "near: held well"), ("potassium", 19, (2, 8, 8, 1), SOFT, "far: lost easily"),
        ("fluorine", 9, (2, 7), SALT, "near: pulls one in well"), ("bromine", 35, (2, 8, 18, 7), SALT, "far: pulls less"))
assert all(z == sum(n) for _, z, n, _, _ in FOUR)


@figure("s13-11-near-and-far-electron", size=(FULL, 2.3), kind="drawing",
        alt="Four shell pictures in a row. Lithium has two rings with 2 and 1 electrons, and potassium four rings with 2, 8, 8 and 1. Fluorine has two rings with 2 and 7, and bromine four rings with 2, 8, 18 and 7. "
            "Under them stands: near, held well; far, lost easily; near, pulls one in well; far, pulls less.")
def four(c):
    page(c, FULL, 2.3)
    for k, (name, z, counts, colour, words) in enumerate(FOUR):
        x, y = 1.75 + 3.38 * k, 3.6
        shells(c, x, y, counts, first=0.55, step=0.33, r=0.075)
        core(c, x, y, z, 0.3)
        c.text((x, 1.25), name, pos="center", color=colour)
        c.text((x, 0.75), words, pos="center", size="footnotesize", color="mutedtext")
