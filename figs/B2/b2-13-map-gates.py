"""B2, Chapter 13, map gates."""

from _b2 import GIBBS, page
from _b2_map import Map

from chb.figlib import FULL, figure

H = 3.5


@figure("b2-13-map-gates", size=(FULL, H), kind="map",
        alt="The map of metabolism of this volume. The streets of glycolysis, of the way back to glucose and of the store of glycogen are strong. Pairs of green bars, the gates, stand on them.")
def f(c):
    page(c, FULL, H)
    m = Map(c, lit=("glycolysis", "back", "store"), seen=(1, 6, 7, 8, 9, 10, 11, 12), here="hexose")
    m.mark("glycolysis", "gate", part=0, at=0.5, off=0)
    m.mark("glycolysis", "gate", part=1, at=0.5, off=0)
    m.mark("back", "gate", part=0, at=0.32, off=0)
    m.mark("back", "gate", part=0, at=0.8, off=0)
    (x, y), (_, v) = m.spot("store", 0, 0.5, 0), m.spot("store", 1, 0.5, 0)
    for h in (max(y, v) + 0.13, min(y, v) - 0.13):
        c.segment((x - 0.16, h), (x + 0.16, h), color=GIBBS, width=2.0)
