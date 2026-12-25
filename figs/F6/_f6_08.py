"""Shared by the figures of F6, Chapter 8: bottles on a shelf, formulas of the type of water, rings with marks, atoms as circles,
bodies in space (tetrahedron, pyramid, prism) and the simple crystal with a hand. All places are in centimetres.

    bottle(c, 3, 1, [ch("CH4"), "methane"])                 a bottle with a label, its floor at (3, 1)
    tower(c, 4, 2, "H", ch("C2H5"))                         two pieces before a bracket and an O
    ring(c, 5, 2, 0.7, {0: "R", 1: "R"})                    a ring of six with two marks, place 0 at the top, with the clock
    solid(c, 6, 2, 1.0, TETRA, "RRBB")                      a carbon atom with four coloured neighbours in space

The marks have a colour and a letter, so that a figure reads in grey too.
"""

import itertools
import math

from _f6 import GREY, INK, SLIP, SOURCE, STRUT, TODAY, WOOD, canvas, page, strip, tint, when
from _f6_03 import W, WATER, arrow, card, ch, mid, say, smooth

from chb.figlib import FULL, WIDE, figure

GLASS = "#475569"
MARKS = {"R": ("#C0392B", "red"), "B": ("#2F6FB7", "blue"), "Y": ("#D79A00", "yellow"), "G": ("#2F8F5B", "green")}
CARBON, OXYGEN = "#374151", "#C0392B"


def polar(a, r=1.0):
    """A point at the angle a in degrees, with the clock from the top."""
    return r * math.sin(math.radians(a)), r * math.cos(math.radians(a))


def plane(c, box, xr, yr, xticks, yticks, xname, yname):
    """Two axes round a box (x0, y0, x1, y1) with ticks and names. Gives the function that turns a pair of values into a place."""
    x0, y0, x1, y1 = box
    at = lambda u, v: (x0 + (x1 - x0) * (u - xr[0]) / (xr[1] - xr[0]), y0 + (y1 - y0) * (v - yr[0]) / (yr[1] - yr[0]))
    for v in yticks:
        c.segment((x0, at(0, v)[1]), (x1, at(0, v)[1]), color="#D8DDE3", width=0.5)
        c.text((x0 - 0.12, at(0, v)[1]), STRUT + f"${v}$", pos="left", gap=0, size="footnotesize")
    for u in xticks:
        c.segment((at(u, 0)[0], y0), (at(u, 0)[0], y0 - 0.1), color=INK, width=0.8)
        c.text((at(u, 0)[0], y0 - 0.32), STRUT + f"${u}$", size="footnotesize")
    c.segment((x0, y0), (x1, y0), color=INK, width=1.0)
    c.segment((x0, y0), (x0, y1), color=INK, width=1.0)
    c.text(((x0 + x1) / 2, y0 - 0.8), STRUT + xname, size="footnotesize")
    c.text((x0 - 0.5, y1 + 0.35), STRUT + yname, pos="right", gap=0, size="footnotesize")
    return at


# ------------------------------------------------------------------------------------------------ bottles
def bottle(c, x, y, words, w=1.7, h=2.6, colour=WATER, level=0.5, there=True, k=0.75, size="footnotesize"):
    """A bottle with its floor in the middle at (x, y). A bottle that is not there has a dashed line and its label."""
    a, b, shoulder, neck = x - w / 2, x + w / 2, y + 0.68 * h, 0.2 * w
    body = [(a, y), (b, y), (b, shoulder), (x + neck, y + 0.83 * h), (x + neck, y + 0.94 * h), (x - neck, y + 0.94 * h), (x - neck, y + 0.83 * h), (a, shoulder)]
    if there:
        c.polygon(body, color=None, fill="#F3F7FA")
        c.polygon([(a, y), (b, y), (b, y + level * h), (a, y + level * h)], color=None, fill=tint(colour, k))
        c.polygon([(x - 1.25 * neck, y + 0.94 * h), (x + 1.25 * neck, y + 0.94 * h), (x + 1.25 * neck, y + h), (x - 1.25 * neck, y + h)], color=GLASS, fill=tint(GLASS, 0.3), width=0.8)
    c.path(body, closed=True, color=GLASS if there else GREY, width=1.2, dash="solid" if there else "dashed")
    words = [words] if isinstance(words, str) else words
    if words:
        tall = 0.42 * len(words) + 0.1
        m = y + 0.34 * h
        c.rounded_rect(a + 0.08, m - tall / 2, b - 0.08, m + tall / 2, 0.04, color=GLASS if there else GREY, width=0.6, fill="white", dash="solid" if there else "dashed")
        mid(c, x, m, words, size=size)


