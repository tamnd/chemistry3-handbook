"""Shared by the figures of O1, Chapter 6 "Left and Right": a drawing with its middle at a point, the dial that shows the swing
of plane light, the crowd of a solution, a glove, and small signs for a centre and for a mirror plane.

    d = mid(c, molecules.structure("structures/2-bromobutane-r.yaml"), 4.0, 2.5, 0.8)
    dial(c, 8.0, 2.5, 33)                     # the swing is turned by 33 degrees with the clock

Angles of light are positive with the clock, as an eye sees them that looks toward the lamp. The canvas is in centimetres.
"""

import dataclasses
import itertools
import math

import numpy as np
from _o1 import CENTRE, IN, OUT, RIGHT, STRUT, WRONG, cross, hook, page, tint
from _o1_ideas import GREY, box, link

from chb import molecule as mole
from chb.figlib import molecules, physics
from chb.figlib.tikz import Canvas

LIGHT, FILM = OUT, "#475569"             # the swing of the light, and a polarising film
ONE, OTHER = "#0F6868", "#B45309"        # one hand and the other hand; a word or a sign repeats each colour
SUGAR = 66.5                             # the specific rotation of sucrose in water, 20 degrees, yellow light
STEEL, WATER = "#C4C9D0", "#DCEAF7"


def polar(a, r=1.0):
    return np.array([r * math.cos(math.radians(a)), r * math.sin(math.radians(a))])


def words(c, x, y, text, colour="ink", pos="center", **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, gap=0, **kw)


def grey(c, x, y, text, **kw):
    words(c, x, y, text, "mutedtext", **kw)


def mid(c, mol, x, y, bond=0.75, **kw):
    """The skeletal formula with the middle of its box at (x, y)."""
    b = molecules.skeletal(Canvas(), mol, (0, 0), bond=bond, **kw).box
    return molecules.skeletal(c, mol, (x - (b[0] + b[2]) / 2, y - (b[1] + b[3]) / 2), bond=bond, **kw)


def turned(mol, angle=0.0, flip=False):
    """The record drawn turned by an angle on the page, or first turned over (left becomes right). The wedges follow from the hand of
    the record, so the molecule stays the same."""
    xy = [np.array([-p[0] if flip else p[0], p[1]], float) for p in mol.xy]
    a, b = polar(angle), polar(angle + 90)
    return dataclasses.replace(mol, xy=[tuple(p[0] * a + p[1] * b) for p in xy])


def named(letters, name=""):
    """(R), (2R,3S) and so on, with the letters in italics, and the name behind them."""
    return "(" + "".join(rf"\emph{{{x}}}" if x in "RS" else x for x in letters) + ")" + ("-" + name if name else "")


def star(c, p, r=0.13, colour=CENTRE):
    """The mark of a centre: a ring round a corner."""
    c.circle(p, r, n=40, color=colour, width=1.5)


def plane(c, x0, y0, x1, y1):
    """A mirror plane that stands upright on the page."""
    c.segment((x0, y0), (x1, y1), color=WRONG, width=1.2, dash="dashed")


def dial(c, x, y, angle=None, r=0.55, ghost=None, colour=LIGHT):
    """What an eye behind the film sees: the direction in which the light swings, angle degrees with the clock. None is light
    that swings in all directions. ghost is another angle, drawn pale."""
    c.circle((x, y), r, n=60, color="muted", fill="white", width=0.8)
    if angle is None:
        for k in range(6):
            a = polar(30 * k, 0.84 * r)
            c.segment((x - a[0], y - a[1]), (x + a[0], y + a[1]), color=colour, width=1.0)
        return
    if ghost is not None:
        a = polar(90 - ghost, 0.86 * r)
        c.segment((x - a[0], y - a[1]), (x + a[0], y + a[1]), color="light", width=1.4)
    a = polar(90 - angle, 0.86 * r)
    c.segment((x - a[0], y - a[1]), (x + a[0], y + a[1]), color=colour, width=2.0)


def sweep(c, x, y, r, a0, a1, colour=LIGHT, width=1.2):
    """An arrow round (x, y) from the angle a0 to a1, both with the clock from the top."""
    t = np.linspace(a0, a1, 40)
    pts = [np.array([x, y]) + polar(90 - a, r) for a in t]
    c.path([tuple(p) for p in pts], color=colour, width=width, arrow="->")


def side_film(c, x, y, h=0.9):
    """A round film, seen from the side at a slant."""
    physics.ellipse(c, (x, y), 0.25, h, fill=tint(FILM, 0.78), color=FILM, width=1.0)


def tube(c, x0, x1, y, h=0.42, fill=WATER, beam=True):
    """A glass tube that lies, with its two windows."""
    c.path([(x0, y - h), (x1, y - h), (x1, y + h), (x0, y + h)], closed=True, fill=fill, color="ink", width=1.0)
    if beam:
        c.segment((x0, y), (x1, y), color=tint(LIGHT, 0.45), width=2.6)
    for x in (x0, x1):
        c.segment((x, y - h - 0.08), (x, y + h + 0.08), color="ink", width=1.8)


