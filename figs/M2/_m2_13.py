"""Shared by the figures of M2, Chapter 13: the frame of linked octahedra, straight, leaned or with a shifted ion, and arrows for moments.

    s = Solid(c, (3, 3), 1.8, 20, 16)                     # one unit is the edge of the straight cube
    octas(s, range(2), range(2), range(2))                # octahedra round the B ions at whole numbers, half an edge from B to X
    big(s, (0.5, 0.5, 0.5))                               # the A ion in the room
    floor(c, (3, 3), 1.6, 12, 3)                          # one floor of the frame from above, 3 x 3 octahedra, leaned by 12 degrees

The octahedra are teal, the A ion is amber, the X ion red and the B ion pale with a dark rim.
"""

import math

import numpy as np
from _m2_poly import *  # noqa: F403
from _m2_poly import LARGE, NIGHT, Solid, el, shade, tint, words

RED = el.colour("O")
AMBER = "#F2B75B"
PALE = "#E2E8F0"


def octas(s, xs, ys, zs, opacity=0.6, r=0.5, colour=LARGE, **kw):
    for i in xs:
        for j in ys:
            for k in zs:
                s.octa((i, j, k), r, colour, opacity=opacity, **kw)


def big(s, p, r=0.24, label="", **kw):
    s.disc(p, AMBER, r, label, edge=shade(AMBER, -0.45), **kw)


def small(s, p, r=0.09, label="", **kw):
    s.disc(p, PALE, r, label, edge=NIGHT, **kw)


def oxide(s, p, r=0.12, label="", **kw):
    s.disc(p, RED, r, label, edge=shade(RED, -0.45), **kw)


def turned(deg):
    a = math.radians(deg)
    return np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])


def floor(c, at, k, lean, n=3, a_ion=0.0, x_ion=0.0, colour=LARGE, first=1, size=1.0):
    """n x n octahedra from above, in units of the straight edge. The A ions with the radius a_ion lie in the holes. Gives the places of B and A."""
    step = math.cos(math.radians(lean)) * size
    at = np.asarray(at, float)
    b = {(i, j): at + k * step * np.array([i - (n - 1) / 2, j - (n - 1) / 2]) for i in range(n) for j in range(n)}
    for (i, j), p in b.items():
        t = turned(lean * (first if (i + j) % 2 == 0 else -first))
        tip = [p + 0.5 * k * size * np.array(v) @ t for v in ((1, 0), (0, 1), (-1, 0), (0, -1))]
        for u in range(4):
            c.polygon([p, tip[u], tip[(u + 1) % 4]], fill=tint(colour, (0.42, 0.55, 0.68, 0.55)[u]), color=colour, width=0.8)
        if x_ion:
            for q in tip:
                c.circle(q, x_ion * k, fill=RED, color=shade(RED, -0.45), width=0.5)
    holes = [at + k * step * np.array([i - (n - 2) / 2, j - (n - 2) / 2]) for i in range(n - 1) for j in range(n - 1)]
    if a_ion:
        for p in holes:
            c.circle(p, a_ion * k, fill=AMBER, color=shade(AMBER, -0.45), width=0.7)
    return b, holes


def side(c, at, k, lean=0.0, shift=0.0):
    """One octahedron from the side with pale neighbours. The B ion is shifted upwards in units of B to X."""
    at = np.asarray(at, float)
    step = 2 * k * math.cos(math.radians(lean))
    for g in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        p = at + step * np.array(g)
        t = turned(lean if g == (0, 0) else -lean)
        tip = [p + k * np.array(v) @ t for v in ((1, 0), (0, 1), (-1, 0), (0, -1))]
        pale = g != (0, 0)
        if pale:                                                    # only the half that faces the middle octahedron
            j = max(range(4), key=lambda u: -np.linalg.norm(tip[u] - at))
            c.polygon([tip[j], (tip[j] + tip[(j + 1) % 4]) / 2, (tip[j] + tip[(j - 1) % 4]) / 2], fill=tint(LARGE, 0.85), color=GREY, width=0.7)
            continue
        c.polygon(tip, fill=tint(LARGE, 0.6), color=LARGE, width=1.4)
        c.segment(tip[0], tip[2], color=tint(LARGE, 0.2), width=0.7)
        for q in tip:
            c.circle(q, 0.17 * k, fill=RED, color=shade(RED, -0.45), width=0.8)
        if shift:
            c.circle(p, 0.13 * k, color=GREY, width=0.8, dash="dashed")
        c.circle(p + (0, shift * k), 0.13 * k, fill=PALE, color=NIGHT, width=1.0)


def moment(c, x, y, h, up=True, colour="ink", width=2.0):
    """One moment as an upright arrow with its middle at (x, y)."""
    d = h / 2 if up else -h / 2
    c.arrow((x, y - d), (x, y + d), color=colour, width=width)


def legend(c, y, items, x=None, step=2.6):
    """Coloured dots with their words in one row, in the middle of the page."""
    x = x if x is not None else W / 2 - step * (len(items) - 1) / 2 - 0.6  # noqa: F405
    for i, (col, name) in enumerate(items):
        c.circle((x + i * step, y), 0.13, fill=col, color=NIGHT, width=0.6)
        words(c, x + i * step + 0.28, y, name, pos="right")
