"""B2, Chapter 10, fig:rsp-map. The map of metabolism with the streets of the respiratory chain in colour."""

from _b2_10 import Map, page
from chb.figlib import FULL, figure

H = 3.5


@figure("b2-10-map-chain", size=(FULL, H), kind="map",
        alt="The map of metabolism. The streets of the loaded trays from the citric acid cycle to the respiratory chain, of oxygen into it and water "
            "out of it, and of the protons to the crowd outside are in strong colour. The streets of the earlier chapters are thin and dark, and all "
            "others are pale. The mark of the reader stands at the chain.")
def draw(c):
    page(c, FULL, H)
    Map(c, lit=("trays", "electrons", "protons"), seen=tuple(range(1, 10)), here="chain")
