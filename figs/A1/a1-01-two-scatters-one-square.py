"""A1, Chapter 1, fig:qst-two-scatters. Two causes at right angles: 5 and 1 percent, and 5 and 0.1 percent."""

import math

from _a1_01 import STRUT, page, triangle

from chb.figlib import FULL, figure

PAIRS = ((5, 1), (5, 0.1))
assert [round(math.hypot(a, b), 2) for a, b in PAIRS] == [5.10, 5.00]


@figure("a1-01-two-scatters-one-square", size=(FULL, 1.2), aspect="auto", kind="drawing",
        alt="Two triangles with a square corner. Left: the flat side is the sampling, 5 percent, the standing side is the method, 1 percent, and the long side is "
            "5.10 percent. Right: the standing side is so short, 0.1 percent, that the triangle is nearly a line; the long side is 5.00 percent.")
def two(c):
    page(c, FULL, 1.2)
    for x, (a, b) in zip((0.3, 7.1), PAIRS, strict=True):
        triangle(c, x, 1.3, a, b, 0.94, (f"sampling, {a} \\%", f"{b:g} \\%", ""))
        c.text((x + 2.0, 2.3), STRUT + f"together: {math.hypot(a, b):.2f} \\%", color="#374151")
    c.text((2.6, 0.3), STRUT + "the old instrument", color="mutedtext")
    c.text((9.5, 0.3), STRUT + "the new instrument", color="mutedtext")
