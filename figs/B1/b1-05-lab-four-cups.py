"""B1, Chapter 5, fig:fld-lab-glasses. Four glasses after an hour, as the text expects them. A sketch, no photograph."""

import math

import numpy as np
from _b1 import STRUT, page
from _b1_04 import spline
from chb.figlib import FULL, figure

COLOURS = "real"
WATER, WHITE = "#DCEBF2", "#FFFFFF"


def glass(c, x, y, wide=2.3, high=2.7, fill=1.7, liquid=WATER):
    """A glass with a liquid up to `fill`."""
    w = wide / 2
    c.polygon([(x - 0.86 * w, y + 0.12), (x + 0.86 * w, y + 0.12), (x + 0.945 * w, y + fill), (x - 0.945 * w, y + fill)], fill=liquid, color=None)
    c.path([(x - w, y + high), (x - 0.86 * w, y), (x + 0.86 * w, y), (x + w, y + high)], color="muted", width=1.4)
    c.segment((x - 0.945 * w, y + fill), (x + 0.945 * w, y + fill), color="#7FA7B8", width=0.9)


def lump(c, x, y, r, seed):
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 2 * math.pi, 11)[:-1]
    d = r * rng.uniform(0.7, 1.15, 10)
    p = np.stack([x + d * np.cos(t), y + 0.7 * d * np.sin(t)], axis=1)
    c.polygon(spline(np.vstack([p, p[:1]]), 6), fill=WHITE, color="#9CA3AF", width=0.8)


@figure("b1-05-lab-four-cups", size=(FULL, 2.2), kind="apparatus",
        alt="Four glasses. Water: a faint white cloud and some thin threads. Salt water: nearly clear, with two thin threads. Vinegar: white pieces that float and lie on the ground. Cooked: one firm white piece on the ground, clear water.")
def draw(c):
    page(c, FULL, 2.2)
    xs, y = (1.9, 5.05, 8.35, 11.65), 1.35
    rng = np.random.default_rng(7)
    for x in xs:
        glass(c, x, y)
    for r in (0.72, 0.55, 0.38):
        t = np.linspace(0, 2 * math.pi, 60)
        c.polygon([(xs[0] + 1.15 * r * math.cos(a), y + 0.85 + 0.85 * r * math.sin(a)) for a in t], fill=WHITE, color=None, opacity=0.35)

    def threads(x, n):
        for k in range(n):
            a, b = x - 0.6 + 1.0 * k / max(n - 1, 1), y + 0.35 + 0.25 * (k % 3)
            p = [(a + 0.17 * i, b + 0.16 * i + rng.uniform(-0.12, 0.12)) for i in range(5)]
            p = [(min(max(u, x - 0.85), x + 0.85), v) for u, v in p]
            c.path(spline(p, 8), color="#9CB6C2", width=1.9)
            c.path(spline(p, 8), color=WHITE, width=1.0)
    threads(xs[0], 5)
    threads(xs[1], 2)
    for k, (a, b, r) in enumerate(((-0.55, 0.32, 0.27), (0.05, 0.3, 0.3), (0.6, 0.33, 0.24), (-0.3, 0.8, 0.2), (0.4, 0.95, 0.22), (-0.65, 1.3, 0.17), (0.0, 1.45, 0.24), (0.68, 1.42, 0.16))):
        lump(c, xs[2] + a, y + b, r, k)
    c.polygon([(xs[3] - 0.42, y + 0.14), (xs[3] + 0.4, y + 0.14), (xs[3] + 0.5, y + 0.52), (xs[3] + 0.1, y + 0.68), (xs[3] - 0.36, y + 0.56)], fill=WHITE, color="#9CA3AF", width=1.0)
    c.segment((0.3, y - 0.03), (13.1, y - 0.03), color="light", width=1.4)
    for x, name, what in zip(xs, ("water", "salt water", "vinegar", "cooked"), ("threads, a thin cloud", "less of it", "white pieces", "as it was")):
        c.text((x, y + 3.05), STRUT + name)
        c.text((x, 0.75), STRUT + what, color="mutedtext")
