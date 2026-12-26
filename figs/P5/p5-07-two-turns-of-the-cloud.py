"""P5, Chapter 7, fig:ram-two-turns. A stick turns once, and its softness along the field goes up and down twice."""

import math

from _p5 import GREY, STRUT, TURN, page, tint
from _p5_07 import cloud

from chb.figlib import figure


def soft(turn):
    """The softness along the field, which points up: 1 along the bond, 0.45 across it."""
    return 0.45 + 0.55 * math.cos(math.tau * turn) ** 2


@figure("p5-07-two-turns-of-the-cloud", size=(5.3, 2.75), kind="graph",
        alt="Nine drawings of a stick with one dark end and an oval cloud, turning clockwise from upright through a full turn. Under them a curve with a dot for each drawing: high when the stick stands upright, at the start, after half a turn and at the end, and low when it lies flat, after a quarter and three quarters.")
def turns(c):
    page(c, 5.3, 2.75)
    fx, fy = lambda t: 2.0 + 10.6 * t, lambda s: 0.6 + 2.6 * s
    c.arrow((0.7, 4.6), (0.7, 6.2), color=GREY, width=1.6, both=True)
    c.text((0.7, 6.25), STRUT + "field", pos="above", size="small", gap=0)
    for k in range(9):
        t = k / 8
        a = math.pi / 2 - math.tau * t
        x, y = fx(t), 5.4
        cloud(c, x, y, 0.62, 0.36, math.degrees(a))
        dx, dy = 0.33 * math.cos(a), 0.33 * math.sin(a)
        c.segment((x - dx, y - dy), (x + dx, y + dy), color=GREY, width=2.0)
        c.circle((x + dx, y + dy), 0.15, color="ink", fill="ink", width=0.7)
        c.circle((x - dx, y - dy), 0.15, color="ink", fill="white", width=0.9)
        c.segment((x, 4.65), (x, fy(soft(t)) + 0.1), color="light", width=0.6)
        c.circle((x, fy(soft(t))), 0.08, color=TURN, fill=TURN, width=0.4)
    c.path([(fx(k / 200), fy(soft(k / 200))) for k in range(201)], color=TURN, width=1.6)
    c.segment((2.0, 1.0), (12.8, 1.0), width=0.8)
    for t, name in ((0, "0"), (0.25, "a quarter"), (0.5, "half a turn"), (0.75, "three quarters"), (1, "one turn")):
        c.segment((fx(t), 1.0), (fx(t), 0.9), width=0.8)
        c.text((fx(t), 0.88), STRUT + name, pos="below", size="small", gap=0)
    for k, w in enumerate(("softness", "along", "the field")):
        c.text((1.75, 3.0 - 0.42 * k), STRUT + w, pos="left", size="small", gap=0)
