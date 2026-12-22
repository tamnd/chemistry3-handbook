"""F2, Chapter 2, fig:lbl-metal-and-skin. The corrosion sign and its two halves."""

from _f2_ghs import pictogram
from _f2_label import MARK, SAY, left

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-02-metal-and-skin", size=(FULL, 1.95), kind="drawing",
        alt="The corrosion sign in the middle. A line from its left half, where drops fall on a bar, goes to the words: metal, May be corrosive to "
            "metals. A line from its right half, where drops fall on a hand, goes to the words: skin and eyes, Causes severe skin burns and eye damage.")
def metal_and_skin(c):
    c.view(0, 13.4, 0, 4.9)
    pictogram(c, 6.7, 2.45, 2.4, "GHS05")
    c.arrow((4.0, 3.35), (5.5, 2.15), color=MARK, width=1.0)
    c.arrow((9.3, 3.35), (7.85, 2.2), color=MARK, width=1.0)
    left(c, 1.0, 4.2, "metal", size="large", color=MARK)
    left(c, 1.0, 3.6, SAY["H290"] + ".")
    left(c, 9.5, 4.2, "skin and eyes", size="large", color=MARK)
    left(c, 9.5, 3.6, ["Causes severe skin burns", "and eye damage."])
    left(c, 9.5, 2.55, "Causes serious eye damage.")
