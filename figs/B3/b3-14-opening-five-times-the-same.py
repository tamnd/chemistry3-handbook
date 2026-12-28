"""B3, Chapter 14, fig:cpr-opening. One line of 96 invented letters in three rows, with five equal pieces."""

from _b3 import page, tint
from _b3_14 import BLOCK, row, whole
from chb.figlib import FULL, figure


@figure("b3-14-opening-five-times-the-same", size=(FULL, 1.5), aspect="auto", kind="drawing",
        alt="Ninety-six letters in three rows. Five pieces of eleven letters are grey, and they all say CGAGTATCTCG. Between each two of them stand eight white letters, each time other ones.")
def opening(c):
    page(c, FULL, 1.5)
    text, kind = whole()
    for r in range(3):
        a = 32 * r
        row(c, 0.32, 3.05 - 1.12 * r, text[a : a + 32], 0.4, 0.62, {k: tint(BLOCK, 0.35) for k in range(32) if kind[a + k] == 9})
