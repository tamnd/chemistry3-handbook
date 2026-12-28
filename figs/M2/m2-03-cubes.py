"""M2, Chapter 3: cubes of balls. The cut cells show the sections of the balls in the three faces towards the reader, and through the gaps the balls inside."""

import itertools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m2_03 import AXIS, BALL, FIRST, GREY, INK, SECOND, Cell, Space, globe, page, words
from chb.figlib import FULL, figure, tint

CORNERS = [np.array(p, float) for p in itertools.product((0, 1), repeat=3)]
FACES = [np.array(p) for p in ((0.5, 0.5, 0), (0.5, 0.5, 1), (0.5, 0, 0.5), (0.5, 1, 0.5), (0, 0.5, 0.5), (1, 0.5, 0.5))]
QUARTERS = [np.array(p) for p in ((0.25, 0.25, 0.25), (0.75, 0.75, 0.25), (0.75, 0.25, 0.75), (0.25, 0.75, 0.75))]
SIMPLE, BODY, CLOSE, DIAMOND = (CORNERS, 0.5), ([*CORNERS, np.full(3, 0.5)], math.sqrt(3) / 4), (CORNERS + FACES, math.sqrt(2) / 4), (CORNERS + FACES + QUARTERS, math.sqrt(3) / 8)
DARK = "#46505E"


def share(pattern):
    """The filled share of a cubic cell from its balls: an eighth of a corner, a half in a face, a whole one inside."""
    places, r = pattern
    n = sum(0.5 ** sum(k in (0, 1) for k in p) for p in places)
    return n, n * 4 / 3 * math.pi * r ** 3


assert [round(share(p)[0], 6) for p in (SIMPLE, BODY, CLOSE, DIAMOND)] == [1, 2, 4, 8]
assert [f"{share(p)[1]:.3f}" for p in (SIMPLE, BODY, CLOSE, DIAMOND)] == ["0.524", "0.680", "0.740", "0.340"]


def section(u, v, r):
    """The part of a disc that lies in the unit square, as points."""
    pts = [(u + r * math.cos(t), v + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)]
    inside = [(min(max(x, 0), 1), min(max(y, 0), 1)) for x, y in pts]
    corner = [(k, m) for k in (0, 1) for m in (0, 1) if abs(k - u) < 1e-9 and abs(m - v) < 1e-9]
    if corner:                                                   # a quarter disc with its corner
        k, m = corner[0]
        good = [(x, y) for x, y in pts if -1e-9 <= x <= 1 + 1e-9 and -1e-9 <= y <= 1 + 1e-9]
        good.sort(key=lambda p: math.atan2(abs(p[1] - m), abs(p[0] - k)))
        return [corner[0], *good]
    return inside


def cut(c, at, edge, pattern, turn=-28.0, tilt=16.0, colour=None, inner=None):
    """A cell with balls that touch, cut at its faces."""
    colour, inner = colour or BALL["A"], inner or BALL["B"]
    places, r = pattern
    s = Space(Cell(100.0), edge / 100, at, turn, tilt)
    faces = [(2, 1), (1, 0), (0, 1 if s.eye[0] > 0 else 0)]     # top, front, side
    def spot(axis, value, u, v):
        return s.xy(np.insert(np.array([u, v], float), axis, value))
    for axis, value in faces:
        c.path([spot(axis, value, *p) for p in ((0, 0), (1, 0), (1, 1), (0, 1))], closed=True, fill=DARK, color=None)
    inside = [p for p in places if not any(k in (0, 1) for k in p)]
    for p in sorted(inside, key=lambda p: float(s.go(p) @ s.eye)):
        globe(c, s.xy(p), r * edge, inner, spot=False)
    for axis, value in faces:
        for p in places:
            if p[axis] == value:
                u, v = np.delete(p, axis)
                c.path([spot(axis, value, *q) for q in section(u, v, r)], closed=True, fill=colour, color="ink", width=0.6)
        c.path([spot(axis, value, *p) for p in ((0, 0), (1, 0), (1, 1), (0, 1))], closed=True, color="ink", width=1.0)
    return s


