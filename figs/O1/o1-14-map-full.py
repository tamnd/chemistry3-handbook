"""O1, Chapter 14, fig:map-full. The map with its 26 ways, coloured by the family where a way begins."""

from _o1_14 import ARROWS, INKS, page, the_map

from chb.figlib import FULL, figure

H = 3.55


START = {n: a for a, _, ways, _ in ARROWS for n in ways}
COLOUR = {"alkane": INKS[5], "alkene": INKS[2], "haloalkane": INKS[1], "alkyne": INKS[4], "diene": INKS[4], "alcohol": INKS[3], "epoxide": INKS[0]}


@figure("o1-14-map-full", size=(FULL, H), aspect="auto", kind="drawing",
        alt="The map with 21 arrows and 26 numbers. Alkane to haloalkane 1. Alkene to haloalkane 2, 3 and 4, to alcohol 5, 6 and "
            "7, to epoxide 8, to alkane 9, to C=O 10. Haloalkane to alkene 11, to alcohol 12, to ether 13, to N, S or CN 14, to "
            "another haloalkane 15. Alkyne to alkene 16 and 17, to alkane 18, to C=O 19, to a longer alkyne 20. Diene to "
            "haloalkane 21. Alcohol to haloalkane 22, to alkene 23, to C=O 24, to ether 25. Epoxide to alcohol 26.")
def map_full(c):
    page(c, FULL, H)
    the_map(c, lambda n: COLOUR[START[n]], y0=0.05)
