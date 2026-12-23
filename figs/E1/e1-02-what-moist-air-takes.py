"""E1, Chapter 2, fig:hai-moist-air. The length of a lock: straight, as a curl, and after an hour in moist air (sato2025)."""

import math

from _e1 import page
from _e1_02 import HAIR, STRUT, tint

from chb.figlib import FULL, figure

LENGTHS = ((25.0, "straight", 0), (5.5, "as a curl", 1), (19.0, "after an hour", 1))     # cm


def lock(length, flat, s, n=5):
    """The line of a lock that has 25 cm of hair and hangs down over `length` cm, with n turns. s is the scale."""
    pts, m = [], 240
    a = 0.0
    if length < 24.9:                                   # the half width of the turns, so that the way along the line stays 25 cm
        lo, hi = 0.0, 3.0
        for _ in range(50):
            a = (lo + hi) / 2
            way = sum(math.hypot(a * (math.cos(2 * math.pi * n * (k + 1) / 400) - math.cos(2 * math.pi * n * k / 400)), length / 400,
                                 flat * a * (math.sin(2 * math.pi * n * (k + 1) / 400) - math.sin(2 * math.pi * n * k / 400))) for k in range(400))
            lo, hi = (a, hi) if way < 25 else (lo, a)
        assert abs(way - 25) < 0.05
    for k in range(m + 1):
        t = 2 * math.pi * n * k / m
        pts.append((s * a * (1 - math.cos(t)), -s * (length * k / m) + s * 0.28 * a * math.sin(t)))
    return pts


@figure("e1-02-what-moist-air-takes", size=(FULL, 2.7), kind="graph",
        alt="Three locks hang beside a scale in centimetres. The straight one reaches 25.0, the curl 5.5, and after an hour in moist air it reaches 19.0. "
            "The curl takes 19.5 centimetres from the length at first and 6.0 after the hour.")
def moist_air(c):
    page(c, FULL, 2.7)
    s, top = 0.205, 6.1
    for v in range(0, 26, 5):
        y = top - s * v
        c.segment((1.1, y), (12.9, y), color="#D1D5DB", width=0.6)
        c.text((0.95, y), str(v), pos="left", gap=0, color="mutedtext")
    c.text((0.1, top + 0.38), STRUT + "cm", pos="right", gap=0, color="mutedtext")
    for k, (n, words, turns) in enumerate(LENGTHS):
        x = 2.3 + 4.0 * k
        pts = [(x + p, top + q) for p, q in lock(n, 0.9, s)]
        for d in (-0.12, 0.0, 0.12):
            c.path([(p + d, q) for p, q in pts], color=HAIR if d == 0 else tint(HAIR, 0.3), width=1.6)
        c.segment((x - 0.4, top), (x + 0.75, top), color="ink", width=2.0)
        c.text((x + 0.15, 0.42), STRUT + words)
        if k:
            y0, y1 = top - s * 25, top - s * n
            c.segment((x + 1.5, y0), (x + 1.5, y1), color="ink", width=1.0)
            for y in (y0, y1):
                c.segment((x + 1.38, y), (x + 1.62, y), color="ink", width=1.0)
            c.text((x + 1.7, top - s * (12.5 if k == 1 else 22.5)), f"{25.0 - n:.1f} cm", pos="right", gap=0)
        c.text((x + 0.95, top - s * (n - 2.5)), f"{n:.1f} cm long" if k == 0 else f"{n:.1f} cm", pos="right", gap=0) if k != 1 else c.text((x + 0.15, top - s * 7.5), f"{n:.1f} cm", pos="center")
