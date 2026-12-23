"""S15, Chapter 3, fig:tbl-map-empty. The map: grams, moles and particles, and the two roads between them."""

from _s15 import page
from _s15_03 import mole_map

from chb.figlib import FULL, figure


@figure("s15-03-map-empty", size=(FULL, 1.7), kind="map",
        alt="Three boxes in a row: mass m, moles n in the middle, particles N. A road with the sign M joins the first two, and a road with the sign N A joins the last two. Over the roads: divide by M, times N A. Under them, for the way back: times M, divide by N A. No road joins the first box and the last one.")
def f(c):
    page(c, FULL, 1.7)
    mole_map(c, 0.25, 2.15)
    c.text((1.6, 0.85), "the scale tells it", color="mutedtext")
    c.text((6.75, 0.85), "you work it out", color="mutedtext")
    c.text((11.9, 0.85), "nobody can count it", color="mutedtext")
