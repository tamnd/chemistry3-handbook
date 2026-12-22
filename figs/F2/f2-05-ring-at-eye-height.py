"""F2, Chapter 5, fig:mak-ring-at-eye-height. The ring of a flask as an eye sees it from above, at its height and from below."""

import math

from _f2_05 import DEEP, PUSH, WATER

from chb.figlib import WIDE, figure

R, TILT = 1.0, 0.24                                              # the neck, and how open the oval is
BOW = 0.3                                                        # the depth of the curved surface


def oval(u0, u1, y=0.0, open_=TILT, r=R):
    """A part of the ring from the angle u0 to u1; the front is where the sine is negative in a view from above."""
    return [(r * math.cos(math.radians(u)), y + open_ * r * math.sin(math.radians(u))) for u in range(u0, u1 + 1, 6)]


@figure("f2-05-ring-at-eye-height", size=(WIDE, 2.5), panels=3, kind="apparatus",
        alt="The neck of a flask three times, with the ring and the surface of the water. From above and from below the ring is an open oval with a front and a back, and the lowest "
            "point of the water does not touch the front. With the eye at its height the ring is one straight line, and the lowest point of the water stands on it.")
def eyes(*cs):
    for c, side, name in zip(cs, (1, 0, -1), ("from above", "at its height", "from below"), strict=True):
        c.view(-2.1, 2.1, -2.35, 2.35)
        c.caption = name
        top = BOW                                                 # the edge of the water; its lowest point is in the plane of the ring
        dish = [(R * u / 10, BOW * (u / 10) ** 2) for u in range(-10, 11)]
        c.path([(-R, -1.8), (R, -1.8), *reversed(dish)], closed=True, color=None, fill=DEEP)
        c.path(dish, color=WATER, width=1.0)
        for s in (-1, 1):
            c.segment((s * R, -1.8), (s * R, 1.8), width=1.0)
        if side == 0:
            c.segment((-1.12 * R, 0), (1.12 * R, 0), width=1.8, color=PUSH)
        else:
            c.path(oval(180, 360, open_=side * TILT), width=1.8, color=PUSH)          # the front, near the eye
            c.path(oval(0, 180, open_=side * TILT), width=0.9, color=PUSH, dash="dashed")
        c.circle((0, 0), 0.07, fill="ink", color=None)
        c.text((1.15, top + 0.75), "", pos="right")
        if side:
            c.text((1.2, -side * 0.3), "front", pos="right", color=PUSH)
            c.text((1.2, side * 0.3), "back", pos="right", color=PUSH)
