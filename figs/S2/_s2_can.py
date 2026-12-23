"""The cold can of S2, for Chapters 6 and 11. Copy this file without a change.

can(a, wet=0.0) is a closed drink can on the line y = 0, 1.7 units wide and 2.95 high. `wet` goes from 0 (dry) to 1 (large drops, and one
that runs down). ring(a, w) is the wet ring under it: draw it before the can. With hole=True the drink runs out at the left side, and its
drops and its ring (fill=DRINK, line=DRINK_LINE) are brown.
beads(a, shape, ...) puts clear drops on any flat shape: a cup, a window, a mirror. The drops are always clear, with a bright spot,
because they are water from the air and never the drink.
onto(a, p, q) is the way back: a dashed arrow like away() of _s2.py, from the air at p to the cold thing at q. It says that water
condenses there. Nobody can see this water on its way."""

import math
import random

import numpy as np
from _s2 import INK, WATER, WATER_EDGE, box, inside, oval, spline

SKIN, SKIN_LINE, BAND, METAL, METAL_LINE = "#7C5CB8", "#3F2A6B", "#F4B63F", "#D5DBE2", "#5B6472"
DRINK, DRINK_LINE = "#8A4B22", "#5A2D10"
CLEAR = "#DDF2FC"


def bead(a, p, r):
    """One clear drop that sits on a thing."""
    x, y = p
    a.shape(spline([(x, y + r), (x + 0.86 * r, y + 0.35 * r), (x + 0.92 * r, y - 0.45 * r), (x, y - 1.05 * r), (x - 0.92 * r, y - 0.45 * r), (x - 0.86 * r, y + 0.35 * r)]), CLEAR, WATER_EDGE, 0.9)
    a.dot((x - 0.3 * r, y + 0.25 * r), 0.24 * r, "#FFFFFF")


def beads(a, shape, r=0.09, gap=0.36, seed=1, room=1.25):
    """Clear drops on a flat shape, in rows that are not quite even. r is the size of a drop, gap the way from one to the next."""
    p, rng = np.asarray(shape, float), random.Random(seed)
    (x0, y0), (x1, y1) = p.min(axis=0), p.max(axis=0)
    y, odd = y0 + 0.5 * gap, False
    while y < y1:
        x = x0 + (0.9 if odd else 0.4) * gap
        while x < x1:
            q = (x + rng.uniform(-0.2, 0.2) * gap, y + rng.uniform(-0.2, 0.2) * gap)
            k = r * rng.uniform(0.65, 1.2)
            if inside(p, [(q[0] + room * k * u, q[1] + room * k * v) for u, v in ((-1, 0), (1, 0), (0, -1), (0, 1))]).all():
                bead(a, q, k)
            x += gap
        y, odd = y + 0.86 * gap, not odd


def ring(a, w=1.05, fill=WATER, line=WATER_EDGE):
    """The wet ring round the foot of a can, seen a little from above."""
    a.shape(spline([(-w, 0.02), (-0.7 * w, 0.2 * w), (0, 0.26 * w), (0.75 * w, 0.2 * w), (w, 0.0), (0.72 * w, -0.2 * w), (0.05 * w, -0.27 * w), (-0.72 * w, -0.2 * w)]), fill, line, 1.2)


def can(a, wet=0.0, hole=False, seed=3):
    """A closed drink can. See the head of this file."""
    foot = [(x, 0.12 - 0.2 * math.sqrt(max(0, 0.7 ** 2 - x * x)) + 0.02) for x in np.linspace(0.7, -0.7, 16)]
    a.shape([(-0.7, 0.14), (-0.85, 0.32), (-0.85, 2.42), (-0.66, 2.75), (0.66, 2.75), (0.85, 2.42), (0.85, 0.32), (0.7, 0.14), *foot], METAL, None)
    low = [(x, 0.32 - 0.2 * math.sqrt(max(0, 0.85 ** 2 - x * x))) for x in np.linspace(0.85, -0.85, 20)]
    top = [(x, 2.42 - 0.2 * math.sqrt(max(0, 0.85 ** 2 - x * x))) for x in np.linspace(-0.85, 0.85, 20)]
    body = [*top, *low]
    a.shape(body, SKIN, None)
    a.shape([(x, y + 1.02 + 0.16 * math.sin(3.7 * x)) for x, y in low] + [(x, y + 0.62 + 0.16 * math.sin(3.7 * x)) for x, y in reversed(low)], BAND, None)
    a.stroke([(-0.62, 2.05), (-0.62, 0.55)], "#A58AD6", 3.0, soft=False)
    a.stroke(top, METAL_LINE, 1.0, soft=False)
    a.stroke([(-0.66, 2.75), (-0.85, 2.42), (-0.85, 0.32), (-0.7, 0.14), *reversed(foot), (0.7, 0.14), (0.85, 0.32), (0.85, 2.42), (0.66, 2.75)], SKIN_LINE, 1.6, soft=False)
    a.shape(oval((0, 2.77), 0.67, 0.17), METAL, METAL_LINE, 1.3)
    a.shape(oval((0, 2.78), 0.54, 0.12), "#EEF1F4", METAL_LINE, 0.8)
    a.shape(oval((0.08, 2.79), 0.2, 0.055), METAL, METAL_LINE, 0.9)
    if hole:
        a.shape(spline([(-0.5, 0.82), (-0.6, 0.35), (-0.55, -0.02), (-0.38, 0.0), (-0.36, 0.4), (-0.38, 0.82)]), DRINK, DRINK_LINE, 1.0)
        a.dot((-0.44, 0.86), 0.12, INK)
    if wet:
        shape = [(x, y - 0.03) for x, y in top] + low
        beads(a, shape, 0.045 + 0.075 * wet, 0.27 + 0.13 * wet, seed)
        if wet > 0.7:
            a.stroke([(0.4, 1.7), (0.42, 1.1), (0.4, 0.6)], CLEAR, 4.0 * a.size)
            bead(a, (0.4, 0.5), 0.17)


def onto(a, p, q, sway=0.12, color=WATER_EDGE):
    """The dashed arrow from the air at p to the cold thing at q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = float(np.linalg.norm(q - p))
    e = (q - p) / d
    n = np.array([-e[1], e[0]])
    t = np.linspace(0, 1, 60)[:, None]
    w = p + t * (d - 0.2) * e + sway * np.sin(2 * math.pi * t) * d / 1.6 * n
    for k in range(0, 54, 11):
        a.stroke(w[k:k + 7], color, 2.4, soft=False)
    m = w[-1]
    a.shape([m - 0.08 * e + 0.15 * n, m - 0.08 * e - 0.15 * n, m + 0.2 * e], color, color, 0.8)
