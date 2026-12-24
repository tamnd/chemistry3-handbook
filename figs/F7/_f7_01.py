"""Shared by the figures of F7, Chapter 1: flat things that one can turn and turn over, a cube and a brick in space, and two mirrors from the top."""

import math

import numpy as np
from _f7 import INVERSION, MIRROR, RIGHT, SAME, TURN, WRONG, _spot, tint

from chb.figlib import elements

PAPER, SHADE, DARK = "#E8EEF7", "#C9D6EA", "#334155"           # the front of a thing, its darker side, and its outline


def flat(pts, at, r=1.0, turn=0.0, flip=False):
    """Points of a flat thing on the page: first the mirror on its upright axis, then the turn, then the size and the place."""
    a, out = math.radians(turn), []
    for x, y in pts:
        x = -x if flip else x
        out.append((at[0] + r * (x * math.cos(a) - y * math.sin(a)), at[1] + r * (x * math.sin(a) + y * math.cos(a))))
    return out


def polar(r, deg, at=(0.0, 0.0)):
    return at[0] + r * math.cos(math.radians(deg)), at[1] + r * math.sin(math.radians(deg))


def windmill(c, at, r, n=3, turn=0.0, flip=False, dot=None, fill=PAPER, color=DARK, dash="solid", width=1.0, squash=1.0):
    """A windmill with n bent blades, the first one upwards. dot = k puts a small mark on blade k."""
    for k in range(n):
        blade = [(0, 0), polar(0.5, 90 - 6), polar(1.0, 90), polar(0.62, 90 + min(48, 200 / n)), (0, 0)]
        pts = flat(flat(blade, (0, 0), 1, 360 * k / n), at, r, turn, flip)
        c.path([(x, at[1] + squash * (y - at[1])) for x, y in pts], closed=True, color=color, fill=fill, dash=dash, width=width)
        if dot == k:
            c.circle(flat(flat([polar(0.64, 104)], (0, 0), 1, 360 * k / n), at, r, turn, flip)[0], 0.075, fill=WRONG, color=None)
    c.circle(at, 0.06 * r + 0.02, fill=color, color=None)


def star(c, at, r, n, turn=0.0, half=0.13, fill=PAPER, color=DARK, width=1.0):
    """A star with n equal straight arms, the first one upwards."""
    for k in range(n):
        a = [(-half, 0), (-half, 1 - half), (0, 1), (half, 1 - half), (half, 0)]
        c.path(flat(a, at, r, turn + 360 * k / n), closed=True, color=color, fill=fill, width=width)
    c.circle(at, 1.25 * half * r, fill=fill, color=color, width=width)


def petals(c, at, r, sizes, turn=0.0, fill=PAPER, color=DARK):
    """A flower: one round petal for each number of sizes, which is its length."""
    n = len(sizes)
    for k, s in enumerate(sizes):
        t = np.linspace(0, 2 * math.pi, 40)
        leaf = [(0.22 * (0.6 + 0.4 * s) * math.sin(u) * 1.2, s * (0.55 - 0.45 * math.cos(u))) for u in t]
        c.path(flat(leaf, at, r, turn + 360 * k / n), closed=True, color=color, fill=fill, width=0.9)
    c.circle(at, 0.15 * r, fill="#F6D776", color=color, width=0.9)


LETTERS = {                                                                    # strokes in a box one high
    "A": [[(-0.36, -0.5), (0, 0.5), (0.36, -0.5)], [(-0.23, -0.14), (0.23, -0.14)]],
    "N": [[(-0.32, -0.5), (-0.32, 0.5), (0.32, -0.5), (0.32, 0.5)]],
    "H": [[(-0.32, -0.5), (-0.32, 0.5)], [(0.32, -0.5), (0.32, 0.5)], [(-0.32, 0), (0.32, 0)]],
    "F": [[(-0.24, -0.5), (-0.24, 0.5), (0.32, 0.5)], [(-0.24, 0.04), (0.2, 0.04)]],
    "O": [[(0.36 * math.cos(t), 0.5 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 49)]],
}


def letter(c, name, at, h, turn=0.0, flip=False, color=DARK, width=4.0, dash="solid"):
    for stroke in LETTERS[name]:
        c.path(flat(stroke, at, h, turn, flip), color=color, width=width, dash=dash)


def flag(c, foot, turn=0.0, left=False, h=1.5, color=DARK, fill=SHADE):
    """A flag on a pole that stands at foot. The cloth flies to the right of the pole, or with left=True to the left."""
    c.path(flat([(0, h), (0.55 * h, 0.78 * h), (0, 0.56 * h)], foot, 1, turn, left), closed=True, color=color, fill=fill, width=1.0)
    c.path(flat([(0, 0), (0, h)], foot, 1, turn), color=color, width=2.0)
    c.circle(foot, 0.06, fill=color, color=None)


