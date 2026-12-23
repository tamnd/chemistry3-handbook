"""S14, Chapter 6, fig:shp-problem-xenon. Two F and three lone pairs on a double pyramid, in three ways."""

from _s14 import SHARED, page
from _s14_06 import shape

from chb.figlib import FULL, domains, figure, models, tint

WAY = domains.directions(5)[0]                      # three in the triangle, then top and bottom
ORDER = {"A": [3, 4, 0, 1, 2], "B": [0, 4, 1, 2, 3], "C": [0, 2, 1, 3, 4]}       # the places of the two F come first


@figure("s14-06-problem-xenon", size=(FULL, 1.85), kind="molecule-3d",
        alt="Three models, A to C, each with Xe, two F and three orange drops on a double pyramid with a pale triangle. A: F on top and below, "
            "the three drops in the triangle. B: one F in the triangle and one below, two drops in the triangle and one on top. C: two F in the "
            "triangle, drops on top, below and at the third corner.")
def xenon(c):
    page(c, FULL, 1.85)
    for (name, order), x in zip(ORDER.items(), (2.3, 6.8, 11.3), strict=True):
        view = {"turn": 14.0, "tilt": 18.0, "at": (x, 2.25), "scale": 0.95}
        c.path([models._place(1.4 * d, **view)[0] for d in WAY[:3]], closed=True, fill=tint(SHARED, 0.88), color=SHARED, width=0.6)
        shape(c, 5, 3, places=WAY[order], centre="Xe", ends="F", bond=1.45, **view)
        c.text((x - 1.75, 4.2), rf"\textbf{{{name}}}")
