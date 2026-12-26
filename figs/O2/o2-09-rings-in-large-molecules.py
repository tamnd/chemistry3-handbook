"""O2, Chapter 9, fig:bnz-large. Adenine, alizarin, aspirin and a piece of graphene, with the aromatic rings in colour."""

import math

import numpy as np
from _o2_09 import BRICK, bond, corners, page, sticks, words

from chb.figlib import FILL, FULL, figure, tint

H = 1.95
B = 0.62


def step(p, degrees, length=B):
    a = math.radians(degrees)
    return np.array([p[0] + length * math.cos(a), p[1] + length * math.sin(a)])


def adenine(c, x, y):
    p = sticks(c, x, y, 6, (1, 3, 5), {3: "N", 5: "N"}, B, fill=BRICK)
    m = x + B * math.sqrt(3) / 2 + B / (2 * math.tan(math.pi / 5))
    q = corners(m, y, 5, B, 144)
    c.polygon(q, fill=tint(BRICK, 0.8), color=None, layer=FILL)
    bond(c, q[0], q[1], cut=(0, 0.2))
    bond(c, q[1], q[2], 2, (m, y), cut=(0.2, 0))
    bond(c, q[2], q[3], cut=(0, 0.2))
    bond(c, q[3], q[4], cut=(0.2, 0))
    words(c, *q[1], r"$\mathrm{N}$")
    words(c, *q[3], r"$\mathrm{N}$")
    words(c, q[3][0] + 0.12, q[3][1] - 0.36, r"$\mathrm{H}$")
    n = step(p[0], 90)
    bond(c, p[0], n, cut=(0, 0.2))
    words(c, n[0] + 0.17, n[1], r"$\mathrm{NH_2}$")


def alizarin(c, x, y):
    w = B * math.sqrt(3) / 2
    left = sticks(c, x - 2 * w, y, 6, (1, 3, 5), None, B, fill=BRICK)
    right = sticks(c, x + 2 * w, y, 6, (0, 2, 4), None, B, fill=BRICK)
    mid = corners(x, y, 6, B)
    for k, a in ((0, 90), (3, -90)):
        bond(c, mid[k], mid[(k + 1) % 6])
        bond(c, mid[k - 1], mid[k])
        o = step(mid[k], a)
        bond(c, mid[k], o, 2, cut=(0, 0.2))
        words(c, *o, r"$\mathrm{O}$")
    for k, a in ((0, 90), (1, 30)):
        o = step(right[k], a)
        bond(c, right[k], o, cut=(0, 0.2))
        words(c, o[0] + 0.16, o[1], r"$\mathrm{OH}$")
    return left


def aspirin(c, x, y):
    p = sticks(c, x, y, 6, (0, 2, 4), None, B, fill=BRICK)
    a = step(p[1], 30)
    bond(c, p[1], a)
    o, h = step(a, 90), step(a, -30)
    bond(c, a, o, 2, cut=(0, 0.2))
    bond(c, a, h, cut=(0, 0.2))
    words(c, *o, r"$\mathrm{O}$")
    words(c, h[0] + 0.16, h[1], r"$\mathrm{OH}$")
    e = step(p[2], -30)
    bond(c, p[2], e, cut=(0, 0.2))
    words(c, *e, r"$\mathrm{O}$")
    k = step(e, -90)
    bond(c, e, k, cut=(0.2, 0))
    o, m = step(k, -150), step(k, -30)
    bond(c, k, o, 2, cut=(0, 0.2))
    bond(c, k, m, cut=(0, 0.2))
    words(c, *o, r"$\mathrm{O}$")
    words(c, m[0] + 0.22, m[1], r"$\mathrm{CH_3}$")


def graphene(c, x, y, b=0.5):
    w = b * math.sqrt(3)
    edges, places = {}, {}
    for i, j in ((0, 0), (1, 0), (-1, 0), (0.5, 1), (-0.5, 1), (0.5, -1), (-0.5, -1)):
        p = corners(x + i * w, y + 1.5 * b * j, 6, b)
        c.polygon(p, fill=tint(BRICK, 0.8), color=None, layer=FILL)
        for k in range(6):
            s, t = tuple(np.round(p[k], 3)), tuple(np.round(p[(k + 1) % 6], 3))
            edges[frozenset((s, t))] = (p[k], p[(k + 1) % 6])
            for a, o in ((s, t), (t, s)):
                places.setdefault(a, set()).add(o)
    for s, t in edges.values():
        bond(c, s, t)
    for a, near in places.items():
        if len(near) == 2:
            u = np.array(a) - np.mean([np.array(n) for n in near], axis=0)
            c.path([a, np.array(a) + 0.5 * b * u / np.linalg.norm(u)], color="muted", width=1.0)


@figure("o2-09-rings-in-large-molecules", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four molecules. Adenine: both of its rings are in colour. Alizarin has three rings in a row, and only the two outer ones are in colour, for the middle one has two double bonds to "
            "oxygen. Aspirin: one ring in colour with two groups on it. A piece of graphene: seven rings, all in colour.")
def large(c):
    page(c, FULL, H)
    y = 2.75
    adenine(c, 0.95, y)
    alizarin(c, 5.1, y)
    aspirin(c, 8.4, y + 0.45)
    graphene(c, 11.85, y)
    for x, t in ((1.35, "adenine"), (5.1, "alizarin"), (8.8, "aspirin"), (11.85, "graphene")):
        words(c, x, 0.3, t)
