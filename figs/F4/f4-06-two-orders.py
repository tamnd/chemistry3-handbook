"""F4, Chapter 6, fig:dep-orders. Seen from one group, the other three go round in one of two ways. That is all the difference."""

import itertools

import numpy as np
from _f4_06 import ALANINE, CLAY, L_ALANINE, balls, page, polar, sign

from chb.figlib import WIDE, figure

COLOURS = "real"
RING = {90: "h", 210: "h", 330: "h"}


def places(order):
    """CH3 toward the eye and the three others behind it, clockwise in this order from the top."""
    s = 8 ** 0.5 / 3
    out = {"CH3": (0.0, 0.0, 1.0)}
    for k, name in enumerate(order):
        out[name] = (*polar(90 - 120 * k, s), -1 / 3)
    return out


@figure("f4-06-two-orders", size=(WIDE, 2.45), aspect="auto", kind="drawing",
        alt="Two clay models from the side of the black ball, which is in front. In the first the balls blue, red and white "
            "follow each other against the clock. In the second they follow each other with the clock.")
def two_orders(c):
    assert sum(sign(ALANINE, places(o)) == L_ALANINE for o in itertools.permutations(("NH2", "COOH", "H"))) == 3
    page(c, WIDE, 2.45)
    for x, order, want, words, _ in ((2.8, ("NH2", "H", "COOH"), 1, "L-alanine", -1),
                                      (8.0, ("NH2", "COOH", "H"), -1, "its mirror image", -1)):
        p = places(order)
        assert sign(ALANINE, p) == want * L_ALANINE, order
        o = np.array([x, 3.75])
        balls(c, o, {k: (1.0 * v[0], 1.0 * v[1], v[2]) for k, v in p.items()}, scale=1.35, r=0.46)
        r, way = 1.95, 1 if want == 1 else -1
        pts = [o + polar(90 + way * t, r) for t in np.linspace(18, 100, 30)]
        c.path(pts[:-1], color="accent", width=1.0)
        c.arrow(pts[-2], pts[-1], color="accent")
        c.text((x, 1.1), "blue, red, white: " + ("against the clock" if want == 1 else "with the clock"))
        c.text((x, 0.55), words, color="mutedtext")
    assert CLAY["CH3"] == "black"
