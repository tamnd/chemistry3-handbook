"""Shared by the figures of I1, Chapter 7: the numbers of the data set group-13, the places of the atoms of diborane and its
relatives, a drawing of electrons as dots, and the wave of three orbitals in a row."""

import importlib.util
import math
import os

import numpy as np
from _i1_08 import (  # noqa: F401
    DOWN,
    GOOD,
    MARK,
    STICK,
    UP,
    WRONG,
    box,
    ce,
    cross,
    page,
    rect,
    say,
    seen,
    step,
)
from chb.figlib import elements as el
from chb.figlib import tint

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(path):
    spec = importlib.util.spec_from_file_location("group_13", os.path.join(HERE, "..", "..", path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


DATA = _load("data/I1/group-13/fetch.py")
NUMBER = DATA.numbers()
ELECTRON = "#1D4ED8"                                    # one outer electron
SMALL = "footnotesize"
R3 = math.sqrt(3)

# ------------------------------------------------------------------------------------------------ places, in pm
END, BRIDGE, BB, WIDE = 119.6, 133.9, 177.5, 121.8      # diborane, Bartell and Carroll 1965: two links, B to B, angle at the ends


def dimer(end, bridge, middle, wide):
    """The places of a molecule X2L6 with two bridges: X, X, the upper and the lower bridge, and four ends. X-X lies along x,
    the bridges stand up and down, and the ends lie in the level plane."""
    h = math.sqrt(bridge ** 2 - (middle / 2) ** 2)
    a = math.radians(wide / 2)
    x, z = middle / 2 + end * math.cos(a), end * math.sin(a)
    p = [(-middle / 2, 0, 0), (middle / 2, 0, 0), (0, h, 0), (0, -h, 0), (-x, 0, z), (-x, 0, -z), (x, 0, z), (x, 0, -z)]
    return [np.array(q, float) for q in p]


DIBORANE = dimer(END, BRIDGE, BB, WIDE)
LINKS = [(0, 4), (0, 5), (1, 6), (1, 7), (0, 2), (1, 2), (0, 3), (1, 3)]    # four ends, then four links of the bridges


def ethane(middle, end, angle=110.9):
    """X, X and six ends of a molecule like ethane, with the ends of one side between those of the other."""
    a = math.radians(180 - angle)
    out = [(-middle / 2, 0, 0), (middle / 2, 0, 0)]
    for side, first in ((-1, 90), (1, 30)):
        for t in range(3):
            b = math.radians(first + 120 * t)
            out.append((side * (middle / 2 + end * math.cos(a)), end * math.sin(a) * math.sin(b), end * math.sin(a) * math.cos(b)))
    return [np.array(q, float) for q in out]


ETHANE_LINKS = [(0, 1)] + [(0, i) for i in (2, 3, 4)] + [(1, i) for i in (5, 6, 7)]


def _prove():
    d = lambda i, j: float(np.linalg.norm(DIBORANE[i] - DIBORANE[j]))
    assert all(abs(d(*b) - END) < 1e-9 for b in LINKS[:4]) and all(abs(d(*b) - BRIDGE) < 1e-9 for b in LINKS[4:])
    assert abs(d(0, 1) - BB) < 1e-9 and round(d(2, 3)) == 201 and round(d(2, 4)) == 206


_prove()


# ------------------------------------------------------------------------------------------------ balls and sticks
def model(c, at, k, atoms, bonds=(), turn=24, tilt=17, stick=3.0, show="none", size=SMALL, pale=None):
    """Balls [(place, symbol, radius in cm)] and sticks [(i, j)] or [(i, j, colour, width)] around `at`, from back to front, with k cm
    for one unit. A stick starts at the rim of a ball as the eye sees it, so that it never runs over a letter."""
    q = [seen(p, turn, tilt) for p, _, _ in atoms]
    parts = [(v[2], 1, i) for i, v in enumerate(q)]
    parts += [((q[b[0]][2] + q[b[1]][2]) / 2, 0, b) for b in bonds]
    for _, what, d in sorted(parts, key=lambda t: t[:2]):
        if what == 0:
            i, j, colour, width = (*d, STICK, stick) if len(d) == 2 else d
            flat = (q[j] - q[i])[:2]
            u = flat / max(np.linalg.norm(flat), 1e-9)
            a, b = k * q[i][:2] + 0.98 * atoms[i][2] * u, k * q[j][:2] - 0.98 * atoms[j][2] * u
            if np.dot(b - a, u) > 0:
                c.segment(np.array(at) + a, np.array(at) + b, color=colour, width=width)
        else:
            _, s, r = atoms[d]
            place = np.array(at) + k * q[d][:2]
            if pale and d in pale:
                c.circle(place, r, fill=tint(el.colour(s), 0.6), color="muted", width=0.5)
            else:
                el.atom(c, place, s, r=r, show=show, size=size)
    return q


# --------------------------------------------------------------------------------------------- electrons as dots
def dot(c, p, r=0.075, color=ELECTRON):
    c.circle(p, r, fill=color, color="ink", width=0.35)


def pair(c, p, q, at=0.5, gap=0.2, r=0.075):
    """Two dots side by side on the way from p to q."""
    p, q = np.array(p, float), np.array(q, float)
    m, u = p + at * (q - p), (q - p) / np.linalg.norm(q - p)
    n = np.array([-u[1], u[0]])
    for s in (-0.5, 0.5):
        dot(c, m + s * gap * n, r)


def lone(c, p, angle, away, gap=0.2, r=0.055):
    """A lone pair at the distance `away` from p, in the direction `angle`."""
    a = math.radians(angle)
    u, n = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    for s in (-0.5, 0.5):
        dot(c, np.array(p) + away * u + s * gap * n, r, "ink")


def letters(c, p, formula, r=0.27, size=SMALL, color="ink"):
    """A symbol on a small white ground, for drawings with lines."""
    c.circle(p, r, fill="white", color=None)
    c.label(p, ce(formula), pos="center", gap=0, size=size, color=color)


# ------------------------------------------------------------------------------------------ three orbitals in a row
ZB, ZH = 1.30, 1.20                                     # Slater exponents: boron 2s and 2p, hydrogen in a molecule
BOHR = 52.917721                                        # pm


def bridge_wave(a, b, d):
    """The wave a * (left lobe) + b * (1s of hydrogen) + d * (right lobe) in the plane of one bridge, in pm: the hydrogen lies at
    (0, height) and the two boron atoms at (-88.75, 0) and (88.75, 0). Each lobe is a mixture of one 2s and three 2p that points
    at the hydrogen."""
    top = DIBORANE[2][1]
    ns, nh = math.sqrt(ZB ** 5 / (3 * math.pi)), math.sqrt(ZH ** 3 / math.pi)

    def lobe(x, y, x0, y0, ux, uy):
        dx, dy = (x - x0) / BOHR, (y - y0) / BOHR
        r = math.hypot(dx, dy)
        return ns * math.exp(-ZB * r) * (r + 3 * (dx * ux + dy * uy)) / 2   # s and p each have a share of 1 to 3

    def f(x, y):
        ux, uy = (BB / 2) / BRIDGE, top / BRIDGE
        out = b * nh * math.exp(-ZH * math.hypot(x, y - top) / BOHR)
        return out + a * lobe(x, y, -BB / 2, 0, ux, uy) + d * lobe(x, y, BB / 2, 0, -ux, uy)

    return f
