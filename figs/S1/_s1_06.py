"""Shared by the pictures of Chapter 6 of S1: a clear tub seen from the side, the pumpkin, the log and the ship, and how deep each thing lies in the water."""

from contextlib import contextmanager

import numpy as np
from _s1 import INK, MATERIALS, PEOPLE, WATER, WATER_EDGE, Art, _runs, apple, box, dense, inside, oval, person, spline, spoon, table, thing, towel, tube

ORANGE, ORANGE_LINE, STALK = "#F08A2C", "#A6520F", "#6F8F3A"

# how much of the height of a floating thing is under water, so that all pictures agree
DEEP = {"pumpkin": 0.6, "apple": 0.75, "board": 0.6, "bottle": 0.12, "ball": 0.15, "bowl": 0.45, "wooden spoon": 0.6}


@contextmanager
def tub(c, x, y, w, h, level=0.75):
    """A clear tub, 2 w wide at the top and h high, with its middle at x and its floor on y. The things that are drawn inside the
    `with` lie in the water. Gives the height of the water and of the floor."""
    a, line = Art(c), "#8A6A1E"
    side = [(x - w, y + h), (x - 0.93 * w, y + 0.18 * h), (x - 0.86 * w, y + 0.03 * h), (x - 0.78 * w, y), (x + 0.78 * w, y), (x + 0.86 * w, y + 0.03 * h), (x + 0.93 * w, y + 0.18 * h), (x + w, y + h)]
    top = y + level * h
    wet = [(x - w + 0.07 * w * (1 - level) / 0.82, top), *side[1:7], (x + w - 0.07 * w * (1 - level) / 0.82, top)]
    a.shape(side, "#FEF7DC", None)
    a.shape(wet, WATER, None)
    yield top, y
    a.shape(wet, "#8CCBEA", None, opacity=0.38)
    a.stroke([wet[0], wet[-1]], WATER_EDGE, 1.5, soft=False)
    a.stroke(side, line, 1.8, soft=False)
    for d in (-1, 1):
        a.stroke([(x + d * (w - 0.04), y + h), (x + d * (w + 0.14), y + h)], line, 3.0, soft=False)


def pumpkin(a):
    """A huge pumpkin, 2.6 units wide and 2 high, on the line y = 0."""
    for x, rx in ((-0.78, 0.55), (0.78, 0.55), (-0.42, 0.62), (0.42, 0.62), (0.0, 0.52)):
        a.shape(oval((x, 0.95), rx, 0.95 if abs(x) < 0.7 else 0.86), ORANGE, ORANGE_LINE, 1.3)
    a.shape(tube([(0.0, 1.82), (0.02, 2.1), (0.2, 2.3)], 0.26, 0.2), STALK, INK, 1.1)
    a.stroke([(-0.95, 1.3), (-1.05, 1.0), (-1.0, 0.7)], "#FFD3A0", 2.2)


def log(a):
    """A log that lies, 3 units long and 0.9 high."""
    fill, line, dark = MATERIALS["wood"]
    a.made(np.array([(-1.25, 0.0), *spline([(1.3, 0.0), (1.5, 0.45), (1.3, 0.9)], closed=False), (-1.25, 0.9)]), "wood")
    a.shape(oval((-1.25, 0.45), 0.27, 0.45), "#F0CF9E", line, 1.2)
    a.shape(oval((-1.25, 0.45), 0.14, 0.24), "none", dark, 1.1)
    a.shape(oval((-1.25, 0.45), 0.05, 0.08), dark, None)


def anchor(a):
    """An anchor of metal, 2.9 units high, on the line y = 0."""
    a.made(tube([(-1.1, 1.05), (-0.85, 0.4), (0.0, 0.16), (0.85, 0.4), (1.1, 1.05)], 0.3), "metal")
    for d in (-1, 1):
        a.made(np.array([(1.35 * d, 0.85), (1.1 * d, 1.45), (0.8 * d, 0.9)]), "metal")
    a.made(box(-0.14, 0.1, 0.14, 2.45, 0.05), "metal")
    a.made(box(-0.75, 1.85, 0.75, 2.1, 0.08), "metal")
    a.c.path(a.T(oval((0, 2.65), 0.24, 0.24)), closed=True, color=MATERIALS["metal"][1], width=4.0)


def ship(a, windows=9):
    """A large ship of metal, 9 units long. The line y = 0 is its waterline, and its keel is at -0.8."""
    a.made(np.array([(-4.2, 0.95), (-3.75, -0.55), (-3.3, -0.8), (3.0, -0.8), (3.6, -0.3), (4.7, 1.25), (3.2, 0.95)]), "metal")
    a.shape(np.array([(-3.4, 0.95), (2.4, 0.95), (2.2, 1.75), (-3.1, 1.75)]), "#FFFFFF", INK, 1.2)
    a.shape(np.array([(-2.4, 1.75), (1.4, 1.75), (1.2, 2.45), (-2.1, 2.45)]), "#FFFFFF", INK, 1.2)
    for k in range(windows):
        a.dot((-3.0 + 0.62 * k, 1.35), 0.13, "#8CCBEA", INK, 0.9)
    for k in range(5):
        a.dot((-1.9 + 0.7 * k, 2.1), 0.13, "#8CCBEA", INK, 0.9)
    for x in (-1.3, 0.2):
        a.shape(np.array([(x - 0.32, 2.45), (x + 0.32, 2.45), (x + 0.24, 3.4), (x - 0.4, 3.4)]), "#D9534A", INK, 1.2)
        a.shape(np.array([(x - 0.37, 3.12), (x + 0.26, 3.12), (x + 0.24, 3.4), (x - 0.4, 3.4)]), INK, None)


