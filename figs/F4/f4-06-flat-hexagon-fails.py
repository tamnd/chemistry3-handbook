"""F4, Chapter 6, fig:dep-flat-ring. Two faults of a flat ring of six carbons: the angle, and the view along each bond."""

import numpy as np
from _f4_06 import BAD, page, polar, spokes

from chb.figlib import FULL, figure


@figure("f4-06-flat-hexagon-fails", size=(FULL, 1.55), aspect="auto", kind="drawing",
        alt="At the left a flat hexagon with the angle 120 degrees at one corner. In the middle two bonds of a carbon with the "
            "angle 109.5 degrees. At the right the view along one bond of the flat ring: the two neighbours in the ring are "
            "one behind the other, and so are the hydrogens.")
def flat_hexagon_fails(c):
    page(c, FULL, 1.55, low=0.95)
    y = 3.2
    ring = [np.array([2.2, y]) + polar(90 - 60 * k, 1.05) for k in range(6)]
    c.path(ring, closed=True, width=1.2)
    c.arc(ring[3], 0.38, 30, 150, color=BAD, width=1.0)
    c.text(ring[3] + (0, 0.72), "120°", color=BAD)
    c.text((2.2, 1.3), "a flat ring needs this")
    o, half = np.array([6.75, 2.55]), 109.47 / 2
    for a in (90 - half, 90 + half):
        c.segment(o, o + polar(a, 1.25), width=1.2)
    c.arc(o, 0.38, 90 - half, 90 + half, color="accent", width=1.0)
    c.text(o + (0, 0.72), "109.5°", color="accent")
    c.text((6.75, 1.3), "but carbon has this")
    x = 11.5
    c.circle((x, y), 0.5, width=1.0)
    spokes(c, (x, y), ("CH2", "H", "H"), 15, 1.2, inner=0.5)
    spokes(c, (x, y), ("CH2", "H", "H"), 0, 1.1, left=(0,))
    c.text((x, 1.3), "along its bonds")
