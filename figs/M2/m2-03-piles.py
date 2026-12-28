"""M2, Chapter 3: the best pile, piles without order, the energies of two stacks, the home lab and the summary."""

import functools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m2_03 import (
    AXIS,
    BALL,
    FIRST,
    GREY,
    INK,
    PLANE,
    SECOND,
    Axes,
    Cell,
    H,
    Space,
    box,
    globe,
    page,
    side,
    words,
)
from chb.figlib import FULL, figure

BEST = math.pi / math.sqrt(18)
WATER, SALT = "#BFDDF2", "#E9ECF1"


@figure("m2-03-two-stacks-almost-equal", size=(FULL, 2.5), kind="energy-profile",
        alt="A sketch of energies for two metals, copper and magnesium. At the top a level for the free atoms. Deep below it two levels that lie close to each other, and a lens shows their small distance. For "
            "copper the stack A B C is a little lower, for magnesium the stack A B.")
def energies(c):
    page(c, FULL, 2.5)
    c.path([(0.75, 0.5), (0.75, 5.9)], color="ink", width=1.0, arrow="->")
    words(c, 0.9, 6.05, "energy", pos="right", gap=0)
    for x, metal, low, high in ((1.3, "copper", "C", "B"), (7.7, "magnesium", "B", "C")):
        names = {"C": "A B C", "B": "A B"}
        c.segment((x, 5.0), (x + 2.1, 5.0), color="ink", width=1.8)
        words(c, x + 1.05, 5.33, "free atoms", size="small")
        for t, y in ((high, 1.2), (low, 1.08)):
            c.segment((x, y), (x + 2.1, y), color=INK[t], width=1.8)
        c.path([(x + 1.05, 4.9), (x + 1.05, 1.32)], color=GREY, width=0.9, arrow="<->")
        words(c, x + 1.2, 3.1, "bonds", pos="right", gap=0, colour="mutedtext", size="small")
        words(c, x + 1.05, 0.55, metal)
        cx, cy, r = x + 4.0, 2.35, 1.25
        c.path([(x + 2.1, 1.35), (cx - 0.62, cy + 1.08)], color=GREY, width=0.6)
        c.path([(x + 2.1, 0.95), (cx - 0.45, cy - 1.17)], color=GREY, width=0.6)
        c.circle((cx, cy), r, fill="#FBFBFD", color=GREY, width=1.0)
        for t, y in ((high, cy + 0.32), (low, cy - 0.45)):
            c.segment((cx - 0.75, y), (cx + 0.75, y), color=INK[t], width=2.2)
            words(c, cx, y + 0.28, names[t], colour=INK[t], size="small")


@figure("m2-03-kepler-to-computer", size=(FULL, 2.75), kind="story",
        alt="Two lines of time. The upper one runs from 1580 to 2020 with marks at 1587, Raleigh asks Harriot, 1606 and 1611, letters and a small book of Kepler, and 1831, Gauss proves the case with order. The end of "
            "the line is drawn larger below, from 1950 to 2020: 1953 a plan, 1998 a proof, 2003 the referees are 99 percent certain, 2014 the last step is checked, 2017 the paper.")
