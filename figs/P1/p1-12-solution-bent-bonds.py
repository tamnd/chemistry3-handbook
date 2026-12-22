"""P1, Chapter 12, fig:mag-solution-bent-bonds. The ring of cyclopropane with the mixes that its angles ask for."""

import math

from _p1_12 import DOWN, body

from chb.figlib import WIDE, figure

SHARE_H = -math.cos(math.radians(114.5)) / (1 - math.cos(math.radians(114.5)))
SHARE = (1 - 2 * SHARE_H) / 2                                      # of s, in each mix that points into the ring
BETWEEN = math.degrees(math.acos(-SHARE / (1 - SHARE)))
BESIDE = (BETWEEN - 60) / 2
assert round(100 * SHARE_H, 1) == 29.3 and round(100 * SHARE, 1) == 20.7 and round(BETWEEN, 1) == 105.1
assert round(BESIDE, 1) == 22.6


@figure("p1-12-solution-bent-bonds", size=(WIDE, 2.7), kind="orbital",
        alt="A triangle of three carbon atoms. From each atom two lobes go to its neighbours, but they point 23 degrees beside "
            "the straight side, outwards. The two lobes of a side meet outside of the line.")
def bent_bonds(c):
    c.fixed = 1.0
    r = 1.75
    ring = [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in (90, 210, 330)]
    for a, p in zip((90, 210, 330), ring, strict=True):
        for s in (-1, 1):
            t = math.radians(a + 180 + s * (30 + BESIDE))
            body(c, p, SHARE, (math.cos(t), math.sin(t), 0), 0.42, back=False)
    for p, q in zip(ring, ring[1:] + ring[:1], strict=True):
        c.segment(p, q, color="ink", width=0.8, dash="dashed")
    p = ring[1]
    t = math.radians(60 + BESIDE)
    c.segment(p, (p[0] + 2.35 * math.cos(t), p[1] + 2.35 * math.sin(t)), color="ink", width=0.8)
    c.arc(p, 2.0, 60, 60 + BESIDE, color="ink", width=0.8)
    c.text((p[0] + 2.35 * math.cos(t), p[1] + 2.35 * math.sin(t)), "23°", pos="left", gap=7)
    for p in ring:
        c.circle(p, 0.2, fill="white", color=DOWN, width=0.8)
        c.label(p, r"\mathrm{C}", pos="center", size="footnotesize")
