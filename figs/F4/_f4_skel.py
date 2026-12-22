"""Shared by the figures of F4 Chapter 5: one molecule in many kinds of drawing, always from its record.

A figure opens the record itself, with the full name of the file, and gives the molecule to these functions. One unit of
the canvas is one centimetre.
"""

import numpy as np
from _f4_tags import COUNT, MARK, MINUS, PLUS, cross, hook, page, tint

from chb.figlib import elements as el
from chb.figlib import models, molecules
from chb.figlib.tikz import Canvas

BOND, WHOLE = molecules.BOND, 0.80            # a bond of a skeleton, and one between two letters
TOUCH = {"H": 1.20, "C": 1.70, "N": 1.60, "O": 1.55}      # half the distance at which two molecules touch, in angstroms
HIDDEN = {0: "#64748B", 1: PLUS, 2: MARK, 3: COUNT}       # the colour of a corner by the count of its hidden hydrogens


def centred(c, p, draw):
    """Draw with the middle of the box at p. draw(canvas, at) gives a Drawn."""
    b = draw(Canvas(), (0.0, 0.0)).box
    return draw(c, (p[0] - (b[0] + b[2]) / 2, p[1] - (b[1] + b[3]) / 2))


def skeleton(c, mol, p, bond=BOND, **kw):
    """The skeletal formula with its middle at p."""
    return centred(c, p, lambda cc, at: molecules.skeletal(cc, mol, at, bond, **kw))


def whole(c, mol, p, bond=WHOLE, **kw):
    """Every atom with its letter and every bond, with the middle at p."""
    full = mol.with_hydrogens()
    return centred(c, p, lambda cc, at: molecules.skeletal(cc, full, at, bond, letters="all", **kw))


def lines(mol):
    """How many bonds each atom has to atoms that are drawn, a double bond as two."""
    n = [0] * len(mol.atoms)
    for b in mol.bonds:
        n[b.a] += b.order
        n[b.b] += b.order
    return n


def hidden(mol):
    """The hydrogens that the skeleton of a molecule does not show, by the number of the carbon: 4 minus the bonds. The
    record has its own count, and the two must agree."""
    out = {}
    for i, (a, n) in enumerate(zip(mol.atoms, lines(mol), strict=True)):
        if a.symbol == "C" and not a.charge:
            out[i + 1] = 4 - n
            assert out[i + 1] == a.h, (mol.smiles, i + 1)
    return out


def dots(c, drawn, atoms, colour=MARK, r=0.095):
    """A dot on each of the atoms (numbers from 1) of a drawing."""
    for n in atoms:
        c.circle(drawn.atom(n), r, n=30, fill=colour if isinstance(colour, str) else colour[n], color="white", width=0.8)


def spheres(c, mol, p, scale=0.3, turn=0.0, tilt=0.0):
    """The model with full balls: each atom as large as the room that it takes. Two balls at about the same height meet in
    a straight line, so each is cut there. Of the others the higher one covers the lower one."""
    full, xyz = models.mo.solid(mol)
    q = models.view(np.asarray(xyz, float), turn, tilt)
    mid = (q[:, :2].min(axis=0) + q[:, :2].max(axis=0)) / 2
    r = [TOUCH[a.symbol] for a in full.atoms]
    c.fixed = 1.0
    turns = np.linspace(0, 2 * np.pi, 91)[:-1]
    for i in np.argsort(q[:, 2]):
        edge = q[i, :2] + r[i] * np.column_stack([np.cos(turns), np.sin(turns)])
        for j in range(len(q)):
            d = q[j, :2] - q[i, :2]
            if j == i or abs(q[j, 2] - q[i, 2]) > 0.3 or np.hypot(*d) >= r[i] + r[j]:
                continue
            most = (d @ d + r[i] ** 2 - r[j] ** 2) / 2          # beyond this value of x.d the other ball is in front
            edge = cut(edge, q[i, :2], d, most)
        colour = el.colour(full.atoms[i].symbol)
        c.polygon([tuple(np.asarray(p, float) + scale * (e - mid)) for e in edge], fill=colour, color="#1E293B", width=0.6)


def cut(edge, origin, d, most):
    """The part of a polygon with (x - origin).d at most this value."""
    out = []
    for a, b in zip(edge, np.roll(edge, -1, axis=0), strict=True):
        u, v = (a - origin) @ d, (b - origin) @ d
        if u <= most:
            out.append(a)
        if (u <= most) != (v <= most):
            out.append(a + (b - a) * (most - u) / (v - u))
    return np.array(out)


def sticks(c, mol, p, scale=0.5, turn=0.0, tilt=0.0):
    """The model with balls and sticks, with its middle near p."""
    _, xyz = models.mo.solid(mol)
    q = models.view(np.asarray(xyz, float), turn, tilt)[:, :2]
    mid = (q.min(axis=0) + q.max(axis=0)) / 2
    models.molecule(c, mol, turn=turn, tilt=tilt, scale=scale, at=np.asarray(p, float) - scale * mid)


def bonds(c, at, pairs, color="ink", width=molecules.LINE, off=0.09):
    """A drawing by hand: at has the places, pairs has (a, b) for a line, (a, b, 2, side) for a double line, where side is 1
    or -1 for the place of the short second line, and 0 for two equal lines."""
    for a, b, *more in pairs:
        p, q = np.asarray(at[a], float), np.asarray(at[b], float)
        u = (q - p) / np.hypot(*(q - p))
        v = np.array([-u[1], u[0]])
        if not more:
            c.segment(p, q, color=color, width=width)
        elif more[1] == 0:
            for s in (-1, 1):
                c.segment(p + s * off * 0.55 * v, q + s * off * 0.55 * v, color=color, width=width)
        else:
            c.segment(p, q, color=color, width=width)
            c.segment(p + more[1] * off * 1.25 * v + 0.09 * u, q + more[1] * off * 1.25 * v - 0.09 * u, color=color, width=width)


def zigzag(p, n, bond=BOND, up=True):
    """The places of n atoms of a chain that starts at p, with 30 degrees between a bond and the horizontal."""
    return [(p[0] + k * bond * 0.8660254, p[1] + (k % 2) * (0.5 if up else -0.5) * bond) for k in range(n)]


def ray(p, deg, bond=BOND):
    """The place one bond away from p in a direction."""
    return (p[0] + bond * np.cos(np.radians(deg)), p[1] + bond * np.sin(np.radians(deg)))


def hexagon(p, bond=BOND):
    """The six corners of a ring with its middle at p, from the top one against the clock."""
    return [ray(p, 90 + 60 * k, bond) for k in range(6)]


__all__ = ["BOND", "COUNT", "HIDDEN", "MARK", "MINUS", "PLUS", "WHOLE", "bonds", "centred", "cross", "dots", "hexagon", "hidden", "hook",
           "lines", "page", "ray", "skeleton", "spheres", "sticks", "tint", "whole", "zigzag"]
