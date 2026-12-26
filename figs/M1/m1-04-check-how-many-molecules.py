"""M1, Chapter 4, fig:stg-check-how-many-molecules. Twenty-four units in eight molecules."""

from _m1_04 import ONE, crowd, page, squares

from chb.figlib import FULL, figure

PLACES = [(0.4, 2.3), (3.6, 2.9), (7.3, 2.2), (1.7, 1.45), (5.1, 1.5), (9.0, 1.35), (0.6, 0.6), (7.6, 0.6)]


@figure("m1-04-check-how-many-molecules", size=(FULL * 0.9, 1.4), kind="particles",
        alt="Twenty-four squares. They stand in two rows of five, one row of four, two rows of three, one pair and two single squares.")
def small(c):
    page(c, FULL * 0.9, 1.4)
    chains = crowd(24, 16, 2)
    assert chains == [5, 5, 4, 3, 3, 2, 1, 1]
    for n, (x, y) in zip(chains, PLACES, strict=True):
        squares(c, x, y, n, step=0.52, single=ONE)