def story(c):
    page(c, FULL, 2.75)
    def upper(t):
        return 0.6 + (t - 1580) * 12.2 / 440
    def lower(t):
        return 0.9 + (t - 1950) * 11.6 / 70
    y1, y2 = 5.0, 1.85
    c.path([(upper(1950), y1 - 0.08), (upper(2020), y1 - 0.08), (lower(2020), y2 + 0.08), (lower(1950), y2 + 0.08)], closed=True, fill="#EEF2F6", color=None)
    c.segment((upper(1580), y1), (upper(2020), y1), color="ink", width=1.4)
    c.segment((lower(1950), y2), (lower(2020), y2), color="ink", width=1.4)
    for t in (1600, 1700, 1800, 1900, 2000):
        c.segment((upper(t), y1), (upper(t), y1 - 0.12), color="ink", width=0.8)
        words(c, upper(t), y1 - 0.36, str(t), size="small", colour="mutedtext")
    for t in range(1950, 2021, 10):
        c.segment((lower(t), y2), (lower(t), y2 - 0.12), color="ink", width=0.8)
        words(c, lower(t), y2 - 0.36, str(t), size="small", colour="mutedtext")
    for t, x, lines in ((1587, 0.3, ["1587: Raleigh asks", "how many balls"]), (1611, 3.35, ["1606 to 1611: Kepler", "claims the best pile"]), (1831, 7.0, ["1831: Gauss proves it", "for piles with order"])):
        c.path([(upper(t), y1), (upper(t), y1 + 0.35), (x + 0.3, y1 + 0.62)], color=SECOND, width=0.9)
        c.circle((upper(t), y1), 0.09, fill=SECOND, color="ink", width=0.5)
        words(c, x, y1 + 1.12, lines, pos="right", gap=0, size="small")
    c.circle((upper(1606), y1), 0.09, fill=SECOND, color="ink", width=0.5)
    for t, x, up, lines in ((1953, 0.75, True, ["1953: Fejes Tóth", "shows a way"]), (1998, 6.35, True, ["1998: Hales announces", "a proof"]), (2003, 7.2, False, ["2003: referees,", "99 percent certain"]),
                            (2014, 10.0, True, ["2014: each step", "checked by program"]), (2017, 11.0, False, ["2017:", "the paper"])):
        x0 = lower(t)
        c.path([(x0, y2), (x0, y2 + (0.42 if up else -0.62))], color=FIRST, width=0.9)
        c.circle((x0, y2), 0.09, fill=FIRST, color="ink", width=0.5)
        words(c, x, y2 + (0.88 if up else -1.12), lines, pos="right", gap=0, size="small")


@figure("m2-03-pour-and-shake", size=(FULL, 2.45), kind="graph",
        alt="A line of the filled share from 0.50 to 0.76. Four bars, one below the other: sunk slowly at 0.56, laid in loosely by hand 0.59 to 0.60, poured 0.609 to 0.625, shaken 0.625 to 0.641. Dashed "
            "lines mark the two ends of a theory, 0.536 and 0.634. Far to the right stands the best pile, 0.7405.")
def pour(c):
    page(c, FULL, 2.45)
    ax = Axes(c, (4.3, 1.1, 12.9, 5.1), (0.5, 0.76), (0, 4))
    ax.ticks(xs=(0.5, 0.55, 0.6, 0.65, 0.7, 0.75), form="{:.2f}")
    words(c, 8.6, 0.28, "filled share")
    for v in (0.536, 0.634):
        c.segment(ax(v, 0), ax(v, 4), color=PLANE, width=0.9, dash="dashed")
        words(c, ax(v, 4)[0], 5.35, f"{v:.3f}", colour=PLANE, size="small")
    words(c, ax(0.585, 4)[0], 5.75, "the two ends of a theory", colour=PLANE, size="small")
    c.segment(ax(BEST, 0), ax(BEST, 4), color=AXIS, width=1.6)
    words(c, ax(BEST, 4)[0], 5.35, "0.7405", colour=AXIS, size="small")
    words(c, ax(BEST, 4)[0] - 0.1, 5.75, "best pile", colour=AXIS, size="small")
    for k, (t, a, b, say) in enumerate((("sunk slowly", 0.56, 0.56, "0.56"), ("put in by hand", 0.59, 0.60, "0.59 to 0.60"), ("poured", 0.609, 0.625, "0.609 to 0.625"), ("shaken", 0.625, 0.641, "0.625 to 0.641"))):
        y = 3.5 - k
        words(c, 4.05, ax(0.5, y)[1], t, pos="left", gap=0)
        p, q = ax(a, y - 0.24), ax(b, y + 0.24)
        if a == b:
            c.circle(ax(a, y), 0.14, fill=FIRST, color="ink", width=0.6)
        else:
            box(c, *p, q[0] - p[0], q[1] - p[1], FIRST)
        left = k == 1                                             # the dashed line would run through the words
        words(c, ax(a, y)[0] - 0.2 if left else ax(max(b, 0.638) if k == 2 else b, y)[0] + 0.24, ax(b, y)[1], say, pos="left" if left else "right", gap=0, size="small")


