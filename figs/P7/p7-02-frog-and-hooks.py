"""P7, Chapter 2, fig:sit-frog-and-hooks. The loop of 1786 and its three borders."""

import math

from _p7 import GREY, METAL, STRUT, page, tint

from chb.figlib import FULL, MARK, figure

SKIN = "#7A8F5A"


@figure("p7-02-frog-and-hooks", size=(FULL, 2.35), kind="drawing",
        alt="Left: two legs of a frog hang from a metal hook on an iron rail, and one foot touches an iron post. Right: the same as "
            "a loop with three parts, nerve and muscle, first metal and second metal, and a question mark at each of the three "
            "places where two parts touch.")
def frog(c):
    page(c, FULL, 2.35)
    # what he saw
    c.path([(0.4, 5.0), (5.4, 5.0), (5.4, 5.3), (0.4, 5.3)], closed=True, width=0.7, fill=tint(METAL, 0.35))
    c.path([(4.7, 0.5), (5.0, 0.5), (5.0, 5.0), (4.7, 5.0)], closed=True, width=0.7, fill=tint(METAL, 0.35))
    c.path([(2.6, 5.0), (2.6, 4.35)], width=2.2, color=GREY)
    c.arc((2.45, 4.35), 0.15, 180, 360, width=2.2, color=GREY)
    legs = ([(2.4, 4.05), (1.75, 3.2), (2.3, 2.2), (1.6, 1.35)], [(2.65, 4.05), (3.35, 3.35), (3.35, 2.4), (4.35, 1.75)])
    for leg in legs:
        c.path(leg, color=SKIN, width=7.5, smooth=True)
    c.circle((2.52, 4.12), 0.26, color=SKIN, width=0.8, fill=SKIN)
    for foot, way in ((legs[0][-1], (200, 235, 270)), (legs[1][-1], (-30, 0, 30))):
        for a in way:
            c.segment(foot, (foot[0] + 0.36 * math.cos(math.radians(a)), foot[1] + 0.36 * math.sin(math.radians(a))), color=SKIN, width=1.6)
    c.text((0.4, 5.35), STRUT + "iron fence", pos="above right", gap=1)
    c.text((2.35, 4.6), STRUT + "metal hook", pos="left", gap=1)
    c.text((1.3, 2.6), STRUT + "two legs", pos="left", gap=0)
    # the same as a loop
    m, r = (10.1, 2.9), 1.75
    for a, b, colour, dash, width in ((95, 205, SKIN, "solid", 7), (215, 325, GREY, "solid", 4), (335, 445, METAL, "solid", 10)):
        c.arc(m, r, a, b, color=colour, width=width, dash=dash)
    for a in (90, 210, 330):
        p = (m[0] + r * math.cos(math.radians(a)), m[1] + r * math.sin(math.radians(a)))
        c.circle(p, 0.3, width=0.9, fill="white", layer=MARK)
        c.text(p, "?")
    c.text((8.35, 4.2), STRUT + "nerve and", pos="left", gap=0)
    c.text((8.35, 3.75), STRUT + "muscle", pos="left", gap=0)
    c.text((11.95, 4.2), STRUT + "second", pos="right", gap=0)
    c.text((11.95, 3.75), STRUT + "metal", pos="right", gap=0)
    c.text((m[0], m[1] - r - 0.2), STRUT + "first metal", pos="below", gap=1)
    c.text(m, STRUT + "one loop")
