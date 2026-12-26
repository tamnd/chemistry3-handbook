"""O3, Chapter 6: road e1."""

from _o3_06 import MARK, OUT, PASS, Land, along, page, the_map, the_ring, words

from chb.figlib import FULL, figure


@figure("o3-06-road-e1", size=(FULL, 2.7), aspect="auto", kind="phase-map",
        alt="Left: the map with a low corner for the cation. The road goes up along the left edge over a ring, rests in the corner and goes right over a second "
            "ring to the alkene. Right: the height along this road: a pass at 45, a valley at 40, a low pass at 41 and the end at minus 20 "
            "kilojoule per mole.")
def road_e1(c):
    page(c, FULL, 2.7)
    land = Land(cation=40.0)
    at = the_map(c, 1.1, 0.95, 5.1, land, route=False, ring=False)
    c.path([at(0, 0), at(0, 1), at(1, 1)], color=PASS, width=2.0, layer=MARK)
    c.arrow(at(0.9, 1), at(1, 1), color=PASS, width=2.0)
    the_ring(c, at(0, 0.75))
    the_ring(c, at(0.125, 1))
    words(c, 1.1, 6.35, "cation", OUT)
    along(c, (8.0, 13.2, 0.95, 5.6), lambda s: land(0, s) if s < 1 else land(s - 1, 1), "cation", OUT)
    assert round(land(0, 0.75)) == 45 and round(land(0.125, 1), 2) == 41.25
