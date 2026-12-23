"""S15, Chapter 7, fig:run-check-bicycles. Eleven wheels and seven frames."""

import math

from _s15 import BUILDS, STRUT, page

from chb.figlib import FULL, figure


def wheel(c, x, y, r=0.42):
    c.circle((x, y), r, width=2.0)
    for a in range(0, 180, 45):
        u, v = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
        c.segment((x - u, y - v), (x + u, y + v), color="muted", width=0.4)
    c.circle((x, y), 0.07, n=16, width=0.6, fill="ink")


def frame(c, x, y, s=1.0):
    """A frame with its fork, its saddle and its bar, with no wheels."""
    p = {k: (x + s * u, y + s * v) for k, (u, v) in {"back": (-0.75, -0.3), "foot": (-0.12, -0.3), "seat": (-0.32, 0.38), "head": (0.42, 0.38), "front": (0.72, -0.3)}.items()}
    for a, b in (("back", "foot"), ("foot", "seat"), ("seat", "back"), ("seat", "head"), ("head", "foot"), ("head", "front")):
        c.segment(p[a], p[b], color=BUILDS, width=1.8)
    c.segment((p["seat"][0] - 0.16 * s, p["seat"][1] + 0.13 * s), (p["seat"][0] + 0.14 * s, p["seat"][1] + 0.13 * s), width=2.4)
    c.segment((p["head"][0] - 0.04 * s, p["head"][1] + 0.16 * s), (p["head"][0] + 0.2 * s, p["head"][1] + 0.2 * s), width=1.8)


@figure("s15-07-check-bicycles", size=(FULL, 1.8), kind="drawing",
        alt="Left: eleven wheels in two rows, six and five. Right: seven bicycle frames without wheels, four and three.")
def f(c):
    page(c, FULL, 1.8)
    for k in range(11):
        wheel(c, 0.75 + 0.98 * (k % 6) + (0.49 if k > 5 else 0), 3.75 - 1.3 * (k // 6))
    for k in range(7):
        frame(c, 7.45 + 1.62 * (k % 4) + (0.81 if k > 3 else 0), 3.75 - 1.35 * (k // 4), 0.9)
    c.text((3.2, 0.9), STRUT + "11 wheels")
    c.text((9.9, 0.9), STRUT + "7 frames")