def bar(c, x, y, w, h, value, colour=FIRST):
    """An upright bar with the filled share."""
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, fill="#FFFFFF", color="ink", width=0.8)
    c.path([(x, y), (x + w, y), (x + w, y + h * value), (x, y + h * value)], closed=True, fill=colour, color="ink", width=0.8)


@figure("m2-03-a-cube-of-balls", size=(FULL, 2.2), kind="crystal",
        alt="Left a cube cut out of touching balls: on each face four quarter discs meet at the middles of the edges, with a dark gap between them. In the middle a cube with eight small balls at its corners. "
            "Right an upright bar that is filled a little more than half, 0.524.")
def cube(c):
    page(c, FULL, 2.2)
    cut(c, (2.6, 3.0), 3.0, SIMPLE)
    s = Space(Cell(100.0), 0.03, (7.6, 3.0), -28, 16)
    s.frame()
    for p in CORNERS:
        s.ball(p, BALL["A"], 0.24)
    s.draw(c)
    bar(c, 11.0, 1.05, 0.9, 3.9, share(SIMPLE)[1])
    words(c, 12.05, 1.05 + 3.9 * 0.26, "0.524", pos="right", gap=0)
    words(c, 12.05, 1.05 + 3.9 * 0.76, "gaps", pos="right", gap=0, colour="mutedtext")
    for x, t in ((2.6, "balls that touch, cut"), (7.6, "the same cell, small balls"), (11.45, "filled share")):
        words(c, x, 0.42, t, colour="mutedtext")


def rose(up):
    """The twelve neighbours at the distance 1: six in the plane, three above, three below. up is True if both triangles lie over each other."""
    six = [np.array([math.cos(math.radians(60 * k)), math.sin(math.radians(60 * k)), 0]) for k in range(6)]
    def three(start, z):
        return [np.array([math.cos(math.radians(start + 120 * k)) / math.sqrt(3), math.sin(math.radians(start + 120 * k)) / math.sqrt(3), z * math.sqrt(2 / 3)]) for k in range(3)]
    return six, three(30, 1), three(30 if up else 90, -1)


@figure("m2-03-twelve-neighbours-twice", size=(FULL, 3.35), kind="crystal",
        alt="Two groups of thirteen small balls from the side: a dark ball in the middle, six around it in its layer, three above and three below, all joined to the middle by lines. Below each group the view from "
            "above: left the upper and the lower triangle lie over each other, right they form a star with six points.")
def twelve(c):
    page(c, FULL, 3.35)
    for x, both, name in ((3.3, True, "A B A: hexagonal"), (10.1, False, "A B C: cubic")):
        six, high, low = rose(both)
        every = [*six, *high, *low]
        assert all(abs(np.linalg.norm(p) - 1) < 1e-9 for p in every)
        assert min(np.linalg.norm(p - q) for p, q in itertools.combinations(every, 2)) > 1 - 1e-9
        s = Space(Cell(1.0), 1.75, (x, 6.0), 12, 14, centre=(0, 0, 0))
        for p in every:
            s.line((0, 0, 0), p, GREY, 1.0, space=True)
        for tri, t in ((high, "B"), (low, "B" if both else "C")):
            s.face(tri, tint(INK[t], 0.8), INK[t], 0.8, space=True, opacity=0.6)
            for p in tri:
                s.ball(p, BALL[t], 0.27, space=True)
        for p in six:
            s.ball(p, BALL["A"], 0.27, space=True)
        s.ball((0, 0, 0), "#1F3A5F", 0.27, space=True)
        s.draw(c)
        at = np.array([x, 2.1])
        for p in six:
            globe(c, at + 1.15 * p[:2], 0.17, tint(INK["A"], 0.8), spot=False, edge=GREY)
        for tri, t, k in ((low, "B" if both else "C", 1.0), (high, "B", 1.0)):
            grow = 1.3 if tri is low and both else 1.0           # the lower triangle is drawn a little larger, or it could not be seen
            c.path([tuple(at + 1.15 * grow * k * p[:2]) for p in tri], closed=True, color=INK[t], width=1.4, dash="dashed" if tri is low else "solid")
            if not (tri is low and both):
                for p in tri:
                    globe(c, at + 1.15 * p[:2], 0.17, BALL[t], spot=False)
        globe(c, at, 0.17, "#1F3A5F", spot=False)
        words(c, x, 0.35, name)
        words(c, x + 1.45, 2.95, "from above", pos="right", gap=0, colour="mutedtext", size="small")
    words(c, 6.7, 1.45, ["solid: the upper triangle", "dashed: the lower one"], colour="mutedtext", size="small")


