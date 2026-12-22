"""F2, Chapter 4, fig:wei-ring. The ring on the neck of a flask from above, from below, and level, when it is one line."""

import math

from _f2_04 import PUSH, WATER, tint

from chb.figlib import FULL, figure


@figure("f2-04-ring-as-an-ellipse", size=(FULL, 2.35), panels=3, kind="apparatus",
        alt="Three views of the neck of a flask with a ring round it. From above and from below the ring is an ellipse, with the water in the middle of it. "
            "With the eye level the front and the back of the ring are one line, and the curve of the water touches it.")
def ring(a, b, d):
    R = 5.0
    for c, tilt, cap in ((a, 1, "eye too high"), (b, 0, "eye level"), (d, -1, "eye too low")):
        c.view(-9, 9, -9, 9)
        s = 1.55
        n = 60
        # the water: a shallow dish, seen under the same angle
        pts = [(R * math.cos(2 * math.pi * i / n), s * abs(tilt) * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]
        surface = [(x, 2.2 * (x / R) ** 4) for x in [R * (2 * i / 40 - 1) for i in range(41)]]
        c.path([(-R, -8.5), *surface, (R, -8.5)], closed=True, color=None, fill=tint(WATER, 0.78))
        c.path(surface, color=WATER, width=1.2)
        if tilt:
            front = [p for p in pts if p[1] * tilt <= 1e-9]
            back = [p for p in pts if p[1] * tilt >= -1e-9]
            c.path(sorted(back), color=PUSH, width=0.9, dash="dashed")
            c.path(sorted(front), color=PUSH, width=1.4)
        else:
            c.segment((-R, 0), (R, 0), color=PUSH, width=1.4)
        for x in (-R, R):
            c.segment((x, -8.5), (x, 8.5), width=1.1)
        c.caption = cap
