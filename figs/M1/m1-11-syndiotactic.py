"""M1, Chapter 11, fig:tac-syndiotactic. The syndiotactic pattern: the methyl groups stand on the two sides in turn."""

from _m1_11 import GREY, comb, flat, page, words
from chb.figlib import FULL, figure


@figure("m1-11-syndiotactic", size=(FULL, 2.0), aspect="auto", kind="structure",
        alt="A zigzag chain with wedges and dashed bonds in turn. Below it the same chain from the edge: the beads stand above and below the line in turn.")
def syndiotactic(c):
    page(c, FULL, 2.0)
    flat(c, 1.35, 3.0, "udududud", bond=0.72, group="CH$_3$")
    comb(c, 1.35, 1.0, "udududud", step=1.247, high=0.5, r=0.13)
    words(c, 11.7, 3.4, "from the front", pos="right", colour=GREY)
    words(c, 11.7, 1.2, "from above", pos="right", colour=GREY)
