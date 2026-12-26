"""P7, Chapter 3, fig:com-check-what-is-a-cloud. Four drawings for the check: two single moments and two means."""

import math

from _p7 import ANION, STRUT, WATER, ion, page, tint
from _p7_03 import haze

from chb.figlib import BACK, FULL, figure


@figure("p7-03-check-what-is-a-cloud", size=(FULL, 1.85), kind="particles",
        alt="Four squares with a plus ion in the middle. A: one minus ion near it. B: one minus and two plus ions farther away. C: an even ring "
            "of haze round the ion with an empty gap between them. D: a haze that is darkest at the ion and fades outwards.")
def check(c):
    page(c, FULL, 1.85)
    side, y = 2.95, 2.5
    xs = (1.72, 5.06, 8.4, 11.74)
    for x, letter, below in zip(xs, "ABCD", ("one moment", "one moment", "a mean", "a mean"), strict=True):
        c.path([(x - side / 2, y - side / 2), (x + side / 2, y - side / 2), (x + side / 2, y + side / 2), (x - side / 2, y + side / 2)],
               closed=True, width=0.7, color="muted", fill=tint(WATER, 0.95) if letter in "AB" else "white", layer=BACK)
        c.text((x, 4.35), r"\strut\textbf{" + letter + "}")
        c.text((x, 0.55), STRUT + below)
    ion(c, xs[0] + 0.62, y + 0.4, -1, 0.17)
    for s, dx, dy in ((-1, -1.05, 0.75), (1, 0.85, 0.95), (1, 0.5, -1.05)):
        ion(c, xs[1] + dx, y + dy, s, 0.17)
    c.circle((xs[2], y), 1.2, color=None, fill=tint(ANION, 0.6), layer=BACK)
    c.circle((xs[2], y), 0.75, color=None, fill="white", layer=BACK)
    haze(c, xs[3], y, 0.55, out=2.6, dark=0.95)
    for x in xs:
        ion(c, x, y, 1, 0.2)
    assert math.hypot(0.62, 0.4) < 0.75
