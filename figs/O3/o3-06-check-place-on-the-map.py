"""O3, Chapter 6: check place on the map."""

from _o3_06 import GREY, page, the_map, the_ring, words

from chb.figlib import FULL, figure


@figure("o3-06-check-place-on-the-map", size=(FULL, 2.55), aspect="auto", kind="phase-map",
        alt="An empty map with C-H breaking to the right and C-X breaking upward. Three rings. P is at the left and above the middle, Q in the middle, S at the right and "
            "below the middle.")
def check_place_on_the_map(c):
    page(c, FULL, 2.55)
    at = the_map(c, 4.3, 0.9, 4.95)
    c.segment(at(0, 0), at(1, 1), color=GREY, width=0.6, dash="dashed")
    for name, x, y in (("P", 0.25, 0.65), ("Q", 0.5, 0.5), ("S", 0.7, 0.25)):
        p = at(x, y)
        the_ring(c, p)
        words(c, p[0] + 0.32, p[1] + (0.1 if name != "Q" else -0.25), "\\textbf{" + name + "}", pos="right")
