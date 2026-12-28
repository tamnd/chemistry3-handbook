"""M2, Chapter 13: arrows for the moments of magnetite and its relatives, and bridgmanite in the Earth."""

import math
import random

from _m2_13 import *  # noqa: F403
from _m2_13 import AMBER, FULL, GREY, LARGE, NIGHT, ONE, RIGHT, SMALL, W, WRONG, even, floor, lines, moment, np, page, panel, panels, tint, words
from chb.figlib import figure
from chb.figlib import physics as pl


@figure("m2-13-arrows-of-magnetite", size=(FULL, 2.3), kind="drawing",
        alt="Three fields and a sum. Small place: an iron ion with the charge 3 plus and five arrows down. Large places: an iron ion with the charge 3 plus and five arrows up, and an iron ion with the charge 2 plus and four arrows up. The sum on the right: four arrows up.")
def arrows(c):
    page(c, FULL, 2.3)
    x = panels(c, (0.05, 3.5, 9.6, W - 0.05), 0.1, 5.0, ("small place", "two large places", "what is left"))
    for m, name, n, up, col in ((x[0], r"Fe$^{3+}$", 5, False, SMALL), (x[1] - 1.5, r"Fe$^{3+}$", 5, True, LARGE), (x[1] + 1.5, r"Fe$^{2+}$", 4, True, LARGE), (x[2], "", 4, True, WRONG)):
        for j in range(n):
            moment(c, m + (j - (n - 1) / 2) * 0.46, 2.95, 2.3, up, col, 2.2)
        if name:
            words(c, m, 1.1, name)
        words(c, m, 0.55 if name else 1.1, f"{n} {'up' if up else 'down'}", col)
    c.segment((x[1], 0.4), (x[1], 4.6), color=GREY, width=0.7, dash="dashed")
    words(c, x[2], 0.55, "$9 - 5 = 4$")


@figure("m2-13-magnets-of-four-kinds", size=(FULL, 3.0), kind="drawing",
        alt="Four rows of arrows. 1, ferromagnet, iron: all arrows up and of one length. 2, antiferromagnet, manganese oxide: up and down in turn, of one length. 3, ferrimagnet, magnetite: long arrows up and short arrows down in turn. 4, no order, hot: arrows in all directions. Rows 1 and 3 pull at a nail, rows 2 and 4 do not.")
def kinds(c):
    page(c, FULL, 3.0)
    rng = random.Random(4)
    for i, (name, what, pull) in enumerate((("ferromagnet", "iron", True), ("antiferromagnet", "MnO, cold", False), ("ferrimagnet", "magnetite", True), ("no order", "any of them, hot", False))):
        y = 6.65 - 1.9 * i
        panel(c, 0.05, y - 0.88, W - 0.05, y + 0.88, k=0.96 if i % 2 else 0.92)
        words(c, 0.3, y + 0.24, rf"\textbf{{{i + 1}. {name}}}", pos="right")
        words(c, 0.3, y - 0.3, what, pos="right")
        for j in range(8):
            a = 4.7 + 0.78 * j
            if i < 3:
                up = i == 0 or j % 2 == 0
                h = 1.25 if i < 2 else 1.4 if up else 0.72
                moment(c, a, y, h, up, ONE if up else WRONG, 2.2)
            else:
                t = rng.uniform(0, 2 * math.pi)
                d = 0.36 * np.array((math.cos(t), math.sin(t)))
                c.arrow(np.array((a, y)) - d, np.array((a, y)) + d, color=GREY, width=2.2)
        words(c, W - 0.3, y, "pulls" if pull else "no pull", RIGHT if pull else GREY, pos="left")


@figure("m2-13-cold-against-hot", size=(3.9, 2.7), kind="graph",
        alt="Three curves against the temperature. The group on the large places starts high and positive, the group on the small places starts negative, and their difference starts between them and positive. All three fall slowly at first, then faster, and meet at zero at the Curie temperature, 858 kelvin.")