def lie(c, name, at, s):
    """A thing as it lies in or on the water, 1 unit = s centimetres, with its lowest point at `at`. Gives its height in centimetres."""
    x, y = at
    if name == "pumpkin":
        pumpkin(Art(c, at, s))
        return 1.9 * s
    if name == "apple":
        apple(Art(c, at, s))
        return 1.35 * s
    if name in ("wooden spoon", "metal spoon"):             # it lies, seen from the side
        a = Art(c, (x + 2.0 * s, y + 0.36 * s), s, turn=90, warp=lambda u, v: (0.55 * u, v))
        spoon(a, name.split()[0].replace("wooden", "wood"))
        return 0.7 * s
    if name == "bottle":                                    # it lies on its side, with the lid on the right
        thing(Art(c, (x - 1.15 * s, y + 0.52 * s), s, turn=-90), "bottle", "plastic")
        return 1.04 * s
    if name in ("board", "small board"):
        w = 1.6 if name == "board" else 0.6
        Art(c, at, s).made(box(-w, 0.0, w, 0.5, 0.04), "wood")
        return 0.5 * s
    if name in ("stone", "small stone"):
        thing(Art(c, at, s if name == "stone" else 0.45 * s), "stone", "stone")
        return 1.3 * s
    if name == "ball":
        thing(Art(c, at, s), "ball", "plastic")
        return 1.6 * s
    if name == "bowl":
        thing(Art(c, at, s), "bowl", "metal")
        return 1.0 * s
    raise ValueError(f"_s1_06.lie: no thing {name}")


def floats(c, name, x, top, s, deep=None):
    """The thing at the top of the water, as deep as DEEP says."""
    high = {"pumpkin": 1.9, "apple": 1.35, "wooden spoon": 0.7, "bottle": 1.04, "board": 0.5, "small board": 0.5, "ball": 1.6, "bowl": 1.0}[name] * s
    k = DEEP[name.replace("small ", "")] if deep is None else deep
    lie(c, name, (x, top - k * high), s)


def splash(c, x, top, w):
    """Drops that fly up beside a thing that has just come into the water."""
    a = Art(c)
    for d in (-1, 1):
        for u, v, r in ((0.05, 0.22, 0.09), (0.35, 0.5, 0.07), (0.55, 0.2, 0.06)):
            a.shape(oval((x + d * (w + u), top + v), r, 1.3 * r), WATER, WATER_EDGE, 0.9)


def reach(c, b, far, near, who):
    """An arm that comes from outside of the picture b, with the hand at `near`."""
    x0, y0, x1, y1 = b
    v = PEOPLE[who]
    f, n = np.asarray(far, float), np.asarray(near, float)
    k = 1.0 if who != "grandfather" else 1.25
    a = Art(c)

    frame = np.array([(x0 + 0.03, y0 + 0.03), (x1 - 0.03, y0 + 0.03), (x1 - 0.03, y1 - 0.03), (x0 + 0.03, y1 - 0.03)])

    def part(end, w0, w1, colour):                          # the line of the sleeve stops at the edge of the picture
        p = tube([f, end], w0 * k, w1 * k)
        a.shape(np.clip(p, frame[0], frame[2]), colour, None)
        _runs(a, frame, dense(p, 0.02), INK, 1.2)

    part(n, 0.42, 0.36, v["skin"])
    e = n + 0.28 * (f - n)
    part(e, 0.66, 0.6, v["top"])
    if who == "sam":                                        # his green stripes
        d = (f - n) / np.linalg.norm(f - n)
        for t in np.arange(0.15, 3.0, 0.42):
            q = e + t * d
            ends = [q + (-0.27 * d[1], 0.27 * d[0]), q + (0.27 * d[1], -0.27 * d[0])]
            if inside(frame, ends).all():
                a.stroke(ends, "#3E9B5B", 4.5, soft=False)
    a.dot(n, 0.27 * k, v["skin"], INK, 1.1)


def room(c, b, left=(0.95, 2.0), right=(-1.0, 2.2), first=(-1.0, 2.0), second=(0.9, 2.0), look=((1, -0.6), (-1, -0.6))):
    """A picture of the lab: Sam on the left, the grandfather on the right, a table with a towel between them, all feet on the floor.
    `left` and `right` are their hands at the table, `first` and `second` the other hands. Gives both places, the middle of the table and the height of its top."""
    x, y = b[0], b[1] + 0.3
    Art(c).stroke([(x + 0.1, y - 0.02), (b[2] - 0.1, y - 0.02)], "#C9B08A", 1.4, soft=False)
    m = person(c, "sam", (x + 1.0, y), 0.44, left=first, right=left, look=look[0])
    g = person(c, "grandfather", (b[2] - 0.98, y), 0.44, left=right, right=second, look=look[1])
    table(c, x + 1.75, b[2] - 1.55, y + 1.3, 0.22, leg=y)
    q = (x + 1.75 + b[2] - 1.55) / 2
    towel(Art(c, (q, y + 1.31)), 1.35, h=0.13)
    return m, g, q, y + 1.31


__all__ = ["DEEP", "INK", "anchor", "floats", "lie", "log", "pumpkin", "reach", "room", "ship", "splash", "tub"]