@figure("m2-03-order-against-fill", size=(FULL, 2.75), kind="phase-map",
        alt="A map. To the right the order grows, upwards the filled share. A pale region holds all piles that are possible. Its upper edge climbs from a point with little order at 0.64 to the point of full order at 0.7405. "
            "Loose piles lie low in the region, and the two corners are marked.")
def order(c):
    page(c, FULL, 2.75)
    ax = Axes(c, (1.9, 0.95, 9.3, 6.4), (0, 1), (0.46, 0.76))
    ax.ticks(ys=(0.5, 0.55, 0.6, 0.65, 0.7, 0.75), form="{:.2f}")
    top = [(0.1 + 0.9 * t, 0.64 + (BEST - 0.64) * t ** 0.8) for t in np.linspace(0, 1, 25)]
    low = [(1.0, 0.46), (0.03, 0.46), (0.05, 0.56)]
    c.path([ax(*p) for p in [*top, *low]], closed=True, fill="#E3EFEF", color=None)
    c.path([ax(*p) for p in top], color=FIRST, width=2.2)
    for p, colour, lines, dx in ((top[0], SECOND, ["0.64: shaken,", "little order"], 0.25), (top[-1], AXIS, ["0.7405: the best pile,", "full order"], 0.25)):
        q = ax(*p)
        c.circle(q, 0.13, fill=colour, color="ink", width=0.6)
        words(c, q[0] + dx, q[1] + (-0.55 if dx == 0.25 and colour == SECOND else 0), lines, pos="right", gap=0, colour=colour)
    m = [ax(p[0], p[1] + 0.018) for p in top[6:17]]
    c.path(m, color=GREY, width=1.2, arrow="->")
    words(c, *ax(0.31, 0.732), ["fuller and more", "regular in one move"], size="small", colour="mutedtext")
    words(c, *ax(0.6, 0.55), "loose piles", colour="mutedtext")
    words(c, 5.6, 0.42, "order")
    words(c, 2.05, 6.7, "filled share", pos="right", gap=0)
    words(c, 11.5, 2.2, ["The outline is", "a sketch."], colour="mutedtext", size="small")


@functools.cache
def pile(n, half, fill, seed, steps=700):
    """n flattened balls (half axes 1, 1 and half) in a box that repeats. The box shrinks, and what overlaps is pushed apart and turned. The rule for
    the touch of two bodies is the simple one of Berne and Pechukas, exact for balls and a little too wide for the others."""
    rng = np.random.default_rng(seed)
    full = n * 4 / 3 * math.pi * half
    edge = (full / 0.2) ** (1 / 3)
    x, u = rng.random((n, 3)) * edge, rng.normal(size=(n, 3))
    u /= np.linalg.norm(u, axis=1)[:, None]
    first, second = np.triu_indices(n, 1)
    k, vx, vu, over = half ** 2 - 1, np.zeros_like(x), np.zeros_like(u), None
    for s in range(steps):
        new = (full / min(fill, 0.2 + (fill - 0.2) * s / (0.6 * steps))) ** (1 / 3)
        x, edge = x * new / edge, new
        r = x[first] - x[second]
        r -= edge * np.round(r / edge)
        near = (r ** 2).sum(1) < 4
        i, j, r = first[near], second[near], r[near]
        both = 2 * np.eye(3) + k * (u[i][:, :, None] * u[i][:, None, :] + u[j][:, :, None] * u[j][:, None, :])
        w = np.linalg.solve(both, r[:, :, None])[:, :, 0]
        over = np.clip(1 - (r * w).sum(1) / 2, 0, None)
        push = 2 * over[:, None] * w
        fx, fu = np.zeros_like(x), np.zeros_like(u)
        np.add.at(fx, i, push)
        np.add.at(fx, j, -push)
        for a in (i, j):
            np.add.at(fu, a, -(2 * k * over * (w * u[a]).sum(1))[:, None] * w)
        fu -= (fu * u).sum(1)[:, None] * u
        vx, vu = 0.9 * vx + 0.06 * fx, 0.9 * vu + 0.06 * fu
        x, u = (x + vx) % edge, u + vu
        u /= np.linalg.norm(u, axis=1)[:, None]
    assert over.max() < 0.08                                      # what is left of the overlap is small
    return x, u, edge, 2 * (over > 1e-4).sum() / n


