"""Shared by the pictures of S2, Chapter 3: pots of clear plastic, the water in them, and the ice that comes out.

A pot has the same outline as its ice. "bowl", "box" and "cup" are seen from the front and stand on y = 0; "star" and "heart" are flat
pans that are seen from on top, round their middle."""

import math

import numpy as np
from _s2 import (
    MATERIALS,
    SKY,
    WATER,
    WATER_EDGE,
    Art,
    _s1,
    box,
    dense,
    number,
    oval,
    shadow,
    spline,
    the_sun,
)
from chb.figlib import MAIN

below = _s1.below
CLEAR, CLEAR_LINE = "#FCEBAE", "#8A6A1E"
SIDE = "#9CCBE2"                                             # the side of a block of ice, in the shade
COLD, WARM = "#3F78B5", "#D9662B"


def _star(r=1.0):
    p = [(r * k * math.cos(t), r * k * math.sin(t)) for i in range(5) for k, t in
         ((1.0, math.radians(90 + 72 * i)), (0.56, math.radians(126 + 72 * i)))]
    q = np.asarray(dense(p, 0.1))
    n = len(q)
    return np.array([np.mean([q[(i + d) % n] for d in (-2, -1, 0, 1, 2)], axis=0) for i in range(n)])


def _heart(r=1.0):
    t = np.linspace(0, 2 * math.pi, 60, endpoint=False)
    q = np.stack([r * np.sin(t) ** 3, r * (0.83 * np.cos(t) - 0.32 * np.cos(2 * t) - 0.13 * np.cos(3 * t) - 0.05 * np.cos(4 * t))], axis=1)
    return np.array([np.mean([q[(i + d) % 60] for d in (-2, -1, 0, 1, 2)], axis=0) if 25 < i < 35 else q[i] for i in range(60)])


FRONT = {
    "bowl": (np.array([(-1.2, 1.15), (-1.12, 0.75), (-0.85, 0.35), (-0.45, 0.08), (0, 0.0), (0.45, 0.08), (0.85, 0.35), (1.12, 0.75), (1.2, 1.15)]), True),
    "box": (np.array([(-1.5, 0.95), (-1.42, 0.0), (1.42, 0.0), (1.5, 0.95)]), False),
    "cup": (np.array([(-0.56, 2.2), (-0.46, 0.0), (0.46, 0.0), (0.56, 2.2)]), False),
}
TOP = {"star": _star, "heart": _heart}
HEIGHT = {"bowl": 0.72, "box": 0.6, "cup": 1.6}              # how high the same water stands in each pot


def outline(kind):
    """The inside of a pot, closed at the top."""
    if kind in TOP:
        return TOP[kind]()
    p, soft = FRONT[kind]
    return spline(p, closed=False) if soft else dense(p, 0.1, closed=False)


def wet(a, kind, h=None):
    """The part of the pot that the water fills, in its own units. h is the height of the water."""
    return outline(kind) if kind in TOP else below(outline(kind), h or HEIGHT[kind])


def pot(a, kind, what="water", h=None):
    """A pot of clear plastic with water ("water"), with ice ("ice") or with nothing (None) in it."""
    p = outline(kind)
    if kind in TOP:
        q = TOP[kind](1.2)
        a.shape(q + (0, -0.16), "#DDBE62", CLEAR_LINE, 1.2)
        a.shape(q, CLEAR, CLEAR_LINE, 1.4)
        if what == "ice":
            a.made(p, "ice")
        else:
            a.shape(p, WATER if what else "#FFF7DA", WATER_EDGE if what else CLEAR_LINE, 1.1)
            if what:
                a.stroke([(-0.32, 0.12), (0.1, 0.12)], "#FFFFFF", 2.2, soft=False)
        return
    a.shape(p, CLEAR, None)
    if what == "ice":
        a.made(wet(a, kind, h), "ice")
    elif what:
        w = wet(a, kind, h)
        y = w[:, 1].max()
        x = w[w[:, 1] > y - 1e-6][:, 0]
        a.shape(w, WATER, None)
        a.stroke([(x.min(), y), (x.max(), y)], WATER_EDGE, 1.8, soft=False)
    a.stroke(p, CLEAR_LINE, 2.0, soft=False)
    for q, s in ((p[0], -1), (p[-1], 1)):
        a.stroke([q, (q[0] + 0.14 * s, q[1])], CLEAR_LINE, 2.4, soft=False)


