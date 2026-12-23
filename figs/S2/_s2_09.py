"""Shared by the figures of S2, Chapter 9: a hill of water from the side, the sheets of paper, a pipette, the water strider, a pond.

The hills have the width and the height that a calculation gives for drops of 0.05 mL on a sheet like baking paper (an angle of 100 degrees
at the edge). Nobody measured them. MM is the size of one millimetre in units of the drawing."""

import math

import numpy as np
from _s2 import INK, PEOPLE, WATER, WATER_EDGE, box, oval, spline, tube

BAKING, BAKING_LINE = "#EAD3A4", "#9A7B45"
SOAP, SOAP_LINE = "#F6D465", "#8A6A1E"
POND, POND_LINE, DENT = "#A9DBF2", "#4A9CC7", "#74BCE0"
WIDE = (0, 5.8, 7.6, 8.9, 10.0, 11.0, 11.8, 12.6, 13.4, 14.0, 14.7, 15.3)      # millimetres, for 0 to 11 drops
HIGH = (0, 2.7, 3.2, 3.4, 3.6, 3.8, 3.9, 4.0, 4.0, 4.1, 4.1, 4.2)


def dome(w, h, n=40):
    """The outline of a hill from the side, from its left foot over the top to its right foot. A small hill is round, a wide one is flat on top."""
    p = 2.0 + 0.9 * max(0.0, 1 - 2.4 * h / w)
    return [(-w / 2 * math.cos(t), h * math.sin(t) ** (2 / p)) for t in (math.pi * k / n for k in range(n + 1))]


def hill(a, w, h, deep=0.0, line=WATER_EDGE, width=1.6):
    """A hill of water on the line y = 0. With `deep` it is seen a little from above, and its foot is an oval, `deep` times as high as wide."""
    top = dome(w, h)
    foot = [(w / 2 * math.cos(t), -deep * w / 2 * math.sin(t)) for t in (math.pi * k / 24 for k in range(1, 24))] if deep else []
    a.shape(top + foot, WATER, line, width)
    if line is None:
        return
    s = min(1.0, h / 0.6)
    a.stroke([(-0.33 * w, 0.52 * h), (-0.25 * w, 0.74 * h), (-0.12 * w, 0.86 * h)], "#FFFFFF", 2.6 * s + 0.6)


def drops_hill(a, n, mm, deep=0.0):
    """The hill of n drops, mm units for a millimetre."""
    hill(a, WIDE[n] * mm, HIGH[n] * mm, deep)


def line_through(a, w, deep):
    """The front of the circle, seen through the water of a hill."""
    a.stroke([(w / 2 * math.cos(t), -deep * w / 2 * math.sin(t)) for t in (math.pi * (0.03 + 0.94 * k / 30) for k in range(31))], "#58788F", 1.7, soft=False)


def spill(a, p, r, n, mm, deep):
    """Water that runs out of the hill of n drops, over the line, at the place p. Draw it after the hill."""
    a.shape(oval(p, 1.3 * r, r), WATER, WATER_EDGE, 1.6)
    a.shape(oval((0, 0), WIDE[n] * mm / 2 - 0.02, deep * WIDE[n] * mm / 2 - 0.02), WATER, None)


def reach(a, who, edge, q, sleeve=0.45, thick=0.5):
    """An arm that comes from the side of the picture, from the point `edge` on its frame, to the hand q."""
    v, (x0, y0), (x1, y1) = PEOPLE[who], edge, q
    x, y = x0 + sleeve * (x1 - x0), y0 + sleeve * (y1 - y0)
    a.shape(tube([(x, y), q], thick, 0.8 * thick), v["skin"], INK, 1.2)
    a.shape([(x0, y0 - 0.75 * thick), (x0, y0 + 0.75 * thick), (x, y + 0.66 * thick), (x, y - 0.66 * thick)], v["top"], INK, 1.2)
    a.dot(q, 0.62 * thick, v["skin"], INK, 1.1)


def sheet(a, w, d, kind="baking"):
    """A sheet of paper that lies flat, seen a little from above, w units wide in front and d deep, with its front edge at y = 0."""
    fill, line = {"baking": (BAKING, BAKING_LINE), "white": ("#FFFFFF", "#5B6472")}[kind]
    a.shape(np.array([(-w / 2, 0), (w / 2, 0), (w / 2 - 0.35 * d, d), (-w / 2 + 0.35 * d, d)]), fill, line, 1.2)


def ring(a, w, deep, width=2.0):
    """A circle of pencil on a sheet that is seen a little from above, w units wide."""
    p = oval((0, 0), w / 2, deep * w / 2, n=60)
    a.stroke([*p, p[0]], "#4A4F58", width, soft=False)


