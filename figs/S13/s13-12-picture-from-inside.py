"""S13, Chapter 12, fig:dec-picture-from-inside. A person in a ring of detectors, and the curve of fluorine-18."""

import math

from _s13 import page
from _s13_12 import GAMMA, HALF, HOUR, LIVE, left, person, ray, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

T = HALF["F-18"] / HOUR
assert abs(left(6, T) - 0.103) < 0.0005 and abs(left(24, T) - 1.1e-4) < 0.05e-4


@figure("s13-12-picture-from-inside", size=(FULL, 2.75), kind="apparatus",
        alt="On the left a person in the middle of a ring of detectors. From one spot in the chest two gamma rays go in opposite "
            "directions, and each one hits a detector. On the right the curve of fluorine-18 against time in hours: one half after "
            "1.8 hours, one tenth after 6 hours.")
def two(c):
    page(c, FULL, 2.75)
    x, y, r = 3.0, 3.75, 2.55
    for k in range(24):
        a, b = math.radians(15 * k - 6.3), math.radians(15 * k + 6.3)
        hit = k in (1, 13)
        pts = [(x + q * math.cos(w), y + q * math.sin(w)) for q, w in ((r, a), (r, b), (r + 0.35, b), (r + 0.35, a))]
        c.path(pts, closed=True, color="ink", width=0.6, fill=GAMMA if hit else tint("#64748B", 0.6))
    person(c, x, y - 2.05, 4.1, fill=tint("#CA8A04", 0.8))
    p = (x, y + 0.6)
    u, v = math.cos(math.radians(15)), math.sin(math.radians(15))
    q = (x + 0.0, y + 0.0)
    c.circle(q, 0.11, color=GAMMA, fill=GAMMA, width=0.4)
    for s in (1, -1):
        ray(c, (q[0] + 0.12 * s * u, q[1] + 0.12 * s * v), (x + s * (r - 0.05) * u, y + s * (r - 0.05) * v), GAMMA, waves=7)
    c.text((x, 0.2), "a ring of detectors", size="footnotesize")
    f = ph.Frame(c, (0, 8), (0, 1.1), box=(7.6, 1.4, 12.9, 5.7))
    f.axes("", r"\text{Share left}", "", "", xticks=(0, 2, 4, 6, 8), yticks=(0, 0.5, 1))
    c.curve(f.fn(lambda t: left(t, T)), color=LIVE)
    c.text((10.25, 0.5), "Time (h)")
    c.point(f(6, left(6, T)), color=LIVE, r=2.4)
    c.text(f(6, 0.2), "one tenth")
    c.point(f(T, 0.5), color=LIVE, r=2.4)
    c.text(f(T + 0.3, 0.54), "one half", pos="right")
