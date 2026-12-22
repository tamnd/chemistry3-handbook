"""F1, Chapter 8, fig:vec-dichlorobenzenes. Two equal arrows on a ring at 60, 120 and 180 degrees, and their sum."""

import math

from _f1_08 import FIRST, HEAVY, SECOND, SUM, atom

from chb.figlib import FULL, figure

ARROW = 1.69                                               # debye, one Cl on the ring (nelson1967)
MEASURED = {60: "2.50", 120: "1.72", 180: "0"}
WORDS = {60: "2.93", 120: "1.69", 180: "0"}


def ray(angle, r):
    t = math.radians(angle)
    return r * math.cos(t), r * math.sin(t)


@figure("f1-08-dichlorobenzenes", size=(FULL, 2.9), panels=3, kind="drawing",
        alt="Three flat rings of six carbon atoms, each with two Cl: on neighbouring carbons, with one carbon between, and across the "
            "ring. Below each ring its two equal arrows stand tip to tail. The sums are 2.93, 1.69 and 0 debye. The measured values are "
            "2.50, 1.72 and 0 debye.")
def dichlorobenzenes(*panels):
    for c, angle in zip(panels, (60, 120, 180), strict=True):
        c.fixed = 1.0
        c.view(-2.0, 2.0, -3.75, 2.15)
        ring = [ray(60 * k, 0.85) for k in range(6)]
        for k in range(6):
            c.segment(ring[k], ring[(k + 1) % 6], width=1.1)
            if k % 2 == 0:
                c.segment(*(tuple(0.8 * v for v in ring[i % 6]) for i in (k, k + 1)), width=1.1)
        for way in (180, 180 + angle):
            c.segment(ray(way, 0.85), ray(way, 1.3), width=1.1)
            atom(c, ray(way, 1.55), "Cl", 0.27)
        u = 0.62
        first, second = ray(0, u * ARROW), ray(angle, u * ARROW)
        total = math.hypot(first[0] + second[0], first[1] + second[1]) / u
        assert abs(total - float(WORDS[angle])) < 0.005 or angle == 180 and total < 1e-9
        shift = (-(min(0, first[0], first[0] + second[0]) + max(0, first[0], first[0] + second[0])) / 2, -2.4 if angle != 180 else -1.75)
        turn, end = ((shift[0] + p[0], shift[1] + p[1]) for p in (first, (first[0] + second[0], first[1] + second[1])))
        lift = 0.12 if angle == 180 else 0
        if angle != 180:
            c.arrow(shift, end, color=SUM, width=2.1)
        c.arrow((shift[0], shift[1] - 0.3 * bool(lift) + lift), (turn[0], turn[1] - 0.3 * bool(lift) + lift), color=FIRST, width=HEAVY)
        c.arrow((turn[0], turn[1] - 0.3 * bool(lift) - lift), (end[0], end[1] - 0.3 * bool(lift) - lift), color=SECOND, width=HEAVY)
        c.text((0, -2.85), f"sum {WORDS[angle]} D" if angle != 180 else "sum 0", pos="center", color=SUM)
        c.text((0, -3.4), f"measured {MEASURED[angle]} D" if angle != 180 else "measured 0", pos="center")
