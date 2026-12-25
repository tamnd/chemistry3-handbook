"""I2, Chapter 3, fig:cis-check-draw-all. Three drawings with three A, two B and one C, of which two are the same form."""

from _i2_03 import ACROSS, number, octahedron, page, panel

from chb.figlib import FULL, figure

DRAWN = ("CABBAA", "BBCAAA", "BAACBA")


def across(places):
    return tuple(sorted("".join(sorted((places[i], places[j]))) for i, j in ACROSS.items() if i < j))


@figure("i2-03-check-draw-all", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="Three octahedra with three A, two B and one C. In the first one C is above, A below, and both B in front. In the second one the two B are above and "
            "below, and C is in front on the left. In the third one B is above, C in front on the right and the other B behind on the right.")
def check_draw_all(c):
    page(c, FULL, 1.75)
    assert across(DRAWN[0]) == across(DRAWN[2]) == ("AB", "AB", "AC") and across(DRAWN[1]) == ("AA", "AC", "BB")
    for k, places in enumerate(DRAWN):
        x = 2.3 + 4.43 * k
        panel(c, x - 2.12, 0.1, x + 2.12, 4.35)
        octahedron(c, x, 2.2, "M", places, s=1.35, r=0.34)
        number(c, (x - 1.75, 3.98), k + 1)
