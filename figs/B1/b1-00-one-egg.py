"""B1, Preface, fig:b1-one-egg. One pan with one egg, on the left before the heat and on the right after it, and what a lens for molecules would show."""

import math

import numpy as np
from _b1 import STRUT, outline, page
from _b1_05 import COLD, HOT, places, spline, thread
from chb.figlib import FULL, figure

COLOURS = "real"
X, Y, R = 6.73, 4.35, 2.25              # the pan
W2 = 2 * X - 2.1                         # the middle of the right lens


def half(points, left):
    """The part of a closed line on one side of the middle of the pan."""
    p = [q for q in points if (q[0] <= X) == left]
    k = max(range(len(p)), key=lambda i: math.dist(p[i], p[i - 1]))          # begin where the cut is
    return p[k:] + p[:k]


def lens(c, x, y, r, to):
    c.segment((x, y), to, color="muted", width=0.8)
    c.circle((x, y), r, n=90, fill="white", color="muted", width=1.0)


@figure("b1-00-one-egg", size=(FULL, 3.0), kind="story",
        alt="One egg in a dark pan, seen from above. In the left half the white is clear and one sees the pan through it. In the right half it is white and firm. A circle on the left shows four threads, "
            "each one folded to a small ball. A circle on the right shows the same threads open and caught in one another. Below stands what is the same: the atoms, and each bond along a chain.")
def egg(c):
    page(c, FULL, 3.0)
    c.polygon([(X - 0.2, Y + 2.1), (X - 0.16, Y + 3.2), (X + 0.16, Y + 3.2), (X + 0.2, Y + 2.1)], fill="#4B5563", color="#1F2937", width=0.8)
    c.circle((X, Y), R, n=120, fill="#6B7280", color="#1F2937", width=1.2)
    c.circle((X, Y), R - 0.2, n=120, fill="#374151", color=None)
    white = [tuple(q) for q in spline(outline(X, Y, 1.5, seed=8, rough=0.16, n=24), 8)]
    c.polygon(half(white, True), fill="#7C7D69", color="#9CA08F", width=0.8)
    c.polygon(half(white, False), fill="#FFFFFF", color="#D1D5DB", width=0.8)
    c.segment((X, Y - R + 0.2), (X, Y + R - 0.2), color="#E5E7EB", width=0.8, dash="dashed")
    c.circle((X, Y), 0.62, n=80, fill="#F5B324", color="#D08A0B", width=0.8)
    c.circle((X - 0.2, Y + 0.24), 0.13, fill="#FBE3A4", color=None)
    lens(c, 2.1, Y, 1.55, (X - 1.0, Y - 0.35))
    lens(c, W2, Y, 1.55, (X + 1.0, Y - 0.35))
    for dx, dy, t in ((-0.68, 0.62, 10), (0.7, 0.5, 75), (-0.5, -0.72, 140), (0.68, -0.68, 200)):
        thread(c, places(2.1 + dx, Y + dy, 0.21, t), width=1.7, halo=0.6, n=6)
    rng = np.random.default_rng(5)
    for angle, off in ((12, 0.62), (-28, -0.15), (58, 0.1), (100, -0.35)):
        a, u = math.radians(angle), np.linspace(-1.12, 1.12, 11)
        v = off + 0.24 * np.where(np.arange(11) % 2, 1, -1) * rng.uniform(0.5, 1, 11)
        thread(c, np.stack([W2 + u * math.cos(a) - v * math.sin(a), Y + u * math.sin(a) + v * math.cos(a)], axis=1), width=1.7, halo=0.6, n=6)
    c.text((2.1, Y + 2.0), STRUT + "before the heat", color=COLD)
    c.text((W2, Y + 2.0), STRUT + "after it", color=HOT)
    c.text((2.1, Y - 1.98), STRUT + "each chain by itself", color="mutedtext")
    c.text((W2, Y - 1.98), STRUT + "chains in a net", color="mutedtext")
    c.text((X, 1.15), STRUT + "\\textbf{the same:} the atoms, and each bond along a chain")
    c.text((X, 0.55), STRUT + "\\textbf{new:} the shape of the chains, and what they do to each other")