def lamp(c, x, y, r=0.36):
    c.circle((x, y), r, n=50, fill=tint("#F2C230", 0.35), color="ink", width=1.0)
    for k in range(8):
        a, b = polar(45 * k, r + 0.1), polar(45 * k, r + 0.28)
        c.segment((x + a[0], y + a[1]), (x + b[0], y + b[1]), color=LIGHT, width=1.0)


def eye(c, x, y, s=1.0, left=True):
    """An eye from the side of the face. It looks to the left, or to the right."""
    c.path([(x - 0.26 * s, y), (x, y + 0.16 * s), (x + 0.26 * s, y), (x, y - 0.16 * s)], closed=True, width=0.9, fill="white")
    c.circle((x + (-0.08 if left else 0.08) * s, y), 0.085 * s, n=24, fill="ink", color=None)


# ------------------------------------------------------------------------------------------------ things of daily life
def _put(o, m, s, pts):
    return [(o[0] + m * s * x, o[1] + s * y) for x, y in pts]


def glove(c, x, y, m=1, s=1.0, fill="#D9A15F", cuff="#8A5A34"):
    """The back of a glove with its thumb at the left for m=1 (a right hand, seen from the back) and at the right for m=-1.
    (x, y) is the middle of its lower side. It is about 0.9 s wide and 2.0 s high."""
    parts = [[(-0.42, 0.18), (0.42, 0.18), (0.4, 1.23), (-0.4, 1.23)]]
    for (u, v), a, length, r in (((-0.29, 1.18), 97, 0.55, 0.125), ((-0.09, 1.2), 91, 0.72, 0.125), ((0.12, 1.2), 87, 0.66, 0.125),
                                 ((0.31, 1.18), 80, 0.46, 0.11), ((-0.34, 0.63), 130, 0.62, 0.14)):
        top = np.array([u, v]) + polar(a, length)
        parts.append([tuple(top + polar(t, r)) for t in np.linspace(a - 90, a + 90, 20)] +
                     [tuple(np.array([u, v]) + polar(t, r)) for t in np.linspace(a + 90, a + 270, 20)])
    for p in parts:
        c.path(_put((x, y), m, s, p), closed=True, fill="ink", color="ink", width=1.8)
    for p in parts:
        c.path(_put((x, y), m, s, p), closed=True, fill=fill, color=None)
    if cuff:
        c.path(_put((x, y), m, s, [(-0.46, 0), (0.46, 0), (0.46, 0.26), (-0.46, 0.26)]), closed=True, fill=cuff, color="ink", width=0.8)


def spoon(c, x, y, s=1.0):
    """A spoon from above, with its middle line at x."""
    c.path(_put((x, y), 1, s, [(-0.05, 0.95), (0.05, 0.95), (0.09, 0), (-0.09, 0)]), closed=True, fill=STEEL, color="ink", width=0.8)
    physics.ellipse(c, (x, y + 1.42 * s), 0.31 * s, 0.52 * s, fill=STEEL, color="ink", width=0.8)
    physics.ellipse(c, (x, y + 1.44 * s), 0.22 * s, 0.41 * s, fill="#E3E7EC", color=None)


def cup(c, x, y, s=1.0, fill="#EEF2F6"):
    """A cup seen from the front, with its handle at the right."""
    t = np.linspace(-90, 90, 30)
    ear = _put((x, y), 1, s, [(0.42 + 0.34 * math.cos(math.radians(a)), 0.72 + 0.36 * math.sin(math.radians(a))) for a in t])
    c.path(ear, color="ink", width=5.2)
    c.path(ear, color=fill, width=3.4)
    c.path(_put((x, y), 1, s, [(-0.46, 1.35), (0.46, 1.35), (0.4, 0), (-0.4, 0)]), closed=True, fill=fill, color="ink", width=0.9)
    physics.ellipse(c, (x, y + 1.35 * s), 0.46 * s, 0.1 * s, fill="white", color="ink", width=0.9)


def screw(c, x, y, m=1, s=1.0):
    """A screw with a thread that rises to the right on its front for m=1, as almost every screw has."""
    p = lambda pts: _put((x, y), m, s, pts)  # noqa: E731
    c.path(p([(-0.15, 0.3), (0.15, 0.3), (0.15, 1.75), (-0.15, 1.75)]), closed=True, fill=STEEL, color="ink", width=0.7)
    c.path(p([(-0.15, 0.3), (0.15, 0.3), (0.0, 0.0)]), closed=True, fill=STEEL, color="ink", width=0.7)
    for k in range(6):
        c.path(p([(-0.22, 0.34 + 0.22 * k), (0.22, 0.45 + 0.22 * k)]), color="ink", width=1.6)
    c.path(p([(-0.42, 2.0), (0.42, 2.0), (0.15, 1.72), (-0.15, 1.72)]), closed=True, fill=STEEL, color="ink", width=0.8)


