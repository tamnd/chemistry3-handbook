"""Shared by the figures of M1: the page in centimetres, the colours of the volume, chains of beads, repeat units between
brackets, and boxes with arrows.

    page(c, 5.35, 2.4)
    chain(c, walk(24, seed=3), kinds="ab" * 12)              # beads on a line that bends
    unit(c, molecules.structure("structures/styrene.yaml"), (3, 2))        # the repeat unit of polystyrene
    says(c, 13.3, 0.3, "measured")                           # measured, computed or simulated

A unit of the first kind is a full bead and one of the second kind an open bead with a dot, so that a figure reads in grey.
A radical at the end of a chain is a red dot. A crystal is violet with straight lines, and loose chains are ochre and bend.
"""

import copy
import math
import random

import numpy as np

from chb.figlib import tint
from chb.figlib.molecules import BOND, skeletal

ONE, TWO, THREE = "#1D4ED8", "#B45309", "#0F6868"          # the first, the second and the third kind of unit
RADICAL, CAP = "#BE123C", "#6B7280"                      # the end that grows, and the cap of a chain that sleeps
CRYSTAL, LOOSE = "#86198F", "#A16207"
RIGHT, WRONG = "#0F6868", "#BE123C"
GREY = "#6B7280"
STRUT = r"\strut "                       # keeps the words of a row on one line


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def cross(c, x, y, r=0.16, colour=WRONG, width=1.6):
    """The mark of a wrong thing."""
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour=RIGHT, width=1.8):
    """The mark of a right thing."""
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)


def says(c, x, y, what, pos="left"):
    """Where the points of a figure come from, with the right end of the words at (x, y)."""
    if what.split()[0] not in ("measured", "computed", "simulated"):
        raise ValueError(f"{what}: the first word is measured, computed or simulated")
    c.text((x, y), STRUT + what, pos=pos, color="mutedtext", gap=0)


# ---------------------------------------------------------------------------------------------- chains of beads
def walk(n, start=(0.0, 0.0), step=0.26, turn=55.0, seed=1, toward=None):
    """The places of n beads on a line that bends by up to turn degrees at each bead. The same seed gives the same line.
    toward is a direction in degrees to which the line comes back, so that a chain can cross a page."""
    dice = random.Random(seed)
    a, out = toward if toward is not None else dice.uniform(0, 360), [tuple(start)]
    for _ in range(n - 1):
        x, y = out[-1]
        out.append((x + step * math.cos(math.radians(a)), y + step * math.sin(math.radians(a))))
        a += dice.uniform(-turn, turn)
        if toward is not None:
            a -= 0.35 * ((a - toward + 180) % 360 - 180)
    return out


def row(n, start=(0.0, 0.0), step=0.26, rise=0.0):
    """The places of n beads in a straight row, or in a zigzag with rise."""
    return [(start[0] + k * step, start[1] + (rise if k % 2 else 0.0)) for k in range(n)]


def bead(c, p, kind="a", r=0.1):
    """One unit: a is full, b is open with a dot, c is a square, and * is the end with one electron."""
    if kind == "a":
        c.circle(p, r, fill=ONE, color=ONE, width=0.6)
    elif kind == "b":
        c.circle(p, r, fill="white", color=TWO, width=1.1)
        c.circle(p, 0.3 * r, fill=TWO, color=TWO, width=0.4)
    elif kind == "c":
        x, y = p
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=tint(THREE, 0.6), color=THREE, width=1.0)
    elif kind == "*":
        c.circle(p, 1.7 * r, fill=tint(RADICAL, 0.8), color=RADICAL, width=1.0)
        c.circle(p, 0.7 * r, fill=RADICAL, color=RADICAL, width=0.4)
    else:
        raise ValueError(f"{kind} is not a, b, c or *")


def chain(c, places, kinds="a", r=0.1, colour="ink", width=1.0):
    """A chain of beads at these places. kinds is one letter for all of them, or a letter for each (see `bead`)."""
    kinds = kinds * len(places) if len(kinds) == 1 else kinds
    if len(kinds) != len(places):
        raise ValueError(f"{len(places)} places and {len(kinds)} kinds")
    c.path(places, color=colour, width=width)
    for p, k in zip(places, kinds, strict=True):
        bead(c, p, k, r)


# ---------------------------------------------------------------------------------------------- the repeat unit
def brackets(c, x0, y0, x1, y1, n="n", lip=0.13, colour="ink", width=1.0):
    """The two brackets round a repeat unit, with the number at the lower right."""
    c.path([(x0 + lip, y0), (x0, y0), (x0, y1), (x0 + lip, y1)], color=colour, width=width)
    c.path([(x1 - lip, y0), (x1, y0), (x1, y1), (x1 - lip, y1)], color=colour, width=width)
    if n:
        c.label((x1, y0), n, pos="right", gap=2.5, color=colour)


