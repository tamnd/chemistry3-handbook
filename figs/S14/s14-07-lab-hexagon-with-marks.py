"""S14, Chapter 7, fig:rng-lab-hexagon. The hexagon from a triangle, the ring with two marks, and three lines of the notebook."""

import math

import numpy as np
from _s14 import page
from _s14_07 import MARKS_PAPER, RED, corners, ring

from chb.figlib import FULL, figure


@figure("s14-07-lab-hexagon-with-marks", size=(FULL, 2.2), kind="drawing",
        alt="Three drawings. (a) A triangle with sides of 18 cm. Two small lines divide each side into three equal parts of 6 cm, and three lines across the "
            "corners make a hexagon. (b) The hexagon with the numbers 1 to 6 on the outside and two torn dark pieces of paper on places 1 and 3. "
            "(c) A page of a notebook with three small rings: places 1 and 2, places 1 and 3, places 1 and 4.")
def lab(c):
    page(c, FULL, 2.2)
    # (a)
    s, x, y = 4.3, 2.35, 0.95
    a, b, t = np.array([x - s / 2, y]), np.array([x + s / 2, y]), np.array([x, y + s * math.sqrt(3) / 2])
    c.polygon([a, b, t], color="muted", width=0.9)
    third = []
    for p, q in ((t, b), (b, a), (a, t)):
        third += [p + (q - p) / 3, p + 2 * (q - p) / 3]
    c.polygon(third, width=1.7)
    assert all(abs(np.linalg.norm(third[k] - third[k - 1]) - s / 3) < 1e-9 for k in range(6))
    c.text((x, y - 0.28), "18 cm", size="footnotesize", color="mutedtext")
    c.text((x + 0.0, y + 2 * s / 3 * math.sqrt(3) / 2 + 0.2), "6 cm", size="footnotesize", color="mutedtext")
    # (b)
    at = (7.15, 2.75)
    p = ring(c, at, 1.35, numbers=True, more=0.5)
    for k in (1, 3):
        c.polygon([p[k - 1] + 1.0 * np.array(q) for q in MARKS_PAPER], fill="#374151", color="ink", width=0.7)
    # (c)
    c.polygon([(9.75, 0.75), (13.2, 0.75), (13.2, 4.95), (9.75, 4.95)], fill="white", color="muted", width=0.9)
    for k in range(8):
        c.segment((9.75, 1.2 + 0.5 * k), (13.2, 1.2 + 0.5 * k), color="light", width=0.6)
    c.segment((10.2, 0.75), (10.2, 4.95), color=RED, width=0.6)
    for k, place in enumerate((2, 3, 4)):
        v = 4.25 - 1.35 * k
        ring(c, (11.0, v), 0.45, marks={1: "dark", place: "dark"}, size=0.1)
        c.text((11.85, v), f"1 and {place}", pos="right", size="small", gap=0)
    for x, word in ((2.35, "(a)"), (7.15, "(b)"), (11.5, "(c)")):
        c.text((x, 0.25), word, size="small")
    assert len(corners(at, 1)) == 6