def pipette(a, water=True):
    """A pipette of clear plastic in one piece, 3.6 units long, with its tip at (0, 0), upright."""
    a.shape(tube([(0, 0.05), (0, 0.9)], 0.12, 0.16), "#FFF7DA", SOAP_LINE, 1.1)
    a.shape(box(-0.14, 0.85, 0.14, 2.6, 0.08), "#FFF7DA", SOAP_LINE, 1.1)
    a.shape(spline([(-0.16, 2.5), (-0.36, 2.85), (-0.36, 3.35), (0, 3.6), (0.36, 3.35), (0.36, 2.85), (0.16, 2.5)]), "#FCEBAE", SOAP_LINE, 1.2)
    if water:
        a.shape(box(-0.09, 0.9, 0.09, 1.9, 0.05), WATER, None)


def ball(a, p, r, fill=WATER, line=WATER_EDGE):
    """A round drop."""
    a.dot(p, r, fill, line, 1.4)
    a.stroke([(p[0] - 0.55 * r, p[1] + 0.15 * r), (p[0] - 0.4 * r, p[1] + 0.45 * r), (p[0] - 0.1 * r, p[1] + 0.6 * r)], "#FFFFFF", 2.0)


# each leg: where it leaves the body, its knee, its foot. The two short ones at the front come last.
LEGS = [((-0.2, 0.78), (-0.85, 1.35), (-2.05, 0.75)), ((0.25, 0.78), (0.95, 1.35), (1.95, 0.85)), ((-0.2, 0.66), (-0.9, 1.1), (-1.95, -0.6)),
        ((0.25, 0.66), (0.95, 1.1), (1.75, -0.6)), ((0.85, 0.7), (1.2, 0.75), (1.55, 0.35)), ((0.8, 0.64), (1.05, 0.55), (1.2, 0.02))]
FLAT = [((-0.2, 0.75), (-0.8, 1.3), (-1.55, 0.0)), ((0.25, 0.75), (0.8, 1.3), (1.6, 0.0)), ((-0.2, 0.7), (-1.0, 1.2), (-2.2, 0.0)),
        ((0.25, 0.7), (1.1, 1.2), (2.3, 0.0)), ((0.8, 0.7), (1.05, 0.9), (1.15, 0.0))]


def strider(a, legs=LEGS, dents=True):
    """A water strider that looks to the right: a thin body, four long legs and two short ones. Each foot stands in a small dent of the water."""
    if dents:
        for _, _, (x, y) in legs:
            a.shape(oval((x, y), 0.36, 0.13), DENT, "#FFFFFF", 1.4)
    for p, q, r in legs:
        a.stroke([p, q, r], INK, 2.6 * a.size, soft=False)
    a.shape(tube([(-1.15, 0.72), (-0.2, 0.8), (0.85, 0.72)], 0.2, 0.3), "#5B4632", INK, 1.2)
    a.dot((1.0, 0.72), 0.17, "#5B4632", INK, 1.2)
    a.dot((1.08, 0.78), 0.06, "#FFFFFF", INK, 0.7)
    for d in (0.0, 0.16):
        a.stroke([(1.12, 0.84), (1.4, 1.05 + d)], INK, 1.2, soft=False)


def surface(x0, x1, feet, depth=0.14, wide=0.3):
    """The line of the water from x0 to x1 at y = 0, with a dent of this depth under each foot."""
    x = np.linspace(x0, x1, 300)
    y = -sum((depth * np.exp(-((x - f) / wide) ** 2) for f in feet), np.zeros(len(x)))
    return np.stack([x, y], axis=1)


def arm(a, who, p, q, r):
    """An arm in front of a table, from the shoulder p over the elbow q to the hand r. `a` is the place that `person` gave back."""
    v = PEOPLE[who]
    a.shape(tube([p, q, r], 0.42, 0.34), v["skin"], INK, 1.2)
    a.shape(tube([p, ((p[0] + q[0]) / 2 + 0.25 * (q[0] - p[0]), (p[1] + q[1]) / 2 + 0.25 * (q[1] - p[1]))], 0.58, 0.52), v["top"], INK, 1.2)


def boxes(a, x, y, n, colour=0, s=0.6):
    """A row of n boxes for counting, the first with its left lower corner at (x, y). The first `colour` boxes are coloured."""
    for k in range(n):
        a.shape(box(x + k * s, y, x + (k + 1) * s, y + s, 0.02), WATER if k < colour else "#FFFFFF", "#5B6472", 1.1)