def board(c, x0, x1, y, t=0.22):
    """The board of a shelf, with its upper side at y."""
    c.polygon([(x0, y - t), (x1, y - t), (x1, y), (x0, y)], color=WOOD, fill=tint(WOOD, 0.45), width=1.0)


# ------------------------------------------------------------------------------------------------ formulas on paper
def tower(c, x, y, a, b, colours=(INK, INK), oxygen="O", size="", d=0.3):
    """A substance of the type of water: the pieces a and b one above the other, a bracket, and O. (x, y) is the point of the bracket."""
    for words, v, colour in ((a, d, colours[0]), (b, -d, colours[1])):
        c.text((x - 0.28, y + v), STRUT + words, pos="left", gap=0, color=colour, size=size)
    r = d + 0.17
    c.path(smooth([(x - 0.22, y + r), (x - 0.1, y + r - 0.08), (x - 0.1, y + 0.12), (x, y), (x - 0.1, y - 0.12), (x - 0.1, y - r + 0.08), (x - 0.22, y - r)]), color=INK, width=1.0)
    c.text((x + 0.3, y), STRUT + oxygen, color=INK, size=size)


def dots(c, p, q, colour=INK, n=4):
    """The row of dots between two atoms, as in the paper of 1858."""
    for k in range(1, n + 1):
        t = k / (n + 1)
        c.circle((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])), 0.022, n=12, color=colour, fill=colour, width=0.3)


def atom(c, x, y, kind, width=1.1):
    """An atom in the manner of the book of 1861: a large circle for carbon, a double one for oxygen, a small one for hydrogen."""
    r = {"C": 0.55, "O": 0.42, "H": 0.2}[kind]
    c.circle((x, y), r, n=80, color=INK, width=width)
    if kind == "O":
        c.circle((x, y), r - 0.1, n=80, color=INK, width=width)


def strokes(c, x, y, n=2, across=True):
    """The strokes in the field where two circles overlap: one for each bond."""
    for k in range(n):
        v = (k - (n - 1) / 2) * 0.12
        c.segment((x - 0.1, y + v) if across else (x + v, y - 0.1), (x + 0.1, y + v) if across else (x + v, y + 0.1), color=INK, width=1.2)


# ------------------------------------------------------------------------------------------------ the ring and its marks
def mark(c, x, y, kind, r=0.15, letter=True, size="scriptsize"):
    """The disc of one group: a colour with its letter. A kind that is no letter of MARKS gives a white disc with these words."""
    colour = MARKS[kind][0] if kind in MARKS else INK
    c.circle((x, y), r, n=40, color=colour, fill=tint(colour, 0.7) if kind in MARKS else "white", width=1.1)
    if letter:
        c.text((x, y), STRUT + kind, color=INK, size=size)


def corners(x, y, r, n=6):
    return [(x + polar(360 * k / n, r)[0], y + polar(360 * k / n, r)[1]) for k in range(n)]


def ring(c, x, y, r, marks=(), double="", numbers=False, colour=INK, disc=0.15, out=0.0, letter=False, free=True):
    """A ring of six places with place 0 at the top and the others with the clock. marks is a set of places with a filled disc, or a
    dictionary that gives each place a letter. double = "fixed" draws three double bonds."""
    p = corners(x, y, r)
    c.path(p, closed=True, color=colour, width=1.4)
    if double == "fixed":
        for k in (0, 2, 4):
            a, b = p[k], p[k + 1]
            i = lambda q: (x + 0.8 * (q[0] - x), y + 0.8 * (q[1] - y))
            a, b = i(a), i(b)
            c.segment((a[0] + 0.1 * (b[0] - a[0]), a[1] + 0.1 * (b[1] - a[1])), (a[0] + 0.9 * (b[0] - a[0]), a[1] + 0.9 * (b[1] - a[1])), color=colour, width=1.2)
    for k, q in enumerate(p):
        if k in marks:
            what = marks[k] if isinstance(marks, dict) else "B"
            mark(c, *q, what, disc, letter=letter or isinstance(marks, dict))
        elif free:
            c.circle(q, 0.045, n=16, color=colour, fill="white", width=0.8)
        if numbers:
            u, v = polar(60 * k, r + disc + 0.17)
            say(c, x + u, y + v, str(k + 1), color=GREY, size="scriptsize")
    return p


