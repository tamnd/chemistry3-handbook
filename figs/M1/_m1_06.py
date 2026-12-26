"""Shared by the figures of M1, Chapter 6: units with arms, a tree with one random number for each arm, nets of wavy chains, glasses, the marks at the
arms of a molecule, and the count of the gel point."""

import copy
import math
import random

from _m1_04 import FILL, GREY, MARK, ONE, THREE, TWO, WARM, WATER, WRONG, cross, dot, graph, lines, page, panel, tint, words

from chb.figlib import molecules
from chb.figlib.tikz import Canvas


# ------------------------------------------------------------------------------------------ the count
def critical(f, s=None):
    """The conversion at the gel point: equal arms, or with a two-armed partner at the balance s."""
    return 1 / (f - 1) if s is None else 1 / math.sqrt(s * (f - 1))


def number_mean(p, f=3):
    return 1 / (1 - f * p / 2)


def mass_mean(p, f=3):
    return (1 + p) / (1 - (f - 1) * p)


def closed(p, f=3, partner=False):
    """The chance that the way through an arm comes to an end, from u = 1 - q + q u^(f-1) with q = p, or p squared with a partner."""
    q, u = (p * p if partner else p), 0.0
    for _ in range(20000):
        u = 1 - q + q * u ** (f - 1)
    return u


def loose(p, f=3, partner=False):
    """The share of the units that are not in the net."""
    return closed(p, f, partner) ** f


assert abs(loose(0.6) - (0.4 / 0.6) ** 3) < 1e-9 and loose(0.45) > 0.999999 and abs(critical(4, 1) - 0.577) < 0.001


# ------------------------------------------------------------------------------------------ units with arms
def unit(c, p, r=0.13, colour=ONE, full=True, width=1.0):
    c.circle(p, r, fill=colour if full else "white", color=colour, width=width, layer=MARK)


def arm(c, p, a, long=0.5, colour="ink", tip=True, width=1.1, r=0.065):
    """A free arm in the direction a (degrees) with a small open end. Gives the end."""
    q = (p[0] + long * math.cos(math.radians(a)), p[1] + long * math.sin(math.radians(a)))
    c.segment(p, q, color=colour, width=width)
    if tip:
        c.circle(q, r, fill="white", color=colour, width=0.9, layer=MARK)
    return q


def go(p, a, d):
    return p[0] + d * math.cos(math.radians(a)), p[1] + d * math.sin(math.radians(a))


# ------------------------------------------------------------------------------------------ one tree of units with three arms, seen from its middle
DEEP = 5


def numbers(seed=2774):
    """{(generation, place): the random number of the link that leads there}."""
    dice = random.Random(seed)
    return {(g, i): round(dice.random(), 2) for g in range(1, DEEP + 1) for i in range(3 * 2 ** (g - 1))}


def parent(g, i):
    return (0, 0) if g == 1 else (g - 1, i // 2)


def place(g, i, step):
    a = math.radians(90 + 360 * (i + 0.5) / (3 * 2 ** (g - 1))) if g else 0
    return g * step * math.cos(a), g * step * math.sin(a)


def reached(num, p):
    """The units that can be reached from the middle at the conversion p."""
    got = {(0, 0)}
    for k in sorted(num):
        if num[k] < p and parent(*k) in got:
            got.add(k)
    return got


def tree(c, x, y, num, p, step=0.43, r=0.075):
    got = reached(num, p)
    for k, v in num.items():
        a, b = place(*parent(*k), step), place(*k, step)
        a, b = (a[0] + x, a[1] + y), (b[0] + x, b[1] + y)
        hot = k in got
        if v < p:
            c.segment(a, b, color=ONE if hot else GREY, width=1.6 if hot else 0.9)
        c.circle(b, r, fill=ONE if hot else "white", color=ONE if hot else GREY, width=0.7, layer=MARK)
    c.circle((x, y), 1.35 * r, fill=TWO, color=TWO, width=0.7, layer=MARK)
    return got


# ------------------------------------------------------------------------------------------ nets
def wavy(p, q, high=0.1, waves=2.5, n=24):
    """The points of a chain that goes from p to q in waves and begins and ends at the two points."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = math.hypot(dx, dy)
    out = []
    for k in range(n + 1):
        t = k / n
        h = high * math.sin(2 * math.pi * waves * t) * min(1, 4 * t, 4 * (1 - t))
        out.append((p[0] + t * dx - h * dy / d, p[1] + t * dy + h * dx / d))
    return out


def lattice(box, nx, ny, shake, seed):
    """Places for knots: a grid of nx by ny in the box, each one moved a little by chance."""
    dice, (x0, y0, x1, y1) = random.Random(seed), box
    return {(i, j): (x0 + (x1 - x0) * i / (nx - 1) + dice.uniform(-shake, shake) * (0 < i < nx - 1), y0 + (y1 - y0) * j / (ny - 1) + dice.uniform(-shake, shake))
            for i in range(nx) for j in range(ny)}


def net(c, at, colour=GREY, knot=ONE, high=0.09, waves=2.5, width=0.9, r=0.07, leave=()):
    """Wavy chains between neighbours on the grid, and the knots. leave holds the pairs without a chain."""
    for (i, j), p in at.items():
        for k in ((i + 1, j), (i, j + 1)):
            if k in at and ((i, j), k) not in leave:
                c.path(wavy(p, at[k], high, waves), color=colour, width=width)
    for p in at.values():
        c.circle(p, r, fill=knot, color=knot, width=0.5, layer=MARK)


# ------------------------------------------------------------------------------------------ things
def glass(c, x, y, w, h, level, fill, wall=0.07):
    """A straight glass with its lower left corner at (x, y), filled up to the height level."""
    c.polygon([(x + wall, y + wall), (x + w - wall, y + wall), (x + w - wall, y + level), (x + wall, y + level)], fill=fill, color=None, layer=FILL)
    c.segment((x + wall, y + level), (x + w - wall, y + level), color=GREY, width=0.8)
    c.path([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], color="ink", width=1.4)


def marked(c, name, x, y, test, n, away=0.42, only=None, **kw):
    """The skeletal formula of a record with its middle at (x, y), and n marks for arms at each atom that passes the test."""
    mol = copy.deepcopy(molecules.structure(f"structures/{name}.yaml"))
    b = molecules.skeletal(Canvas(), mol, **kw).box
    d = molecules.skeletal(c, mol, at=(x - (b[0] + b[2]) / 2, y - (b[1] + b[3]) / 2), **kw)
    for i, a in enumerate(mol.atoms):
        if not test(a) or (only is not None and i not in only):
            continue
        px, py = d.at[i]
        near = [d.at[v if u == i else u] for u, v in [(q.a, q.b) for q in mol.bonds] if i in (u, v)]
        vx, vy = px - sum(q[0] for q in near) / len(near), py - sum(q[1] for q in near) / len(near)
        up = 1 if vy >= -0.05 else -1
        for k in range(n):
            c.circle((px + 0.24 * (k - (n - 1) / 2), py + up * away), 0.085, fill=TWO, color=TWO, width=0.5, layer=MARK)
    return d


__all__ = ["DEEP", "FILL", "GREY", "MARK", "ONE", "THREE", "TWO", "WARM", "WATER", "WRONG", "arm", "closed", "critical", "cross", "dot", "glass", "go", "graph", "lattice", "lines", "loose", "marked",
           "mass_mean", "net", "number_mean", "numbers", "page", "panel", "parent", "place", "reached", "tint", "tree", "unit", "wavy", "words"]
