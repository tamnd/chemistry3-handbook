"""Shared by the figures of F7, Chapter 10: clouds with two signs on the atoms of a molecule, the sum over the moves, and level diagrams. The dark
blue shade is plus and the light grey one is minus, and each shape has its sign written on it. The shapes are sketches and not computed.

    paint([*p_cloud(v, (0, 0, 0), (0, 0, 1), 1.0), *s_cloud(v, (0, 1, 0.6), 0.4, -1), *bond(c, v, (0, 0, 0), (0, 1, 0.6))])
    total("C3v", (1, 0, 0), "E")                           # (2, -1, -1)
    shelf(c, 3.0, 4.2, 1.6, "2a1", 2)                      # one level with its electrons

A view is v = (turn, tilt, scale, at), with x to the reader, y to the right and z up, as in the tables. Nobody types a character or a combination:
each one comes from _f7_groups.py.
"""

import math

import numpy as np
from _f7 import MINUS, PLUS, colour, plane
from _f7_07 import CLASS, DARK, GROUP, HEAD, MIRROR, PAPER, PLACE, RIGHT, ROWS, SAME, SHADE, TURN, WRONG, M, around, box, cross, dart, group, hook
from _f7_07 import mark, move, page, polar, rims, row, spot3, square, table, tint
from _f7_groups import act, chars, fall

from chb.figlib import boxes

FLAT = (0, 0)                                                                    # the plane yz of the page
EDGE = {1: "#1E3A8A", -1: "#64748B"}
INK = {1: "white", -1: "ink"}
FILL = {1: PLUS, -1: MINUS}
HYDROGEN = [(math.cos(math.radians(t)), math.sin(math.radians(t)), -0.4) for t in PLACE]
CORNERS = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]                     # methane in its cube
SIGNS = ((1, 1, 1, 1), *(tuple(p[j] for p in CORNERS) for j in range(3)))        # a1, and t2 along x, y and z
SIX_MOVES = ("E", "C3", "C3^2", "s1", "s2", "s3")
ARRIVES = (0, 1, 2, 0, 2, 1)                                                     # where the cloud of atom 1 goes under the six moves


def hull(pts):
    """The outline round a set of points of the page."""
    pts = sorted({(round(float(x), 5), round(float(y), 5)) for x, y in pts})

    def half(seq):
        out = []
        for p in seq:
            while len(out) > 1 and (out[-1][0] - out[-2][0]) * (p[1] - out[-2][1]) - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0]) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    return half(pts) + half(pts[::-1])


def disc(at, r, n=40):
    return [(at[0] + r * math.cos(2 * math.pi * k / n), at[1] + r * math.sin(2 * math.pi * k / n)) for k in range(n)]


def paint(parts):
    for _, draw in sorted(parts, key=lambda t: t[0]):
        draw()


def _sign(c, p, sign, size):
    if size is not None:
        c.label(p, "+" if sign > 0 else "-", pos="center", size=size, color=INK[sign])


def s_cloud(c, v, place, r, sign, size="", opacity=0.88, word=None, up=0.5):
    """A round cloud as one part: its size is r in angstroms. The sign stands a little higher than the middle, where the dot of the atom is."""
    if abs(r) < 1e-9:
        return []
    p, z = spot3(place, v)

    def draw():
        c.circle(p, r * v[2], fill=FILL[sign], color=EDGE[sign], width=0.9, opacity=opacity)
        if word:
            c.label(p, word, pos="center", size=size, color=INK[sign])
        else:
            _sign(c, (p[0], p[1] + up * r * v[2]), sign, size)
    return [(z, draw)]


def lobe(c, v, base, way, length, sign, wide=0.33, size="", opacity=0.88):
    """One half of a p cloud: a drop that starts at the atom and points along way."""
    way = np.asarray(way, float) / np.linalg.norm(way)
    base = np.asarray(base, float)
    r = wide * length
    (p, _), (q, z) = spot3(base + 0.04 * length * way, v), spot3(base + (length - r) * way, v)
    pts = hull(disc(p, 0.03 * length * v[2]) + disc(q, r * v[2]))

    def draw():
        c.path(pts, closed=True, fill=FILL[sign], color=EDGE[sign], width=0.9, opacity=opacity)
        _sign(c, q, sign, size)
    return [(z, draw)]


def p_cloud(c, v, base, way, length, sign=1, wide=0.33, size="", opacity=0.88):
    """A p cloud with its plus half along way, or with sign = -1 with its minus half."""
    way = np.asarray(way, float)
    return lobe(c, v, base, way, length, sign, wide, size, opacity) + lobe(c, v, base, -way, length, -sign, wide, size, opacity)


def clover(c, v, base, a, b, length, sign=1, size="small", opacity=0.88):
    """A d cloud with four leaves. The plus leaves lie along a and against a, the minus leaves along b and against b."""
    out = []
    for way, s in ((a, sign), (b, -sign)):
        for f in (1, -1):
            out += lobe(c, v, base, f * np.asarray(way, float), length, s, 0.27, size, opacity)
    return out


