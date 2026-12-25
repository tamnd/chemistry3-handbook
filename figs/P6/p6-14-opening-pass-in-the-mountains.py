"""P6, Chapter 14, fig:top-opening. A pass with a line, people who cross it, and a clock."""

from _p6_14 import cos, ENERGY, FULL, line, MANY, page, radians, sin, slope, walker, WAY, words

from chb.figlib import figure


@figure("p6-14-opening-pass-in-the-mountains", size=(FULL, 3.0), kind="drawing",
        alt="A path goes from a valley on the left over a pass and down on the right. Five people climb, one steps over a red line at "
        "the top, two go down. Beside the line someone sits with a clock.")
def f(c):
    page(c, FULL, 3.0)
    up = slope(c, 0.3, 13.1, 1.0, 3.6, sharp=2.0, foot=0.3, width=2.2)
    line(c, (6.7, up(6.7) - 0.45), (6.7, up(6.7) + 1.75))
    for x, fast in ((1.6, 1.2), (3.3, 0.8), (4.3, 1.1), (4.9, 0.7), (5.7, 1.0), (6.95, 1.0), (8.6, 1.2), (10.6, 0.9)):
        walker(c, x, up(x) + 0.04, 0.85, color=WAY if x > 6.7 else MANY, fast=fast, light=x < 6.7)
    x, y = 8.15, 6.35
    c.circle((x, y), 0.62, width=1.4, fill="white")
    for a in range(0, 360, 30):
        c.segment((x + 0.52 * cos(radians(a)), y + 0.52 * sin(radians(a))), (x + 0.6 * cos(radians(a)), y + 0.6 * sin(radians(a))), width=0.8)
    c.path([(x, y), (x, y + 0.40)], width=1.6)
    c.path([(x, y), (x + 0.36, y - 0.16)], color=ENERGY, width=1.2)
    words(c, x + 0.8, y, "how many in one hour?", pos="right")
    words(c, 6.55, 6.6, "the line", pos="left", color=ENERGY)
    words(c, 1.6, 0.65, "one valley")
    words(c, 11.7, 0.65, "the other valley")
    words(c, 2.6, 4.9, "how crowded?", color=MANY)
    words(c, 2.6, 4.4, "how fast?", color=MANY)
