"""S14, Chapter 9, fig:gec-touching-length. Two sticks and two balls from the same amount of clay, and where they touch."""

import math

from _s14 import MARK, page

from chb.figlib import FULL, figure, tint

THICK, LONG = 0.42, 5.2                             # radius and length of a stick; the ball has the same volume
BALL = (0.75 * THICK ** 2 * LONG) ** (1 / 3)
assert math.isclose(math.pi * THICK ** 2 * LONG, 4 / 3 * math.pi * BALL ** 3)
CLAY = "#B7793F"


@figure("s14-09-touching-length", size=(FULL, 1.6), kind="drawing",
        alt="Left: two long sticks of clay lie on each other, and a thick teal line marks the whole length along which they touch. Right: two balls of the same amount of "
            "clay side by side, and one teal spot marks where they touch.")
def touching(c):
    page(c, FULL, 1.6)
    x0, y = 0.7, 2.4
    for s in (-1, 1):
        c.rounded_rect(x0, y + s * THICK - THICK, x0 + LONG, y + s * THICK + THICK, 0.12, fill=tint(CLAY, 0.5), color="ink", width=1.0)
    c.segment((x0 + 0.05, y), (x0 + LONG - 0.05, y), color=MARK, width=4.0)
    for s in (-1, 1):
        c.circle((9.9 + s * BALL, y), BALL, fill=tint(CLAY, 0.5), color="ink", width=1.0)
    c.circle((9.9, y), 0.12, color=MARK, fill=MARK, width=0.5)
    c.text((x0 + LONG / 2, 0.75), "touch along a line", color=MARK)
    c.text((9.9, 0.75), "touch at one spot", color=MARK)
