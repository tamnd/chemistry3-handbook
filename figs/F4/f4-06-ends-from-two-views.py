"""F4, Chapter 6, fig:dep-ends. The distance of the ends of butane is made of a part along the bond and a part across it."""

import numpy as np
from _f4_06 import SPOKE, STEP, B, clock, ends, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ALONG = B + 2 * STEP
assert (round(ALONG, 2), round(SPOKE, 2), round(2 * SPOKE, 2)) == (2.55, 1.44, 2.88)
assert round((ALONG ** 2 + SPOKE ** 2) ** 0.5, 2) == round(ends(60), 2) == 2.93


@figure("f4-06-ends-from-two-views", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="At the left the four carbons of butane from the side at 0 degrees, with the lengths 0.51, 1.53 and 0.51 along the "
            "bond. In the middle and at the right the same chain from the end, at 60 and at 180 degrees: two spokes of 1.44, "
            "and the distance across between their tips, 1.44 and 2.88 angstroms.")
def ends_from_two_views(c):
    page(c, FULL, 1.9, low=0.25)
    s, o = 1.35, np.array([3.0, 2.5])
    p = [o + s * np.array(v) for v in ((-B / 2 - STEP, SPOKE), (-B / 2, 0), (B / 2, 0), (B / 2 + STEP, SPOKE))]
    c.path(p, width=1.4)
    c.segment(p[0], p[3], color="accent", width=1.0, dash="dashed")
    for q in p:
        c.circle(q, 0.09, n=20, fill="ink")
    c.text((p[0] + p[3]) / 2 + (0, 0.28), "2.55 Å", color="accent")
    y = 1.75
    marks = [p[0][0], p[1][0], p[2][0], p[3][0]]
    for a, b, words in zip(marks, marks[1:], ("0.51", "1.53", "0.51")):
        ph.dimension(c, (a, y), (b, y))
        c.text(((a + b) / 2, y - 0.3), words, color="mutedtext")
    c.text((3.0, 0.55), "from the side", color="mutedtext")
    for x, angle, words in ((8.0, 60, "1.44 Å"), (11.4, 180, "2.88 Å")):
        o = np.array([x, 2.5 if angle == 60 else 3.2])
        size = SPOKE * (s if angle == 60 else 0.85)
        a, b = o + clock(0, size), o + clock(angle, size)
        c.segment(o, a, width=1.4)
        c.segment(o, b, width=1.4)
        shift = np.array([0.0, 0.0]) if angle == 60 else np.array([0.35, 0])
        c.segment(a + shift, b + shift, color="accent", width=1.0, dash="dashed")
        c.text((a + b) / 2 + ((0.35, 0.3) if angle == 60 else (0.95, 0)), words, color="accent")
        c.text(o + clock(0, size / 2) - (0.42, 0), "1.44", color="mutedtext")
        for q in (o, a, b):
            c.circle(q, 0.09, n=20, fill="ink")
        c.text((x, 1.2), f"{angle}°")
        c.text((x, 0.55), "from the end", color="mutedtext")
