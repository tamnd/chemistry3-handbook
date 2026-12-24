"""F7, Chapter 4, fig:mtb-lab-cut. The triangle from both sides and the sheet with the places."""

import math

from _f7 import MIRROR, page
from _f7_01 import DARK, PAPER, SHADE, polar
from _f7_04 import PLACE, moved, square

from chb.figlib import FULL, figure

R = 8 / math.sqrt(3)                                                              # the way from the middle to a corner, for sides of 8 cm


@figure("f7-04-lab-triangle-to-cut", size=(FULL, 2.3), kind="drawing",
        alt="Left, the front of a triangle of card with a dot in the middle and a, b, c in the corners. Its side is 8 centimetres. In the middle its back, darker and without a dot, turned over about the line through a, with a at the right and b and c exchanged. Right, a sheet of paper with the outline of the triangle, the numbers 1, 2 and 3 at the corners and three broken lines, each from a corner through the middle.")
def cut(c):
    page(c, FULL, 2.3)
    r = 1.45
    assert abs(2 * R * math.sin(math.radians(60)) - 8) < 1e-9
    for x, state, fill, words in ((1.75, "abc", PAPER, "front"), (5.75, moved("abc", "s1"), SHADE, "back")):
        at = (x, 3.2)
        c.path([polar(r, a, at) for a in PLACE], closed=True, color=DARK, fill=fill, width=1.3)
        for a, letter in zip(PLACE, state, strict=True):
            c.text(polar(0.64 * r, a, at), letter, tick=True)
        if words == "front":
            c.circle(at, 0.08, color=None, fill=DARK)
        c.text((x + 0.3, 0.5), words, tick=True)
    p, q = polar(r, 240, (1.75, 3.2)), polar(r, 0, (1.75, 3.2))
    dx, dy = 0.27 * math.sin(math.radians(30)), -0.27 * math.cos(math.radians(30))
    c.arrow((p[0] + dx, p[1] + dy), (q[0] + dx, q[1] + dy), color="muted", width=0.9, both=True)
    c.label(((p[0] + q[0]) / 2 + 0.62, (p[1] + q[1]) / 2 - 0.42), r"8\,\mathrm{cm}", pos="center", size="small")
    at = (10.6, 3.2)
    square(c, (8.25, 1.05), (12.95, 5.5), color="muted", fill="white", width=0.9)
    c.path([polar(r, a, at) for a in PLACE], closed=True, color=DARK, width=1.1)
    for k, a in enumerate(PLACE):
        c.segment(polar(r, a, at), polar(1.15, a + 180, at), color=MIRROR, width=1.1, dash="dashed")
        c.text(polar(r + 0.3, a, at), str(k + 1), tick=True)
    c.text((10.6, 0.5), "sheet with the places", tick=True)
