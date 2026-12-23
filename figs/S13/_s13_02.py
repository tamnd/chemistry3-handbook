"""Shared by the figures of S13, Chapter 2: the alpha particle, the cloud of electrons, the way of a particle past a small
centre, a tube to look through, a person, and the counts of 1913."""

import csv
import math
import os
import random

from _s13 import ELECTRON, PROTON

from chb.figlib import tint

GOLD, LEAD, WAY, BACKWAY, FLASH, NIGHT = "#C8961E", "#6B7280", "#4B5563", "#B45309", "#D9F99D", "#1F2937"
HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "..", "..", "data/S13/geiger-marsden-1913/extract/angles.csv"), newline="", encoding="utf-8") as f:
    ROWS = [r for r in csv.DictReader(f) if r["series"] == "1"]
COUNT = {float(r["angle_deg"]): float(r["gold_N"]) for r in ROWS}       # gold, 1913, Table II, 15 to 150 degrees


def alpha(c, x, y, r=0.13):
    """The particle: a red ball with a plus, larger than an electron."""
    c.circle((x, y), r, fill=PROTON, color="white", width=0.4)
    s, w = 0.55 * r, max(0.6, 5.0 * r)
    c.segment((x - s, y), (x + s, y), color="white", width=w)
    c.segment((x, y - s), (x, y + s), color="white", width=w)


def cloud(c, x, y, r, n=60, seed=1, dot=0.028, free=0.0):
    """The electrons of an atom as dots, more of them near the middle. A dot is a place and no picture of an electron.
    No dot is drawn nearer to the middle than free."""
    rnd = random.Random(seed)
    for _ in range(n):
        q, a = r * rnd.random() ** 0.8, 2 * math.pi * rnd.random()
        if q > free:
            c.circle((x + q * math.cos(a), y + q * math.sin(a)), dot, color=None, fill=ELECTRON)


def way(p, half=60.0):
    """The way past a centre that pushes with k/r^2, computed in small steps. p is how far the straight line would pass
    the centre, and 1 is the distance where a head-on particle turns. Gives the points and the turn in degrees."""
    x, y, u, v, out = -half, float(p), 1.0, 0.0, [(-half, float(p))]
    while x * u + y * v < 0 or math.hypot(x, y) < half:
        r = math.hypot(x, y)
        t = 0.01 * r
        u, v = u + 0.25 * x * t / r ** 3, v + 0.25 * y * t / r ** 3
        x, y = x + u * t, y + v * t
        r = math.hypot(x, y)
        u, v = u + 0.25 * x * t / r ** 3, v + 0.25 * y * t / r ** 3
        out.append((x, y))
    turn = math.degrees(math.atan2(v, u))
    if p:
        # the formula of Rutherford, tan(turn/2) = 1/(2p)
        assert abs(turn - 2 * math.degrees(math.atan(1 / (2 * p)))) < 2.5, (p, turn)
    return out, turn


def clip(points, x0, x1, y0, y1):
    return [(x, y) for x, y in points if x0 <= x <= x1 and y0 <= y <= y1]


def tube(c, x, y, angle, length=1.3, r=0.16, colour="#475569"):
    """A microscope as a tube. (x, y) is the end with the screen, and the eye is at the other end."""
    a = math.radians(angle)
    e, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))

    def at(s, t):
        return x + s * e[0] + t * n[0], y + s * e[1] + t * n[1]
    c.polygon([at(0.08, -r), at(0.7 * length, -r), at(0.7 * length, r), at(0.08, r)], fill=tint(colour, 0.45), color=colour, width=0.7)
    c.polygon([at(0.7 * length, -0.6 * r), at(length, -0.6 * r), at(length, 0.6 * r), at(0.7 * length, 0.6 * r)],
              fill=tint(colour, 0.25), color=colour, width=0.7)
    c.segment(at(0, -1.5 * r), at(0, 1.5 * r), color="#4D7C0F", width=2.4)
    return at(length, 0)


def person(c, x, y, s=1.0, cloth="#4C7391", hair="#3D2B1F", skin="#C98F62", reach=(-1.2, -0.2)):
    """A person who sits and looks to the left. (x, y) is the middle of the head, and reach is the hand from the head."""
    def at(u, v):
        return x + s * u, y + s * v
    c.path([at(-0.1, -0.42), at(0.42, -0.5), at(0.72, -1.0), at(0.78, -2.1), at(-0.05, -2.1), at(-0.12, -1.2)], closed=True, fill=cloth, color=None)
    c.path([at(0.1, -0.85), at(-0.35, -1.25), at(*reach)], color=cloth, width=7.5 * s, smooth=True)
    c.circle(at(*reach), 0.13 * s, fill=skin, color=None)
    c.polygon([at(-0.02, -0.2), at(0.22, -0.2), at(0.25, -0.55), at(-0.02, -0.5)], fill=skin, color=None)
    c.circle(at(0, 0), 0.36 * s, fill=skin, color=None)
    c.polygon([at(-0.34, -0.02), at(-0.47, -0.1), at(-0.32, -0.16)], fill=skin, color=None)
    c.path([at(-0.27, 0.25), at(-0.1, 0.4), at(0.15, 0.42), at(0.38, 0.22), at(0.42, -0.08), at(0.28, -0.22), at(0.2, 0.08), at(0.0, 0.2)],
           closed=True, fill=hair, color=None)
