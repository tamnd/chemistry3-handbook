"""T1, Chapter 11, the opening. A flow sheet with ten boxes and two loops, and a snake with its tail in its mouth."""

import math

from _t1 import BACK, FILL, MARK, page, tint, words
from _t1_11 import mill

from chb.figlib import FULL, figure

H = 3.0
GREEN = "#4D7C0F"


def snake(c, x, y, r):
    """The body begins thin at the mouth and goes round to the head. Angles in degrees, against the clock."""
    first, last = 68.0, 418.0
    n = 180

    def half(t):                                                         # half the width of the body on its way t from 0 to 1
        return 0.05 + 0.3 * math.sin(math.pi / 2 * min(1, t / 0.55)) - 0.09 * max(0, (t - 0.8) / 0.2)

    def at(a, d):
        return x + (r + d) * math.cos(math.radians(a)), y + (r + d) * math.sin(math.radians(a))

    ts = [k / n for k in range(n + 1)]
    ang = [first + (last - first) * t for t in ts]
    c.path([at(a, half(t)) for a, t in zip(ang, ts)] + [at(a, -half(t)) for a, t in zip(ang[::-1], ts[::-1])], closed=True, color=GREEN, width=1.1,
           fill=tint(GREEN, 0.55), layer=FILL)
    for k in range(6, 34):                                               # a pattern on the back
        t = k / 35
        a = first + (last - first) * t
        d = 0.55 * half(t)
        c.path([at(a - 2.6, 0), at(a, d), at(a + 2.6, 0), at(a, -d)], closed=True, color=None, fill=tint(GREEN, 0.1), layer=FILL)
    # the head covers the tail
    b = last
    top = [at(b - 6, 0.27), at(b + 2, 0.42), at(b + 10, 0.42), at(b + 20, 0.27), at(b + 27, 0.1), at(b + 14, 0.07)]
    low = [at(b + 14, -0.07), at(b + 25, -0.12), at(b + 18, -0.27), at(b + 9, -0.36), at(b + 1, -0.36), at(b - 6, -0.27)]
    c.path(top + low, closed=True, color=GREEN, width=1.1, fill=tint(GREEN, 0.35), layer=MARK)
    c.circle(at(b + 9, 0.22), 0.07, color=None, fill="white", layer=MARK)
    c.circle(at(b + 9, 0.22), 0.04, color=None, fill="ink", layer=MARK)


@figure("t1-11-opening-snake", size=(FULL, H), kind="drawing",
        alt="Left: a flow sheet with ten empty boxes. Five stand in the upper row, and an arrow runs back over three of them. From the last one the way goes down to the lower row, where two boxes and a third one below them form a second loop. Right: a snake that lies in a ring and holds its own tail in its mouth.")
def way(c):
    page(c, FULL, H)
    mill(c, (1.35, 3.1, 4.85, 6.6, 8.35), 5.6, 3.2, 1.35, w=1.05, h=0.75, names=False, over=0.95)
    snake(c, 11.35, 3.8, 1.5)
    words(c, 4.9, 7.0, "ten boxes, two loops")
    words(c, 11.35, 7.0, "no beginning, no end")
    c.segment((9.35, 0.7), (9.35, 7.2), color="light", width=0.8, layer=BACK)