def broad(c, p, q, w=0.26, colour=GREY, fill=0.55):
    """A broad arrow from p to q. It shows a way or a change of a whole thing, and never a movement of electrons."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    n, neck = np.array([-u[1], u[0]]), q - 1.5 * w * u
    pts = [p + n * w / 2, neck + n * w / 2, neck + n * w, q, neck - n * w, neck - n * w / 2, p - n * w / 2]
    c.path([tuple(k) for k in pts], closed=True, fill=tint(colour, fill), color=colour, width=0.8)


def solid_faces(m=1, size=(1.0, 0.72, 1.35), cut=2.25, turn=32.0, tilt=24.0):
    """The faces that an eye sees of a simple crystal: a box with three unequal edges, where four corners that do not share an edge
    are cut off. m = -1 is its mirror image, seen in the mirror. Each face is (points on the page, is it a cut corner, light 0 to 1)."""
    walls = [(np.eye(3)[k] * s / size[k], 1.0, False) for k in range(3) for s in (1, -1)]
    signs = [(a, b, d) for a in (1, -1) for b in (1, -1) for d in (1, -1) if a * b * d == 1]
    walls += [(np.array(s) / np.array(size), cut, True) for s in signs]
    normal, far = np.array([w[0] for w in walls]), np.array([w[1] for w in walls])
    corners = []
    for i, j, k in itertools.combinations(range(len(walls)), 3):
        if abs(np.linalg.det(normal[[i, j, k]])) > 1e-9:
            p = np.linalg.solve(normal[[i, j, k]], far[[i, j, k]])
            if (normal @ p <= far + 1e-9).all():
                corners.append(p)
    a, b = math.radians(turn), math.radians(tilt)
    see = np.array([[1, 0, 0], [0, math.sin(b), math.cos(b)], [0, -math.cos(b), math.sin(b)]]) @ np.array(
        [[math.cos(a), math.sin(a), 0], [-math.sin(a), math.cos(a), 0], [0, 0, 1]])
    out = []
    for n, d, small in walls:
        eye_side = see @ (n / np.linalg.norm(n))
        if eye_side[2] <= 1e-6:
            continue
        on = np.unique(np.round([see @ p for p in corners if abs(n @ p - d) < 1e-7], 6), axis=0)[:, :2]
        centre = on.mean(axis=0)
        on = on[np.argsort(np.arctan2(on[:, 1] - centre[1], on[:, 0] - centre[0]))]
        out.append(([(m * x, y) for x, y in on], small, float(eye_side @ np.array([-0.35, 0.6, 0.72]))))
    return out


def crystal(c, x, y, m=1, s=1.0, angle=0.0, width=1.0):
    """The simple crystal of solid_faces with its middle at (x, y), drawn turned by an angle on the page."""
    colour = ONE if m == 1 else OTHER
    a, b = polar(angle), polar(angle + 90)
    for pts, small, light in solid_faces(m):
        place = [tuple(np.array([x, y]) + s * (p[0] * a + p[1] * b)) for p in pts]
        c.path(place, closed=True, fill=tint(colour, 0.15) if small else tint(GREY, 0.72 + 0.24 * max(0.0, light)), color="ink", width=width)


def beaker(c, x, y, w=1.9, h=1.7, level=1.1, fill=WATER):
    """A beaker from the side. (x, y) is the middle of its floor."""
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level), (x - w / 2, y + level)], closed=True, fill=fill, color=None)
    c.path([(x - w / 2 - 0.08, y + h), (x - w / 2, y + h - 0.1), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h - 0.1), (x + w / 2 + 0.08, y + h)],
           color="ink", width=1.0)


def hand_of(xyz4):
    """+1 or -1 for the hand of four directions in their order."""
    a, b, d, e = (np.asarray(p, float) for p in xyz4)
    return float(np.sign(np.dot(np.cross(b - a, d - a), e - a)))


def rows(mol):
    """All atoms of a record with its hydrogens, and their places."""
    full, xyz = mole.solid(mol)
    return full, np.array(xyz, float)


def laid(first, other, order=None):
    """The places of `other` (atoms by three) after the best turn onto `first`, and how far apart like atoms are then: the root mean
    square of the distances. order names for each atom of `first` its partner in `other`."""
    a, b = np.asarray(first, float), np.asarray(other, float)
    b = b if order is None else b[list(order)]
    ca, cb = a.mean(axis=0), b.mean(axis=0)
    u, _, vt = np.linalg.svd((b - cb).T @ (a - ca))
    turn = u @ np.diag([1, 1, np.sign(np.linalg.det(u @ vt))]) @ vt
    moved = (b - cb) @ turn + ca
    return moved, float(np.sqrt(((moved - a) ** 2).sum(axis=1).mean()))


__all__ = ["CENTRE", "FILM", "GREY", "IN", "LIGHT", "ONE", "OTHER", "OUT", "RIGHT", "STEEL", "SUGAR", "WATER", "WRONG", "beaker", "box",
           "broad", "cross", "crystal", "cup", "dial", "eye", "glove", "grey", "hand_of", "hook", "laid", "lamp", "link", "mid", "named", "page", "plane", "polar", "rows", "screw",
           "side_film", "solid_faces", "spoon", "star", "sweep", "tint", "tube", "turned", "words"]
