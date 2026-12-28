"""Shared by the figures of M2, Chapter 4, and by all who need polyhedra: stacked balls, the holes between them and linked polyhedra.

    s = Solid(c, at=(4, 3), k=1.6, turn=20, tilt=14)          # a Scene of _m2.py with three more parts
    s.disc((0, 0, 0), BALL, 0.5)                              # a ball in a colour, with the radius in units of the crystal
    s.hole((0.5, 0.5, 0.5), LARGE, 0.2)                       # an empty hole: a dashed ring
    s.body(corners, LARGE)                                    # any convex body from its corners, for example an octahedron
    s.paint()

The small (tetrahedral) hole has the colour SMALL and the large (octahedral) hole the colour LARGE in the whole chapter. Equal balls
that stand for no element have the colours of BALL, one for each letter of the stack. A layer of a close packing is made by `layer`.
In a stack the unit is the distance of two balls that touch, in a cell it is the edge.
"""

import itertools
import math

import numpy as np
from _m2 import (CUBE, FCC, GREY, NIGHT, ONE, RIGHT, THREE, TWO, WRONG, Scene, ball, box, cells, cross, hook, letter, lines, mark, page,
                 panel, tint, words)

from chb.figlib import FULL
from chb.figlib import elements as el

W = 2.54 * FULL
SMALL, LARGE = "#B45309", "#0F6868"                       # tetrahedral and octahedral holes
STACK = {"A": "#93C5FD", "B": "#C4B5FD", "C": "#CBD5E1"}   # the letters of the layers
RIM = "#475569"
HIGH = math.sqrt(2 / 3)                                    # from one close-packed layer to the next, in units of the distance of two balls
SHIFT = {"A": (0.0, 0.0), "B": (0.5, 1 / (2 * math.sqrt(3))), "C": (0.0, 1 / math.sqrt(3))}
LIGHT = np.array([-0.4, -0.55, 0.75]) / math.sqrt(0.4 ** 2 + 0.55 ** 2 + 0.75 ** 2)
OCTA = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
TETRA = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]


def layer(name, floor, steps):
    """The balls of one close-packed layer: `steps` is a list of pairs (i, j) of whole steps along the two directions at 60 degrees."""
    dx, dy = SHIFT[name]
    return [np.array([i + 0.5 * j + dx, j * math.sqrt(3) / 2 + dy, floor * HIGH]) for i, j in steps]


def patch(n, m):
    return [(i, j) for j in range(m) for i in range(n)]


def hull(pts):
    """The faces of the convex body with the given corners: a list of (normal, corners in order)."""
    pts = [np.asarray(p, float) for p in pts]
    mid, faces = sum(pts) / len(pts), []
    for a, b, d in itertools.combinations(pts, 3):
        n = np.cross(b - a, d - a)
        if np.linalg.norm(n) < 1e-9:
            continue
        n = n / np.linalg.norm(n)
        n = n if (a - mid) @ n > 0 else -n
        if any((p - a) @ n > 1e-6 for p in pts) or any(np.allclose(n, m, atol=1e-6) for m, _ in faces):
            continue
        on = [p for p in pts if abs((p - a) @ n) < 1e-6]
        m = sum(on) / len(on)
        u = (on[0] - m) / np.linalg.norm(on[0] - m)
        v = np.cross(n, u)
        faces.append((n, sorted(on, key=lambda p: math.atan2((p - m) @ v, (p - m) @ u))))
    return faces


def shade(colour, k):
    """The colour with white (k > 0) or black (k < 0) in it."""
    v = [int(colour[i:i + 2], 16) for i in (1, 3, 5)]
    to = 255 if k > 0 else 0
    return "#" + "".join(f"{round(x + (to - x) * abs(k)):02X}" for x in v)


class Solid(Scene):
    """A scene with balls in chosen colours, empty holes and polyhedra."""

    def disc(self, p, colour, r=0.5, label="", pale=False, edge=RIM, up=0.0):
        self.rooms.append((np.asarray(p, float) @ self.cell, r))
        q, s = self.on(p), r * self.k
        fill = tint(colour, 0.6) if pale else colour

        def draw(c):
            c.circle(q, s, fill=fill, color="muted" if pale else edge, width=0.6)
            if label:
                words(c, q[0], q[1], label)
        self.parts.append((self.deep(p) + up, 2, ("draw", draw)))

    def hole(self, p, colour=LARGE, r=0.2, width=1.3, up=0.0):
        q, s = self.on(p), r * self.k
        self.parts.append((self.deep(p) + up, 2, ("draw", lambda c: c.circle(q, s, color=colour, width=width, dash="dashed"))))

    def body(self, corners, colour, opacity=0.62, back=False, width=0.8, edge=None, up=0.0):
        """A convex body, seen from outside. The faces that look at the reader are drawn, and with back=True the others as lines."""
        flat = [np.asarray(p, float) @ self.cell for p in corners]
        inner = np.linalg.inv(self.cell)
        for n, pts in hull(flat):
            face = [self.on(p @ inner) for p in pts]
            z = float(np.mean([self.deep(p @ inner) for p in pts])) + up
            if n @ self.eye < 1e-6:
                if back:
                    self.parts.append((z, 0, ("draw", lambda c, f=face: c.polygon(f, fill="none", color=tint(edge or colour, 0.4), width=0.5))))
                continue
            k = 0.62 - 0.5 * max(0.0, 1 - float(n @ LIGHT))
            self.parts.append((z, 0, ("draw", lambda c, f=face, k=k: c.polygon(f, fill=shade(colour, k), color=edge or shade(colour, -0.35),
                                                                               width=width, opacity=opacity))))

    def octa(self, middle, r, colour=LARGE, axes=CUBE, **kw):
        """An octahedron round `middle` with its corners at the distance r along the three axes."""
        a = np.asarray(axes, float)
        self.body([np.asarray(middle, float) + r * np.asarray(v, float) @ a for v in OCTA], colour, **kw)



def panels(c, cut, y0, y1, heads, top=None, k=0.95):
    """Panels side by side between the numbers of `cut`, with a bold head above each. Gives the middles."""
    mid = []
    for i, t in enumerate(heads):
        a, b = cut[i] + (0.08 if i else 0), cut[i + 1] - 0.08
        panel(c, a, y0, b, y1, k=k)
        mid.append((a + b) / 2)
        words(c, mid[-1], top or y1 + 0.3, r"\textbf{" + t + "}")
    return mid


def even(n):
    """n + 1 cuts for n panels of one width."""
    return tuple(0.05 + (W - 0.1) * i / n for i in range(n + 1))


__all__ = ["CUBE", "FCC", "FULL", "GREY", "HIGH", "LARGE", "NIGHT", "OCTA", "ONE", "RIGHT", "RIM", "SHIFT", "SMALL", "STACK", "TETRA", "THREE",
           "TWO", "W", "WRONG", "Solid", "ball", "box", "cells", "cross", "el", "even", "hook", "hull", "layer", "letter", "lines", "mark", "page",
           "panel", "panels", "patch", "shade", "tint", "words"]
