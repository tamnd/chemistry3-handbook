"""Shared by the pictures of Chapter 4 of S1: the rain, the coats of Teddy, a spoon that gives water, one test, and the numbers of the story."""

import random

import numpy as np
from _s1 import INK, MATERIALS, PEOPLE, WATER, WATER_EDGE, Art, bowl, box, dense, oval, page, person, sieve, spline, spoon, table, towel, tube

# spoons of water until the first drip, as Mai and Sam counted them in the story. The plastic had ten and no drip.
STORY = (("cotton", "cloth", 3), ("wool", "wool", 6), ("kitchen paper", "kitchen paper", 1), ("writing paper", "paper", 4), ("plastic", "plastic", 10))
SKY, GRASS = "#DCE6EE", "#BFD9A8"
SKIN, SKIN_EDGE = "#F6C93C", "#8A6410"                    # the real raincoat


def outside(c, x1, y1, floor=1.5):
    """A grey day: the sky, the grass, a cloud over the whole width."""
    a = Art(c)
    a.shape(box(0, 0, x1, y1, 0.3), SKY, None)
    r = box(0, 0, x1, y1, 0.3)
    a.shape(np.array([(x, min(y, floor)) for x, y in r]), GRASS, None)
    a.stroke([(0, floor), (x1, floor)], "#7FA565", 1.2, soft=False)
    top = [(x, y1 - 0.75 - 0.22 * (k % 2)) for k, x in enumerate(np.linspace(0.1, x1 - 0.1, 14))]
    a.shape(np.array([*spline(top, closed=False), (x1 - 0.1, y1 - 0.1), (0.1, y1 - 0.1)]), "#9FAFBF", None)


def rain(c, x0, x1, y0, y1, dry=(), step=0.62, seed=4):
    """Strokes of rain, all with one slope. `dry` has boxes (x0, y0, x1, y1) with no rain in them."""
    rng = random.Random(seed)
    a = Art(c)
    for i, x in enumerate(np.arange(x0, x1, step)):
        for y in np.arange(y0 + 0.4 * (i % 2), y1 - 0.4, 0.85):
            p, q = (x + rng.uniform(-0.12, 0.12), y), (x + 0.1, y + 0.36)
            if any(b[0] < p[0] < b[2] and b[1] - 0.36 < p[1] < b[3] for b in dry):
                continue
            a.stroke([p, (p[0] + 0.1, q[1])], "#5B97BE", 1.7, soft=False)


def coat(a, material, left, right, wet=False):
    """A coat for teddy(): `a` is what teddy gave back, and left and right are his hands. A wet one has spots, holes and a hem in rags."""
    if material == "raincoat":
        def cover(p, n):
            a.shape(p, SKIN, SKIN_EDGE, 1.3)
    else:
        def cover(p, n):
            a.made(p, material, seed=n)
    for h, x in ((left, -1), (right, 1)):
        s = np.array((0.85 * x, 2.45))
        m = (s + h) / 2 + (0.15 * x, -0.1)
        cover(tube([s, m, m + 0.62 * (np.asarray(h) - m)], 0.98, 1.0), 2 + x)
    hem = [(1.5, 0.75), (1.1, 0.5), (0.8, 0.85), (0.45, 0.45), (0.1, 0.9), (-0.3, 0.55), (-0.65, 0.95), (-1.0, 0.5), (-1.5, 0.8)] if wet else [(1.5, 0.55), (0, 0.42), (-1.5, 0.55)]
    cover(dense([(-0.7, 2.72), (0.7, 2.72), (1.15, 2.1), *hem, (-1.15, 2.1)], 0.2), 1)
    if material == "raincoat":
        a.stroke([(0, 2.7), (0, 0.45)], SKIN_EDGE, 1.2, soft=False)
        for y in (2.2, 1.65, 1.1):
            a.dot((0.2, y), 0.1, "#FFFFFF", SKIN_EDGE, 1.0)
    if wet:
        for p, rx, ry in (((-0.7, 1.9), 0.38, 0.3), ((0.75, 1.3), 0.4, 0.32), ((0.05, 2.35), 0.35, 0.2)):
            a.shape(oval(p, rx, ry), "#A9BBCB", None, opacity=0.75)
        for p, rx, ry in (((-0.45, 1.25), 0.3, 0.25), ((0.55, 1.95), 0.22, 0.18)):
            a.shape(spline([(p[0] - rx, p[1]), (p[0] - 0.3 * rx, p[1] + ry), (p[0] + rx, p[1] + 0.5 * ry), (p[0] + 0.5 * rx, p[1] - ry), (p[0] - 0.5 * rx, p[1] - 0.6 * ry)]), "#B9814B", MATERIALS[material][1], 1.0)


