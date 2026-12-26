"""M1, Chapter 1, fig:btl-name-three-ways. One unit with three names, and where each name comes from."""

from _m1_01 import ONE, PS, THREE, TWO, bracketed, page, shape, words
from _m1 import box, link

from chb.figlib import FULL, figure


@figure("m1-01-name-three-ways", size=(FULL, 2.6), kind="map",
        alt="In the middle the repeat unit of polystyrene. Three boxes: polystyrene, with an arrow from the drawing of the monomer styrene; poly(1-phenylethylene), with an arrow from the unit; "
            "PS, with an arrow from the name polystyrene.")
def names(c):
    page(c, FULL, 2.6)
    shape(c, "styrene", 2.0, 4.8, bond=0.7)
    words(c, 2.0, 2.9, "the small molecule")
    bracketed(c, PS, 7.3, 5.0, bond=0.62, pad=0.28)
    words(c, 7.3, 2.9, "the unit")
    a = box(c, 2.0, 1.0, 3.0, 0.8, "polystyrene", ONE)
    b = box(c, 7.3, 1.0, 4.4, 0.8, "poly(1-phenylethylene)", TWO)
    d = box(c, 12.0, 1.0, 1.5, 0.8, "PS", THREE)
    link(c, (2.0, 2.65, 0.1, 0.1), a)
    link(c, (7.3, 2.65, 0.1, 0.1), b)
    c.path([(2.0, 0.55), (2.0, 0.2), (12.0, 0.2), (12.0, 0.55)], color="ink", width=0.9, arrow="->")
    words(c, 12.0, 1.75, "two letters", THREE)
