"""A3, Chapter 6, fig:flm-instrument. The five boxes of the volume for absorption in a flame."""

from _a3 import five, page
from _a3_06 import flame

from chb.figlib import FULL, figure

H = 1.6


@figure("a3-06-absorption-instrument", size=(FULL, H), kind="apparatus",
        alt="Five boxes in a row, joined by arrows: the source is a lamp of the metal that blinks, the sample is the flame, the selector is a grating behind the flame, then come the detector and the number, which is on minus off.")
def instrument(c):
    page(c, FULL, H)
    at = five(c, 0.2, 13.25, 2.1, names={"source": ["lamp of the", "metal, blinks"], "sample": ["spray", "and flame"], "selector": ["grating,", "behind the flame"], "detector": ["counts", "light"], "number": ["on minus", "off"]})
    flame(c, at["sample"][0], 2.62, 0.7, 1.25)