def ice(a, kind, h=None, seed=1):
    """The ice from a pot, a block with a side in the shade. It needs a little more room than its water, so it is a little higher."""
    w = np.asarray(wet(a, kind, h or 1.05 * HEIGHT.get(kind, 1)), float)
    d = np.array((0, -0.2) if kind in TOP else (0.2, 0.16))
    if kind in TOP:
        for k in np.linspace(1, 0.1, 8):
            a.shape(w + k * d, SIDE, SIDE, 0.6)
        a.c.path(a.T(w + d), closed=True, color=MATERIALS["ice"][1], width=1.3, layer=MAIN)
    else:
        for k in np.linspace(1, 0.1, 8):
            a.shape(w + k * d, SIDE, SIDE, 0.6)
    a.made(w, "ice", seed=seed)


def plate(a, w=1.6, k=0.3):
    """A flat plate that is seen a little from above, round (0, 0)."""
    shadow(a, 1.02 * w, -0.2)
    a.shape(oval((0, -0.08), w, k * w), "#D8D2C4", "#4C4A55", 1.1)
    a.shape(oval((0, 0), w, k * w), "#FBF4E6", "#4C4A55", 1.3)
    a.c.path(a.T(oval((0, 0), 0.72 * w, 0.72 * k * w)), closed=True, color="#2F6DB5", width=1.4, layer=MAIN)


def bend(c, p0, p1, p2, color, width=5.0):
    """A bent arrow from p0 over p1 to p2, in centimetres."""
    a = Art(c)
    q = spline([p0, p1, p2], closed=False, n=24)
    v = q[-1] - q[-5]
    v = v / np.linalg.norm(v)
    n = np.array([-v[1], v[0]])
    a.stroke(q[:-2], color, width, soft=False)
    e = q[-1]
    a.shape([e + 0.32 * v, e - 0.22 * v + 0.32 * n, e - 0.22 * v - 0.32 * n], color, color, 0.8)


def small(a, full):
    """The small cup of the chapter, 1.2 units high, full to the brim or empty."""
    p = dense([(-0.5, 1.2), (-0.38, 0.0), (0.38, 0.0), (0.5, 1.2)], 0.1, closed=False)
    a.shape(p, CLEAR, None)
    if full:
        w = below(p, 1.05)
        a.shape(w, WATER, None)
        a.stroke([(-0.48, 1.05), (0.48, 1.05)], WATER_EDGE, 1.8, soft=False)
    a.stroke(p, CLEAR_LINE, 1.9, soft=False)


def pouring(a):
    """The small cup that leans to the left, with water at its lip. Draw it in a place with a turn."""
    p = np.asarray(dense([(-0.5, 1.2), (-0.38, 0.0), (0.38, 0.0), (0.5, 1.2)], 0.1))
    a.shape(p, CLEAR, None)
    lip = a.T((-0.5, 1.2))[0]
    Art(a.c).shape(below(a.T(p), lip[1]), WATER, None)
    a.stroke(p[:-9], CLEAR_LINE, 1.7, soft=False)
    Art(a.c).stroke([lip, lip + (-0.06, -0.25), lip + (-0.07, -1.05)], WATER_EDGE, 4.6)
    Art(a.c).stroke([lip, lip + (-0.06, -0.25), lip + (-0.07, -1.05)], WATER, 2.8)


def clear_jug(a):
    """An empty jug of clear plastic, 2.3 units high, with the lip on the right."""
    a.stroke([(-0.6, 1.9), (-1.25, 1.75), (-1.2, 0.8), (-0.6, 0.55)], CLEAR_LINE, 3.4)
    a.shape(clear_jug.BODY, CLEAR, CLEAR_LINE, 1.6)


