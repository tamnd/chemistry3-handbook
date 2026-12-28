"""M3, Chapter 4, section 4. Four plates with two holes each, for a check question."""

# names
import math

from _crack import plate
from _m3 import LINE, arrow, page, says, words

from chb.figlib import FULL, MAIN, figure
# end

H = 2.4


@figure("m3-04-check-where-it-tears", size=(FULL, H), kind="drawing",
        alt="Four wide plates that are pulled up and down, each with two places marked 1 and 2. Plate a: a slit across the pull and a slit along the pull. Plate b: a round hole and an oval hole that lies across the pull. Plate c: a round hole and an oval hole that stands along the pull. Plate d: a long slit and a short slit, both across the pull, with ends of the same radius.")
def tears(c):
    page(c, FULL, H)
    s = 2.54 * FULL / 4

    def hole(x, y, a, b):
        c.polygon([(x + a * math.cos(2 * math.pi * i / 90), y + b * math.sin(2 * math.pi * i / 90)) for i in range(90)], fill="#ffffff", color=LINE, width=1.3, layer=MAIN)

    shapes = (((0.5, 0.05), (0.05, 0.5)), ((0.4, 0.4), (0.5, 0.2)), ((0.4, 0.4), (0.2, 0.5)), ((0.62, 0.05), (0.2, 0.05)))
    for k, (one, two) in enumerate(shapes):
        x, y0, y1 = s * (k + 0.5), 1.3, 4.7
        plate(c, x - 1.45, y0, x + 1.45, y1)
        for (a, b), y, name in ((one, 3.85, "1"), (two, 2.15, "2")):
            hole(x - 0.15, y, a, b)
            words(c, x + 1.15, y, name)
        for u in (-0.9, 0, 0.9):
            arrow(c, x + u, y1 + 0.08, x + u, y1 + 0.5, width=1.8)
            arrow(c, x + u, y0 - 0.08, x + u, y0 - 0.5, width=1.8)
        words(c, x - 1.35, 5.5, rf"\textbf{{{'abcd'[k]}}}", pos="right", gap=0)
    says(c, 13.35, 0.25, "drawn")
