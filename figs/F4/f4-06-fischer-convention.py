"""F4, Chapter 6, fig:dep-fischer-rule. What the cross of Fischer means: side lines toward the reader, upright lines away."""

import numpy as np
from _f4_06 import cross, hand, page

from chb.figlib import FULL, figure


@figure("f4-06-fischer-convention", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A plain cross with COOH above, CH3 below, NH2 left and H right. Beside it the same cross with its meaning: the two "
            "lines to the sides are full wedges, and the lines up and down are broken wedges.")
def fischer_convention(c):
    page(c, FULL, 1.75, low=0.0)
    y = 2.6
    cross(c, (3.3, y), [("NH2", "H")], "COOH", "CH3", arm=1.0, end=1.05)
    c.text((6.75, y), "means", color="mutedtext")
    hand(c, (10.1, y), {"COOH": (90, "h"), "CH3": (-90, "h"), "NH2": (180, "w"), "H": (0, "w")}, want="L", size=1.1)
    c.text((3.3, 0.4), "what you write", color="mutedtext")
    c.text((10.1, 0.4), "what you must see", color="mutedtext")
    assert np.isfinite(y)
