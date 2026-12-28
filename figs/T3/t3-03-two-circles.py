"""T3, Chapter 3, fig:cta-two-circles. The waste of the two roads as two areas. No scheme."""

import math

from _t3 import GONE, MASS, page, says, tint, words
from _t3_03 import NEW, OLD

from chb.figlib import figure


@figure("t3-03-two-circles", size=(5.3, 2.7), kind="drawing",
        alt="Two hatched circles whose area is the waste for one kilogram of ibuprofen: 3.70 kilograms for the older road with six steps, 0.77 kilograms for the road of 1992 with three steps. Beside each stands a circle of the same size for one kilogram of product.")
def circles(c):
    page(c, 5.3, 2.7)
    k = 1.05                                                        # radius in cm of one kilogram
    y = 3.7
    for x, r, name in ((4.6, OLD, ["older road,", "six steps"]), (10.9, NEW, ["road of 1992,", "three steps"])):
        rad = k * math.sqrt(r["e"])
        c.circle((x, y), rad, fill=tint(GONE, 0.72), color=GONE, width=0.9)
        s = -rad + 0.18
        while s < rad:
            h = math.sqrt(rad * rad - s * s)
            u = math.sqrt(0.5)
            c.segment((x + s * u - h * u, y + s * u + h * u), (x + s * u + h * u, y + s * u - h * u), color=GONE, width=0.5)
            s += 0.18
        c.rounded_rect(x - 0.72, y - 0.24, x + 0.72, y + 0.24, 0.08, color=GONE, width=0.5, fill="white")
        words(c, x, y, f"{r['e']:.2f} kg", colour=GONE)
        px = x - rad - k - 0.15
        c.circle((px, y), k * 0.999, fill=tint(MASS, 0.55), color=MASS, width=0.9)
        words(c, px, y, "1 kg", colour="ink")
        words(c, x, 1.2, name)
    words(c, 0.3, 0.4, "blue-grey: product, hatched: waste", pos="right", colour="mutedtext")
    says(c, 13.2, 0.4, "computed as upper limits")
