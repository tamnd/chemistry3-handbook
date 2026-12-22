"""F4, Chapter 11, fig:han-daily. Six things with their mirror images: a screw, a glove and a spring have a hand, a nail, a cup and
a spoon have none."""

import math

import numpy as np
from _f4_06 import polar
from _f4_11 import note, page

from chb.figlib import FULL, figure, tint


def helix(turns, r, pitch, n=60):
    """A right-handed coil that stands upright, as (x, y up, depth toward the reader)."""
    t = np.linspace(0, 2 * math.pi * turns, int(n * turns) + 1)
    out = np.stack([r * np.cos(t), pitch * t / (2 * math.pi), -r * np.sin(t)], axis=1)
    # right-handed: with x to the right, y up and z toward the reader, the turn from x to -z goes with a rise in y
    a, b = out[0], out[1]
    assert np.cross(a * (1, 0, 1), b * (1, 0, 1))[1] * (b - a)[1] > 0
    return out


def put(o, m, pts):
    return [(o[0] + m * x, o[1] + y) for x, y in pts]


def screw(c, o, m):
    c.path(put(o, m, [(-0.14, 0.1), (0.14, 0.1), (0.14, 1.55), (-0.14, 1.55)]), closed=True, fill="#C4C9D0", color="ink", width=0.7)
    c.path(put(o, m, [(-0.14, 0.1), (0.14, 0.1), (0.0, -0.18)]), closed=True, fill="#C4C9D0", color="ink", width=0.7)
    front = helix(6, 0.21, 0.22)
    for k in range(6):
        some = [(x, y + 0.14) for x, y, z in front if z > 1e-6 and k <= y / 0.22 <= k + 1]
        assert (some[-1][0] - some[0][0]) * (some[-1][1] - some[0][1]) > 0          # the front of a right-handed thread rises to the right
        c.path(put(o, m, some), color="ink", width=1.6)
    c.path(put(o, m, [(-0.4, 1.8), (0.4, 1.8), (0.16, 1.55), (-0.16, 1.55)]), closed=True, fill="#C4C9D0", color="ink", width=0.8)


def spring(c, o, m):
    p = helix(5, 0.36, 0.34)
    for back in (True, False):
        run = []
        for x, y, z in [*p, (0, 0, 0 if back else -1)]:
            if (z < 0) == back and (x, y, z) != (0, 0, -1):
                run.append((x, y))
            elif run:
                if len(run) > 2:
                    c.path(put(o, m, run), color="light" if back else "ink", width=2.0)
                run = []


def glove(c, o, m):
    parts = [[(-0.42, -0.1), (0.42, -0.1), (0.4, 0.95), (-0.4, 0.95)]]
    for (x, y), a, length, r in (((-0.29, 0.9), 97, 0.55, 0.125), ((-0.09, 0.92), 91, 0.72, 0.125), ((0.12, 0.92), 87, 0.66, 0.125),
                                 ((0.31, 0.9), 80, 0.46, 0.11), ((-0.34, 0.35), 130, 0.62, 0.14)):
        top = np.array([x, y]) + polar(a, length)
        parts.append([tuple(top + polar(t, r)) for t in np.linspace(a - 90, a + 90, 20)] +
                     [tuple(np.array([x, y]) + polar(t, r)) for t in np.linspace(a + 90, a + 270, 20)])
    for x in parts:
        c.path(put(o, m, x), closed=True, fill="ink", color="ink", width=1.8)
    for x in parts:
        c.path(put(o, m, x), closed=True, fill="#D9A15F", color=None)
    c.path(put(o, m, [(-0.46, -0.28), (0.46, -0.28), (0.46, -0.02), (-0.46, -0.02)]), closed=True, fill="#8A5A34", color="ink", width=0.8)


def nail(c, o, m):
    c.path(put(o, m, [(-0.08, 0.1), (0.08, 0.1), (0.08, 1.7), (-0.08, 1.7)]), closed=True, fill="#C4C9D0", color="ink", width=0.7)
    c.path(put(o, m, [(-0.08, 0.1), (0.08, 0.1), (0.0, -0.18)]), closed=True, fill="#C4C9D0", color="ink", width=0.7)
    c.path(put(o, m, [(-0.27, 1.7), (0.27, 1.7), (0.27, 1.82), (-0.27, 1.82)]), closed=True, fill="#C4C9D0", color="ink", width=0.7)


def cup(c, o, m):
    t = np.linspace(-90, 90, 30)
    for w, col in ((5.2, "ink"), (3.4, "#EEF2F6")):
        c.path(put(o, m, [(0.36 + 0.34 * math.cos(math.radians(a)), 0.72 + 0.36 * math.sin(math.radians(a))) for a in t]), color=col, width=w)
    c.path(put(o, m, [(-0.46, 1.35), (0.46, 1.35), (0.4, 0.05), (-0.4, 0.05)]), closed=True, fill="#EEF2F6", color="ink", width=0.9)
    e = np.linspace(0, 2 * math.pi, 50)
    c.path(put(o, m, [(0.46 * math.cos(a), 1.35 + 0.1 * math.sin(a)) for a in e]), closed=True, fill="white", color="ink", width=0.9)


def spoon(c, o, m):
    c.path(put(o, m, [(-0.05, 0.8), (0.05, 0.8), (0.09, -0.15), (-0.09, -0.15)]), closed=True, fill="#C4C9D0", color="ink", width=0.8)
    e = np.linspace(0, 2 * math.pi, 50)
    c.path(put(o, m, [(0.3 * math.cos(a), 1.25 + 0.5 * math.sin(a)) for a in e]), closed=True, fill="#C4C9D0", color="ink", width=0.8)
    c.path(put(o, m, [(0.21 * math.cos(a), 1.27 + 0.4 * math.sin(a)) for a in e]), closed=True, fill="#E3E7EC", color=None)


@figure("f4-11-hands-in-daily-life", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Six things, each beside its mirror image. Above, with a hand: a screw, a glove and a spring. Below, with no hand: a nail, a cup "
            "and a spoon.")
def daily(c):
    page(c, FULL, 2.5)
    rows = ((3.55, "#B45309", "with a hand", (("screw", screw), ("glove", glove), ("spring", spring))),
            (0.75, "#64748B", "with no hand", (("nail", nail), ("cup", cup), ("spoon", spoon))))
    for y, colour, words, things in rows:
        c.rounded_rect(0.05, y - 0.7, 13.4, y + 2.1, 0.12, color=None, fill=tint(colour, 0.9), layer=0)
        note(c, (1.25, y + 0.75), words, "ink")
        for k, (name, draw) in enumerate(things):
            x = 4.3 + 3.55 * k
            m = -1 if name == "cup" else 1
            draw(c, (x - 0.85, y), m)
            draw(c, (x + 0.85, y), -m)
            c.segment((x, y - 0.25), (x, y + 1.95), color="muted", width=0.8, dash="dashed")
            note(c, (x, y - 0.46), name)
