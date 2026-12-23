"""Shared by the figures of S2, Chapter 5: white glasses, a hat, a cup of tea, fog on a field, smoke, dust, spoons with a white patch."""

import math

import numpy as np
from _s2 import GRASS, INK, MATERIALS, TEA, WATER, WATER_EDGE, Art, box, ground, number, oval, person, spline, tube
from _s2_steam import EDGE, PUFF, whitecloud

from chb.figlib import MAIN

SNOW = "#F4F8FB"


def glasses(a):
    """White glasses for the grandfather. `a` is the place that person() gave back."""
    for x in (-0.38, 0.38):
        a.shape(oval((x, 5.15), 0.33, 0.31), "#FFFFFF", "#4A4F58", 1.8)
        a.stroke([(x - 0.16, 5.04), (x, 4.99), (x + 0.16, 5.04)], "#C3CBD3", 1.2)
    a.stroke([(-0.06, 5.18), (0.06, 5.18)], "#4A4F58", 1.8)


def hat(a, color="#3E9B5B"):
    """A hat of wool on the head of a person."""
    a.shape(spline([(-1.12, 5.62), (-1.05, 6.2), (-0.6, 6.68), (0, 6.82), (0.6, 6.68), (1.05, 6.2), (1.12, 5.62), (0, 5.8)]), color, INK, 1.2)
    a.shape(tube([(-1.1, 5.66), (0, 5.84), (1.1, 5.66)], 0.36), "#F6D465", INK, 1.1)
    a.dot((0, 6.92), 0.24, "#F6D465", INK, 1.1)


def cup(a):
    """A cup with hot tea on the line y = 0, 1.5 units wide and 1.2 high."""
    fill, line, _ = MATERIALS["pottery"]
    a.stroke([(0.68, 0.95), (1.08, 0.9), (1.05, 0.45), (0.58, 0.35)], line, 6.5)
    a.stroke([(0.68, 0.95), (1.08, 0.9), (1.05, 0.45), (0.58, 0.35)], fill, 3.8)
    a.shape(spline([(-0.75, 1.15), (-0.7, 0.5), (-0.42, 0.05), (0, 0.0), (0.42, 0.05), (0.7, 0.5), (0.75, 1.15), (0, 1.1)]), fill, line, 1.4)
    a.shape(oval((0, 1.15), 0.75, 0.2), fill, line, 1.3)
    a.shape(oval((0, 1.13), 0.62, 0.14), TEA, line, 0.9)


def winter(c, b, y, n=None):
    """A yard with snow, y centimetres above the foot of the box b."""
    ground(c, *b, floor=b[1] + y, wall="#CFE3EF", under=SNOW)
    a = Art(c)
    for k in range(9):
        a.dot((b[0] + 0.35 + (1.37 * k) % (b[2] - b[0] - 0.7), b[1] + y + 0.5 + (2.3 * k) % (b[3] - b[1] - y - 0.9)), 0.055, "#FFFFFF")
    c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
    if n:
        number(c, (b[0] + 0.5, b[3] - 0.5), n)


def field(a, w=2.0):
    """A field with a tree and a flat cloud of fog on it, 2 w units wide, on the line y = 0."""
    a.shape(box(-w, 0.0, w, 0.75, 0.12), GRASS, None)
    a.shape(tube([(0.35 * w, 0.6), (0.35 * w, 1.9)], 0.24, 0.18), "#8A6A4C", "#5B3A1E", 1.1)
    a.shape(spline([(0.35 * w - 0.75, 1.75), (0.35 * w - 0.55, 2.4), (0.35 * w, 2.75), (0.35 * w + 0.55, 2.4), (0.35 * w + 0.75, 1.75), (0.35 * w, 1.55)]), "#5FA35A", "#2F6B38", 1.2)
    n = max(5, round(3.2 * w))
    whitecloud(a, [(-w + 0.42 + (2 * w - 0.84) * k / (n - 1), 0.72 + (0.2, -0.05, 0.12)[k % 3], (0.4, 0.34, 0.42)[k % 3]) for k in range(n)])


def fire(a):
    """A fire of wood with dark smoke, 3 units high, on the line y = 0."""
    whitecloud(a, [(0.0, 1.15, 0.24), (0.22, 1.45, 0.3), (-0.05, 1.8, 0.34), (0.35, 2.1, 0.38), (0.05, 2.5, 0.38), (0.5, 2.75, 0.34)], "#3E424A", "#6A6F78", "#4C5058")
    a.shape(spline([(-0.42, 0.25), (-0.38, 0.65), (-0.1, 1.15), (0.05, 0.8), (0.28, 1.0), (0.42, 0.55), (0.38, 0.25)]), "#F6A93B", "#B8431C", 1.2)
    a.shape(spline([(-0.18, 0.25), (-0.12, 0.55), (0.03, 0.75), (0.18, 0.5), (0.18, 0.25)]), "#FFD447", None)
    for p, q in (((-0.65, 0.12), (0.55, 0.32)), ((-0.55, 0.32), (0.65, 0.12))):
        a.shape(tube([p, q], 0.2), "#A9743F", "#5B3A1E", 1.2)


