"""S15, Chapter 3, fig:tbl-summary-map. The map to keep, with two empty places for the roads of Chapters 9 and 10."""

from _s15 import MARK, link, page
from _s15_03 import mole_map, place

from chb.figlib import FULL, figure


@figure("s15-03-summary-map", size=(FULL, 2.75), kind="map",
        alt="The map with mass m, moles n in the middle and particles N, and the two roads with M and N A. Under the place in the middle two dashed empty places wait: the roads of Chapter 9 and of Chapter 10.")
def f(c):
    page(c, FULL, 2.75)
    at = mole_map(c, 0.25, 4.9)
    for x, t in ((3.6, "Chapter 9"), (9.9, "Chapter 10")):
        b = place(c, x, 1.2, 3.0, 1.1, t, "", dash="dashed")
        link(c, b, at["n"], colour="muted", dash="dashed")
    c.text((6.75, 0.25), "each road ends in the middle", color=MARK)
    c.text((1.6, 3.75), "the scale tells it", color="mutedtext")
    c.text((11.9, 3.75), "nobody can count it", color="mutedtext")
