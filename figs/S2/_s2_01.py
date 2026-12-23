"""Shared by the figures of S2, Chapter 1: the puddle like a cat, the dog, the crack, the ghost, wet and dry things."""

import numpy as np
from _s2 import CHALK, DUST, GRASS, INK, STRUT, TABLE, WATER_EDGE, Art, box, clock, drop, oval, pool, spline, tube

CAT = [(-1.86, 1.28), (-1.52, 0.92), (-1.18, 0.92), (-0.84, 1.28), (-0.72, 0.62), (-0.5, 0.36), (0.3, 0.5), (1.1, 0.46), (1.55, 0.32), (1.86, 0.56),
       (1.9, 1.0), (1.74, 1.36), (2.02, 1.46), (2.32, 1.02), (2.28, 0.42), (1.95, -0.05), (1.86, -0.42), (1.9, -0.86), (1.52, -0.9), (1.36, -0.55),
       (0.4, -0.56), (0.0, -0.92), (-0.4, -0.88), (-0.5, -0.5), (-0.95, -0.36), (-1.5, -0.3), (-1.95, 0.0), (-2.08, 0.5), (-1.96, 0.92)]
FLAT = 0.82                                                 # the yard is seen a little from the side


def cat(a, wet=True):
    """The puddle that looks like a cat, 4.4 units wide, or the ring of dust that it leaves."""
    p = spline([(x, FLAT * y) for x, y in CAT[7:] + CAT[:7]])
    if wet:
        a.shape(p, "#C9AE7C", None, opacity=0.6)
        pool(a, p, shine=False)
        for q in ([(-1.6, 0.42), (-1.1, 0.42)], [(0.1, 0.08), (1.2, 0.08)], [(0.4, -0.14), (0.9, -0.14)]):
            a.stroke(q, "#FFFFFF", 2.4)
    else:
        a.shape(p, "#EBDBB9", None)
        a.stroke([*p, p[0]], DUST, 3.2, soft=False)
        for x, y in ((-1.5, 0.3), (-0.2, -0.1), (0.9, 0.12), (1.6, 0.0), (-0.9, 0.1), (0.4, 0.22)):
            a.dot((x, y), 0.035, DUST)


def ring(a, pts, color=CHALK, width=3.4):
    """A closed line of chalk."""
    a.stroke([*pts, pts[0]], DUST, width + 1.6, soft=False)
    a.stroke([*pts, pts[0]], color, width, soft=False)


def dog(a, tongue=True):
    """A dog that drinks: 3 units long and 2 high, on the line y = 0, with the head on the left near the ground."""
    fur, dark, line = "#F1E2C8", "#A9743F", "#5B3A1E"
    a.shape(tube([(1.25, 1.3), (1.6, 1.75), (1.55, 2.15)], 0.24, 0.12), fur, line, 1.2)
    for x in (-0.25, 0.95):
        a.shape(tube([(x + 0.14, 1.0), (x + 0.16, 0.12)], 0.3, 0.24), "#DCC7A3", line, 1.1)
    a.shape(spline([(-0.65, 1.25), (-0.3, 1.62), (0.5, 1.55), (1.2, 1.55), (1.42, 1.15), (1.15, 0.72), (0.4, 0.78), (-0.4, 0.65), (-0.7, 0.9)]), fur, line, 1.3)
    a.shape(oval((0.62, 1.22), 0.32, 0.22), dark, None)
    for x in (-0.48, 1.12):
        a.shape(tube([(x, 1.0), (x - 0.02, 0.12)], 0.34, 0.27), fur, line, 1.2)
    a.shape(tube([(-0.5, 1.2), (-0.95, 0.85)], 0.55, 0.5), fur, line, 1.2)
    a.shape(tube([(-0.85, 0.95), (-1.0, 0.72)], 0.44, 0.4), fur, None)
    a.shape(spline([(-0.72, 0.98), (-1.05, 1.08), (-1.35, 0.82), (-1.62, 0.5), (-1.58, 0.28), (-1.32, 0.26), (-0.95, 0.45), (-0.7, 0.7)]), fur, line, 1.3)
    a.shape(spline([(-0.86, 1.05), (-0.62, 0.95), (-0.55, 0.55), (-0.72, 0.4), (-0.9, 0.62)]), dark, line, 1.2)
    a.dot((-1.62, 0.4), 0.1, INK)
    a.dot((-1.16, 0.72), 0.06, INK)
    a.stroke([(-0.66, 1.42), (-0.42, 1.18), (-0.4, 0.9)], "#D8392F", 5.0)
    if tongue:
        a.shape(tube([(-1.42, 0.26), (-1.45, 0.05)], 0.15), "#F08A96", "#8F2F2A", 0.9)


def crack(a, w=1.0):
    """A crack in the ground, 2 w units wide and seen a little from above."""
    up = [(-1.0, 0.12), (-0.68, 0.02), (-0.5, 0.2), (-0.15, 0.05), (0.12, 0.22), (0.42, 0.04), (0.7, 0.16), (1.0, 0.06)]
    low = [(0.72, 0.0), (0.44, -0.16), (0.1, -0.02), (-0.14, -0.2), (-0.5, -0.04), (-0.7, -0.16)]
    a.shape([(w * x, w * y) for x, y in up + low], "#4A3420", "#4A3420", 1.0)
    for q in ([(-0.5, 0.2), (-0.62, 0.42)], [(0.42, -0.16), (0.55, -0.4)], [(0.12, 0.22), (0.2, 0.4)]):
        a.stroke([(w * x, w * y) for x, y in q], "#4A3420", 2.2)


