"""S15, Chapter 11, fig:bur-check-reading. The same burette before and after a titration, for the reader to read."""

from _s15 import page
from _s15_11 import part, words

from chb.figlib import FULL, figure

START, END = 1.30, 18.75


@figure("s15-11-check-reading", size=(FULL, 2.6), kind="drawing",
        alt="Two parts of the same burette. In the left one, marked start, the lowest point of the liquid is three small lines below the number 1. In the right one, marked end, it lies half way between the seventh and the eighth small line below the number 18.")
def f(c):
    page(c, FULL, 2.6)
    for x, v, a, name in ((3.6, START, 0.8, "start"), (9.9, END, 17.9, "end")):
        part(c, x, 1.2, 6.0, 1.5, a, a + 1.2, v, deep=0.28)
        words(c, x, 0.5, name)