@figure("m2-03-cube-in-the-stack", size=(FULL, 3.1), kind="crystal",
        alt="A cube that stands on one corner, with small balls at its corners and in the middles of its faces. The balls lie at four heights, marked at the left with A, B, C and A: one ball, six, six and one. "
            "The six of each middle height form a triangle that is drawn in the colour of its layer.")
def corner(c):
    page(c, FULL, 3.1)
    z = np.ones(3) / math.sqrt(3)
    x = np.array([1, -1, 0]) / math.sqrt(2)
    cell = Cell(1.0)
    cell.M = np.stack([x, np.cross(z, x), z])                    # the long diagonal points up
    k = 3.55
    s = Space(cell, k, (6.0, 3.95), 17, 9)
    s.frame()
    groups = {}
    for p in CORNERS + FACES:
        groups.setdefault(round(sum(p)), []).append(p)
    assert [len(groups[i]) for i in range(4)] == [1, 6, 6, 1]
    for i, t in enumerate("ABCA"):
        y = s.at[1] + k * ((i / 3 - 0.5) * math.sqrt(3)) * math.cos(math.radians(9))
        c.segment((1.7, y), (10.2, y), color=INK[t], width=0.6, dash="dotted", layer=0)
        words(c, 1.35, y, t, colour=INK[t])
        words(c, 10.45, y, "1 atom" if i in (0, 3) else "6 atoms", pos="right", gap=0, colour="mutedtext")
        if i in (1, 2):
            far = sorted(groups[i], key=lambda p: -np.linalg.norm(p - np.full(3, i / 3)))[:3]
            s.face(far, tint(INK[t], 0.75), INK[t], 0.9, opacity=0.65)
        for p in groups[i]:
            s.ball(p, BALL[t], 0.24)
    s.draw(c)


@figure("m2-03-why-seventy-four", size=(FULL, 2.35), kind="structure",
        alt="Left a square face of the cell with four quarter discs at the corners and a whole disc in the middle. The discs touch along the diagonal, which is marked r, 2r and r. Right the sum in four lines, "
            "with the end 0.740.")
def why(c):
    page(c, FULL, 2.35)
    a, x, y = 4.1, 0.9, 1.15
    r = a * math.sqrt(2) / 4
    c.path([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], closed=True, fill="#EEF1F4", color=None)
    for u, v in ((0, 0), (1, 0), (1, 1), (0, 1), (0.5, 0.5)):
        c.path([(x + a * p, y + a * q) for p, q in section(u, v, math.sqrt(2) / 4)], closed=True, fill=BALL["A"], color="ink", width=0.8)
    c.path([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], closed=True, color="ink", width=1.0)
    c.segment((x, y), (x + a, y + a), color=AXIS, width=1.6)
    e = math.sqrt(0.5)
    for q in (r, 3 * r):
        c.segment((x + e * q - 0.1, y + e * q + 0.1), (x + e * q + 0.1, y + e * q - 0.1), color=AXIS, width=1.6)
    for q, t in ((0.5 * r, "r"), (2 * r, "2r"), (3.5 * r, "r")):
        c.label((x + e * q - 0.25, y + e * q + 0.25), t, pos="center", color=AXIS)
    c.label((x + a / 2, y - 0.4), "a", pos="center")
    for k, (t, m) in enumerate((("the diagonal of the face", r"\sqrt2\,a = 4r"), ("the edge", r"a = 2\sqrt2\,r"), ("four balls in the cell", r"4\cdot\tfrac43\pi r^3"), ("the share", r"\frac{16\pi r^3/3}{16\sqrt2\,r^3} = \frac{\pi}{3\sqrt2} = 0.740"))):
        yy = 4.95 - 1.15 * k
        words(c, 5.9, yy, t, pos="right", gap=0, colour="mutedtext")
        c.label((9.45, yy), m, pos="right", gap=0)


