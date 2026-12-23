"""S14, Chapter 7, fig:rng-to-graphite. One ring, two, seven, and a piece of the net in graphite."""

import math

from _s14 import page
from _s14_07 import PALE, net

from chb.figlib import FULL, figure

R = 0.42
SEVEN = ((0, 0), (1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
SHEET = [(i, j) for j in range(-2, 3) for i in range(-3, 4) if -2 <= i + j / 2 <= 2]


@figure("s14-07-ring-to-graphite", size=(FULL, 1.75), kind="structure",
        alt="Four drawings in a row: one ring of six, two rings that share a side, seven rings of which one is in the middle, and a piece of a net of rings. "
            "Short free lines at the edge of the net show that it goes on.")
def growing(c):
    page(c, FULL, 1.75)
    y = 2.55
    net(c, (1.0, y), ((0, 0),), r=R, fill=PALE)
    net(c, (3.1 - R * math.sqrt(3) / 2, y), ((0, 0), (1, 0)), r=R, fill=PALE)
    points, sides = net(c, (6.0, y), SEVEN, r=R, fill=PALE)
    assert len(points) == 24
    at = (10.9, y)
    points, sides = net(c, at, SHEET, r=R, fill=PALE)
    ends = [k for s in sides for k in s]
    for k, q in points.items():
        if ends.count(k) == 2:
            two = [points[b if a == k else a] for a, b in sides if k in (a, b)]
            u = 2 * q - two[0] - two[1]
            c.segment(q, q + 0.24 * u / math.hypot(*u), color="muted", width=1.2)
    for x, words in ((1.0, "one ring"), (3.1, "two"), (6.0, "seven"), (10.9, "a piece of the net")):
        c.text((x, 0.3), words, size="small")
