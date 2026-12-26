"""B2, Chapter 12: the map of the volume with the streets of the leaf."""

from _b2 import page
from _b2_map import Map

from chb.figlib import FULL, figure

H = 3.5


@figure("b2-12-map-leaf", size=(FULL, H), aspect="auto", kind="story",
        alt="The map of metabolism. The streets of the leaf are lit: from light and water down to the Calvin cycle, from CO2 to the Calvin cycle, and from there up to sugar and starch. "
            "The streets of the earlier chapters are dark. A red pin stands at the Calvin cycle.")
def leaf(c):
    page(c, FULL, H)
    Map(c, lit=(12,), seen=(1, 5, 6, 7, 8, 9, 10, 11), here="calvin")