def wheel(c, at, r, half=0.12):
    """The empty rim and hub of a wheel."""
    c.circle(at, r, color=DARK, fill=PAPER, width=3.0)
    c.circle(at, half * r, color=DARK, fill=SHADE, width=1.0)


def hook(c, at, s=0.2):
    x, y = at
    c.path([(x - s, y), (x - 0.25 * s, y - 0.7 * s), (x + s, y + 0.8 * s)], color=RIGHT, width=1.8)


def cross(c, at, s=0.17):
    x, y = at
    for k in (1, -1):
        c.segment((x - s, y - k * s), (x + s, y + k * s), color=WRONG, width=1.8)


BOX = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
SIDES = [(axis, s) for axis in range(3) for s in (-1, 1)]


def box(c, half, v, faces=True, dots=(), hidden=True, spin=0.0, more=(), tick=0.13):
    """A box with the half edges `half` in the view v = (turn, tilt, scale, at). faces=False draws it as a frame that one can see through.
    dots are corners with a mark. spin turns the box about the upright axis first."""
    a = math.radians(spin)

    def place(p):
        x, y, z = p[0] * half[0], p[1] * half[1], p[2] * half[2]
        return x * math.cos(a) + z * math.sin(a), y, z * math.cos(a) - x * math.sin(a)

    front = {}
    for axis, s in SIDES:
        n = [0, 0, 0]
        n[axis] = s
        front[axis, s] = _spot(place([4 * t for t in n]), *v)[1] > _spot((0, 0, 0), *v)[1] + 0.02
    parts = []
    for i in range(3):
        j, k = (i + 1) % 3, (i + 2) % 3
        for s in (-1, 1):
            for t in (-1, 1):
                p, q = [0, 0, 0], [0, 0, 0]
                p[i], q[i] = -1, 1
                p[j] = q[j] = s
                p[k] = q[k] = t
                seen = front[j, s] or front[k, t]
                (P, z), (Q, w) = _spot(place(p), *v), _spot(place(q), *v)
                if seen or hidden:
                    parts.append(((z + w) / 2 + (0.3 if seen else -0.3), lambda P=P, Q=Q, seen=seen: c.segment(
                        P, Q, color=DARK if seen else "muted", width=1.1 if seen else 0.6, dash="solid" if seen else "dashed")))
    if faces:
        for axis, s in SIDES:
            if not front[axis, s]:
                continue
            j, k = (axis + 1) % 3, (axis + 2) % 3
            pts = []
            for u, w in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                p = [0, 0, 0]
                p[axis], p[j], p[k] = s, u, w
                pts.append(_spot(place(p), *v)[0])
            parts.append((0.5, lambda pts=pts, axis=axis: c.path(pts, closed=True, color=None, fill=(SHADE, "#F4F7FB", PAPER)[axis])))
    for p in dots:
        P, z = _spot(place(p), *v)
        parts.append((z + 0.6, lambda P=P: c.circle(P, tick, fill=DARK, color=None)))
    for _, draw in sorted([*parts, *more], key=lambda part: part[0]):
        draw()


MARKED = [(1, 1, 1), (-1, -1, 1), (1, -1, -1), (-1, 1, -1)]                    # the corners with hydrogen, y upright


def methane(c, v, places, half=1.0, ghosts=()):
    """The parts of a molecule of methane in a cube: sticks, one carbon and four hydrogen atoms. ghosts are empty rings."""
    parts = []
    O, z0 = _spot((0, 0, 0), *v)
    parts.append((z0, lambda: elements.atom(c, O, "C", 0.27)))
    for p in places:
        P, z = _spot([half * t for t in p], *v)
        long = math.dist(O, P)
        end = [P[i] + 0.2 * (O[i] - P[i]) / long for i in (0, 1)]                # the stick stops at the edge of the ball
        parts.append((z / 2, lambda end=end: c.segment(O, end, width=1.6, color="ink")))
        parts.append((z + 5, lambda P=P: elements.atom(c, P, "H", 0.2)))
    for p in ghosts:
        P, z = _spot([half * t for t in p], *v)
        parts.append((z + 4, lambda P=P: c.circle(P, 0.2, color="muted", width=0.9, dash="dashed", fill="white")))
    return parts


def mirror_top(c, hinge, deg, length, inner=1, real=True, width=2.6):
    """A mirror seen from the top, as a thick line from the hinge at the angle deg, with short strokes on its back."""
    c.segment(hinge, polar(length, deg, hinge), color=MIRROR, width=width if real else 0.8, dash="solid" if real else "dashed")
    if real:
        for k in range(1, int(length / 0.3)):
            p = polar(0.3 * k, deg, hinge)
            c.segment(p, polar(0.16, deg + inner * 60, p), color=MIRROR, width=0.6)


__all__ = ["BOX", "DARK", "INVERSION", "MARKED", "PAPER", "SAME", "SHADE", "TURN", "WRONG", "box", "cross", "flag", "flat", "hook", "letter", "methane",
           "mirror_top", "petals", "polar", "star", "tint", "wheel", "windmill"]
