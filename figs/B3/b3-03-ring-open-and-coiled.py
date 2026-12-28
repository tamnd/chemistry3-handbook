"""B3, Chapter 3, fig:pkg-open-and-coiled. The axis of one ring of DNA with 0, 1 and 3 missing turns that all sit in the coil; the lines have the same length."""

from _b3 import DNA, page
from _b3_01 import words
from _b3_03 import ring_of, tangle
from chb.figlib import FULL, figure


@figure("b3-03-ring-open-and-coiled", size=(FULL, 1.65), aspect="auto", kind="drawing",
        alt="Three closed lines of the same length. The first is an open ring. The second passes over itself once, like an eight. The third is slim and passes over itself three times.")
def open_and_coiled(c):
    page(c, FULL, 1.65)
    for k, x, high, a in ((0, 2.3, 0.5, "no turn missing"), (1, 6.4, 0.75, "one missing"), (3, 11.0, 0.27, "three missing")):
        marks = tangle(c, [(ring_of(k, 8.8, high), DNA)], lambda p, x=x: (x + p[0], 2.45 + p[1]), width=3.0, gap=0.17 if k < 3 else 0.13)
        if [m[-1] for m in marks] != [-1] * k:
            raise ValueError("the coil has a wrong hand")
        words(c, x, 0.45, a)
