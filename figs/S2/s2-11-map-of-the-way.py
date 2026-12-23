"""S2, Chapter 11, fig:jrn-map-of-the-way. The map: the way of the water with its places and arrows."""

from _s2 import MAIN, WATER_EDGE, Art, box, drop, page
from _s2_11 import flake, land, mark, way

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-11-map-of-the-way", size=(FULL, 3.15), kind="drawing",
        alt="A map with places and arrows that make a ring. On the right is the sea, with the Sun over it. A dashed arrow goes up from the sea into the "
            "air. An arrow goes on to a white cloud. From the cloud, rain falls on the land and snow falls on a high hill. From the snow a river runs past "
            "three houses down to the sea.")
def map_of_the_way(c):
    page(c, FULL, 3.15)
    land(c)
    for x, y in ((4.9, 5.05), (5.6, 4.7), (6.25, 5.15), (5.35, 4.0), (6.1, 4.1)):
        drop(Art(c), (x, y), 0.13)
    for x, y in ((3.25, 5.75), (2.85, 5.3), (3.55, 5.2)):
        flake(Art(c, (x, y), 0.2))
    way(c, [(10.9, 2.3), (11.2, 3.6), (10.6, 5.1)], WATER_EDGE, dashed=True)
    way(c, [(10.1, 5.7), (9.0, 6.45), (7.2, 6.45)])
    way(c, [(6.9, 5.3), (6.95, 4.4), (6.75, 3.3)])
    way(c, [(3.5, 6.9), (2.5, 6.75), (2.1, 5.5)])
    way(c, [(4.9, 0.75), (6.6, 0.55), (8.3, 0.5)])
    mark(c, (11.4, 0.95), "sea")
    mark(c, (5.0, 6.35), "cloud")
    mark(c, (1.5, 2.9), "hill")
    mark(c, (3.4, 1.75), "river")
    c.path(box(0.05, 0.05, 13.4, 7.9, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
