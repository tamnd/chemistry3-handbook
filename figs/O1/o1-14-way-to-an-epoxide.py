"""O1, Chapter 14, fig:map-way. The way from an alkane to an epoxide on the map."""

from _o1_14 import INKS, page, the_map

from chb.figlib import FULL, figure

H = 3.55


@figure("o1-14-way-to-an-epoxide", size=(FULL, H), aspect="auto", kind="drawing",
        alt="The map with all ways pale but three. Number 1 leads from alkane to haloalkane, number 11 from haloalkane to alkene, "
            "and number 8 from alkene to epoxide. The boxes of alkane and epoxide are strong.")
def way_to_an_epoxide(c):
    page(c, FULL, H)
    the_map(c, lambda n: INKS[1] if n in (1, 11, 8) else None, y0=0.05, strong=("alkane", "epoxide"))
