"""T2, Chapter 12, fig:mbr-osmosis-three-ways. The same two waters at three pressures."""

from _t2 import WATER, page, words
from _t2_12 import SALT, cell

from chb.figlib import FULL, figure


@figure("t2-12-osmosis-three-ways", size=(FULL, 2.35), kind="drawing",
        alt="Three vessels with sea water on the left of a wall. At 10 bar the water goes into the sea water, at 26 bar nothing "
            "moves, and at 55 bar the water goes out into the fresh water.")
def views(c):
    page(c, FULL, 2.35)
    for x, bar, way, one, two in ((1.15, 10, -1, "10 bar", "into the sea"), (5.65, 26, 0, "26 bar", "at rest"), (10.15, 55, 1, "55 bar", "out of the sea")):
        cell(c, x, 1.5, 3.05, 2.6, bar, 7 + bar, way)
        words(c, x + 1.6, 4.95, one)
        words(c, x + 1.6, 4.5, two, colour=WATER if way else "mutedtext")
        words(c, x + 0.95, 1.05, "sea", colour=SALT)
        words(c, x + 2.4, 1.05, "fresh", colour=WATER)
