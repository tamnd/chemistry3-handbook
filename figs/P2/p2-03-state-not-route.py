"""P2, Chapter 3, fig:hea-state-not-route. Two paths up one hill: their lengths differ and the height does not."""

import math

from _p2_03 import HEAT_IN, SYSTEM

from chb.figlib import WIDE, figure

A, B = (0.8, 0.6), (8.4, 3.4)


def short(k):
    s = k / 80
    return (A[0] + (B[0] - A[0]) * s, A[1] + (B[1] - A[1]) * (3 * s * s - 2 * s ** 3))


def long(k):
    s = k / 80
    y = A[1] + (B[1] - A[1]) * s + 2.6 * math.sin(math.pi * s ** 1.3)
    return (A[0] + (B[0] - A[0]) * s, y)


@figure("p2-03-state-not-route", size=(WIDE, 2.4), kind="drawing",
        alt="Two paths from a start to an end that lies higher. One path climbs steadily. The other one climbs over a peak "
            "and comes down to the same end. The difference of height between start and end is one and the same.")
def state_not_route(c):
    c.curve([short(k) for k in range(81)], color="ink", width=1.3)
    c.curve([long(k) for k in range(81)], color="muted", width=1.3, dash="dashed")
    for p, name, pos in ((A, "start", "below"), (B, "end", "above right")):
        c.point(p, color=SYSTEM)
        c.text(p, name, pos=pos)
    c.text((5.6, 1.75), "path 1", pos="below right")
    c.text((3.2, 4.0), "path 2", pos="above left", color="muted")
    c.helper(A, (10.4, A[1]))
    c.helper(B, (10.4, B[1]))
    c.arrow((9.9, A[1]), (9.9, B[1]), color=HEAT_IN, width=1.2)
    c.label((10.0, 2.0), r"\Delta H", pos="right", color=HEAT_IN)
