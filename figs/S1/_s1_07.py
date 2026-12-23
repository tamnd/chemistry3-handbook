"""Shared by the pictures of Chapter 7 of S1: the one large magnet, the two cans, the flat lid, the tyre and the crane.

The magnet is in the hand of the grandfather in every picture. The steel can has ribs and a square sign, the aluminium
can has a neck and a round sign, so that a child finds them in a small picture and in a grey print."""

import json
import math

import numpy as np
from _s1 import INK, MATERIALS, PEOPLE, Art, box, oval, spline, thing, tube
from _s1_02 import _Pen

DARK, DARKER, SIGN = "#555963", "#24262C", {"steel": "#2F6DB5", "aluminium": "#D9722E"}


def magnet(a, back=True):
    """The magnet: a dark grey block, 2 units wide and 0.7 high, with its middle at (0, 0). It pulls at its lower side."""
    if back:
        a.shape(np.array([(-1.0, 0.35), (1.0, 0.35), (1.18, 0.6), (-0.82, 0.6)]), "#7A7F8A", DARKER, 1.1)
        a.shape(np.array([(1.0, -0.35), (1.18, -0.1), (1.18, 0.6), (1.0, 0.35)]), "#3E414A", DARKER, 1.1)
    a.shape(box(-1.0, -0.35, 1.0, 0.35, 0.06), DARK, DARKER, 1.3)


def held(a, arm=(2.6, 2.4)):
    """The magnet in the hand of the grandfather, with the end of his blue sleeve at `arm`."""
    v = PEOPLE["grandfather"]
    d = np.array(arm) - (0.35, 0.75)
    q = np.array([0.35, 0.75]) + 0.42 * d
    a.shape(tube([(0.3, 0.6), tuple(q)], 0.62, 0.6), v["skin"], INK, 1.1)
    a.shape(tube([tuple(np.array([0.35, 0.75]) + 0.3 * d), arm], 0.85, 1.05, soft=False), v["top"], INK, 1.2)
    a.shape(oval((0.12, 0.62), 0.72, 0.42), v["skin"], INK, 1.1)
    magnet(a)
    for k in range(4):                                       # the fingers in front
        x = -0.48 + 0.34 * k
        a.shape(tube([(x + 0.04, 0.62), (x, 0.02)], 0.3, 0.28), v["skin"], INK, 1.0)


def can(a, kind, sign=True):
    """A can that stands on y = 0, 1.7 units wide and 2.5 high."""
    line = MATERIALS["metal"][1]
    if kind == "steel":
        low = [(0.85 * math.cos(t), 0.14 + 0.14 * math.sin(t)) for t in np.linspace(-math.pi, 0, 20)]
        a.made(np.array([*low, (0.85, 2.38), (-0.85, 2.38)]), "metal", step=1.0)
        for y in (0.42, 0.56, 1.94, 2.08):
            a.stroke([(0.85 * math.cos(t), y + 0.12 * math.sin(t)) for t in np.linspace(-math.pi, 0, 14)], line, 0.9)
        a.shape(oval((0, 2.38), 0.85, 0.15), "#DDE3E9", line, 1.3)
        a.shape(oval((0, 2.38), 0.68, 0.1), "#C9D1D9", line, 0.8)
    else:
        low = [(0.66 * math.cos(t), 0.12 + 0.1 * math.sin(t)) for t in np.linspace(-math.pi, 0, 20)]
        a.made(np.array([*low, (0.85, 0.36), (0.85, 2.05), (0.64, 2.42), (-0.64, 2.42), (-0.85, 2.05), (-0.85, 0.36)]), "metal", step=1.0)
        a.shape(oval((0, 2.42), 0.64, 0.12), "#DDE3E9", line, 1.3)
        a.shape(oval((0.02, 2.43), 0.5, 0.075), "#C9D1D9", line, 0.7)
        a.shape(oval((0.12, 2.45), 0.2, 0.035), "#F2F5F8", line, 0.7)
    if sign:
        col = SIGN[kind]
        if kind == "steel":
            a.shape(box(-0.45, 0.82, 0.45, 1.72, 0.05), "#FFFFFF", col, 2.4)
            a.shape(box(-0.2, 1.07, 0.2, 1.47, 0.02), col, None)
        else:
            a.shape(oval((0, 1.27), 0.5, 0.5), "#FFFFFF", col, 2.4)
            a.shape(oval((0, 1.27), 0.22, 0.22), col, None)


def lid(a):
    """The flat lid of a biscuit box, 3 units wide, that lies on y = 0 and is seen a little from above."""
    line = MATERIALS["metal"][1]
    low = [(1.5 * math.cos(t), 0.36 + 0.36 * math.sin(t)) for t in np.linspace(-math.pi, 0, 30)]
    a.made(np.array([*low, (1.5, 0.66), (-1.5, 0.66)]), "metal", step=1.0)
    a.shape(oval((0, 0.66), 1.5, 0.36, n=60), "#D3DAE1", line, 1.3)
    a.shape(oval((0, 0.67), 1.25, 0.27, n=60), "#C4CDD6", line, 0.8)
    a.stroke([(-0.95, 0.72), (-0.5, 0.83), (0.1, 0.86)], "#FFFFFF", 2.2)


