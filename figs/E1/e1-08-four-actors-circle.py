"""E1, Chapter 8, fig:lau-circle. Chemistry, warmth, time and movement in three washes with the same result. The sizes are an idea and not measured."""

import math

from _e1 import page, tint
from _e1_08 import STRUT

from chb.figlib import FULL, figure

PARTS = (("chemistry", "#0F6868"), ("warmth", "#B45309"), ("time", "#6B7280"), ("movement", "#1D4ED8"))
WASHES = (("a boil wash", "in an old kettle", (16, 42, 26, 16), 0), ("40 °C and", "a modern powder", (44, 16, 24, 16), 150), ("by hand", "in a basin", (20, 16, 20, 44), 80))
assert all(sum(w[2]) == 100 for w in WASHES)


@figure("e1-08-four-actors-circle", size=(FULL, 2.15), kind="drawing",
        alt="Three circles of the same size, each cut in four pieces: chemistry, warmth, time and movement. In the boil wash warmth is the largest piece, at 40 °C with a "
            "modern powder it is chemistry, and by hand it is movement.")
def circles(c):
    page(c, FULL, 2.15)
    r = 1.95
    for k, (a, b, shares, start) in enumerate(WASHES):
        m, at = (2.2 + 4.52 * k, 3.35), float(start)
        for (name, colour), s in zip(PARTS, shares, strict=True):
            turn = 3.6 * s
            pts = [(m[0] + r * math.cos(math.radians(at - turn * i / 40)), m[1] + r * math.sin(math.radians(at - turn * i / 40))) for i in range(41)]
            c.path([m] + pts, closed=True, color=colour, width=1.0, fill=tint(colour, 0.7))
            q = math.radians(at - turn / 2)
            d = 0.52 * r if s > 30 else 0.58 * r
            c.text((m[0] + d * math.cos(q), m[1] + d * math.sin(q)), name, size="scriptsize" if s < 20 else "footnotesize")
            at -= turn
        c.text((m[0], 0.95), STRUT + a)
        c.text((m[0], 0.5), STRUT + b)
