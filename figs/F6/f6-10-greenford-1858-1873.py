"""F6, Chapter 10, fig:dye-greenford. Perkin's works at Greenford Green in 1858 and 1873, a print with its source and licence."""

from _f6_10 import FULL, GREY, figure, page, say

from chb.figlib import photo

PRINT = photo.read("photos/greenford-works-1858-1873")


@figure("f6-10-greenford-1858-1873", size=(FULL, 2.55), aspect="auto", kind="photograph",
        alt="A print. In a small frame above: a few low buildings between trees and one tall smoking chimney, the works in 1858. Below, over the whole width: a long row of buildings with eight or more smoking chimneys, the works in 1873.")
def greenford(c):
    page(c, FULL, 2.55)
    photo.show(c, PRINT, width=13.4, at=(0.03, 6.42), bar=False, credit=False)
    say(c, 0.05, 0.25, "Picture: A. S. Cattell and Co., Wellcome Collection, CC BY 4.0", pos="right", color=GREY)