def sheet_over(a, w=1.9):
    """A sheet of paper that lies flat on the lid."""
    a.made(np.array([(-w, 0.26), (w, 0.26), (w - 0.4, 1.06), (0.4 - w, 1.06)]), "paper", step=0.8)


def tyre(a):
    """A tyre that lies against the heap: a ring of rubber, 2 units wide, on y = 0."""
    line = MATERIALS["rubber"][1]
    a.made(oval((0, 1.0), 1.0, 1.0, n=60), "rubber")
    a.shape(oval((0, 1.0), 0.52, 0.52, n=50), "#FFF6E3", line, 1.3)


def crane(c, p, s=1.0):
    """A yellow crane on tracks with its cab at p and its arm to the left. Gives the point where the rope begins."""
    a, y, line = Art(c, p, s), "#F2C230", "#7A5B10"
    a.shape(np.array([(-0.2, 2.2), (0.35, 2.3), (-4.35, 5.55), (-4.6, 5.3)]), y, line, 1.3)
    for k in range(1, 8):
        t, u = k / 8, (k + 0.5) / 8
        q0, q1 = np.array([-0.2, 2.2]) + t * np.array([-4.4, 3.1]), np.array([0.35, 2.3]) + u * np.array([-4.7, 3.25])
        a.stroke([tuple(q0), tuple(q1)], line, 1.0, soft=False)
    a.shape(box(-1.2, 0.0, 1.7, 0.75, 0.36), "#4C5058", INK, 1.2)
    for x in (-0.85, -0.05, 0.6, 1.3):
        a.dot((x, 0.37), 0.24, "#9AA3AF", INK, 0.9)
    a.shape(box(-0.8, 0.8, 1.6, 1.7, 0.1), y, line, 1.3)
    a.shape(np.array([(-0.8, 1.65), (0.6, 1.65), (0.6, 2.85), (-0.35, 2.85)]), y, line, 1.3)
    a.shape(np.array([(-0.55, 1.75), (0.35, 1.75), (0.35, 2.65), (-0.22, 2.65)]), "#DDF2FB", line, 1.1)
    a.dot((0.05, 2.15), 0.2, "#B97D54", INK, 0.9)            # the driver
    a.shape(spline([(-0.2, 2.22), (0.05, 2.5), (0.3, 2.22)]), "#E4483C", INK, 0.8)
    return a.T((-4.5, 5.35))[0]


def big_magnet(c, top, y, r=1.15):
    """The round magnet of the crane on its rope. `top` is the end of the arm and y the lower side of the magnet."""
    a = Art(c)
    x = top[0]
    a.stroke([(x, top[1]), (x, y + 1.0)], INK, 2.0, soft=False)
    for q in (-0.7, 0.7):
        a.stroke([(x, y + 1.0), (x + q * r, y + 0.55)], INK, 1.6, soft=False)
    a.shape(box(x - r, y, x + r, y + 0.55, 0.1), DARK, DARKER, 1.3)
    a.shape(box(x - r + 0.1, y + 0.36, x + r - 0.1, y + 0.46, 0.04), "#8B909B", None)


def piece(c, name, p, s=0.6, turn=0.0):
    """One thing of a heap by its name."""
    a = Art(c, p, s, turn=turn)
    if name in ("steel", "aluminium"):
        can(a.sub(s=0.85), name)
    elif name == "tyre":
        tyre(a)
    elif name == "lid":
        lid(a.sub(s=0.7))
    else:
        what, of = {"pan": ("pan", "metal"), "bucket": ("bucket", "metal"), "chair": ("chair", "wood"), "steel chair": ("chair", "metal"), "ball": ("ball", "plastic"),
                    "book": ("book", "paper"), "pillow": ("pillow", "cloth")}[name]
        thing(a, what, of)


STAYS = (("tyre", (1.25, 0.75), 0.8, 0), ("chair", (3.0, 0.7), 0.72, 0), ("aluminium", (4.55, 0.65), 0.72, 0), ("ball", (6.0, 0.6), 0.62, 0))


def outlines():
    """The magnet, the four things that stay and the three that go up, as short paths for interactive/crane-goes-on/figure.js.
    Each list has [path, fill, line, width], 40 units for a centimetre, on a page of 11 cm. The last number is the way up."""
    y, pen = 6.55, _Pen()
    big_magnet(pen, (5.4, 9.1), y, 4.0)
    parts = [pen.out]
    for name, x, s in (("tyre", 1.35, 1.05), ("chair", 4.0, 0.98), ("aluminium", 6.75, 0.95), ("ball", 9.45, 0.9)):
        pen = _Pen()
        piece(pen, name, (x, 2.1), s)
        parts.append(pen.out)
    for name, x, s, high in (("steel", 2.6, 0.95, 2.5 * 0.85), ("bucket", 5.3, 0.95, 2.28), ("pan", 7.9, 0.95, 1.15)):
        pen = _Pen()
        piece(pen, name, (x, 0.35), s)
        parts.append([pen.out, round(40 * (y - high * s - 0.35))])
    return json.dumps(parts, separators=(",", ":"))


__all__ = ["DARK", "SIGN", "STAYS", "big_magnet", "can", "crane", "held", "lid", "magnet", "outlines", "piece", "sheet_over", "tyre"]