def ghost(a):
    """A friendly ghost, 2 units wide and 2.4 high."""
    a.shape(spline([(-0.8, 0.15), (-0.78, 1.4), (-0.45, 2.15), (0, 2.35), (0.45, 2.15), (0.78, 1.4), (0.8, 0.15), (0.52, 0.34), (0.27, 0.08), (0, 0.34), (-0.27, 0.08), (-0.52, 0.34)]), "#FFFFFF", "#5B6472", 1.6)
    for x in (-0.27, 0.27):
        a.shape(oval((x, 1.55), 0.09, 0.14), INK, None)
    a.shape(oval((0, 1.15), 0.12, 0.16), "#8F2F2A", INK, 1.0)
    for x in (-1, 1):
        a.stroke([(0.78 * x, 1.3), (1.08 * x, 1.42), (1.15 * x, 1.7)], "#5B6472", 1.6)


def leaf(a, wet):
    """A green leaf on its stalk, 2.4 units high, with drops on it or without."""
    a.shape(spline([(0, 0.35), (0.72, 0.8), (0.8, 1.5), (0, 2.4), (-0.8, 1.5), (-0.72, 0.8)]), "#6DB868", "#2F6B38", 1.4)
    a.stroke([(0, 0.0), (0, 2.2)], "#2F6B38", 2.2, soft=False)
    for y in (0.8, 1.2, 1.6):
        for x in (-1, 1):
            a.stroke([(0, y), (0.45 * x, y + 0.3)], "#2F6B38", 1.0, soft=False)
    if wet:
        for p in ((-0.4, 1.02), (0.35, 0.86), (0.28, 1.72), (-0.3, 1.66), (0.05, 1.32)):
            a.shape(oval(p, 0.15, 0.13), "#A9DBF2", WATER_EDGE, 1.2)


def cloths(a, kind, wet=True, rail=True):
    """A yellow towel: "fold" on a table, "heap" on a table, or "open" on a rail. About 2 units wide."""
    fill, line, mark = "#F6D465", "#8A6A1E", "#E8A317"
    if kind == "fold":
        for k in range(4):
            a.shape(box(-0.95, 0.05 + 0.3 * k, 0.95, 0.35 + 0.3 * k, 0.14), fill, line, 1.3)
            a.stroke([(-0.6, 0.2 + 0.3 * k), (0.85, 0.2 + 0.3 * k)], mark, 1.4)
    elif kind == "heap":
        a.shape(spline([(-1.05, 0.05), (-1.0, 0.5), (-0.6, 0.75), (-0.45, 1.15), (0.0, 1.05), (0.25, 1.35), (0.55, 0.95), (0.95, 0.6), (1.05, 0.05), (0, 0.0)]), fill, line, 1.4)
        for q in ([(-0.8, 0.15), (-0.5, 0.5), (-0.4, 0.95)], [(-0.2, 0.1), (0.05, 0.5), (0.2, 1.15)], [(0.35, 0.15), (0.5, 0.45), (0.8, 0.5)], [(-0.55, 0.12), (-0.2, 0.55)]):
            a.stroke(q, line, 1.2)
    else:
        a.shape(box(-0.85, 0.35, 0.85, 2.2, 0.04), fill, line, 1.4)
        for y in (0.6, 0.72):
            a.stroke([(-0.85, y), (0.85, y)], mark, 2.0, soft=False)
        if rail:
            a.stroke([(-1.15, 2.2), (1.15, 2.2)], INK, 3.0, soft=False)
        for x in np.arange(-0.75, 0.8, 0.25):
            a.stroke([(x, 0.35), (x, 0.18)], line, 1.1, soft=False)
    if wet:
        for x, y in {"fold": ((-0.6, 0.6), (0.2, 0.95), (0.65, 0.35)), "heap": ((-0.7, 0.35), (0.1, 0.75), (0.7, 0.3)), "open": ((-0.45, 1.6), (0.4, 1.3), (-0.1, 0.95))}[kind]:
            drop(a, (x, y), 0.12)


def top(c, b):
    """A table seen from above that fills the box b."""
    a = Art(c)
    a.shape(box(*b, 0.3), TABLE, "#C9B99C", 1.0)
    return a


def quarter(a, k):
    """The clock k quarters of an hour after the start at three."""
    clock(a, 3 + k // 4, 15 * k % 60, sector=15 * k)


def tag(a, p, words):
    """A word on a white label with its middle at p."""
    w = 0.16 * len(words) + 0.28
    a.shape(box(p[0] - w, p[1] - 0.32, p[0] + w, p[1] + 0.32, 0.14), "#FFFFFF", "#C9B99C", 1.0)
    a.word(p, words + STRUT)


def grass(a, xs, y):
    """Small tufts of grass on the line y."""
    for x in xs:
        for d in (-0.14, 0.0, 0.14):
            a.stroke([(x + 0.4 * d, y), (x + d, y + 0.34 - abs(d))], GRASS, 2.4)
