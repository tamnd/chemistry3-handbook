"""O2, Chapter 9, fig:bnz-corner-down. Regular polygons with three to eight corners, each with one corner at the bottom of the same circle."""

from _o2_09 import CENTRE, compass, page, words

from chb.figlib import FULL, figure

H = 1.55


@figure("o2-09-corner-down", size=(FULL, H), aspect="auto", kind="graph",
        alt="Six equal circles in a row. In them stand a triangle, a square, a pentagon, a hexagon, a ring of seven and a ring of eight, each with one corner at the bottom. A dotted line goes "
            "through all centres. The bottom has the height 2, the centre 0 and the top minus 2, in units of beta.")
def corner(c):
    page(c, FULL, H)
    y, r = 2.3, 0.95
    c.path([(0.6, y), (13.3, y)], color="muted", width=0.9, dash="dotted")
    for v in (-2, 0, 2):
        words(c, 0.48, y - v * r / 2, f"${v}$", "muted", "left")
    for k, n in enumerate(range(3, 9)):
        x = 1.6 + 2.13 * k
        compass(c, x, y, r, n, CENTRE)
        words(c, x, 0.75, f"${n}$")
    words(c, 6.9, 0.25, "corners", "muted")