def slices(x, u, edge, half, z):
    """The ellipses in the plane at the height z, as (middle, matrix)."""
    out = []
    for p, a in zip(x, u, strict=True):
        dz = z - p[2] - edge * round((z - p[2]) / edge)
        A = np.eye(3) + (1 / half ** 2 - 1) * np.outer(a, a)
        P, q = A[:2, :2], A[:2, 2] * dz
        m = -np.linalg.solve(P, q)
        rest = 1 - A[2, 2] * dz ** 2 + m @ P @ m
        if rest > 0:
            out.append((p[:2] + m, P / rest))
    return out


@figure("m2-03-sweets-fill-better", size=(FULL, 2.65), kind="particles",
        alt="Two square cuts through simulated piles. Left discs of different size, the sections of equal balls, with much space between them. Right ellipses in all directions, the sections of flattened balls, with less "
            "space. Below: balls, 0.64, about 6 neighbours that touch. Flattened balls, 0.68 to 0.71, about 10.")
def sweets(c):
    page(c, FULL, 2.65)
    for x0, n, half, fill, lines, colour in ((1.3, 150, 1.0, 0.64, ["balls: 0.64", "about 6 neighbours touch"], BALL["A"]), (7.6, 320, 0.5, 0.69, ["flattened balls: 0.68 to 0.71", "about 10 neighbours touch"], BALL["B"])):
        x, u, edge, _ = pile(n, half, fill, 7)
        size, y0 = 4.6, 1.6
        k = size / 9.5
        corner = np.array([x0, y0])
        box(c, x0, y0, size, size, "#F4F6F8", edge="ink")
        for m, P in slices(x, u, edge, half, edge / 2):
            w, v = np.linalg.eigh(P)
            ring = [m + v @ (np.array([math.cos(t), math.sin(t)]) / np.sqrt(w)) for t in np.linspace(0, 2 * math.pi, 49)]
            for sx in (-edge, 0, edge):
                for sy in (-edge, 0, edge):
                    pts = [p + np.array([sx, sy]) for p in ring]
                    if any(0 < p[0] < 9.5 and 0 < p[1] < 9.5 for p in pts):
                        c.path([tuple(corner + np.clip(k * p, 0, size)) for p in pts], closed=True, fill=colour, color="ink", width=0.6)
        words(c, x0 + size / 2, 0.8, lines)


@figure("m2-03-lab-cup-of-salt", size=(FULL, 2.1), kind="apparatus",
        alt="The same clear cup four times, with a mark at the same height. First empty, m0. Then with water up to the mark, m1. Then with loosely poured grains up to the mark, m2. Then with grains that lie closer, on a folded "
            "cloth, m3.")
