"""Shared by the figures of M2, Chapter 1: grains of salt and sugar as bodies with flat faces, and the numbers of the cells.

A grain is the part of space on the inner side of a list of planes. Its corners are computed from the planes, so its angles are true.
"""

import itertools
import math
import random

import numpy as np
from _m2 import (CUBE, FCC, GREY, NIGHT, ONE, RIGHT, THREE, TWO, WRONG, Scene, ball, box, cells, cross, hook, letter, lines, mark, page,
                 panel, salt_sites, tint, words)

from chb.figlib import FILL, FULL
from chb.figlib import elements as el

W = 2.54 * FULL
CELL = cells("cells")
A = float(CELL["9003308"]["a_pm"])                         # the edge of the cube of salt, pm
BETA = float(CELL["3500015"]["beta_deg"])                  # the slanted angle in the cell of sugar, degrees
assert (A, BETA) == (564.01, 102.76)
LIGHT = np.array([-0.45, -0.35, 0.82]) / math.hypot(-0.45, -0.35, 0.82)


def corners(planes):
    """The faces of the body that lies behind all planes (normal, distance): a list of (normal, corners in order)."""
    planes = [(np.asarray(n, float) / np.linalg.norm(n), d) for n, d in planes]
    faces = []
    for i, (n, d) in enumerate(planes):
        pts = []
        for (m, e), (q, f) in itertools.combinations([p for j, p in enumerate(planes) if j != i], 2):
            a = np.array([n, m, q])
            if abs(np.linalg.det(a)) < 1e-9:
                continue
            p = np.linalg.solve(a, [d, e, f])
            if all(p @ u <= v + 1e-7 for u, v in planes) and not any(np.linalg.norm(p - o) < 1e-6 for o in pts):
                pts.append(p)
        if len(pts) > 2:
            mid = np.mean(pts, axis=0)
            u = pts[0] - mid
            u = u / np.linalg.norm(u)
            v = np.cross(n, u)
            faces.append((n, sorted(pts, key=lambda p: math.atan2((p - mid) @ v, (p - mid) @ u))))
    return faces


def salt_grain(a=1.0, b=1.0, h=1.0, wear=0.12, chip=None):
    """A box with worn corners. chip is a plane (normal, distance) that breaks a piece off."""
    out = [((s, 0, 0), a / 2) for s in (1, -1)] + [((0, s, 0), b / 2) for s in (1, -1)] + [((0, 0, s), h / 2) for s in (1, -1)]
    far = (a + b + h) / 2 / math.sqrt(3) - wear
    out += [((i, j, k), far) for i, j, k in itertools.product((1, -1), repeat=3)]
    return out + ([chip] if chip else [])


def sugar_grain(a=0.8, b=1.3, h=0.7, ends=0.0):
    """A block of sugar on its large face: two pairs of faces meet at the angle of the cell. ends is the share of the slanted end faces."""
    t = math.radians(BETA)
    out = [((0, 0, s), h / 2) for s in (1, -1)] + [((s * math.sin(t), 0, -s * math.cos(t)), a / 2) for s in (1, -1)]
    if ends:                                               # faces of the kind {110} at both ends, so that no outline is a rectangle
        out += [((i * 0.62, j, 0.0), b / 2) for i in (1, -1) for j in (1, -1)]
    else:
        out += [((0, s, 0), b / 2) for s in (1, -1)]
    return out


def body(c, at, planes, size, spin=0.0, high=52.0, colour="#E5E7EB", edge="#6B7280", dark=0.55, width=0.6):
    """A grain that lies on the table at the point `at` of the page. spin turns it on the table, high is the angle from which we look down."""
    t, e = math.radians(spin), math.radians(high)
    turn = np.array([[math.cos(t), -math.sin(t), 0], [math.sin(t), math.cos(t), 0], [0, 0, 1]])
    eye = np.array([0, -math.cos(e), math.sin(e)])
    up = np.array([0, math.sin(e), math.cos(e)])
    for n, pts in corners(planes):
        n = turn @ n
        if n @ eye < 1e-6:
            continue
        flat = [(at[0] + size * (turn @ p)[0], at[1] + size * ((turn @ p) @ up)) for p in pts]
        c.polygon(flat, fill=mix(colour, dark * (1 - max(0.0, float(n @ LIGHT)))), color=edge, width=width)


def lift(v, spin=0.0, high=52.0):
    """Where the point v of a body lies on the page, seen as in `body`, in units of its size."""
    t, e = math.radians(spin), math.radians(high)
    x, y = v[0] * math.cos(t) - v[1] * math.sin(t), v[0] * math.sin(t) + v[1] * math.cos(t)
    return np.array([x, y * math.sin(e) + v[2] * math.cos(e)])


def mix(colour, k):
    """The colour with the share k of black in it."""
    v = [int(colour[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x * (1 - k)):02X}" for x in v)


def salt_heap(seed, n):
    """n grains of salt: (planes, spin). Most are boxes, every sixth is broken."""
    dice = random.Random(seed)
    out = []
    for k in range(n):
        a, b, h = (dice.uniform(0.82, 1.12) for _ in range(3))
        chip = ((dice.uniform(0.6, 1), dice.uniform(-1, -0.6), dice.uniform(0.7, 1)), 0.42) if k % 6 == 4 else None
        out.append((salt_grain(a, b, h, dice.uniform(0.02, 0.09), chip), dice.uniform(0, 90)))
    return out


def sugar_heap(seed, n):
    dice = random.Random(seed)
    return [(sugar_grain(dice.uniform(0.8, 1.1), dice.uniform(1.1, 1.45), dice.uniform(0.55, 0.85), 1.0 if k % 4 else 0.0), dice.uniform(0, 360))
            for k in range(n)]


def panels(c, cut, y0, y1, heads, top=None, k=0.95):
    """Panels side by side between the numbers of `cut`, with a bold head above each. Gives the middles."""
    mid = []
    for i, t in enumerate(heads):
        a, b = cut[i] + (0.08 if i else 0), cut[i + 1] - 0.08
        panel(c, a, y0, b, y1, k=k)
        mid.append((a + b) / 2)
        words(c, mid[-1], (top or y1 + 0.3), r"\textbf{" + t + "}")
    return mid


__all__ = ["A", "BETA", "CELL", "CUBE", "FCC", "FILL", "FULL", "GREY", "NIGHT", "ONE", "RIGHT", "THREE", "TWO", "W", "WRONG", "Scene", "ball",
           "body", "box", "cells", "corners", "cross", "el", "hook", "letter", "lift", "lines", "mark", "mix", "page", "panel", "panels", "salt_grain",
           "salt_heap", "salt_sites", "sugar_grain", "sugar_heap", "tint", "words"]