def d_zz(c, v, base, length, sign=1, way=(0, 0, 1), size="small", opacity=0.88):
    """The d cloud 2z^2 - x^2 - y^2: two leaves on the axis and a ring round the middle."""
    way = np.asarray(way, float) / np.linalg.norm(way)
    u = np.cross(way, (0.3, 0.5, 0.8))
    u = u / np.linalg.norm(u)
    w, base = np.cross(way, u), np.asarray(base, float)
    ring = [spot3(base + 0.42 * length * (math.cos(t) * u + math.sin(t) * w), v)[0] for t in np.linspace(0, 2 * math.pi, 30)]
    pts = hull([q for p in ring for q in disc(p, 0.13 * length * v[2], 16)])
    z = spot3(base, v)[1]
    out = [(z - 0.02, lambda: c.path(pts, closed=True, fill=FILL[-sign], color=EDGE[-sign], width=0.9, opacity=opacity))]
    for f in (1, -1):
        out += lobe(c, v, base, f * way, length, sign, 0.27, size, opacity)
    return out


def bond(c, v, a, b, color="#94A3B8", width=2.2, lift=0.0, dash="solid"):
    """A stick between two atoms, in two halves, so that the depth is right."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    m, out = (a + b) / 2, []
    for s, t in ((a, m), (m, b)):
        (p, y), (q, z) = spot3(s, v), spot3(t, v)
        out.append(((y + z) / 2 + lift, lambda p=p, q=q: c.segment(p, q, color=color, width=width, dash=dash)))
    return out


def atom(c, v, place, word="", r=0.07, lift=0.02, off=None, size="small"):
    """The place of a nucleus as a small dot, with a letter beside it."""
    p, z = spot3(place, v)

    def draw():
        c.circle(p, r, fill=DARK, color="white", width=0.6)
        if word:
            c.text((p[0] + off[0], p[1] + off[1]) if off else p, word, size=size)
    return [(z + lift, draw)]


WATER = ((0, 0, 0), (0, 0.76, -0.59), (0, -0.76, -0.59))
AMMONIA = ((0, 0, 0), *((0.94 * math.cos(math.radians(t)), 0.94 * math.sin(math.radians(t)), -0.38) for t in PLACE))
METHANE = ((0, 0, 0), *(tuple(0.63 * x for x in p) for p in CORNERS))


def frame(c, v, places, r=0.06, width=2.2, lift=0.0):
    """The sticks and the dots of a molecule: the first place is the middle atom."""
    out = atom(c, v, places[0], r=r, lift=6)
    for p in places[1:]:
        out += bond(c, v, places[0], p, width=width, lift=lift) + atom(c, v, p, r=r, lift=6)
    return out


def water_cloud(c, v, name, size="small", opacity=0.88):
    """The four filled outer orbitals of water as a sketch: which atoms take part, and with which sign."""
    o, a, b = WATER
    if name == "2a1":
        return s_cloud(c, v, o, 0.62, 1, size, opacity) + s_cloud(c, v, a, 0.3, 1, size, opacity) + s_cloud(c, v, b, 0.3, 1, size, opacity)
    if name == "1b2":
        return p_cloud(c, v, o, (0, 1, 0), 0.95, 1, 0.33, size, opacity) + s_cloud(c, v, a, 0.36, 1, size, opacity) + s_cloud(c, v, b, 0.36, -1, size, opacity)
    if name == "3a1":
        return (lobe(c, v, o, (0, 0, 1), 1.2, 1, 0.38, size, opacity) + lobe(c, v, o, (0, 0, -1), 0.62, -1, 0.38, size, opacity)
                + s_cloud(c, v, a, 0.27, -1, size, opacity) + s_cloud(c, v, b, 0.27, -1, size, opacity))
    return p_cloud(c, v, o, (1, 0, 0), 1.05, 1, 0.36, size, opacity)


def methane_cloud(c, v, k, size="small", opacity=0.88):
    """The orbital 2a1 of methane (k = 0) or the member of 1t2 along x, y or z (k = 1, 2, 3)."""
    o, *h = METHANE
    if not k:
        return s_cloud(c, v, o, 0.55, 1, size, opacity) + [q for p in h for q in s_cloud(c, v, p, 0.32, 1, size, opacity)]
    way = tuple(float(j == k - 1) for j in range(3))
    return p_cloud(c, v, o, way, 0.95, 1, 0.33, size, opacity) + [q for p in h for q in s_cloud(c, v, p, 0.32, 1 if p[k - 1] > 0 else -1, size, opacity)]


def bond_cloud(c, v, k, size="small", opacity=0.88):
    """The bond to the hydrogen atom k = 1 to 4 of methane: half the sum of the four orbitals with the signs of this atom."""
    h = np.array(METHANE[k])
    return lobe(c, v, (0, 0, 0), h, 1.55, 1, 0.31, size, opacity) + lobe(c, v, (0, 0, 0), -h, 0.55, -1, 0.36, size, opacity)


def total(g, places, i, start=0, sign=None):
    """The sum over all moves for the row i, from the cloud on the atom start. sign(m) is the factor of the cloud itself."""
    out = [0.0] * len(places)
    for k, moves in enumerate(CLASS[g]):
        for m in moves:
            q = act(m, places[start])
            j = min(range(len(places)), key=lambda n: math.dist(places[n], q))
            out[j] += ROWS[g][i][k] * (sign(m) if sign else 1)
    return out


def small(values):
    """The same pattern with the smallest whole numbers."""
    least = min((abs(x) for x in values if abs(x) > 1e-9), default=1)
    return tuple(round(x / least) for x in values)


def beads(c, at, r, values, big=0.42, start=0, ring=True, size="small", numbers=False, words=None, top=2):
    """A pattern on a ring seen from above: a ball for each atom, with its number on it. The size follows the number, and the shade is the sign."""
    n = len(values)
    pts = [polar(r, start + 360 * k / n, at) for k in range(n)]
    if ring:
        c.path(pts, closed=True, color="#94A3B8", width=1.6)
    for k, (p, x) in enumerate(zip(pts, values, strict=True)):
        if x == 0:
            c.circle(p, 0.09, fill="white", color="muted", width=1.0)
        else:
            s = 1 if x > 0 else -1
            c.circle(p, big * math.sqrt(abs(x) / top), fill=FILL[s], color=EDGE[s], width=1.0)
            c.label(p, (words[k] if words else f"{x:g}"), pos="center", size=size, color=INK[s])
        if numbers:
            q = polar(r + big + 0.22, start + 360 * k / n, at)
            c.text(q, str(k + 1), size="small", color="mutedtext")
    return pts


def shelf(c, x, y, w, name="", electrons=0, many=1, side="right", gap=0.14, color="ink", size="small", width=2.0, dash="solid"):
    """One level: many short lines side by side, w wide together, with electrons from the left and the name at one side. Gives its two ends."""
    one = (w - (many - 1) * gap) / many
    for k in range(many):
        a = x + k * (one + gap)
        c.segment((a, y), (a + one, y), color=color, width=width, dash=dash)
        here = min(2, max(0, electrons - 2 * k)) if electrons <= 2 * many else 0
        if here:
            boxes.spin(c, a + one / 2, y, "ud"[:here], height=0.5)
    if name:
        c.label((x + w + 0.1, y) if side == "right" else (x - 0.1, y), name, pos=side, gap=0, size=size, color=color)
    return (x, y), (x + w, y)


def small_row(name, count=0):
    """The name of an orbital: 3a1 for (A1, 3)."""
    return (str(count) if count else "") + row(name, small=True)


def tie(c, p, q, color="#94A3B8", width=0.9, dash="dashed"):
    """A thin line between two levels."""
    c.segment(p, q, color=color, width=width, dash=dash)


def check():
    three = [(round(x, 6), round(y, 6), z) for x, y, z in HYDROGEN]
    assert small(total("C3v", three, "A1")) == (1, 1, 1) and small(total("C3v", three, "E")) == (2, -1, -1)
    assert all(abs(x) < 1e-9 for x in total("C3v", three, "A2"))
    assert fall("Td", lambda m: sum(math.dist(act(m, p), p) < 0.01 for p in CORNERS)) == {"A1": 1, "T2": 1}
    ring = [polar(1, 60 * k) + (0,) for k in range(6)]

    def up(m):
        return round(act(m, (0, 0, 1))[2])
    assert [small(total("D6h", ring, r, sign=up)) for r in ("A2u", "E1g", "E2u", "B2g")] == [
        (1,) * 6, (2, 1, -1, -2, -1, 1), (2, -1, -1, 2, -1, -1), (1, -1, 1, -1, 1, -1)]
    assert chars("D6h", lambda m: up(m) * sum(math.dist(act(m, p), p) < 0.01 for p in ring)) == [6, 0, 0, 0, -2, 0, 0, 0, 0, -6, 0, 2]
    for g, places in (("C3v", AMMONIA), ("Td", METHANE)):
        assert all(min(math.dist(act(m, p), q) for q in places) < 0.01 for c in CLASS[g] for m in c for p in places)
    assert all(sum(a * b for a, b in zip(p, q, strict=True)) == 0 for p, q in ((s, t) for s in SIGNS for t in SIGNS if s != t))
    print("the combinations of Chapter 10: checked")


__all__ = [
    "AMMONIA", "ARRIVES", "CLASS", "CORNERS", "DARK", "EDGE", "FILL", "FLAT", "GROUP", "HEAD", "HYDROGEN", "INK", "METHANE", "MINUS", "MIRROR", "PAPER", "PLACE", "PLUS", "RIGHT",
    "ROWS", "SAME", "SHADE", "SIGNS", "SIX_MOVES", "TURN", "WATER", "WRONG", "M", "act", "around", "atom", "beads", "bond", "bond_cloud", "box", "boxes", "chars", "clover", "colour",
    "cross", "d_zz", "dart", "disc", "fall", "frame", "group", "hook", "hull", "lobe", "mark", "methane_cloud", "move", "p_cloud", "page", "paint", "plane", "polar", "rims", "row", "s_cloud",
    "shelf", "small", "small_row", "spot3", "square", "table", "tie", "tint", "total", "water_cloud"]

if __name__ == "__main__":
    check()