def cups(c):
    page(c, FULL, 2.1)
    rng = np.random.default_rng(3)
    for k, (name, m) in enumerate((("empty", "m_0"), ("water", "m_1"), ("salt, poured", "m_2"), ("salt, tapped", "m_3"))):
        x, y, w, h, top = 1.75 + 3.3 * k, 1.75, 0.8, 3.0, 2.2
        def half(z, w=w, h=h):
            return w + 0.32 * z / h
        if k:
            c.path([(x - half(0), y), (x + half(0), y), (x + half(top), y + top), (x - half(top), y + top)], closed=True, fill=WATER if k == 1 else "#FFFFFF", color=None)
        if k > 1:
            a = 0.2 if k == 2 else 0.176                         # the distance of the grains: loose and closer
            rows = int(top / a)
            for i in range(rows):
                z = (i + 0.5) * top / rows
                wide = half(z) - 0.09
                n = int(2 * wide / a) + 1
                for j in range(n):
                    px, py = x - wide + 2 * wide * j / (n - 1), y + z
                    t = rng.uniform(0, math.pi / 2)
                    c.path([(px + 0.088 * math.cos(t + q * math.pi / 2), py + 0.088 * math.sin(t + q * math.pi / 2)) for q in range(4)], closed=True, fill=SALT, color=GREY, width=0.4)
        c.path([(x - half(h), y + h), (x - half(0), y), (x + half(0), y), (x + half(h), y + h)], color="ink", width=1.4)
        c.segment((x - half(top) - 0.12, y + top), (x + half(top) + 0.12, y + top), color=AXIS, width=1.4, dash="dashed")
        if k == 0:
            words(c, x + half(top) + 0.2, y + top + 0.28, "mark", pos="right", gap=0, colour=AXIS, size="small")
        if k == 3:
            for q in (0.1, 0.24):
                c.path([(x - 1.25, y - q), (x + 1.25, y - q)], color=PLANE, width=2.6)
            words(c, x + 1.3, y - 0.55, "cloth", pos="left", gap=0, colour=PLANE, size="small")
        c.label((x, 0.9), m, pos="center")
        words(c, x, 0.4, name, colour="mutedtext")


@figure("m2-03-summary-stacking", size=(FULL, 1.9), kind="drawing",
        alt="Five small pictures joined by arrows: a packed layer from above, a stack from the side with the letters A B C A, a cube with balls in its faces, a bar filled to 0.74, and a row of dark and light boxes with the "
            "words real metals: about one percent.")
def summary(c):
    page(c, FULL, 1.9)
    y = 2.95
    for i in range(3):
        for j in range(3):
            globe(c, (0.55 + 0.62 * i + 0.31 * (j % 2), y - 0.54 + 0.537 * j), 0.31, BALL["A"], spot=False)
    ys = side(c, "ABCA", (3.55, y - 0.95), 0.72, columns=2, line=False)
    for t, q in zip("ABCA", ys, strict=True):
        words(c, 3.1, q, t, colour=INK[t], size="small")
    s = Space(Cell(1.0), 1.45, (6.75, y), -24, 16)
    s.frame()
    for p in np.ndindex(3, 3, 3):
        if sum(p) % 2 == 0:
            s.ball(np.array(p) / 2, BALL["A"], 0.13)
    s.draw(c)
    box(c, 9.05, y - 0.95, 0.55, 1.9, "#FFFFFF")
    box(c, 9.05, y - 0.95, 0.55, 1.9 * BEST, FIRST)
    for i, m in enumerate("cchccccc"):
        box(c, 11.35, y - 0.95 + 0.24 * i, 0.9, 0.24, H[m])
    for a, b in ((2.42, 2.85), (4.95, 5.5), (8.05, 8.6), (10.1, 10.65)):
        c.path([(a, y), (b, y)], color=GREY, width=1.4, arrow="->")
    for x, lines in ((1.3, ["a packed", "layer"]), (4.0, ["a row", "of letters"]), (6.75, ["the cube", "inside"]), (9.33, ["share", "0.7405"]), (11.8, ["a real metal:", "faults, c/a"])):
        words(c, x, 0.75, lines)
