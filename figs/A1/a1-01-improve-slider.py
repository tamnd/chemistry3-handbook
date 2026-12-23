"""A1, Chapter 1, fig:qst-improve. The method stays at 1 percent, and the sampling falls from 5 to 2.5 and to 1 percent."""

import math

from _a1_01 import STRUT, page, triangle

from chb.figlib import FULL, figure

STEPS = ((5, 1), (2.5, 1), (1, 1))
assert [round(math.hypot(a, b), 2) for a, b in STEPS] == [5.10, 2.69, 1.41]


@figure("a1-01-improve-slider", size=(FULL, 1.1), aspect="auto", kind="drawing",
        alt="Three triangles. The method stays at 1 percent. The sampling is 5, 2.5 and 1 percent, and the long side is 5.10, 2.69 and 1.41 percent.")
def steps(c):
    page(c, FULL, 1.1)
    for x, (a, b) in zip((0.3, 7.1, 11.0), STEPS, strict=True):
        triangle(c, x, 1.3, a, b, 1.05, (f"{a:g} \\%", f"{b:g} \\%", ""))
        c.text((x + 1.05 * a / 2, 0.3), STRUT + f"together {math.hypot(a, b):.2f} \\%", color="#374151")
