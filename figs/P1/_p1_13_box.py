"""Shared by the figures of P1, Chapter 13, that count the hits of a small crowd on a piston.

Forty balls with the mass of a nitrogen molecule fly in a box of 24 x 20 x 3.45 nm at 300 K, and 1 bar follows. A ball does
not notice the others, so its way is exact: it goes to and fro between the walls. The places are random (a fixed seed). The
velocities toward the piston are the 40 middle values of the bell curve of Maxwell in a random order, so that the crowd has
the energy of its temperature. The moving figures press-the-box and same-push-fewer-hits have the same table in figure.js."""

import math
import os
import re
from statistics import NormalDist

import numpy as np
from _p1_13 import AIR, PUSH, ROOT

from chb.figlib import BACK

R = 8.31446261815324e-3                                 # kJ/(mol K), and 1 kJ/mol is 1 u nm^2/ps^2
M, N, L0, H, DEEP = 28.014, 40, 24.0, 20.0, 3.45        # u, balls, nm
BAR = 1e5 / 6.02214076e3                                # 1 u/(nm ps^2) in bar
BALL = 0.34                                             # nm, the size in the picture
WATCH = 100.0                                           # ps


def table():
    """x/L, y/H, and the two velocities at 300 K in nm/ps for each ball."""
    rng = np.random.default_rng(18)
    s = math.sqrt(R * 300 / M)
    v = np.array([NormalDist().inv_cdf((i + 0.5) / N) for i in range(N)])
    v *= s / math.sqrt((v * v).mean())
    return [[round(float(a), 4) for a in row] for row in
            zip(rng.uniform(0.02, 0.98, N), rng.uniform(0.02, 0.98, N), rng.permutation(v), rng.permutation(v), strict=True)]


CROWD = table()


def same_in(name):
    """True when the table in interactive/<name>/figure.js is this one."""
    with open(os.path.join(ROOT, "interactive", name, "figure.js"), encoding="utf-8") as f:
        text = re.search(r"var CROWD = (\[.*?\]\]);", f.read(), re.S).group(1)
    return [[float(a) for a in row.split(",")] for row in re.findall(r"\[([^\[\]]+)\]", text)] == CROWD


def fold(u, side):
    """The place in the box of a ball that has gone to u without walls."""
    u %= 2 * side
    return 2 * side - u if u > side else u


def hits(L, T):
    """(time in ps, push in u nm/ps) of each hit on the piston in the first 100 ps."""
    k, out = math.sqrt(T / 300), []
    for x, _, vx, _ in CROWD:
        v = vx * k
        a = x * L if v > 0 else 2 * L - x * L           # the way still to go to the piston is L - a, or that and 2L more
        t = ((L - a) % (2 * L)) / abs(v)
        while t <= WATCH:
            out.append((t, 2 * M * abs(v)))
            t += 2 * L / abs(v)
    return sorted(out)


def mean(L, T):
    """The hits in 1 ns, the mean push of a hit (u nm/ps) and the pressure (bar) over a long time."""
    k = math.sqrt(T / 300)
    v = [abs(row[2]) * k for row in CROWD]
    rate, force = sum(v) / (2 * L), M * sum(a * a for a in v) / L
    assert abs(force / (H * DEEP) * BAR / (N * R * T / (L * H * DEEP) * BAR) - 1) < 1e-3    # the law pV = N k_B T
    return 1000 * rate, force / rate, force / (H * DEEP) * BAR


def crowd(c, x, y, L, T, colour=AIR):
    """The box with its lower left corner at (x, y) after 100 ps, and the piston on the right."""
    c.path([(x + L + 5, y + H), (x, y + H), (x, y), (x + L + 5, y)], width=1.0)
    c.polygon([(x + L, y), (x + L + 1.2, y), (x + L + 1.2, y + H), (x + L, y + H)], fill="light", layer=BACK)
    k = math.sqrt(T / 300)
    for a, b, vx, vy in CROWD:
        p = fold(a * L + vx * k * WATCH, L), fold(b * H + vy * k * WATCH, H)
        # the drawn ball stays inside the walls
        q = [min(max(u, 1.3 * BALL), s - 1.3 * BALL) for u, s in zip(p, (L, H), strict=True)]
        c.circle((x + q[0], y + q[1]), BALL, color=colour, fill=colour, width=0.3)


def counter(c, x, y, L, T, wide, high):
    """The hits on the piston in 100 ps: a tick for each one, as high as its push. The base line is at (x, y), and `high` is
    the height of a push of 60 u nm/ps. Gives the number of ticks."""
    c.segment((x, y), (x + wide, y), width=0.6)
    marks = hits(L, T)
    for t, p in marks:
        c.segment((x + wide * t / WATCH, y), (x + wide * t / WATCH, y + high * p / 60), color=PUSH, width=1.3)
    for t in (0, 50, 100):
        c.segment((x + wide * t / WATCH, y), (x + wide * t / WATCH, y - 0.5), width=0.6)
        c.text((x + wide * t / WATCH, y - 1.7), f"{t} ps" if t else "0", size="footnotesize")
    return len(marks)
