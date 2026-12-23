"""S14, Chapter 3, fig:brg-laue-spots. The spots of a cubic crystal with the beam along an edge, computed from the rule of Bragg.

The cell of zinc sulfide has an edge of 541 pm, and only planes with three odd or three even numbers reflect. The rays are
a mixture with waves from 40 to 150 pm. The plate stands 3.5 cm behind the crystal. The size of a spot is only drawn: it
gets smaller with the size of the three numbers.
"""

import math

from _s14_03 import FILL, page

from chb.figlib import WIDE, figure

EDGE, NEAR, FAR, PLATE = 541.0, 40.0, 150.0, 3.5

SPOTS = {}
for h in range(-13, 14):
    for k in range(-13, 14):
        for m in (1, 2, 3):
            if (h, k) == (0, 0) or len({h % 2, k % 2, m % 2}) > 1:
                continue
            if m == 2 and (h + k + m) % 4 == 2:
                continue                                     # zinc and sulfur work against each other here
            g = h * h + k * k + m * m
            rays = 2 * m * EDGE / g
            forward = EDGE / rays - m                        # the part of the way that goes to the plate
            if NEAR <= rays <= FAR and forward > 0:
                x, y = PLATE * h / forward, PLATE * k / forward
                # the turn away from the beam is twice the angle of Bragg
                d = EDGE / math.sqrt(g)
                assert abs(math.atan2(math.hypot(x, y), PLATE) - 2 * math.asin(rays / (2 * d))) < 1e-9
                SPOTS.setdefault((round(x, 3), round(y, 3)), []).append(g)


@figure("s14-03-laue-spots", size=(WIDE, 3.5), kind="spectrum",
        alt="A pale plate with one large dark spot in the middle and dozens of small dark spots around it. The pattern looks the same after a quarter turn, and its left half is the mirror image of its right half.")
def laue_spots(c):
    page(c, WIDE, 3.5)
    x0, y0 = 2.54 * WIDE / 2, 2.54 * 3.5 / 2
    c.rounded_rect(x0 - 4.2, y0 - 4.2, x0 + 4.2, y0 + 4.2, 0.1, color="muted", width=0.9, fill="#EFE8D9", layer=FILL)
    for (x, y), g in SPOTS.items():
        if max(abs(x), abs(y)) < 4.0:
            c.circle((x0 + x, y0 + y), 0.03 + 0.55 / math.sqrt(min(g)) ** 1.15, color=None, fill="#2B2F36")
    c.circle((x0, y0), 0.42, color=None, fill="#2B2F36")
    c.circle((x0, y0), 0.52, color="#8C8577", width=1.6)