def dust(a):
    """A small cart that goes to the right on a dry road, with dust behind it. About 3 units wide, on the line y = 0."""
    whitecloud(a, [(-1.35, 0.3, 0.26), (-1.05, 0.5, 0.32), (-0.75, 0.3, 0.26), (-1.45, 0.75, 0.24), (-0.95, 0.9, 0.24)], "#A98A56", "#E3CB9B", "#C9AD75")
    a.stroke([(1.0, 0.65), (1.45, 1.1)], INK, 3.0, soft=False)
    a.made(np.array([(-0.35, 0.45), (1.0, 0.45), (1.1, 1.05), (-0.45, 1.05)]), "wood", step=1.0)
    for x in (-0.02, 0.7):
        a.dot((x, 0.28), 0.28, "#5B4632", INK, 1.3)
        a.dot((x, 0.28), 0.09, "#C9B99C", INK, 0.9)


def breath(a, k):
    """The white cloud of a breath to the right of (0, 0): k = 2 large, 1 small, 0 nothing."""
    if k == 2:
        whitecloud(a, [(0.35, 0.0, 0.2), (0.68, 0.12, 0.3), (0.7, -0.16, 0.24), (1.12, 0.12, 0.38), (1.12, -0.2, 0.28), (1.55, 0.08, 0.32)])
    elif k == 1:
        whitecloud(a, [(0.95 + 0.62 * x, 0.18 + 0.62 * y, 0.6 * r) for x, y, r in PUFF])


def patch(a, k=1.0):
    """The white patch on the bowl of spoon(a, "metal"), k times as large as at the start."""
    a.shape(spline([(k * x, 3.2 + k * y) for x, y in ((-0.44, -0.1), (-0.36, 0.42), (0.02, 0.62), (0.38, 0.4), (0.45, -0.1), (0.25, -0.52), (-0.2, -0.55))]), "#FFFFFF", EDGE, 1.3)


def drops(a, r, seed=5, size=(0.09, 0.2), n=60, fill=WATER):
    """Drops of water of different sizes that do not touch each other, in the circle of radius r round (0, 0)."""
    rng, out = np.random.default_rng(seed), []
    for _ in range(6000):
        if len(out) == n:
            break
        q, s = rng.uniform(-r, r, 2), rng.uniform(*size)
        if math.hypot(*q) + s < r - 0.05 and all(math.hypot(q[0] - x, q[1] - y) > s + t + 0.05 for x, y, t in out):
            out.append((q[0], q[1], s))
    for x, y, s in out:
        a.dot((x, y), s, fill, WATER_EDGE, 1.0)
        a.dot((x - 0.32 * s, y + 0.34 * s), 0.26 * s, "#FFFFFF")


def fridge(a, x=0.0, y=0.0):
    """An open refrigerator, 2.95 units wide with its door and 5.45 high. Its free shelf is at y = 3.1."""
    a.shape(box(x, y, x + 2.3, y + 5.2, 0.14), "#FFFFFF", "#5B6472", 1.5)
    a.shape(box(x + 0.2, y + 0.3, x + 2.1, y + 5.0, 0.08), "#E3F1F8", "#5B6472", 1.1)
    for q in (1.6, 3.1):
        a.stroke([(x + 0.2, y + q), (x + 2.1, y + q)], "#5B6472", 2.0, soft=False)
    a.shape(np.array([(x + 2.3, y), (x + 2.95, y - 0.35), (x + 2.95, y + 5.45), (x + 2.3, y + 5.2)]), "#EDF0F3", "#5B6472", 1.4)
    a.shape(box(x + 0.4, y + 1.62, x + 0.95, y + 2.6, 0.04), "#FFFFFF", "#3F78B5", 1.3)
    a.shape(box(x + 0.4, y + 1.9, x + 0.95, y + 2.2, 0.02), "#3F78B5", None)
    a.shape(box(x + 1.15, y + 1.62, x + 1.95, y + 2.1, 0.08), "#F6D465", "#8A6A1E", 1.2)
    a.shape(box(x + 0.5, y + 0.32, x + 1.8, y + 0.95, 0.08), "#8CC27A", "#2F6B38", 1.2)


def head(c, p, s, who="sam", mood="o"):
    """The head and the shoulders of a person with the mouth near p. Gives the place of the mouth."""
    a = person(c, who, (p[0], p[1] - 4.58 * s), s, left=None, right=None, mood=mood, look=(1.0, -0.4), legs=False)
    hat(a)
    return a

