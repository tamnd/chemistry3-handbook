"""T3, Chapter 1, fig:www-three-slices. Three slices with holes at different places, and three slices with one cut."""

from _t3 import GONE, WRONG, arrow, cross, page, words
from _t3_01 import rect
from chb.figlib import FULL, figure


def slab(c, x, y, h, holes):
    """An upright slice; the holes are pairs of heights over y."""
    a = 0.0
    for lo, hi in [*holes, (h, h)]:
        if lo > a:
            rect(c, x, y + a, x + 0.55, y + lo, "#8F6B00", "#D9A520", 0.55, 1.1)
        a = hi


@figure("t3-01-three-slices", size=(FULL, 3.3), kind="drawing",
        alt="Two rows with three upright slices. Above, each slice has a hole at another height, and an arrow from the left goes "
            "through the first hole and stops at the second slice. Below, one straight cut goes through all three slices at the "
            "same height, and the arrow comes out on the right.")
def views(c):
    page(c, FULL, 3.3)
    xs = (4.2, 6.6, 9.0)
    for x, h in zip(xs, (0.7, 1.9, 1.2), strict=True):
        slab(c, x, 4.65, 3.0, [(h, h + 0.4)])
    arrow(c, [(1.4, 5.55), (6.45, 5.55)], colour=GONE, width=1.6)
    cross(c, 6.28, 5.98, 0.15)
    words(c, 11.6, 6.15, ["nothing", "gets through"])
    for x in xs:
        slab(c, x, 0.6, 3.0, [(1.4, 1.75)])
    arrow(c, [(1.4, 2.18), (12.6, 2.18)], colour=GONE, width=1.6)
    words(c, 11.6, 3.0, "all of it")
    c.segment((3.4, 2.4), (10.3, 2.4), color=WRONG, width=1.0, dash="dashed")
    words(c, 2.2, 3.0, "one knife", colour=WRONG)
    c.arrow((2.95, 2.85), (3.4, 2.48), color=WRONG, width=0.9)
