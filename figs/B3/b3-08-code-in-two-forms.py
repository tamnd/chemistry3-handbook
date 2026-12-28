"""B3, Chapter 8, fig:cdn-two-forms. All 64 words as a square and as a wheel, from data/B3/genetic-code."""

from _b3 import page
from _b3_01 import words
from _b3_08 import KIND, square, wheel
from chb.figlib import FULL, figure


@figure("b3-08-code-in-two-forms", size=(FULL, 3.55), aspect="auto", kind="drawing",
        alt="At the left a square with 16 blocks of four words and the name of the amino acid beside them. At the right a wheel with the first letter in the middle, the second and the third letter in two rings, and the names at the edge. All words with U in the middle have the colour of oily side chains. UAA, UAG and UGA are stop words.")
def code_in_two_forms(c):
    page(c, FULL, 3.55)
    square(c, 0.05, 8.35, w=1.46, line=0.42, gap=0.07)
    wheel(c, 9.82, 4.88, 3.5)
    x = 0.2
    for kind, name, room in (("oily", "oily", 1.5), ("polar", "polar", 1.65), ("plus", "plus", 1.5), ("minus", "minus", 1.75), ("none", "glycine", 2.0), ("stop", "end of the chain", 3.0)):
        c.circle((x, 0.45), 0.13, fill=KIND[kind], color=None)
        words(c, x + 0.25, 0.45, name, "right")
        x += room
