"""M1, Chapter 11, fig:tac-isotactic. The isotactic pattern: all methyl groups on one side of the flat chain, as a formula with wedges and seen from the edge."""

from _m1_11 import GREY, comb, flat, page, words
from chb.figlib import FULL, figure


@figure("m1-11-isotactic", size=(FULL, 2.0), aspect="auto", kind="structure",
        alt="A zigzag chain with eight full wedges that all come toward the reader. Below it the same chain from the edge: all beads stand above the line.")
def isotactic(c):
    page(c, FULL, 2.0)
    flat(c, 1.35, 3.0, "uuuuuuuu", bond=0.72, group="CH$_3$")
    comb(c, 1.35, 1.0, "uuuuuuuu", step=1.247, high=0.5, r=0.13)
    words(c, 11.7, 3.4, "from the front", pos="right", colour=GREY)
    words(c, 11.7, 1.2, "from above", pos="right", colour=GREY)