def raincoat(a, left, right):
    """A yellow raincoat over the clothes of person(): `a` is what person gave back, and left and right are the hands."""
    for h, x in ((left, -1), (right, 1)):
        s = np.array((0.78 * x, 3.55))
        a.shape(tube([s, (s + h) / 2 + (0.35 * x, 0), h + (s - h) * 0.22], 0.72, 0.66), SKIN, SKIN_EDGE, 1.2)
    a.shape(spline([(-1.15, 1.1), (-0.98, 2.6), (-0.92, 3.6), (-0.5, 4.12), (0, 3.98), (0.5, 4.12), (0.92, 3.6), (0.98, 2.6), (1.15, 1.1), (0, 1.0)]), SKIN, SKIN_EDGE, 1.3)
    a.stroke([(0, 3.95), (0, 1.02)], SKIN_EDGE, 1.2, soft=False)
    for y in (3.3, 2.6, 1.9):
        a.dot((0.2, y), 0.11, "#FFFFFF", SKIN_EDGE, 1.0)


def cup(c, x, y, s=0.62, water=True):
    """A clear plastic cup, 1.7 units high, half full."""
    a = Art(c, (x, y), s)
    a.shape(np.array([(-0.55, 0), (0.55, 0), (0.75, 1.7), (-0.75, 1.7)]), "#F4FAFD", None)
    if water:
        a.shape(np.array([(-0.55, 0), (0.55, 0), (0.67, 1.0), (-0.67, 1.0)]), WATER, None)
        a.stroke([(-0.67, 1.0), (0.67, 1.0)], WATER_EDGE, 1.0, soft=False)
    a.shape(np.array([(-0.55, 0), (0.55, 0), (0.75, 1.7), (-0.75, 1.7)]), "none", "#5B7C93", 1.4)


def pouring(c, tip, to, s=0.3, turn=-100, flip=False):
    """A wooden spoon whose bowl is at `tip`, and the water that runs from it down to `to`. Gives the end of its handle in centimetres."""
    x, y = tip
    q = Art(c)
    q.shape(tube([(x, y - 0.05), (0.5 * (x + to[0]), 0.5 * (y + to[1])), to], 0.42 * s, 0.3 * s), WATER, WATER_EDGE, 0.8)
    a = Art(c, (0, 0), s, turn=-turn if flip else turn)
    a.at = np.asarray(tip) - a.T((0, 3.3))[0]
    spoon(a, "wood")
    return a.T((0, 0.5))[0]


def test(a, material, drips=0, level=0.0, w=0.95):
    """One test: the bowl, the sieve on it, the piece of a material in the sieve."""
    bowl(a, level)
    sieve(a, material, drips, w)


def room(c, b, left=(0.95, 2.0), right=(-1.0, 2.2), towelled=True):
    """A picture of the lab: Mai on the left, the grandfather on the right, a table between them. `left` is the hand of Mai at the table,
    and `right` the hand of the grandfather at it. Gives both places, the middle of the table and the height of its top."""
    x, y = b[0], b[1] + 0.3
    Art(c).stroke([(x + 0.1, y - 0.02), (b[2] - 0.1, y - 0.02)], "#C9B08A", 1.4, soft=False)
    m = person(c, "mai", (x + 1.15, y), 0.44, left=(-1.0, 2.0), right=left, look=(1, -0.6))
    g = person(c, "grandfather", (b[2] - 1.08, y), 0.44, left=right, right=(0.9, 2.0), look=(-1, -0.6))
    table(c, x + 2.0, b[2] - 1.72, y + 1.3, 0.22, leg=y)
    q = (x + 2.0 + b[2] - 1.72) / 2
    if towelled:
        towel(Art(c, (q, y + 1.31)), 1.0, h=0.13)
    return m, g, q, y + 1.31


def sleeve(c, b, far, near, w0, w1):
    """The arm of Mai in a picture that shows only her hand. It ends at the edge of the picture b."""
    x0, y0, x1, y1 = b
    Art(c).shape(np.clip(tube([far, near], w0, w1), (x0, y0), (x1, y1)), PEOPLE["mai"]["top"])


def spoons(c, x, y, n, of=0, step=0.93, s=0.24):
    """A row of n spoons, the first at x, and empty outlines of spoons up to `of`."""
    for k in range(max(n, of)):
        a = Art(c, (x + k * step, y), s)
        if k < n:
            spoon(a, "wood")
        else:
            for p in (tube([(0, 0.15), (0, 1.4), (0, 2.5)], 0.34, 0.24), oval((0, 3.2), 0.62, 0.82)):
                a.shape(p, "#FFFFFF", "#8C8C94", 1.0)


__all__ = ["GRASS", "INK", "SKY", "STORY", "coat", "cup", "outside", "page", "pouring", "rain", "raincoat", "room", "sleeve", "spoons", "test"]
