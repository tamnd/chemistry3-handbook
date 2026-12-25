"""M1, Chapter 11, fig:tac-atactic. A chain without a pattern: the hands are drawn by lot."""

from _m1_11 import GREY, comb, flat, page, words
from chb.figlib import FULL, figure


@figure("m1-11-atactic", size=(FULL, 2.0), aspect="auto", kind="structure",
        alt="A zigzag chain with wedges and dashed bonds without order. Below it the same chain from the edge.")
def atactic(c):
    page(c, FULL, 2.0)
    flat(c, 1.35, 3.0, "uduuuddd", bond=0.72, group="CH$_3$")
    comb(c, 1.35, 1.0, "uduuuddd", step=1.247, high=0.5, r=0.13)
    words(c, 11.7, 3.4, "from the front", pos="right", colour=GREY)
    words(c, 11.7, 1.2, "from above", pos="right", colour=GREY)
