"""M1, Chapter 4, fig:stg-problem-crowd-at-80. Forty units in eight chains that a program joined by chance."""

from _m1_04 import ONE, crowd, page, squares

from chb.figlib import FULL, figure

SEED = 118
PLACES = [(4.9, 2.95), (0.4, 1.35), (0.7, 3.65), (8.0, 1.95), (6.0, 0.55), (3.4, 2.35), (11.9, 0.9), (12.2, 3.8)]


@figure("m1-04-problem-crowd-at-80", size=(FULL, 1.75), kind="particles",
        alt="Forty squares in eight pieces, spread over the picture: rows of 13, 11, 8, 3 and 2 squares and three single ones.")
def crowd80(c):
    page(c, FULL, 1.75)
    chains = crowd(40, 32, SEED)
    assert chains == [13, 11, 8, 3, 2, 1, 1, 1]
    for n, (x, y) in zip(chains, PLACES, strict=True):
        squares(c, x, y, n, step=0.42, single=ONE)
