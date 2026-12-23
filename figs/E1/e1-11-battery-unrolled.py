"""E1, Chapter 11, fig:led-battery-unrolled. The five layers of a lithium-ion cell, and the roll that is made of them."""

import math

from _e1 import page
from _e1_11 import CARBON, OXIDE, words

from chb.figlib import FILL, FULL, figure, tint

LAYERS = (("a sheet of metal", "#D97706", 0.10, 0.55), ("carbon", CARBON, 0.24, 0.25), ("plastic, full of holes and liquid", "#0284C7", 0.12, 0.82),
          ("an oxide of a metal", OXIDE, 0.24, 0.3), ("a sheet of metal", "#71717A", 0.10, 0.55))


def slab(c, x, y, long, wide, high, colour, light):
    """A flat box in a slanting view, with the lower corner in front at (x, y)."""
    d = (0.95 * wide, 0.42 * wide)
    a, b = (x, y + high), (x + long, y + high)
    c.path([a, b, (b[0] + d[0], b[1] + d[1]), (a[0] + d[0], a[1] + d[1])], closed=True, color="ink", width=0.6, fill=tint(colour, light), layer=FILL)
    c.path([(x, y), (x + long, y), b, a], closed=True, color="ink", width=0.6, fill=tint(colour, max(0, light - 0.25)), layer=FILL)
    c.path([(x + long, y), (x + long + d[0], y + d[1]), (b[0] + d[0], b[1] + d[1]), b], closed=True, color="ink", width=0.6, fill=tint(colour, max(0, light - 0.15)), layer=FILL)
    return d


@figure("e1-11-battery-unrolled", size=(FULL, 2.35), kind="drawing",
        alt="Left: a cell as a roll, seen from its end, as a spiral of thin layers in a case. Right: the layers one above the other: a sheet of metal, "
            "carbon, a plastic sheet with holes, an oxide of a metal, and another sheet of metal.")
def unrolled(c):
    page(c, FULL, 2.35)
    x, y = 1.75, 3.3
    c.circle((x, y), 1.55, fill="#E4E4E7", color="ink", width=1.2, layer=FILL)
    c.circle((x, y), 1.4, fill="white", color=None, layer=FILL)
    for shift, colour, w in ((0.0, CARBON, 2.0), (0.105, "#0284C7", 0.8), (0.21, OXIDE, 2.0), (0.315, "#0284C7", 0.8)):
        pts = []
        for k in range(0, 1051, 6):
            r = 0.2 + shift + 0.42 * k / 360
            if r > 1.36:
                break
            pts.append((x + r * math.cos(math.radians(k)), y + r * math.sin(math.radians(k))))
        c.path(pts, color=colour, width=w)
    words(c, x, 1.15, ["rolled up,", "in its case"])
    for k, (name, colour, high, light) in enumerate(LAYERS):
        yy = 0.55 + 1.0 * k
        slab(c, 4.35, yy, 3.6, 0.95, high, colour, light)
        if k == 2:
            for i in range(11):
                for j in range(3):
                    t = 0.2 + 0.3 * j
                    c.circle((4.35 + 0.95 * 0.95 * t + 0.22 + 0.32 * i, yy + high + 0.42 * 0.95 * t), 0.035, fill="ink", color=None)
        c.segment((8.95, yy + 0.32), (9.2, yy + 0.32), color="muted", width=0.6)
        words(c, 9.2, yy + 0.32, name if k != 2 else ["a plastic sheet,", "full of holes"], pos="right")