def pattern(marks, n=6):
    """The name of a pattern on a ring: the smallest of all its turns and turns of the back."""
    return min(tuple(sorted((s * m + t) % n for m in marks)) for s in (1, -1) for t in range(n))


# ------------------------------------------------------------------------------------------------ bodies in space
_t = 1 / math.sqrt(3)
TETRA = [(0, 0, 1), *((2 * math.sqrt(2) / 3 * math.sin(a), -2 * math.sqrt(2) / 3 * math.cos(a), -1 / 3) for a in (0, 2 * math.pi / 3, 4 * math.pi / 3))]
SQUARE = [(1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0)]
PYRAMID = [(0.8, 0, -0.75), (0, 0.8, -0.75), (-0.8, 0, -0.75), (0, -0.8, -0.75)]
assert all(abs(math.dist(a, b) - math.sqrt(8 / 3)) < 1e-9 for a, b in itertools.combinations(TETRA, 2))


def look(p, turn=25.0, tilt=20.0):
    """A point in space as an eye sees it: to the right, up, and toward the eye. z of the body points up."""
    a, b = math.radians(turn), math.radians(tilt)
    x, y = p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a)
    return x, p[2] * math.cos(b) + y * math.sin(b), p[2] * math.sin(b) - y * math.cos(b)


def solid(c, x, y, s, places, kinds, turn=25.0, tilt=20.0, r=0.2, edges=(), letter=True, core="C", core_at=(0, 0, 0), sticks=True):
    """A carbon atom at (x, y) with neighbours at `places`, one letter of MARKS or one word for each. What is far away is drawn first.
    edges is a list of pairs of places that a thin line joins."""
    seen = [look(p, turn, tilt) for p in places]
    mid_ = look(core_at, turn, tilt)
    on = lambda q: (x + s * q[0], y + s * q[1])
    parts = []
    for i, j in edges:
        a, b = seen[i], seen[j]
        parts.append((min(a[2], b[2]) - 0.3, "edge", a, b))
    for q, kind in zip(seen, kinds, strict=True):
        if sticks:
            parts.append(((q[2] + mid_[2]) / 2 - 0.05, "stick", mid_, q))
        parts.append((q[2], "ball", q, kind))
    if core:
        parts.append((mid_[2], "core", mid_, core))
    for _, what, a, b in sorted(parts, key=lambda t: t[0]):
        if what == "edge":
            c.segment(on(a), on(b), color="#9AA5B1", width=0.9)
        elif what == "stick":
            far = math.dist(a[:2], b[:2]) * s                    # the stick ends at the rim of both discs, so that it crosses no letter
            if far > 1.7 * r:
                p, q = on(a), on(b)
                at = lambda t: (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
                c.segment(at(0.92 * r / far), at(1 - 0.92 * r / far), color=INK, width=3.4)
                c.segment(at(0.92 * r / far), at(1 - 0.92 * r / far), color="#D5DAE0", width=2.0)
        elif what == "ball":
            mark(c, *on(a), b, r * (1 + 0.12 * a[2]), letter=letter)
        else:
            c.circle(on(a), r, n=40, color=INK, fill=tint(CARBON, 0.55), width=1.1)
            say(c, *on(a), b, size="scriptsize")
    return [on(q) for q in seen]


ALL = list(itertools.combinations(range(4), 2))              # the six edges of a tetrahedron
FLOOR = [(0, 1), (1, 2), (2, 3), (3, 0)]                     # the four sides of a square


_s3 = math.sqrt(3) / 2
PRISM = [(0, 1, 0.75), (-_s3, -0.5, 0.75), (_s3, -0.5, 0.75), (0, 1, -0.75), (-_s3, -0.5, -0.75), (_s3, -0.5, -0.75)]
PRISM_EDGES = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]


