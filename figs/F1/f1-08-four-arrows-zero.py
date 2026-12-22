"""F1, Chapter 8, fig:vec-four-arrows. The four arrows of methane, tip to tail: they end where they began."""

import numpy as np
from _f1_08 import CORNERS, FIRST, SECOND, SUM

from chb.figlib import FULL, figure, models

VIEW = {"turn": 16, "tilt": 12, "at": (0, 0), "scale": 1.0}
COLOURS = (FIRST, SECOND, "#5B3E8C", SUM)


@figure("f1-08-four-arrows-zero", size=(FULL, 2.4), panels=2, kind="drawing",
        alt="Left: four arrows from one point to the corners of a tetrahedron. Right: the same four arrows one after the other. The "
            "fourth one ends at the start of the first one.")
def four_arrows_zero(a, b):
    def spot(p):
        return models._place(np.array(p, float), **VIEW, flat=True)[0]

    for c in (a, b):
        c.fixed = 1.0
    here = np.zeros(3)
    for p, colour in zip([CORNERS[k] for k in (0, 1, 3, 2)], COLOURS, strict=True):
        words = "(" + ", ".join(f"{v:g}" for v in p).replace("-", "−") + ")"
        a.arrow((0, 0), tuple(spot(p)), color=colour, width=1.9)
        a.text(tuple(spot(p)), words, pos="right" if spot(p)[0] > 0 else "left", gap=5, color=colour)
        b.arrow(tuple(spot(here)), tuple(spot(here + p)), color=colour, width=1.9)
        here = here + p
    assert not here.any()
    b.point((0, 0), r=2.6)
    b.text((0, 0), "start and end", pos="left", gap=7)
    a.caption = "all from one point"
    b.caption = "one after the other"