@figure("m2-03-body-centred-touch", size=(FULL, 2.55), kind="crystal",
        alt="Left the body-centred cell, cut at its faces: quarter discs at the corners that do not meet, and through the gaps the ball in the middle. Right the cut through two opposite edges, a rectangle with "
            "four quarter discs and one whole disc that touch along the long diagonal. Between the two quarter discs on an edge there is a short gap.")
def body(c):
    page(c, FULL, 2.55)
    cut(c, (2.7, 3.55), 3.1, BODY)
    a, x, y = 3.6, 6.7, 1.6
    w, r = a * math.sqrt(2), a * math.sqrt(3) / 4
    box = [(x, y), (x + w, y), (x + w, y + a), (x, y + a)]
    c.path(box, closed=True, fill="#EEF1F4", color=None)
    for px, py, a0 in ((x, y, 0), (x + w, y, 90), (x + w, y + a, 180), (x, y + a, 270)):
        c.path([(px, py)] + [(px + r * math.cos(math.radians(a0 + t)), py + r * math.sin(math.radians(a0 + t))) for t in range(0, 91, 3)], closed=True, fill=BALL["A"], color="ink", width=0.8)
    globe(c, (x + w / 2, y + a / 2), r, BALL["B"], width=0.8, spot=False)
    c.path(box, closed=True, color="ink", width=1.0)
    c.segment((x, y), (x + w, y + a), color=AXIS, width=1.6)
    c.label((x + w / 2 - 0.55, y + a / 2 + 0.42), r"\sqrt3\,a = 4r", pos="center", color=AXIS)
    gap = a - 2 * r
    assert round(100 * gap / a) == 13
    for q in (y + r, y + r + gap):
        c.segment((x + w + 0.08, q), (x + w + 0.45, q), color=SECOND, width=1.0)
    c.path([(x + w + 0.28, y + r), (x + w + 0.28, y + r + gap)], color=SECOND, width=1.4)
    words(c, x + w + 0.55, y + a / 2, "gap", pos="right", gap=0, colour=SECOND, size="small")
    c.label((x - 0.3, y + a / 2), "a", pos="center")
    c.label((x + w / 2, y - 0.38), r"\sqrt2\,a", pos="center")
    words(c, 2.7, 0.45, "the cell, cut at its faces", colour="mutedtext")
    words(c, x + w / 2, 0.45, "the cut through two opposite edges", colour="mutedtext")


@figure("m2-03-four-fractions", size=(FULL, 2.3), kind="crystal",
        alt="Four cubes cut out of touching balls, with a bar below each one: diamond 0.340 with wide gaps, simple cubic 0.524, body-centred cubic 0.680, cubic close-packed 0.740.")
def four(c):
    page(c, FULL, 2.3)
    for k, (p, name) in enumerate(((DIAMOND, "diamond"), (SIMPLE, "simple cubic"), (BODY, "body-centred"), (CLOSE, "close-packed"))):
        x = 1.75 + 3.33 * k
        cut(c, (x, 4.05), 1.95, p)
        v = share(p)[1]
        w, h, y = 2.5, 0.38, 1.45
        c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h)], closed=True, fill="#FFFFFF", color="ink", width=0.8)
        c.path([(x - w / 2, y), (x - w / 2 + w * v, y), (x - w / 2 + w * v, y + h), (x - w / 2, y + h)], closed=True, fill=FIRST, color="ink", width=0.8)
        words(c, x, 1.08, f"{v:.3f}")
        words(c, x, 0.5, name, colour="mutedtext")
