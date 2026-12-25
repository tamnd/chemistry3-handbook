"""O3, Chapter 6: road e1cb."""

from _o3_06 import IN, MARK, PASS, Land, along, page, the_map, the_ring, words

from chb.figlib import FULL, figure


@figure("o3-06-road-e1cb", size=(FULL, 2.7), aspect="auto", kind="phase-map",
        alt="Left: the map with a low corner for the carbanion. The road goes right along the lower edge over a ring, rests in the corner and goes up over a "
            "second ring to the alkene. Right: the height along this road: a pass at 45, a valley at 40, a low pass at 41 and the end at "
            "minus 20 kilojoule per mole.")
def road_e1cb(c):
    page(c, FULL, 2.7)
    land = Land(carbanion=40.0)
    at = the_map(c, 1.1, 0.95, 5.1, land, route=False, ring=False)
    c.path([at(0, 0), at(1, 0), at(1, 1)], color=PASS, width=2.0, layer=MARK)
    c.arrow(at(1, 0.9), at(1, 1), color=PASS, width=2.0)
    the_ring(c, at(0.75, 0))
    the_ring(c, at(1, 0.125))
    words(c, 6.2, 0.55, "carbanion", IN)
    along(c, (8.0, 13.2, 0.95, 5.6), lambda s: land(s, 0) if s < 1 else land(1, s - 1), "carbanion", IN)
