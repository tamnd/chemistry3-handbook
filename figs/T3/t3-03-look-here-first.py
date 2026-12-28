"""T3, Chapter 3, fig:cta-look-here. In, out and thrown away."""

from _t3 import GONE, MASS, page, process, ruler, says, words

from chb.figlib import figure


@figure("t3-03-look-here-first", size=(5.3, 2.9), kind="drawing",
        alt="A box with the word reaction and a dotted line round it. From the left 2.63 kilograms go in. To the right leaves one kilogram of product, drawn as ten squares. Below lies a heap of a little more than 16 hatched squares, 1.63 kilograms.")
def look(c):
    page(c, 5.3, 2.9)
    process(c, 6.7, 5.4, "reaction", goes_in=["2.63 kg go in"], product="product, 1.00 kg", waste=1 / 0.38 - 1, one=0.1, a=0.42, cols=4, drop=0.7, reach=1.9)
    words(c, 8.3, 2.7, ["1.63 kg for the bin"], pos="right", colour=GONE)
    words(c, 2.9, 2.2, ["in = product + waste"], colour=MASS)
    ruler(c, 0.3, 0.25, "100 g", 0.42)
    says(c, 13.2, 0.35, "computed")