clear_jug.BODY = np.array([(-0.65, 0.0), (0.65, 0.0), (0.72, 1.9), (1.0, 2.3), (-0.7, 2.3)])


def lean(a, part=0.42):
    """A clear jug in a place with a turn, with water whose top is flat. Gives the height of the water in centimetres."""
    clear_jug(a)
    q = a.T(clear_jug.BODY)
    y = q[:, 1].min() + part * (q[:, 1].max() - q[:, 1].min())
    w = below(q, y)
    x = w[w[:, 1] > y - 1e-6][:, 0]
    b = Art(a.c)
    b.shape(w, WATER, None)
    b.stroke([(x.min(), y), (x.max(), y)], WATER_EDGE, 2.0, soft=False)
    a.shape(clear_jug.BODY, "none", CLEAR_LINE, 1.6)
    return y


def half_frozen(a):
    """The cup in the night: ice at the wall and on top, water in the middle."""
    pot(a, "cup", "ice", 1.58)
    a.shape(spline([(-0.22, 0.3), (0.22, 0.3), (0.27, 0.85), (0.2, 1.25), (-0.2, 1.25), (-0.27, 0.85)]), WATER, WATER_EDGE, 1.1)


def window(a, time):
    """A small window that shows the evening, the night or the morning, 2.4 units wide, round (0, 0)."""
    a.shape(box(-1.2, -0.75, 1.2, 0.75, 0.05), "#C98B4E", "#7A4B22", 1.2)
    a.shape(box(-1.05, -0.6, 1.05, 0.6, 0.02), {"evening": "#F8C58B", "night": "#2C3B66", "morning": SKY}[time], "#7A4B22", 0.9)
    if time == "night":
        t = np.linspace(-1.2, 1.2, 20)
        a.shape([*[(0.45 + 0.36 * math.cos(q + 3.14), 0.05 + 0.36 * math.sin(q + 3.14)) for q in t],
                 *[(0.62 + 0.42 * math.cos(q + 3.14), 0.05 + 0.3 * math.sin(q + 3.14)) for q in t[::-1]]], "#FFF2B8", "#D9B94A", 0.8)
        for p in ((-0.75, 0.3), (-0.3, -0.2), (-0.1, 0.38), (0.85, -0.3)):
            a.dot(p, 0.05, "#FFF2B8")
    elif time == "evening":
        r = 0.42
        a.shape([(0.4 + r * math.cos(q), -0.35 + r * math.sin(q)) for q in np.linspace(0, math.pi, 24)], "#F2803A", "#C25A1C", 1.0)
        a.shape(box(-1.05, -0.6, 1.05, -0.35, 0.02), "#8CC27A", "#5E8F4F", 0.8)
    else:
        the_sun(a.sub((0.45, 0.1), 0.42))
        a.shape(box(-1.05, -0.6, 1.05, -0.35, 0.02), "#8CC27A", "#5E8F4F", 0.8)


def lab_tray(a, what):
    """The flat tray of the lab with its three boxes. what: None (empty), "one" (the first has water), "all", or "ice"."""
    a.shape(box(-2.0, -0.22, 2.0, 0.0, 0.1), "#5673A6", "#1B2C49", 1.3)
    for k, (x, kind, s) in enumerate(((-1.1, "box", 0.55), (0.22, "cup", 0.62), (1.18, "bowl", 0.6))):
        full = what in ("all", "ice") or (what == "one" and k == 0)
        pot(a.sub((x, 0.02), s), kind, ("ice" if what == "ice" else "water") if full else None)


def frame(c, boxes):
    """The edges of the pictures of a strip and their numbers again, on top of the things."""
    for k, b in enumerate(boxes):
        c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
        number(c, (b[0] + 0.5, b[3] - 0.5), k + 1)


__all__ = ["CLEAR", "CLEAR_LINE", "COLD", "HEIGHT", "WARM", "below", "bend", "clear_jug", "frame", "half_frozen", "ice", "lab_tray", "lean", "outline", "plate", "pot",
           "pouring", "small", "wet", "window"]