def unit(c, monomer, at, n="n", bond=BOND, tail=0.62, **kw):
    """The repeat unit that comes from a monomer with one double bond between two carbon atoms, as styrene or propene, with
    `at` in the middle between the two atoms of the chain. It comes from the record of the monomer: the double bond opens,
    the chain runs from left to right, and the groups stand above it. A bond is open at each side and goes through its
    bracket. n="" leaves the brackets out. Gives the ends of the two open bonds, the left one first."""
    twins = [b for b in monomer.bonds if b.order == 2 and not b.aromatic and all(monomer.atoms[i].symbol == "C" for i in (b.a, b.b))]
    if len(twins) != 1:
        raise ValueError(f"{monomer.smiles}: {len(twins)} double bonds of carbon that can open, and a unit needs one")
    i, j = twins[0].a, twins[0].b
    if len(monomer._near(i)) > len(monomer._near(j)):
        i, j = j, i                                                # the end without a group comes first
    if len(monomer._near(i)) > 1:
        raise ValueError(f"{monomer.smiles}: both ends of the double bond have a group; draw this unit by hand")
    mol = copy.deepcopy(monomer)
    mol._bond(i, j).order = 1
    for k in (i, j):
        mol.atoms[k].h += 1                                        # its place in the chain: no electron is left alone
    old = [np.array(p, float) for p in monomer.xy]
    xy = list(old)
    xy[i], xy[j] = np.array([0.0, 0.0]), np.array([math.cos(math.pi / 6), 0.5])
    groups = [k for k in mol._near(j) if k != i]
    for first, up in zip(groups, {0: (), 1: (90,), 2: (125, 55)}[len(groups)], strict=True):
        part, todo = {first}, [first]                              # the atoms of this group, which turns as one piece
        while todo:
            for k in mol._near(todo.pop()):
                if k != j and k not in part:
                    part.add(k)
                    todo.append(k)
        if i in part:
            raise ValueError(f"{monomer.smiles}: the double bond is in a ring, and this unit does not open")
        v = old[first] - old[j]
        a = math.radians(up) - math.atan2(v[1], v[0])
        turn = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
        for k in part:
            xy[k] = xy[j] + turn @ (old[k] - old[j])
    mol.xy = [tuple(p) for p in xy]
    middle = bond * (xy[i] + xy[j]) / 2
    move = np.asarray(at, float) - middle
    d = skeletal(c, mol, at=tuple(bond * xy[0] + move), bond=bond, **kw)
    p, q = bond * xy[i] + move, bond * xy[j] + move
    slope = np.array([math.cos(math.pi / 6), 0.5])
    left, right = p + bond * (1 + tail) * slope * (-1, 1), q + bond * (1 + tail) * slope * (1, -1)
    c.segment(p, left, color="ink", width=0.8)
    c.segment(q, right, color="ink", width=0.8)
    if n:
        x0, y0, x1, y1 = d.box
        half = max(p[0] - x0, x1 - q[0], 0.62 * bond) + 0.12
        brackets(c, p[0] - half, min(y0, p[1]) - 0.3, q[0] + half, max(y1, q[1]) + 0.18, n)
    return tuple(left), tuple(right)


# ---------------------------------------------------------------------------------------------- boxes with arrows
def box(c, x, y, w, h, lines, colour=GREY, strong=False, line=0.42):
    """An idea in a box with its middle at (x, y). lines is one string or a list of lines; one that starts with $ is math.
    Gives (x, y, w, h) for `link`."""
    lines = [lines] if isinstance(lines, str) else list(lines)
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=colour, width=1.4 if strong else 0.8,
                   fill=tint(colour, 0.8 if strong else 0.92))
    for k, t in enumerate(lines):
        c.text((x, y + line * ((len(lines) - 1) / 2 - k)), t if t.startswith("$") else STRUT + t)
    return x, y, w, h


def _edge(b, q):
    """The point where the line from the middle of the box b to the point q leaves the box."""
    x, y, w, h = b
    dx, dy = q[0] - x, q[1] - y
    t = min(w / 2 / abs(dx) if dx else 9e9, h / 2 / abs(dy) if dy else 9e9)
    return x + t * dx, y + t * dy


def link(c, a, b, words="", side=1, colour="ink", dash="solid", at=0.5, width=0.9, gap=0.05):
    """An arrow from the box a to the box b, and what it means beside it: to the left of the way for side=1."""
    p, q = _edge(a, b), _edge(b, a)
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    if d <= 2 * gap:
        raise ValueError("the two boxes touch, so there is no room for an arrow")
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    p, q = (p[0] + gap * u[0], p[1] + gap * u[1]), (q[0] - gap * u[0], q[1] - gap * u[1])
    c.arrow(p, q, color=colour, width=width, dash=dash)
    if words:
        m = (p[0] + at * (q[0] - p[0]), p[1] + at * (q[1] - p[1]))
        c.text(m, words, pos=math.degrees(math.atan2(side * u[0], -side * u[1])), color="mutedtext" if colour == "ink" else colour, gap=3)


__all__ = ["CAP", "CRYSTAL", "GREY", "LOOSE", "ONE", "RADICAL", "RIGHT", "STRUT", "THREE", "TWO", "WRONG", "bead", "box", "brackets", "chain",
           "cross", "hook", "link", "page", "row", "says", "tint", "unit", "walk"]
