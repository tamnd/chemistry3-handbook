"""F2, Chapter 6, fig:bat-stir-bar-shapes. Which bar lies well on which ground: a straight one and an oval one in a round flask, a straight one on a flat ground."""

import math

from _f2_06 import HOT, STEEL, cross, good, tint

from chb.figlib import FULL, figure

R = 3.2                    # cm, the inside of a round flask of about 100 mL
HALF, THICK = 1.5, 0.35    # cm, half the length and half the thickness of the straight bar
LOW = R - math.sqrt(R * R - HALF * HALF)          # how far the glass lies below the middle of a bar that stands on its two ends
assert round(LOW, 2) == 0.37


def shell(c):
    pts = [(R * math.sin(math.radians(a)), R - R * math.cos(math.radians(a))) for a in range(-75, 76, 5)]
    c.path(pts, width=1.6, color="ink")


def straight(c, y):
    c.rounded_rect(-HALF, y, HALF, y + 2 * THICK, 0.12, fill="white", width=1.0)
    c.rounded_rect(-HALF + 0.25, y + 0.2, HALF - 0.25, y + 2 * THICK - 0.2, 0.05, fill=tint(STEEL, 0.3), color=None)


@figure("f2-06-stir-bar-shapes", size=(FULL, 1.95), panels=3, kind="drawing",
        alt="Three drawings of a stirring bar on the ground of a vessel. (a) A straight bar in a round flask touches the glass with its two ends only, and there is a gap under "
            "its middle. (b) An oval bar in the same flask lies on the glass with its middle. (c) A straight bar with a small ring lies on a flat ground.")
def shapes(a, b, d):
    for c in (a, b, d):
        c.view(-4.2, 4.2, -1.4, 4.2)
    edge = [(HALF * k / 10, R - math.sqrt(R * R - (HALF * k / 10) ** 2)) for k in range(-10, 11)]
    a.path(edge, closed=True, color=None, fill=tint(HOT, 0.35))
    shell(a)
    straight(a, LOW)
    a.segment((0, -0.75), (0, 0.18), color=HOT, width=0.8)
    a.text((0, -1.05), "gap", gap=0, size="small", color=HOT)
    cross(a, (3.0, 3.6), 0.45)
    shell(b)
    egg = [(1.35 * math.cos(math.radians(t)), 0.62 + 0.62 * math.sin(math.radians(t))) for t in range(0, 360, 6)]
    assert all(math.hypot(x, y - R) <= R + 1e-9 for x, y in egg)            # the oval bar is inside the flask
    b.path(egg, closed=True, fill="white", width=1.0)
    b.rounded_rect(-0.85, 0.42, 0.85, 0.82, 0.05, fill=tint(STEEL, 0.3), color=None)
    good(b, (3.0, 3.6), 0.45)
    d.path([(-3.2, 3.4), (-3.2, 0.0), (3.2, 0.0), (3.2, 3.4)], width=1.6)
    straight(d, 0.12)
    d.rounded_rect(-0.22, 0.0, 0.22, 0.12 + 2 * THICK + 0.12, 0.08, fill="white", width=1.0)
    good(d, (2.4, 3.6), 0.45)
    a.caption, b.caption, d.caption = "straight bar, round flask", "oval bar, round flask", "straight bar, flat ground"
