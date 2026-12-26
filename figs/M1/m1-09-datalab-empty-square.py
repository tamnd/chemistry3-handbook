"""M1, Chapter 9, fig:cop-datalab-empty-square. The empty diagram for the seven points of the data lab."""

from _m1_09 import GREY, page, square, words
from chb.figlib import FULL, figure


@figure("m1-09-datalab-empty-square", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="An empty square diagram with a fine grid from 0 to 1 on both sides and the diagonal.")
def datalab_empty_square(c):
    page(c, FULL, 3.4)
    box = (3.3, 1.25, 10.1, 8.05)
    f = square(c, box, "share of the fluorostyrene in the mixture", "share in the chain")
    for k in range(1, 20):
        for p, q in (((k / 20, 0), (k / 20, 1)), ((0, k / 20), (1, k / 20))):
            c.segment(f(*p), f(*q), color="light", width=1.0 if k % 2 == 0 else 0.5)
    for k in (1, 2, 3, 4, 6, 7, 8, 9):
        words(c, f(k / 10, 0)[0], 0.93, f"{k / 10}", colour=GREY)
        words(c, 3.15, f(0, k / 10)[1], f"{k / 10}", pos="left", colour=GREY)