def prism(c, x, y, s, marks=(), turn=25.0, tilt=22.0, lie=False, r=0.17, width=1.7):
    """The prism of six carbon atoms, upright or lying on a side face. marks is a dictionary from a corner to a letter."""
    body = [(p[2], p[0], p[1]) for p in PRISM] if lie else PRISM
    seen = [look(p, turn, tilt) for p in body]
    on = [(x + s * q[0], y + s * q[1]) for q in seen]
    back = min(range(6), key=lambda k: seen[k][2])                # the corner that is hidden behind the others
    for i, j in PRISM_EDGES:
        hidden = back in (i, j)
        c.segment(on[i], on[j], color=GREY if hidden else INK, width=0.9 if hidden else width, dash="dashed" if hidden else "solid")
    for k in sorted(range(6), key=lambda k: seen[k][2]):
        if k in marks:
            mark(c, *on[k], marks[k], r)
        else:
            c.circle(on[k], 0.06, n=16, color=INK, fill="white", width=0.9)
    return on


def crystal_faces(m=1, size=(1.0, 0.72, 1.35), cut=2.25, turn=32.0, tilt=24.0):
    """The faces that an eye sees of a simple crystal: a box where four corners that do not share an edge are cut off. For m = 1 the
    small face of the front is at the right, and m = -1 is the mirror image. Each face is (points on the page, is it a small face, light from 0 to 1). After figs/O1/_o1_06.py."""
    walls = [(tuple(s / size[k] if i == k else 0.0 for i in range(3)), 1.0, False) for k in range(3) for s in (1, -1)]
    walls += [(tuple(s / d for s, d in zip(signs, size, strict=True)), cut, True) for signs in itertools.product((1, -1), repeat=3) if math.prod(signs) == 1]
    dot3 = lambda a, b: sum(p * q for p, q in zip(a, b, strict=True))
    cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
    points = []
    for (n1, d1, _), (n2, d2, _), (n3, d3, _) in itertools.combinations(walls, 3):
        det = dot3(n1, cross(n2, n3))
        if abs(det) > 1e-9:
            u, v, w = cross(n2, n3), cross(n3, n1), cross(n1, n2)
            p = tuple((d1 * u[i] + d2 * v[i] + d3 * w[i]) / det for i in range(3))
            if all(dot3(n, p) <= d + 1e-9 for n, d, _ in walls):
                points.append(p)
    out = []
    for n, d, small in walls:
        length = math.sqrt(dot3(n, n))
        eye = look([a / length for a in n], turn, tilt)
        if eye[2] <= 1e-6:
            continue
        on = sorted({(round(q[0], 6), round(q[1], 6)) for q in (look(p, turn, tilt) for p in points if abs(dot3(n, p) - d) < 1e-7)})
        u, v = sum(q[0] for q in on) / len(on), sum(q[1] for q in on) / len(on)
        on.sort(key=lambda q: math.atan2(q[1] - v, q[0] - u))
        out.append(([(-m * a, b) for a, b in on], small, max(0.0, -0.35 * eye[0] + 0.6 * eye[1] + 0.72 * eye[2])))
    return out


HANDS = {1: "#0F6868", -1: "#B45309"}                        # the colour of the small faces: right and left


def crystal(c, x, y, m=1, s=1.0, angle=0.0, width=0.9):
    """The simple crystal of the right (1) or of the left (-1) form with its middle at (x, y), turned on the page by an angle."""
    a = math.radians(angle)
    for pts, small, light in crystal_faces(m):
        place = [(x + s * (u * math.cos(a) - v * math.sin(a)), y + s * (u * math.sin(a) + v * math.cos(a))) for u, v in pts]
        c.polygon(place, color=INK, fill=tint(HANDS[m], 0.25) if small else tint(GREY, 0.72 + 0.24 * light), width=width)


__all__ = ["ALL", "CARBON", "FLOOR", "FULL", "GLASS", "GREY", "HANDS", "INK", "MARKS", "OXYGEN", "PRISM", "PRISM_EDGES", "PYRAMID", "SLIP", "SOURCE", "SQUARE", "STRUT", "TETRA",
           "TODAY", "W", "WATER", "WIDE", "WOOD", "arrow", "atom", "board", "bottle", "canvas", "card", "ch", "corners", "crystal", "dots", "figure",
           "itertools", "look", "mark", "math", "mid", "page", "pattern", "plane", "polar", "prism", "ring", "say", "smooth", "solid", "strip", "strokes",
           "tint", "tower", "when"]
