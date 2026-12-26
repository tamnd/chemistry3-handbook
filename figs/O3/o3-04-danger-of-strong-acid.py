"""O3, Chapter 4, fig:sup-danger. Two hazard pictograms with their meaning. The points of the signs are in _o3_ghs.py."""

from _o3_04 import page, words
from _o3_ghs import pictogram

from chb.figlib import FULL, figure

H = 1.75
COLOURS = "real"                                           # red, white and black of the regulation


@figure("o3-04-danger-of-strong-acid", size=(FULL, H), kind="drawing",
        alt="Two square signs with a red border, standing on a corner. The first shows a liquid that eats a hand and a metal bar. The second shows an exclamation mark. Beside them: "
            "eats skin and metal; its vapour harms the lungs.")
def signs(c):
    page(c, FULL, H)
    pictogram(c, 2.1, 2.3, 1.75, "GHS05")
    words(c, 4.1, 2.55, "eats skin", pos="right")
    words(c, 4.1, 2.05, "and metal", pos="right")
    pictogram(c, 8.6, 2.3, 1.75, "GHS07")
    words(c, 10.6, 2.55, "its vapour", pos="right")
    words(c, 10.6, 2.05, "harms the lungs", pos="right")
