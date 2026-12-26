"""M1, Chapter 11, fig:tac-problem-four. Problem: four chains seen from the edge."""

from _m1_11 import comb, page, words
from chb.figlib import FULL, figure


@figure("m1-11-problem-four-chains", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Four chains A to D of eleven units each with groups above and below a line.")
def problem_four_chains(c):
    page(c, FULL, 2.7)
    for k, (name, word) in enumerate((("A", "uuuuuuuuuuu"), ("B", "uduuddduduu"), ("C", "udududududu"), ("D", "uuuduuuuduu"))):
        y = 5.9 - 1.6 * k
        words(c, 0.6, y, name)
        comb(c, 2.0, y, word, step=1.0, high=0.42, r=0.13)
