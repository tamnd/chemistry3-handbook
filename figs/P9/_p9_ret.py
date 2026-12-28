"""Shared by the figures of Chapter 9 of P9: the two models of data/P9, the dye of the eye in the crystal 1U19 and after a turn, formulas as lines,
a lying switch of two rings, boxes with electrons, and a landscape of two cones seen from the side.

The lower curve is dark and the upper curve is orange. A photon is a straight arrow in its colour, a step in the dark a wavy one.
"""

import importlib.util
import math
import os

import numpy as np
from _p9_mea import BACK, BAD, DONE, FILL, FULL, GLOW, GREY, HEAT, INK, PALE, STAR, Plot, card, figure, hue, lines, page, photon, star, tint, wavy, way, words

HERE = os.path.dirname(os.path.abspath(__file__))
WIDE = 2.54 * FULL
BENT, STRAIGHT = "#7C3AED", "#0E7490"            # the two forms of a switch


def _load(folder):
    spec = importlib.util.spec_from_file_location(folder.replace("-", "_"), os.path.join(HERE, "..", "..", "data", "P9", folder, "fetch.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


switch, crossing = _load("switch-model"), _load("crossing-model")

# The 20 carbon atoms of the dye in the crystal 1U19 (Protein Data Bank, CC0 1.0), in angstroms. The bond 11-12 lies between 13 and 14 here.
DYE = np.array([(-1.866, -1.797, -1.897), (-2.779, -1.228, -0.835), (-2.691, 0.022, -0.153), (-3.888, 0.48, 0.798), (-4.942, -0.621, 1.07),
                (-5.189, -1.581, -0.052), (-3.911, -2.216, -0.567), (-4.678, 1.676, 0.204), (-3.393, 0.894, 2.224), (-1.475, 0.904, -0.282),
                (-0.158, 0.613, -0.494), (1.033, 1.474, -0.518), (2.233, 0.815, -0.583), (3.548, 1.439, -0.536), (4.719, 0.696, -0.468),
                (5.072, -0.53, 0.3), (6.379, -0.862, 0.191), (7.086, -1.859, 0.929), (4.077, -1.301, 1.138), (0.823, 2.982, -0.468)])
TIES = [(0, 1, 1), (1, 2, 2), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 6, 1), (6, 1, 1), (3, 7, 1), (3, 8, 1), (2, 9, 1), (9, 10, 2), (10, 11, 1),
        (11, 12, 2), (12, 13, 1), (13, 14, 2), (14, 15, 1), (15, 16, 2), (16, 17, 1), (15, 18, 1), (11, 19, 1)]


def turned(degrees):
    """The places of the atoms with the angle at the bond 11-12 set to `degrees`. The half with the ring stays."""
    q = DYE.copy()
    o, axis = q[13], (q[14] - q[13]) / np.linalg.norm(q[14] - q[13])
    b, d = q[12] - o, q[15] - q[14]
    v, w = b - (b @ axis) * axis, d - (d @ axis) * axis
    g = math.radians(-degrees) - math.atan2(np.cross(axis, v) @ w, v @ w)
    for i in (15, 16, 17, 18):
        r = q[i] - o
        q[i] = o + r * math.cos(g) + np.cross(axis, r) * math.sin(g) + axis * (axis @ r) * (1 - math.cos(g))
    return q


def bond(c, p, q, order=1, color=INK, width=1.3, gap=0.075, side=0):
    """A bond as a line, or as two lines. side = 0 puts them to both sides, 1 or -1 puts the shorter one to one side."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    if order == 1:
        c.segment(p, q, color=color, width=width)
        return
    u = (q - p) / np.linalg.norm(q - p)
    n = np.array([-u[1], u[0]])
    if side:
        c.segment(p, q, color=color, width=width)
        c.segment(p + 1.5 * gap * side * n + 0.12 * (q - p), q + 1.5 * gap * side * n - 0.12 * (q - p), color=color, width=width)
    else:
        for s in (-gap, gap):
            c.segment(p + s * n, q + s * n, color=color, width=width)


def dye(c, x, y, straight=False, s=0.36, lit=True, color=INK, width=1.3, tilt=0.0):
    """The chain of the dye as lines, from the places in the crystal seen from the front. (x, y) is the middle of the bond that turns."""
    q = turned(180 if straight else 41)[:, :2]
    a = math.radians(tilt)
    q = q - (DYE[13, :2] + DYE[14, :2]) / 2
    q = np.array([(x + s * (u * math.cos(a) - v * math.sin(a)), y + s * (u * math.sin(a) + v * math.cos(a))) for u, v in q])
    if lit:
        c.segment(q[13], q[14], color=tint(STAR, 0.55), width=9.0, layer=BACK)
    for i, j, order in TIES:
        bond(c, q[i], q[j], order, color, width, gap=0.12 * s)
    return q


def ring(c, x, y, r, start=0.0, color=INK, width=1.3):
    p = [(x + r * math.cos(start + k * math.pi / 3), y + r * math.sin(start + k * math.pi / 3)) for k in range(6)]
    c.path(p, closed=True, color=color, width=width)
    inner = [(x + 0.76 * (u - x), y + 0.76 * (v - y)) for u, v in p]
    for k in (0, 2, 4):
        c.segment(inner[k], inner[k + 1], color=color, width=width * 0.85)
    return p


def azo(c, x, y, angle=180, s=0.36, bend=120.0, color=INK, letters=True):
    """Two rings with N=N between them, turned by `angle` at the N=N bond and seen from the front. (x, y) is the middle of N=N. Lengths in angstroms
    times s. Gives the two far ends on the page and their distance in space."""
    nn, cn, across = 1.25, 1.42, 2.80
    a, t = math.radians(bend), math.radians(angle)
    left = np.array([math.cos(a), math.sin(a), 0.0])
    right = np.array([-math.cos(a), math.sin(a) * math.cos(t), math.sin(a) * math.sin(t)])
    n1, n2 = np.array([-nn / 2, 0, 0]), np.array([nn / 2, 0, 0])

    def at(p):
        return x + s * p[0], y + s * p[1]
    ends = []
    for n, u in ((n1, left), (n2, right)):
        first, mid = n + cn * u, n + (cn + across / 2) * u
        flat = np.array([-u[1], u[0], 0.0])
        flat = flat / np.linalg.norm(flat)
        pts = [at(mid + across / 2 * (-math.cos(k * math.pi / 3) * u + math.sin(k * math.pi / 3) * flat)) for k in range(6)]
        c.path(pts, closed=True, color=color, width=1.3)
        m = np.array(at(mid))
        inner = [m + 0.74 * (np.array(p) - m) for p in pts]
        for k in (0, 2, 4):
            c.segment(inner[k], inner[k + 1], color=color, width=1.1)
        bond(c, at(n), at(first), 1, color)
        ends.append(n + (cn + across) * u)
    bond(c, at(n1), at(n2), 2, color, gap=0.05)
    if letters:
        for n in (n1, n2):
            c.circle(at(n), 0.17, color=None, fill="white")
            words(c, *at(n), "N", color="#0353C9")
    return at(ends[0]), at(ends[1]), float(np.linalg.norm(ends[0] - ends[1]))


def box(c, x, y, electrons, w=0.62, h=0.5, color=INK):
    """A box with one or two electrons as half arrows."""
    c.polygon([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], fill="white", color=color, width=1.1)
    for k, up in enumerate(electrons):
        u = x + (k - (len(electrons) - 1) / 2) * 0.2
        c.arrow((u, y - 0.18 * up), (u, y + 0.19 * up), color=INK, width=1.0)


def stream(c, x0, x1, y, wide, color, text="", k=0.45, **kw):
    """A broad arrow from x0 to x1 with the width `wide` in centimetres."""
    if wide > 0.02:
        s = 1 if x1 > x0 else -1
        head = min(0.55, abs(x1 - x0) * 0.4)
        h = wide / 2
        c.polygon([(x0, y - h), (x1 - s * head, y - h), (x1 - s * head, y - h - 0.12), (x1, y), (x1 - s * head, y + h + 0.12), (x1 - s * head, y + h), (x0, y + h)],
                  fill=tint(color, k), color=color, width=0.9)
    if text:
        words(c, (x0 + x1) / 2, y, text, **kw)


class Cones:
    """Two cones tip to tip, E = +-sqrt((a x)^2 + (b y)^2), seen from the side and a little from above. The turn x and the other way y go from -1 to 1."""

    def __init__(self, x, y, wide, high, turn=28.0, tilt=20.0):
        self.x, self.y, self.wide, self.high, self.turn, self.tilt = x, y, wide, high, math.radians(turn), math.radians(tilt)

    def at(self, u, v, e):
        p, q = u * math.cos(self.turn) - v * math.sin(self.turn), u * math.sin(self.turn) + v * math.cos(self.turn)
        return self.x + self.wide * p, self.y + self.high * e * math.cos(self.tilt) + self.wide * q * math.sin(self.tilt)

    def far(self, u, v):
        return u * math.sin(self.turn) + v * math.cos(self.turn)

    def draw(self, c, rounds=7, steps=40):
        """Pieces of both cones from the back to the front. The lower cone first, because we look from above."""
        for sign, color in ((-1, INK), (1, STAR)):
            parts = []
            for i in range(rounds):
                r0, r1 = i / rounds, (i + 1) / rounds
                for j in range(steps):
                    a0, a1 = 2 * math.pi * j / steps, 2 * math.pi * (j + 1) / steps
                    pts = [(r0, a0), (r1, a0), (r1, a1), (r0, a1)]
                    mid = (r0 + r1) / 2 * math.cos((a0 + a1) / 2), (r0 + r1) / 2 * math.sin((a0 + a1) / 2)
                    parts.append((self.far(*mid), i, [self.at(r * math.cos(a), r * math.sin(a), sign * r) for r, a in pts]))
            for far, i, pts in sorted(parts, key=lambda p: -p[0]):
                shade = 0.55 + 0.3 * (far + 1) / 2 if sign > 0 else 0.62 + 0.26 * (far + 1) / 2
                c.polygon(pts, fill=tint(color, shade), color=tint(color, shade - 0.18), width=0.4)

    def line(self, c, y, color, width=1.6, sign=1, n=60):
        reach = math.sqrt(max(0.0, 1 - y * y))
        us = np.linspace(-reach, reach, n)
        c.path([self.at(u, y, sign * math.hypot(u, y)) for u in us], color=color, width=width)


__all__ = ["BACK", "BAD", "BENT", "DONE", "FILL", "FULL", "GLOW", "GREY", "HEAT", "INK", "PALE", "STAR", "STRAIGHT", "WIDE", "Cones", "Plot", "azo", "bond", "box", "card",
           "crossing", "dye", "figure", "hue", "lines", "math", "np", "page", "photon", "ring", "star", "stream", "switch", "tint", "turned", "wavy", "way", "words"]
