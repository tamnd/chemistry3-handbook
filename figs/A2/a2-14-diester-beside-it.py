"""A2, Chapter 14, fig:cld-diester. The first and the second case to one scale (chemotion.csv)."""

from _a2 import page
from _a2_14 import pair

from chb.figlib import FULL, figure

H = 3.5


@figure("a2-14-diester-beside-it", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Two sheets, one above the other, to the same scales. The first case has nine carbon lines and five proton signals, with one at 5.65 ppm. The"
            " second case has seven carbon lines and four proton signals, and nothing near 5.65 ppm.")
def diester_beside_it(c):
    page(c, FULL, H)
    pair(c, "first", "second", H, ends=(8, 1))
