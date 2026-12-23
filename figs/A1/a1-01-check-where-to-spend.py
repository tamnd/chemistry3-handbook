"""A1, Chapter 1, fig:qst-check-spend. Three laboratories, three triangles."""

from _a1_01 import STRUT, page, triangle

from chb.figlib import FULL, figure

LABS = (("A", 1, 4), ("B", 4, 1), ("C", 3, 3))


@figure("a1-01-check-where-to-spend", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Three triangles with a square corner. A: the flat side is 1, the standing side is 4. B: the flat side is 4, the standing side is 1. C: both sides are 3.")
def labs(c):
    page(c, FULL, 1.75)
    for x, (name, a, b) in zip((0.6, 4.2, 9.3), LABS, strict=True):
        triangle(c, x, 1.25, a, b, 0.75, (f"{a} \\%", f"{b} \\%", ""))
        c.text((x + 0.375 * a, 0.3), STRUT + name)