def cold(c):
    page(c, 3.9, 2.7)
    f = pl.Frame(c, (0, 1.12), (-6.2, 10.2), box=(0.7, 0.35, 7.0, 6.2))
    c.arrow(f(0, 0), f(1.13, 0), color=NIGHT, width=0.9)
    c.arrow(f(0, -6.2), f(0, 10.4), color=NIGHT, width=0.9)
    t = 1 - np.linspace(1, 0, 90) ** 2
    m = (1 - t ** 1.7) ** 0.42
    for k, col, name, w in ((9, LARGE, "large places", 1.6), (-5, SMALL, "small places", 1.6), (4, WRONG, "what one sees", 2.6)):
        c.path([f(a, k * b) for a, b in zip(t, m, strict=True)], color=col, width=w)
        words(c, 7.15 if k != 9 else 5.7, f(0, k * 0.82)[1] if k != 9 else f(0, 8.2)[1], name, col, pos="right")
        if k != 9:
            c.segment(f(0.62 if k == 4 else 0.62, k * float(np.interp(0.62, t, m))), (7.05, f(0, k * 0.82)[1]), color=col, width=0.6, dash="dotted")
    c.point(f(1, 0), color=NIGHT, r=3.4)
    words(c, f(1, 0)[0] + 0.1, f(0, 0)[1] - 0.4, "858 K", pos="right")
    words(c, 9.75, f(0, 0)[1] + 0.1, "temperature", pos="left")
    words(c, 0.1, 6.5, "magnetization", pos="right")


@figure("m2-13-inside-the-earth", size=(FULL, 2.75), kind="drawing",
        alt="Three panels. Left: a quarter of the Earth in section, with a wide band from 670 to 2,700 kilometres of depth in amber around the core. Middle: rock of many grains, most of them amber. Right: nine leaned octahedra from above with large ions in the holes.")
def earth(c):
    page(c, FULL, 2.75)
    x = panels(c, even(3), 0.1, 6.25, ("the Earth", "a piece of the rock", "one grain, magnified"))
    o, k = np.array([x[0] - 1.95, 0.55]), 4.0 / 6371
    def ring(r):
        return [tuple(o + r * k * np.array((math.cos(a), math.sin(a)))) for a in np.linspace(0, math.pi / 2, 60)]
    for r, col in ((6371, "#CBD5E1"), (6371 - 670, AMBER), (6371 - 2700, "#94A3B8"), (6371 - 2890, "#FB923C"), (1220, "#FDE047")):
        c.polygon([tuple(o), *ring(r)], fill=col, color=NIGHT, width=0.6)
    for d in (670, 2700):
        p = o + (6371 - d) * k * np.array((math.cos(0.9), math.sin(0.9)))
        q = np.array((x[0] + 0.62, 5.75 if d == 670 else 5.25))
        c.segment(p, q, color=NIGHT, width=0.6)
        words(c, x[0] + 1.98, q[1], "670 km" if d == 670 else "2,700 km", pos="left")
    words(c, o[0] + 1.42, 1.2, "core")
    rng = np.random.default_rng(7)
    seeds = np.array([(i + 0.5 * (j % 2) + rng.uniform(-0.25, 0.25), 0.87 * j + rng.uniform(-0.2, 0.2)) for i in range(-1, 7) for j in range(-1, 8)]) * 0.75
    a0, b0 = x[1] - 1.9, 0.55
    w, h = 3.8, 5.2
    dark = set(rng.choice(len(seeds), len(seeds) // 5, replace=False).tolist())
    for i, p in enumerate(seeds):
        poly = [np.array(v, float) for v in ((0, 0), (w, 0), (w, h), (0, h))]
        for j, q in enumerate(seeds):
            if i == j:
                continue
            n, mid = q - p, (p + q) / 2
            out = []
            for u, v in zip(poly, poly[1:] + poly[:1], strict=True):
                du, dv = (u - mid) @ n, (v - mid) @ n
                if du <= 0:
                    out.append(u)
                if du * dv < 0:
                    out.append(u + (v - u) * du / (du - dv))
            poly = out
            if len(poly) < 3:
                break
        if len(poly) >= 3:
            c.polygon([tuple(v + (a0, b0)) for v in poly], fill="#94A3B8" if i in dark else tint(AMBER, 0.15 + 0.3 * float(rng.uniform())), color=NIGHT, width=0.7)
    floor(c, (x[2], 3.2), 1.36, 13, 3, a_ion=0.17)


_ = lines
